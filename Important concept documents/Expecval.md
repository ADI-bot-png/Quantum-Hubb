# Projectors (Projection Operators) in Quantum Computing

## Conceptual Overview
Quantum states represented as kets undergo matrix transformations to steer a system through a circuit, while directional filtering isolates specific state components from a larger superposition. A **projector** (or projection operator) is a linear matrix operator that extracts the exact amplitude component of a quantum state aligned with a target state or subspace, zeroing out everything orthogonal to it. Within quantum circuits and Quantum Machine Learning (QML), orthogonal projectors govern post-measurement state collapse, define stabilizer syndrome checks in error correction, and act as subspace masks in Quantum Singular Value Transformation (QSVT).

---

## 1. Mathematical Form & Axioms

For any normalized target state $\vert{}\phi\rangle$ (column vector) and its conjugate transpose bra $\langle\phi\vert{}$ (row vector), the projector $P_\phi$ is constructed via their **outer product**:

$$P_\phi = \vert{}\phi\rangle\langle\phi\vert{}$$

When applied to an arbitrary quantum state $\vert{}\psi\rangle$, it filters out orthogonal directions and retains only the component along $\vert{}\phi\rangle$:

$$P_\phi \vert{}\psi\rangle = \big(\vert{}\phi\rangle\langle\phi\vert{}\big)\vert{}\psi\rangle = \langle\phi\vert{}\psi\rangle \, \vert{}\phi\rangle$$

### Defining Axioms
Any valid orthogonal projector $P$ must satisfy two strict algebraic properties:
1. **Idempotence ($P^2 = P$):** Projecting a state a second time leaves it unchanged because it already lies entirely within the target subspace.
2. **Hermiticity ($P^\dagger = P$):** The matrix equals its own conjugate transpose, restricting its eigenvalues strictly to $1$ (inside the subspace) and $0$ (orthogonal to it).

---

## 2. Step-by-Step Working (Matrix Representation)

For a single qubit in the computational basis $\vert{}0\rangle = \begin{pmatrix} 1 \\\\ 0 \end{pmatrix}$ and $\vert{}1\rangle = \begin{pmatrix} 0 \\\\ 1 \end{pmatrix}$:

**1. Construct the $\vert{}0\rangle$ Projector ($P_0$):**

$$P_0 = \vert{}0\rangle\langle 0\vert{} = \begin{pmatrix} 1 \\\\ 0 \end{pmatrix} \begin{pmatrix} 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix}$$

**2. Construct the $\vert{}1\rangle$ Projector ($P_1$):**

$$P_1 = \vert{}1\rangle\langle 1\vert{} = \begin{pmatrix} 0 \\\\ 1 \end{pmatrix} \begin{pmatrix} 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\\\ 0 & 1 \end{pmatrix}$$

**3. Filter a Superposition State:**  
Given a normalized state $\vert{}\psi\rangle = 0.6\vert{}0\rangle + 0.8\vert{}1\rangle = \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix}$, applying $P_0$ eliminates the orthogonal $\vert{}1\rangle$ amplitude:

$$P_0 \vert{}\psi\rangle = \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix} = \begin{pmatrix} 0.6 \\\\ 0 \end{pmatrix} = 0.6\vert{}0\rangle$$

**4. Verify Idempotence ($P_0^2 = P_0$):**

$$P_0^2 = \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} = P_0$$

---

## 3. State Collapse & Subspace Filtering

For a complete set of orthogonal projectors satisfying $\sum_i P_i = I$:

* **Post-Measurement State Collapse:** When a projective measurement yields outcome $i$, the state snaps onto the projected vector and re-normalizes by its Euclidean norm:

$$\vert{}\psi_{\text{after}}\rangle = \frac{P_i \vert{}\psi\rangle}{\Vert{} P_i \vert{}\psi\rangle \Vert{}} = \frac{0.6\vert{}0\rangle}{0.6} = \vert{}0\rangle$$

* **Subspace Projectors:** Summing orthogonal projectors isolates multi-qubit subspaces without disturbing internal superpositions (used in quantum error correction parity checks and block encoding):

$$P_{\text{even}} = \vert{}00\rangle\langle 00\vert{} + \vert{}11\rangle\langle 11\vert{}$$


# Expectation Values in Quantum Computing

## Conceptual Overview
While quantum states evolve as complex superpositions inside a circuit, extracting classical information requires measuring observables and aggregating their outcomes into a continuous statistical readout. An **expectation value** represents the average numerical outcome obtained across infinitely many identical state preparations and measurements. Constructed directly from orthogonal projectors via spectral decomposition, expectation values bridge quantum probability amplitudes and classical post-processing—serving as the differentiable output layer in Variational Quantum Circuits and Quantum Machine Learning (QML).

