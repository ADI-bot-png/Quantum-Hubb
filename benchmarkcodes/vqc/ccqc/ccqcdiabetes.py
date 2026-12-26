import time
import numpy as np
import pandas as pd
import pennylane as qml
import torch
import torch.nn as nn
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import MinMaxScaler


data = pd.read_csv("diabetes.csv")
zero_missing_cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
data[zero_missing_cols] = data[zero_missing_cols].replace(0, np.nan)

y = data.pop("Outcome").values
X = data.values


n_qubits = 8
n_layers = 3
dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def angle_ccqc_8q(inputs, weights):

    qml.AngleEmbedding(inputs, wires=range(n_qubits), rotation="Y")

    qml.StronglyEntanglingLayers(weights, wires=range(n_qubits))

    return [qml.expval(qml.PauliZ(i)) for i in range(4)]


class PureAngleCCQC8Q(nn.Module):
    def __init__(self, n_layers=3, n_qubits=8):
        super().__init__()
        self.weights = nn.Parameter(0.1 * torch.randn(n_layers, n_qubits, 3))
        self.bias    = nn.Parameter(torch.zeros(1))

    def forward(self, x):
        expvals = torch.stack(angle_ccqc_8q(x, self.weights), dim=1).float()
        # Sum local Z expectations + bias (zero classical Linear layers!)
        return 2.0 * expvals.sum(dim=1) + self.bias


def train_and_predict(X_tr, y_tr, X_va, epochs=75, lr=0.03):
    torch.manual_seed(42)
    model = PureAngleCCQC8Q(n_layers=n_layers, n_qubits=n_qubits)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=0.03)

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

total_params = sum(p.numel() for p in PureAngleCCQC8Q().parameters())
print(f"8-Qubit Angle Pure CCQC Parameters: {total_params} (72 quantum angles + 1 bias)\n", flush=True)

for fold, (train_idx, val_idx) in enumerate(skf.split(X, y), 1):

    imputer = SimpleImputer(strategy="median")
    X_tr_imp = imputer.fit_transform(X[train_idx])
    X_va_imp = imputer.transform(X[val_idx])


    low_clip  = np.percentile(X_tr_imp, 2, axis=0)
    high_clip = np.percentile(X_tr_imp, 98, axis=0)
    X_tr_clip = np.clip(X_tr_imp, low_clip, high_clip)
    X_va_clip = np.clip(X_va_imp, low_clip, high_clip)

    
    scaler = MinMaxScaler(feature_range=(0, np.pi))
    X_tr_scaled = scaler.fit_transform(X_tr_clip)
    X_va_scaled = scaler.transform(X_va_clip)

    X_tr = torch.tensor(X_tr_scaled, dtype=torch.float32)
    X_va = torch.tensor(X_va_scaled, dtype=torch.float32)
    y_tr_np, y_va_np = y[train_idx], y[val_idx]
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
    f"\nSUMMARY 8-Qubit Angle Pure CCQC (Outlier-Clipped MinMax) | Train Err: {mean_tr:.4f} "
    f"| Val Err: {mean_va:.4f} | Val Acc: {1 - mean_va:.4f} | Gen Gap: {mean_va - mean_tr:+.4f} "
    f"| ROC-AUC: {np.mean(va_aucs):.4f} | Time: {elapsed:.1f}s",
    flush=True
)
