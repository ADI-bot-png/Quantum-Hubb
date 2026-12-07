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
1 & 1 \\ 
1 & -1 
\end{bmatrix}
$$

which when operated on a basis state maps it into a superposition state, for instance

$$
H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}} \quad \text{and} \quad H|1\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}
$$

### iv) The Pauli-Y (Y) gate
The Y gate combines the actions of both the X and Z gates, meaning it flips the state of the qubit while also applying a complex phase shift. In Dirac notation, this functionality is accomplished by the matrix Y, where

$$
Y = \begin{bmatrix} 
0 & -i \\ 
i & 0 
\end{bmatrix}
$$

which when operated on a basis state flips the state and introduces an imaginary phase factor $i$, for instance

$$
Y|0\rangle = i|1\rangle \quad \text{and} \quad Y|1\rangle = -i|0\rangle
$$

### v) The Phase (S) gate
Also known as the $\sqrt{Z}$ gate, the S gate leaves the $|0\rangle$ state unchanged and applies a quarter-turn ($90^\circ$ or $\pi/2$) phase shift to the $|1\rangle$ state. In quantum methods, this functionality is accomplished by the matrix S, where

$$
S = \begin{bmatrix} 
1 & 0 \\ 
0 & i 
\end{bmatrix}
$$

which when operated on a basis state multiplies the $|1\rangle$ component by $i$, for instance

$$
S|0\rangle = |0\rangle \quad \text{and} \quad S|1\rangle = i|1\rangle
$$

### vi) The $\pi/8$ (T) gate
The T gate is a finer phase-shift gate (equal to $\sqrt{S}$) that leaves $|0\rangle$ unchanged and shifts the phase of the $|1\rangle$ state by $45^\circ$ ($\pi/4$). It is crucial for universal quantum computation. In Dirac notation, this functionality is accomplished by the matrix T, where

$$
T = \begin{bmatrix} 
1 & 0 \\ 
0 & e^{i\pi/4} 
\end{bmatrix}
$$

which when operated on a basis state applies this smaller phase rotation to $|1\rangle$, for instance

$$
T|0\rangle = |0\rangle \quad \text{and} \quad T|1\rangle = e^{i\pi/4}|1\rangle
$$



$$
T|0\rangle = |0\rangle \quad \text{and} \quad T|1\rangle = e^{i\pi/4}|1\rangle
$$




<p align="center">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/x_h_z_gates_bloch.gif" alt="X, H, and Z Gates" width="45%">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/y_s_t_gates_bloch.gif" alt="Y, S, and T Gates" width="45%">
</p>

## 2) Multi-Qubit Gates

### i) The Controlled-NOT (CNOT / CX) gate
The CNOT gate operates on two qubits: a **control qubit** and a **target qubit**. It acts like a conditional classical XOR gate—if the control qubit is in state \(\vert{}1\rangle\), it flips the target qubit (applying an X gate); if the control qubit is \(\vert{}0\rangle\), it leaves the target qubit unchanged. Because it can entangle two separate qubits (such as creating Bell states), it is one of the most essential building blocks in quantum circuits.

#### Circuit Representation
```text
Control (q0) ────●────
                 │
Target  (q1) ────⊕────
```

#### Matrix Formation
In the standard 2-qubit computational basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$, this conditional bit-flip functionality is accomplished by the $4 \times 4$ unitary matrix $CNOT$, where

$$
CNOT = \begin{bmatrix} 
1 & 0 & 0 & 0 \\ 
0 & 1 & 0 & 0 \\ 
0 & 0 & 0 & 1 \\ 
0 & 0 & 1 & 0 
\end{bmatrix}
$$

#### Mathematical Function
Using Dirac outer-product notation, the operator projects the control qubit onto $|0\rangle$ (doing nothing) or $|1\rangle$ (applying $X$ to the target):

$$
CNOT = |0\rangle\langle 0| \otimes I + |1\rangle\langle 1| \otimes X
$$

When operated on the two-qubit basis states $|c, t\rangle$, it maps $|c, t\rangle \rightarrow |c, c \oplus t\rangle$ (where $\oplus$ is addition modulo 2):

$$
CNOT|00\rangle = |00\rangle, \quad CNOT|01\rangle = |01\rangle, \quad CNOT|10\rangle = |11\rangle, \quad CNOT|11\rangle = |10\rangle
$$

<p align="center">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/cnot_gate.png" width="70%">

</p>



### ii) The Controlled-Z (CZ) gate
The CZ gate is a two-qubit gate that applies a phase-flip (Z gate) to the target qubit **if and only if** both the control and target qubits are in the \(\vert{}1\rangle\) state. Unlike the CNOT gate, the CZ gate is completely symmetric—it does not matter which qubit is designated as the control and which is the target. It is widely used in superconducting quantum processors (like IBM and Google hardware) because it is often easier to implement physically than CNOT.

#### Circuit Representation
```text
Control (q0) ────●────
                 │
Target  (q1) ────●────
```
*(Alternatively drawn with a standard `[Z]` box on the target wire.)*

#### Matrix Formation
In the computational basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$, this conditional phase-shift functionality is accomplished by the diagonal $4 \times 4$ matrix $CZ$, where

