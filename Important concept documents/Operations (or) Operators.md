# Singular Value Decomposition (SVD) & Polar Decomposition

## 1. Singular Value Decomposition (SVD)

**Conceptual Overview:**  
Quantum states represented as kets undergo matrix transformations to encode data, manipulate amplitudes, or steer a system toward a structured probabilistic outcome. While native quantum circuits rely on reversible unitary gates, complex operations—such as data embedding, measurement effects, or non-unitary layers in Quantum Machine Learning (QML)—require breaking arbitrary transformations down into executable steps. Singular Value Decomposition (SVD) factorizes any linear operator into three structured stages: an initial basis rotation, a pure directional scaling along orthogonal axes, and a final basis rotation. By isolating the scaling weights (singular values) from the unitary rotations, SVD exposes the entanglement structure across qubits and allows complex matrix operations to be systematically mapped onto quantum circuits.

**Mathematical Form:**  
Any matrix $A$ (including non-square or non-symmetric operators) can be decomposed into three matrices:

$$A = U D V^\dagger$$

where $U$ and $V$ are unitary rotation matrices ($U^\dagger U = I$, $V^\dagger V = I$), and $D$ is a diagonal matrix containing non-negative real singular values ($\sigma_i \ge 0$).

### Step-by-Step Working (Matrix Representation)

Let's decompose matrix $A$:

$$A = \begin{pmatrix} 0.2 & 0.2 \\\\ 0.4 & 1 \end{pmatrix}$$

**1. Compute $A^T A$ to make it symmetric:**

$$A^T A = \begin{pmatrix} 0.2 & 0.4 \\\\ 0.2 & 1 \end{pmatrix} \begin{pmatrix} 0.2 & 0.2 \\\\ 0.4 & 1 \end{pmatrix} = \begin{pmatrix} 0.20 & 0.44 \\\\ 0.44 & 1.04 \end{pmatrix}$$

**2. Find eigenvalues ($\lambda_i$) of $A^T A$ and take square roots for $D$:**  
Solving $\det(A^T A - \lambda I) = 0$ gives $\lambda_1 \approx 1.2283$ and $\lambda_2 \approx 0.0117$.

$$\sigma_1 = \sqrt{1.2283} \approx 1.108, \quad \sigma_2 = \sqrt{0.0117} \approx 0.108 \implies D = \begin{pmatrix} 1.108 & 0 \\\\ 0 & 0.108 \end{pmatrix}$$

**3. Find normalized eigenvectors of $A^T A$ to form $V$:**

$$V \approx \begin{pmatrix} 0.393 & -0.919 \\\\ 0.919 & 0.393 \end{pmatrix}$$

**4. Compute columns of $U$ using $u_i = \frac{1}{\sigma_i} A v_i$:**

$$U \approx \begin{pmatrix} 0.237 & -0.972 \\\\ 0.972 & 0.237 \end{pmatrix}$$

**5. Final SVD Matrix Product ($A = U D V^T$):**

$$\begin{pmatrix} 0.2 & 0.2 \\\\ 0.4 & 1 \end{pmatrix} \approx \begin{pmatrix} 0.237 & -0.972 \\\\ 0.972 & 0.237 \end{pmatrix} \begin{pmatrix} 1.108 & 0 \\\\ 0 & 0.108 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\\\ -0.919 & 0.393 \end{pmatrix}$$


<img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/svd_bloch.gif" width="45%">
---

## 2. Polar Decomposition

**Conceptual Overview:**  
Where SVD separates a transformation into two distinct rotations sandwiching a scaling step, Polar Decomposition consolidates the operation into a direct two-stage sequence: a pure positive stretching followed by a single unitary rotation. Analogous to representing a complex number by its magnitude and phase ($r e^{i\theta}$), it partitions any square matrix transformation into its amplitude distortion and its coherent rotational alignment. Within quantum circuits and QML workflows, this provides a direct mechanism to separate reversible unitary gate evolution from non-unitary noise or contraction, enabling distorted operators to be resolved back to their nearest valid unitary gate.

**Mathematical Form:**  
Any square operator $A$ can be factored into a unitary operator $W$ and a positive semi-definite operator $J$:

$$A = W J$$

where $J = \sqrt{A^\dagger A} = V D V^\dagger$ is Hermitian with non-negative eigenvalues, and $W = U V^\dagger$ is unitary.

### Step-by-Step Working (Matrix Representation)

Using the components from our SVD of matrix $A$:

**1. Compute the positive stretch matrix $J = V D V^T$:**

$$J \approx \begin{pmatrix} 0.393 & -0.919 \\\\ 0.919 & 0.393 \end{pmatrix} \begin{pmatrix} 1.108 & 0 \\\\ 0 & 0.108 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\\\ -0.919 & 0.393 \end{pmatrix} = \begin{pmatrix} 0.263 & 0.362 \\\\ 0.362 & 0.954 \end{pmatrix}$$

**2. Compute the unitary rotation matrix $W = U V^T$:**

$$W \approx \begin{pmatrix} 0.237 & -0.972 \\\\ 0.972 & 0.237 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\\\ -0.919 & 0.393 \end{pmatrix} = \begin{pmatrix} 0.986 & -0.164 \\\\ 0.164 & 0.986 \end{pmatrix}$$

**3. Final Polar Matrix Product ($A = W J$):**

$$\begin{pmatrix} 0.2 & 0.2 \\\\ 0.4 & 1 \end{pmatrix} \approx \begin{pmatrix} 0.986 & -0.164 \\\\ 0.164 & 0.986 \end{pmatrix} \begin{pmatrix} 0.263 & 0.362 \\\\ 0.362 & 0.954 \end{pmatrix}$$

<img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/polar_bloch.gif" width="45%">
