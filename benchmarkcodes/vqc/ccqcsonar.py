import time
import numpy as np
import pandas as pd
import pennylane as qml
import torch
import torch.nn as nn
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder, RobustScaler


data = pd.read_csv("sonar data.csv", header=None)
y = LabelEncoder().fit_transform(data.pop(data.columns[-1]))
X = data.values

row_mean = np.mean(X, axis=1, keepdims=True)
row_std  = np.std(X, axis=1, keepdims=True)
row_max  = np.max(X, axis=1, keepdims=True)
row_norm = np.linalg.norm(X, axis=1, keepdims=True)
X_64 = np.hstack([X, row_mean, row_std, row_max, row_norm])


n_qubits = 6
n_layers = 5
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def pure_ccqc_circuit(inputs, weights):
    norms = torch.linalg.norm(inputs, dim=-1, keepdim=True) + 1e-8
    qml.StatePrep(inputs / norms, wires=range(n_qubits))
    qml.StronglyEntanglingLayers(weights, wires=range(n_qubits))
    return qml.expval(qml.PauliZ(0))


class PureCCQC(nn.Module):
    def __init__(self, n_layers=5, n_qubits=6):
        super().__init__()
        self.weights = nn.Parameter(0.1 * torch.randn(n_layers, n_qubits, 3))
        self.bias    = nn.Parameter(torch.zeros(1))

    def forward(self, x):
        expval = pure_ccqc_circuit(x, self.weights).float()
        return 4.0 * expval + self.bias

def train_and_predict(X_tr, y_tr, X_va, epochs=80, lr=0.03):
    torch.manual_seed(42)
    model = PureCCQC(n_layers=n_layers, n_qubits=n_qubits)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=0.05)

    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad()
        logits = model(X_tr)
        loss = criterion(logits, y_tr)
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.no_grad():
        tr_probs = torch.sigmoid(model(X_tr)).numpy()
        va_probs = torch.sigmoid(model(X_va)).numpy()
    return tr_probs, va_probs


start = time.time()
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
tr_errs, va_errs, va_aucs = [], [], []

total_params = sum(p.numel() for p in PureCCQC().parameters())
print(f"Pure CCQC Trainable Parameters: {total_params} (90 quantum angles + 1 scalar bias)\n", flush=True)

for fold, (train_idx, val_idx) in enumerate(skf.split(X_64, y), 1):
    scaler = RobustScaler()
    X_tr = torch.tensor(scaler.fit_transform(X_64[train_idx]), dtype=torch.float32)
    X_va = torch.tensor(scaler.transform(X_64[val_idx]), dtype=torch.float32)
    y_tr_np = y[train_idx]
    y_va_np = y[val_idx]
    y_tr = torch.tensor(y_tr_np, dtype=torch.float32)

    tr_probs, va_probs = train_and_predict(X_tr, y_tr, X_va)

    tr_err = 1.0 - accuracy_score(y_tr_np, (tr_probs >= 0.5).astype(int))
    va_err = 1.0 - accuracy_score(y_va_np, (va_probs >= 0.5).astype(int))
    va_auc = roc_auc_score(y_va_np, va_probs)

    tr_errs.append(tr_err)
    va_errs.append(va_err)
    va_aucs.append(va_auc)

    print(
        f"Fold {fold}/5 | Train Err: {tr_err:.4f} | Val Err: {va_err:.4f} "
        f"| Gap: {va_err - tr_err:+.4f} | ROC-AUC: {va_auc:.4f}",
        flush=True
    )

elapsed = time.time() - start
mean_tr = np.mean(tr_errs)
mean_va = np.mean(va_errs)
print(
    f"\nSUMMARY Pure CCQC (Schuld) | Train Err: {mean_tr:.4f} | Val Err: {mean_va:.4f} "
    f"| Val Acc: {1 - mean_va:.4f} | Gen Gap: {mean_va - mean_tr:+.4f} "
    f"| ROC-AUC: {np.mean(va_aucs):.4f} | Time: {elapsed:.1f}s",
    flush=True
)

