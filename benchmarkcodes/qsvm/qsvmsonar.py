import time
import numpy as np
import pandas as pd
import pennylane as qml
import torch
import torch.nn as nn
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.svm import SVC


data = pd.read_csv("sonar data.csv", header=None)
y = LabelEncoder().fit_transform(data.pop(data.columns[-1]))
X = data.values

row_mean = np.mean(X, axis=1, keepdims=True)
row_std  = np.std(X, axis=1, keepdims=True)
row_max  = np.max(X, axis=1, keepdims=True)
row_norm = np.linalg.norm(X, axis=1, keepdims=True)
X_64 = np.hstack([X, row_mean, row_std, row_max, row_norm])


n_qubits = 8
n_blocks = 8
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def adaptive_sonar_feature_map(x, input_scales, var_weights):
    scaled_x = (x * input_scales).view(-1, n_blocks, n_qubits)
    for b in range(n_blocks):
        for q in range(n_qubits):
            qml.RY(scaled_x[:, b, q], wires=q)
        for q in range(n_qubits):
            qml.RZ(var_weights[b, q], wires=q)
        for q in range(n_qubits):
            qml.CNOT(wires=[q, (q + 1) % n_qubits])
    return qml.state()

def compute_torch_kernel(A, B, input_scales, var_weights):
    states_A = adaptive_sonar_feature_map(A, input_scales, var_weights)
    states_B = adaptive_sonar_feature_map(B, input_scales, var_weights)
    return torch.abs(torch.matmul(states_A, torch.conj(states_B).T)) ** 2

def kernel_target_alignment(K, y_pm):
    Y = torch.outer(y_pm, y_pm)
    return torch.sum(K * Y) / (torch.norm(K) * torch.norm(Y) + 1e-8)


start = time.time()
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

tr_errs, va_errs, va_aucs, sv_counts = [], [], [], []

print("--- Running Adaptive QSVM (8-Qubit QKA + SVC | 60+4 Spectral Features) ---\n", flush=True)

for fold, (train_idx, val_idx) in enumerate(skf.split(X_64, y), 1):
    scaler = StandardScaler()
    X_tr_t = torch.tensor(scaler.fit_transform(X_64[train_idx]), dtype=torch.float32)
    X_va_t = torch.tensor(scaler.transform(X_64[val_idx]), dtype=torch.float32)
    y_tr_np, y_va_np = y[train_idx], y[val_idx]
    y_tr_pm = torch.tensor(2 * y_tr_np - 1, dtype=torch.float32)


    torch.manual_seed(42)
    input_scales = nn.Parameter(torch.full((64,), 0.12))
    var_weights  = nn.Parameter(0.1 * torch.randn(n_blocks, n_qubits))
    optimizer = torch.optim.Adam([input_scales, var_weights], lr=0.015, weight_decay=0.02)

    for epoch in range(35):
        optimizer.zero_grad()
        K_tr = compute_torch_kernel(X_tr_t, X_tr_t, input_scales, var_weights)
        loss = 1.0 - kernel_target_alignment(K_tr, y_tr_pm)
        loss.backward()
        optimizer.step()

    with torch.no_grad():
        K_tr_opt = compute_torch_kernel(X_tr_t, X_tr_t, input_scales, var_weights).numpy()
        K_va_opt = compute_torch_kernel(X_va_t, X_tr_t, input_scales, var_weights).numpy()

    qsvm = SVC(kernel="precomputed", C=2.0, random_state=42).fit(K_tr_opt, y_tr_np)

    tr_err = 1.0 - accuracy_score(y_tr_np, qsvm.predict(K_tr_opt))
    va_err = 1.0 - accuracy_score(y_va_np, qsvm.predict(K_va_opt))
    va_auc = roc_auc_score(y_va_np, qsvm.decision_function(K_va_opt))

    tr_errs.append(tr_err)
    va_errs.append(va_err)
    va_aucs.append(va_auc)
    sv_counts.append(len(qsvm.support_))

    print(
        f"Fold {fold}/5 | Train Err: {tr_err:.4f} | Val Err: {va_err:.4f} "
        f"| Val Acc: {1 - va_err:.4f} | ROC-AUC: {va_auc:.4f} | SVs: {len(qsvm.support_)}",
        flush=True
    )

mean_tr = np.mean(tr_errs)
mean_va = np.mean(va_errs)
print("\n" + "=" * 85)
print(
    f"Adaptive QSVM (8-Qubit QKA) | Train Err: {mean_tr:.4f} | Val Err: {mean_va:.4f} "
    f"| Val Acc: {1 - mean_va:.4f} | ROC-AUC: {np.mean(va_aucs):.4f} "
    f"| Avg Params: ~{128 + int(np.mean(sv_counts)) + 1} | Time: {time.time() - start:.1f}s"
)
print("=" * 85, flush=True)

