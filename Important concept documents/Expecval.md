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

## 3. Role in Quantum Machine Learning (QML)

* **Differentiable Readout:** Because $\langle \psi(\theta) \vert{} M \vert{} \psi(\theta) \rangle$ varies smoothly with gate parameters $\theta$, classical optimizers can compute analytical gradients (via the Parameter-Shift Rule) to train quantum circuits.
* **Multi-Class Routing:** Measuring expectation values across multiple qubits ($\langle Z_1 \rangle, \dots, \langle Z_k \rangle$) or reading projector probabilities ($\langle P_i \rangle$) maps high-dimensional quantum amplitudes into classical feature vectors for downstream neural layers.
