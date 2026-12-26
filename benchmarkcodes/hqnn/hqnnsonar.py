import time
import numpy as np
import pandas as pd
import pennylane as qml
import torch
import torch.nn as nn
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler

data = pd.read_csv("sonar data.csv", header=None)
y = LabelEncoder().fit_transform(data.pop(data.columns[-1]))
X = data.values

row_mean = np.mean(X, axis=1, keepdims=True)
row_std  = np.std(X, axis=1, keepdims=True)
row_max  = np.max(X, axis=1, keepdims=True)
row_norm = np.linalg.norm(X, axis=1, keepdims=True)
X_64 = np.hstack([X, row_mean, row_std, row_max, row_norm])

n_qubits = 4
n_layers = 2
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def quantum_core(angles_4, q_weights):
    for l in range(n_layers):
        qml.AngleEmbedding(angles_4, wires=range(n_qubits), rotation="Y")
        qml.StronglyEntanglingLayers(q_weights[l : l + 1], wires=range(n_qubits))
    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]


class CustomHybridQNN(nn.Module):
    def __init__(self, in_features=64, n_qubits=4, n_layers=2):
        super().__init__()
        self.dropout    = nn.Dropout(p=0.30)
        self.compressor = nn.Linear(in_features, n_qubits)                       
        self.q_weights  = nn.Parameter(0.1 * torch.randn(n_layers, n_qubits, 3))
        self.readout    = nn.Linear(n_qubits, 1)                                 

    def forward(self, x):
       
        angles_4 = 1.2 * torch.tanh(self.compressor(self.dropout(x)))
        q_out = torch.stack(quantum_core(angles_4, self.q_weights), dim=1).float()
        return self.readout(q_out).squeeze(-1)


start = time.time()
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

tr_errs, va_errs, va_aucs = [], [], []
total_params = sum(p.numel() for p in CustomHybridQNN().parameters())
print(f"--- Running Fixed Hybrid QNN (64->4 Qubits, 2 Re-uploading Layers | {total_params} Params) ---\n", flush=True)

for fold, (train_idx, val_idx) in enumerate(skf.split(X_64, y), 1):
    scaler = StandardScaler()
    X_tr = torch.tensor(scaler.fit_transform(X_64[train_idx]), dtype=torch.float32)
    X_va = torch.tensor(scaler.transform(X_64[val_idx]), dtype=torch.float32)
    y_tr_np, y_va_np = y[train_idx], y[val_idx]
    y_tr = torch.tensor(y_tr_np, dtype=torch.float32)

    torch.manual_seed(42)
    model = CustomHybridQNN(in_features=64, n_qubits=n_qubits, n_layers=n_layers)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.02, weight_decay=0.05)

    for epoch in range(90):
        model.train()
        optimizer.zero_grad()
        loss = criterion(model(X_tr), y_tr)
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.no_grad():
        tr_probs = torch.sigmoid(model(X_tr)).numpy()
        va_probs = torch.sigmoid(model(X_va)).numpy()

    tr_err = 1.0 - accuracy_score(y_tr_np, (tr_probs >= 0.5).astype(int))
    va_err = 1.0 - accuracy_score(y_va_np, (va_probs >= 0.5).astype(int))
    va_auc = roc_auc_score(y_va_np, va_probs)

    tr_errs.append(tr_err)
    va_errs.append(va_err)
    va_aucs.append(va_auc)

    print(
        f"Fold {fold}/5 | Train Err: {tr_err:.4f} | Val Err: {va_err:.4f} "
        f"| Val Acc: {1 - va_err:.4f} | Gap: {va_err - tr_err:+.4f} | ROC-AUC: {va_auc:.4f}",
        flush=True
    )

mean_tr = np.mean(tr_errs)
mean_va = np.mean(va_errs)
print("\n" + "=" * 90)
print(
    f"FINAL Fixed Hybrid QNN (64->4) | Train Err: {mean_tr:.4f} | Val Err: {mean_va:.4f} "
    f"| Val Acc: {1 - mean_va:.4f} | Gen Gap: {mean_va - mean_tr:+.4f} "
    f"| ROC-AUC: {np.mean(va_aucs):.4f} | Time: {time.time() - start:.1f}s"
)
print("=" * 90, flush=True)
