# Singular Value Decomposition (SVD) & Polar Decomposition

## 1. Singular Value Decomposition (SVD)

**Intuition:**  
SVD takes any complicated transformation and breaks it into three simple actions: rotate the axes cleanly, stretch along those axes, and rotate to the final angle. In quantum computing, this separates standard reversible gate rotations from irreversible stretching and reveals whether qubits are entangled.

**Mathematical Form:**  
Any matrix $A$ (even non-square or non-symmetric) can be factored into three matrices:

```math
A = U D \(V^\dagger\)
```

where $U$ and $V$ are unitary rotation matrices ($U^\dagger U = I$, $V^\dagger V = I$), and $D$ is a diagonal matrix of non-negative real singular values ($\sigma_i \ge 0$).

<details>
<summary><strong>Step-by-Step Working (Matrix Representation)</strong></summary>

Let's decompose matrix $A$:

```math
A \(= \begin{pmatrix} 0.2 & 0.2 \\ 0.4 & 1 \end{pmatrix}\)
```

**1. Compute $A^T A$ to make it symmetric:**

```math
A^T A \(= \begin{pmatrix} 0.2 & 0.4 \\ 0.2 & 1 \end{pmatrix} \begin{pmatrix} 0.2 & 0.2 \\ 0.4 & 1 \end{pmatrix} = \begin{pmatrix} 0.20 & 0.44 \\ 0.44 & 1.04 \end{pmatrix}\)
```

**2. Find eigenvalues ($\lambda_i$) of $A^T A$ and take square roots for $D$:**  
Solving $\det(A^T A - \lambda I) = 0$ gives $\lambda_1 \approx 1.2283$ and $\lambda_2 \approx 0.0117$.

```math
\(\sigma_1 = \sqrt{1.2283} \approx 1.108, \quad \sigma_2 = \sqrt{0.0117} \approx 0.108 \implies D = \begin{pmatrix} 1.108 & 0 \\ 0 & 0.108 \end{pmatrix}\)
```

**3. Find normalized eigenvectors of $A^T A$ to form $V$:**

```math
V \(\approx \begin{pmatrix} 0.393 & -0.919 \\ 0.919 & 0.393 \end{pmatrix}\)
```

**4. Compute columns of $U$ using $u_i = \frac{1}{\sigma_i} A v_i$:**

```math
U \(\approx \begin{pmatrix} 0.237 & -0.972 \\ 0.972 & 0.237 \end{pmatrix}\)
```

**5. Final SVD Matrix Product ($A = U D V^T$):**

```math
\(\begin{pmatrix} 0.2 & 0.2 \\ 0.4 & 1 \end{pmatrix} \approx \begin{pmatrix} 0.237 & -0.972 \\ 0.972 & 0.237 \end{pmatrix} \begin{pmatrix} 1.108 & 0 \\ 0 & 0.108 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\ -0.919 & 0.393 \end{pmatrix}\)
```

</details>

---

## 2. Polar Decomposition

**Intuition:**  
Polar decomposition combines the two rotations of SVD into one, splitting a transformation into just two steps: stretch first, then rotate. In quantum computing and QML, this splits noisy operations into a pure distortion part and the closest valid unitary quantum gate.

**Mathematical Form:**  
Any square operator $A$ can be written as the product of a unitary operator $W$ and a positive semi-definite operator $J$:

```math
A = W J
```

where $J = \sqrt{A^\dagger A} = V D V^\dagger$ is Hermitian with non-negative eigenvalues, and $W = U V^\dagger$ is unitary.

<details>
<summary><strong>Step-by-Step Working (Matrix Representation)</strong></summary>

Using the components from our SVD of matrix $A$:

**1. Compute the positive stretch matrix $J = V D V^T$:**

```math
J \(\approx \begin{pmatrix} 0.393 & -0.919 \\ 0.919 & 0.393 \end{pmatrix} \begin{pmatrix} 1.108 & 0 \\ 0 & 0.108 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\ -0.919 & 0.393 \end{pmatrix} = \begin{pmatrix} 0.263 & 0.362 \\ 0.362 & 0.954 \end{pmatrix}\)
```

**2. Compute the unitary rotation matrix $W = U V^T$:**

```math
W \(\approx \begin{pmatrix} 0.237 & -0.972 \\ 0.972 & 0.237 \end{pmatrix} \begin{pmatrix} 0.393 & 0.919 \\ -0.919 & 0.393 \end{pmatrix} = \begin{pmatrix} 0.986 & -0.164 \\ 0.164 & 0.986 \end{pmatrix}\)
```

**3. Final Polar Matrix Product ($A = W J$):**

```math
\(\begin{pmatrix} 0.2 & 0.2 \\ 0.4 & 1 \end{pmatrix} \approx \begin{pmatrix} 0.986 & -0.164 \\ 0.164 & 0.986 \end{pmatrix} \begin{pmatrix} 0.263 & 0.362 \\ 0.362 & 0.954 \end{pmatrix}\)
```

</details>