---

## 1. Mathematical Form & Connection to Projectors

For a normalized quantum state $\vert{}\psi\rangle$ and a Hermitian observable $M$ ($M = M^\dagger$), the expectation value is defined as the inner product:

$$\langle M \rangle = \langle \psi \vert{} M \vert{} \psi \rangle$$

### Spectral Decomposition Bridge
Any Hermitian observable $M$ decomposes into its real eigenvalues $\lambda_i$ weighted by their corresponding orthogonal projectors $P_i = \vert{}e_i\rangle\langle e_i\vert{}$:

$$M = \sum_i \lambda_i P_i$$

Sandwiching this expansion between $\langle\psi\vert{}$ and $\vert{}\psi\rangle$ establishes the exact relationship between projectors and expectation values:

$$\langle M \rangle = \langle \psi \vert{} \left( \sum_i \lambda_i P_i \right) \vert{} \psi \rangle = \sum_i \lambda_i \underbrace{\langle \psi \vert{} P_i \vert{} \psi \rangle}_{\langle P_i \rangle = p(i)} = \sum_i \lambda_i \, p(i)$$

* **Projector Expectation ($\langle P_i \rangle$):** Yields the exact probability $p(i) = \vert{}\langle e_i \vert{} \psi \rangle\vert{}^2$ of collapsing into basis state $\vert{}e_i\rangle$.
* **Observable Expectation ($\langle M \rangle$):** Computes the weighted average of the observable's eigenvalues $\lambda_i$ scaled by those projector probabilities.

---

## 2. Step-by-Step Working (Matrix Representation)

Consider a normalized single-qubit superposition state $\vert{}\psi\rangle$ and the Pauli-$Z$ observable:

$$\vert{}\psi\rangle = 0.6\vert{}0\rangle + 0.8\vert{}1\rangle = \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix}, \quad Z = \begin{pmatrix} 1 & 0 \\\\ 0 & -1 \end{pmatrix}$$

**1. Decompose $Z$ into Computational Projectors ($P_0$ and $P_1$):**  
With eigenvalues $\lambda_0 = +1$ and $\lambda_1 = -1$:

$$Z = (+1)P_0 + (-1)P_1 = \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} - \begin{pmatrix} 0 & 0 \\\\ 0 & 1 \end{pmatrix}$$

**2. Compute Projector Expectations (Outcome Probabilities):**

$$\langle P_0 \rangle = \begin{pmatrix} 0.6 & 0.8 \end{pmatrix} \begin{pmatrix} 1 & 0 \\\\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix} = 0.36$$

$$\langle P_1 \rangle = \begin{pmatrix} 0.6 & 0.8 \end{pmatrix} \begin{pmatrix} 0 & 0 \\\\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix} = 0.64$$

**3. Compute Total Observable Expectation ($\langle Z \rangle$):**

$$\langle Z \rangle = \langle \psi \vert{} Z \vert{} \psi \rangle = \begin{pmatrix} 0.6 & 0.8 \end{pmatrix} \begin{pmatrix} 1 & 0 \\\\ 0 & -1 \end{pmatrix} \begin{pmatrix} 0.6 \\\\ 0.8 \end{pmatrix} = (1)(0.36) + (-1)(0.64) = -0.28$$

---

## 3. Relationship Between Projectors & Expectation Values

Projectors and expectation values operate as two halves of the same measurement pipeline—one isolates outcome probabilities, while the other aggregates them into a single statistical readout:

* **Projectors Extract Individual Probabilities ($\langle P_i \rangle$):** Evaluating the expectation value of a single orthogonal projector $P_i = \vert{}e_i\rangle\langle e_i\vert{}$ yields the exact Born's rule probability $p(i)$ of collapsing into basis state $\vert{}e_i\rangle$:

$$\langle P_i \rangle = \langle \psi \vert{} P_i \vert{} \psi \rangle = \vert{}\langle e_i \vert{} \psi \rangle\vert{}^2 = p(i)$$

* **Observables Aggregate Weighted Projectors ($\langle M \rangle$):** Via spectral decomposition ($M = \sum_i \lambda_i P_i$), any Hermitian observable's expectation value is simply the linear combination of its projector probabilities scaled by their corresponding eigenvalues $\lambda_i$:

$$\langle M \rangle = \sum_i \lambda_i \langle P_i \rangle = \sum_i \lambda_i \, p(i)$$
