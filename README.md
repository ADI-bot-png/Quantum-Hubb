# Quantum-Hubb
This is my total study under the Quantum field 

All the topics handled are in time-sequence manner as its a proof of what i have worked on:--

# Realizing the Bloch Sphere
All of us studying this repository , know that The Bloch Sphere forms the basic of the Quantum field , the Hilbert space it holds and on a loose terms every aspect related to quantum is expressed through this Bloch sphere


So on a loose term we can say that , its realizing the Introduction/ basics to quantum computation etc.

It all starts with representing qubits' states analytically as partial mathematical distinct objects with its own characteristic property , borrowed from quantum mechanics , the notation used is the Dirac Notation , This notation gives a easy to understand method of viewing the quantum state as a matrix of complex number , and together they form the vector in a Hilbert space / Hilbert field 

                        The ket representation->    |1> = [0 1]  |0> = [1 0]
                        The Bra representation ->  <1| = [0      <0| = [1
                                                          1]            0]

Further curiosity to this field , function and its mechanism can be easily entertained through structural access to the internet

On my understanding , and according to the better scope of this documentation , let us focus on the visualization and realising the Hilbert space along with the Bloch sphere with the help of qubit manipulation (using quantum gates).



Long concept in crisp , ket are the quantum state representation of the qubit in matrix form and are subject to matrix transformations , such that the transformed matrices/output formed serves any purpose as the state declares. This can be explored further like linking the qubit to certain state and then linking it to any data , and actually having a structured probabilistic way to end up in a state , through multiple circuits (series of qubit manipulation either using gates or programmed logic) 



These matrix transformations are brought upon as Analogical to the gates used in (Classical) Bit manipulation , and hence have there name as "Quantum gates" 

There are two kinds of quantum gates :- 
            1> Single Qubit Quantum Gates 
            2> Multi qubits Quantum Gates


## 1) Single-Qubit Gates

### i) The NOT (X) gate
This is analogous to the NOT gate in classical bits. In Dirac notation, this functionality of toggling the qubit's state is accomplished by the matrix X, where

$$
X = \begin{bmatrix} 
0 & 1 \\ 
1 & 0 
\end{bmatrix}
$$

which when operated on a basis state reverses its value completely, for instance

$$
X|0\rangle = |1\rangle \quad \text{and} \quad X|1\rangle = |0\rangle
$$

### ii) The Phase-Flip (Z) gate
Unlike the X gate which flips the state, the Z gate leaves the $|0\rangle$ state unchanged and flips the sign (phase) of $|1\rangle$. In Dirac notation, this functionality of introducing a phase shift is accomplished by the matrix Z, where

$$
Z = \begin{bmatrix} 
1 & 0 \\ 
0 & -1 
\end{bmatrix}
$$


which when operated on a state alters the phase of the $|1\rangle$ component, for instance

$$
Z|0\rangle = |0\rangle \quad \text{and} \quad Z|1\rangle = -|1\rangle
$$

### iii) The Hadamard (H) gate
This gate has no classical analog and is used to create superposition, putting a qubit into an equal combination of both $|0\rangle$ and $|1\rangle$ states. In Dirac notation, this functionality is accomplished by the matrix H, where

$$
H = \frac{1}{\sqrt{2}} \begin{bmatrix} 
1 & 0 \\ 
0 & -1 
\end{bmatrix}
$$

which when operated on a basis state maps it into a superposition state, for instance

$$
H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}} \quad \text{and} \quad H|1\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}
$$


### Bloch Sphere Visualization ($X \rightarrow H \rightarrow Z$)
The animation below shows a qubit starting in $|0\rangle$ and sequentially passing through the **NOT ($X$)**, **Hadamard ($H$)**, and **Pauli-Z ($Z$)** gates:

<p align="center">
  <img src="x_h_z_gates_bloch.gif" alt="Bloch Sphere Animation of X, H, and Z Gates" width="450">
</p>











