import time
import numpy as np
import pandas as pd
import pennylane as qml
import torch
import torch.nn as nn
from sklearn.decomposition import PCA
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# 1. Load Sonar dataset (208 rows, 60 features)
data = pd.read_csv("sonar data.csv", header=None)
y = LabelEncoder().fit_transform(data.pop(data.columns[-1]))
X = data.values

# 2. Pure Quantum Data-Reuploading CCQC (6 Qubits, 4 Re-uploading Layers)
n_qubits = 6
n_layers = 4
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def reuploading_ccqc(inputs, input_weights, circuit_weights):
    # Re-upload the 6 features at EVERY layer with trainable frequency weights!
    for l in range(n_layers):
        qml.AngleEmbedding(inputs * input_weights[l], wires=range(n_qubits), rotation="Y")
        qml.StronglyEntanglingLayers(circuit_weights[l : l + 1], wires=range(n_qubits))
    # Local 3-qubit readout (avoids global barren plateau, still 100% pure quantum expectation sum)
    return [qml.expval(qml.PauliZ(i)) for i in range(3)]

class PureReuploadingCCQC(nn.Module):
    def __init__(self, n_layers=4, n_qubits=6):
        super().__init__()
        # Trainable frequency scalers for inputs (4 * 6 = 24 params)
        self.input_weights   = nn.Parameter(torch.ones(n_layers, n_qubits))
        # Trainable quantum gate angles (4 * 6 * 3 = 72 params)
        self.circuit_weights = nn.Parameter(0.1 * torch.randn(n_layers, n_qubits, 3))
        # Single scalar bias (1 param) -> Total = 97 parameters (Zero nn.Linear layers!)
        self.bias            = nn.Parameter(torch.zeros(1))

    def forward(self, x):
        expvals = torch.stack(
            reuploading_ccqc(x, self.input_weights, self.circuit_weights), dim=1
        ).float()
        # Sum the 3 local Z expectations + bias (no classical matrix multiplication!)
        return 3.0 * expvals.sum(dim=1) + self.bias

# 3. 5-Fold Stratified Cross-Validation Benchmark
start = time.time()
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
tr_errs, va_errs, va_aucs = [], [], []

total_params = sum(p.numel() for p in PureReuploadingCCQC().parameters())
print(f"Pure Re-Uploading CCQC Params: {total_params} (24 input scales + 72 gate angles + 1 bias)\n", flush=True)

for fold, (train_idx, val_idx) in enumerate(skf.split(X, y), 1):
    # Fit StandardScaler -> PCA(6) -> MinMaxScaler(-pi, pi) strictly inside each fold!
    scaler = StandardScaler()
    pca = PCA(n_components=n_qubits, random_state=42)
    angle_scaler = MinMaxScaler(feature_range=(-np.pi, np.pi))

    X_tr_np = angle_scaler.fit_transform(pca.fit_transform(scaler.fit_transform(X[train_idx])))
    X_va_np = angle_scaler.transform(pca.transform(scaler.transform(X[val_idx])))

    X_tr = torch.tensor(X_tr_np, dtype=torch.float32)
    X_va = torch.tensor(X_va_np, dtype=torch.float32)
    y_tr_np, y_va_np = y[train_idx], y[val_idx]
    y_tr = torch.tensor(y_tr_np, dtype=torch.float32)

    torch.manual_seed(42)
    model = PureReuploadingCCQC(n_layers=n_layers, n_qubits=n_qubits)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.03, weight_decay=0.05)

    for epoch in range(50):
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
        f"| Gap: {va_err - tr_err:+.4f} | ROC-AUC: {va_auc:.4f}",
        flush=True
    )

elapsed = time.time() - start
mean_tr = np.mean(tr_errs)
mean_va = np.mean(va_errs)
print(
    f"\nSUMMARY Pure Re-Uploading CCQC | Train Err: {mean_tr:.4f} | Val Err: {mean_va:.4f} "
    f"| Val Acc: {1 - mean_va:.4f} | Gen Gap: {mean_va - mean_tr:+.4f} "
    f"| ROC-AUC: {np.mean(va_aucs):.4f} | Time: {elapsed:.1f}s",
    flush=True
)