$$
CZ = \begin{bmatrix} 
1 & 0 & 0 & 0 \\ 
0 & 1 & 0 & 0 \\ 
0 & 0 & 1 & 0 \\ 
0 & 0 & 0 & -1 
\end{bmatrix}
$$

#### Mathematical Function
Using Dirac outer-product notation, the CZ operator is expressed as:

$$
CZ = |0\rangle\langle 0| \otimes I + |1\rangle\langle 1| \otimes Z
$$

When operated on the two-qubit basis states $|c, t\rangle$, it leaves $|00\rangle$, $|01\rangle$, and $|10\rangle$ untouched while introducing a $-1$ phase factor to $|11\rangle$:

$$
CZ|00\rangle = |00\rangle, \quad CZ|01\rangle = |01\rangle, \quad CZ|10\rangle = |10\rangle, \quad CZ|11\rangle = -|11\rangle
$$

<p align="center">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/cz_gate.png" width="70%">

</p>



### iii) The SWAP gate
The SWAP gate is a two-qubit operation that exchanges the quantum states of two qubits. It is purely a routing operation—if qubit q₀ is in state \(\vert{}\psi\rangle\) and qubit q₁ is in state \(\vert{}\phi\rangle\), applying SWAP transforms the joint state \(\vert{}\psi\rangle \otimes \vert{}\phi\rangle\) into \(\vert{}\phi\rangle \otimes \vert{}\psi\rangle\). In real quantum hardware where qubits have limited physical connectivity, SWAP gates are used to move quantum information between non-adjacent qubits (often decomposed into three alternating CNOT gates).

#### Circuit Representation
```text
Qubit 0 (q0) ────×────
                 │
Qubit 1 (q1) ────×────
```

#### Matrix Formation
In the standard 2-qubit computational basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$, this state-exchanging functionality is accomplished by the $4 \times 4$ unitary matrix $SWAP$, where

$$
SWAP = \begin{bmatrix} 
1 & 0 & 0 & 0 \\ 
0 & 0 & 1 & 0 \\ 
0 & 1 & 0 & 0 \\ 
0 & 0 & 0 & 1 
\end{bmatrix}
$$

#### Mathematical Function
Using Dirac outer-product notation, the SWAP operator maps every basis state $|a, b\rangle \rightarrow |b, a\rangle$:

$$
SWAP = |00\rangle\langle 00| + |01\rangle\langle 10| + |10\rangle\langle 01| + |11\rangle\langle 11|
$$

When operated on the two-qubit basis states, it leaves $|00\rangle$ and $|11\rangle$ unchanged while swapping $|01\rangle$ and $|10\rangle$:

$$
SWAP|00\rangle = |00\rangle, \quad SWAP|01\rangle = |10\rangle, \quad SWAP|10\rangle = |01\rangle, \quad SWAP|11\rangle = |11\rangle
$$

<p align="center">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/swap_gate.png" width="70%">
</p>


### iv) The Toffoli (CCNOT) gate
The Toffoli gate—also known as the **Controlled-Controlled-NOT (CCNOT)** gate—is a three-qubit gate consisting of two control qubits and one target qubit. It flips the target qubit (applying an \(X\) gate) **if and only if** both control qubits are in the \(\vert{}1\rangle\) state; otherwise, all qubits remain unchanged. Because it can simulate classical NAND and AND gates reversibly, the Toffoli gate is universal for classical reversible computation and plays a major role in quantum error correction and arithmetic circuits.

#### Circuit Representation
```text
Control 1 (q0) ────●────
                   │
Control 2 (q1) ────●────
                   │
Target    (q2) ────⊕────
```

#### Matrix Formation
In the 3-qubit computational basis $\{|000\rangle, |001\rangle, |010\rangle, |011\rangle, |100\rangle, |101\rangle, |110\rangle, |111\rangle\}$, this doubly-controlled bit-flip is accomplished by the $8 \times 8$ unitary matrix $CCNOT$, where

$$
CCNOT = \begin{bmatrix} 
1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 
0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 
0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\ 
0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 
0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 
0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ 
0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 \\ 
0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 
\end{bmatrix}
$$

#### Mathematical Function
Using Dirac outer-product notation, the Toffoli operator applies $I$ unless both control qubits are $|1\rangle$, in which case it applies $X$ to the target:

$$
CCNOT = \big(|00\rangle\langle 00| + |01\rangle\langle 01| + |10\rangle\langle 10|\big) \otimes I + |11\rangle\langle 11| \otimes X
$$

When operated on three-qubit basis states $|c_1, c_2, t\rangle$, it maps $|c_1, c_2, t\rangle \rightarrow |c_1, c_2, t \oplus (c_1 \cdot c_2)\rangle$:

$$
CCNOT|110\rangle = |111\rangle, \quad CCNOT|111\rangle = |110\rangle, \quad \text{and } CCNOT|c_1, c_2, t\rangle = |c_1, c_2, t\rangle \text{ for all other states}
$$

<p align="center">
  <img src="https://github.com/ADI-bot-png/Material-Support-to-Qhubb/blob/main/toffoli_gate.png" width="70%">
</p>
