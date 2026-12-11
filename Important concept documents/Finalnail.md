## Qiskit Circuit Architecture, Dynamic Control & Job Execution

Qiskit constructs quantum algorithms by combining **quantum and classical registers**, **modular custom instructions**, **real-time classical control flow**, and **primitive job execution (`Sampler` and `Estimator`)**.

---

### 1. Registers & Circuit Initialization
A `QuantumCircuit` is built from two fundamental components:
* **`QuantumRegister`:** Allocates named physical/virtual qubits initialized to the ground state \(\vert{}0\rangle\).
* **`ClassicalRegister`:** Allocates classical bits used to store measurement outcomes and drive conditional logic.

#### Code
```python
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

q = QuantumRegister(2, "q")
c = ClassicalRegister(2, "c")
qc = QuantumCircuit(q, c)

qc.h(q[0])          # Put q[0] into superposition
qc.cx(q[0], q[1])   # Entangle q[0] and q[1]
print(qc.draw("text"))
```

#### Output
```text
     ┌───┐     
q_0: ┤ H ├──■──
     └───┘┌─┴─┐
q_1: ─────┤ X ├
          └───┘
c: 2/══════════
```

---

### 2. Measuring Qubits: Full Readout vs. Individual Classical Bits
Measurement collapses a qubit's superposition into a classical bit (`0` or `1`):
* **`qc.measure_all()`:** Measures every qubit at the end of a circuit and automatically attaches a classical register named `meas`.
* **`qc.measure(q[i], c[j])`:** Measures a specific qubit into a chosen classical bit, keeping the result available mid-circuit for conditional branching.

#### Code
```python
# Selective measurement into specific classical bits
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])
print(qc.draw("text"))
```

#### Output
```text
     ┌───┐     ┌─┐   
q_0: ┤ H ├──■──┤M├───
     └───┘┌─┴─┐└╥┘┌─┐
q_1: ─────┤ X ├─╫─┤M├
          └───┘ ║ └╥┘
c: 2/═══════════╩══╩═
                0  1 
```

---

### 3. Reusing Collapsed Qubits
Once measured, a qubit collapses into a definite classical basis state (\(\vert{}0\rangle\) or \(\vert{}1\rangle\)). To **reuse** that same physical qubit in a subsequent step:
1. Reset it back to \(\vert{}0\rangle\) using `qc.reset(q[0])` (or a conditional \(X\) gate if the measured bit is `1`).
2. Re-apply a Hadamard gate (`H`) to generate a fresh superposition.

#### Code
```python
q = QuantumRegister(1, "q")
c = ClassicalRegister(2, "c")
qc = QuantumCircuit(q, c)

# First use
qc.h(q[0])
qc.measure(q[0], c[0])

# Reset & reuse the same qubit
qc.reset(q[0])
qc.h(q[0])
qc.measure(q[0], c[1])

print(qc.draw("text"))
```

#### Output
```text
     ┌───┐┌─┐     ┌───┐┌─┐
  q: ┤ H ├┤M├─|0>─┤ H ├┤M├
     └───┘└╥┘     └───┘└╥┘
c: 2/══════╩════════════╩═
           0            1 
```

---

### 4. Custom Circuits as Reusable Instructions
Any subcircuit can be encapsulated into a black-box gate using `.to_instruction()`, allowing modular reuse across larger circuits without rewriting gate sequences.

#### Code
```python
# Build reusable 2-qubit Bell block
sub = QuantumCircuit(2, name="BellPair")
sub.h(0)
sub.cx(0, 1)
bell_inst = sub.to_instruction()

# Append into a larger 3-qubit circuit
main_qc = QuantumCircuit(3)
main_qc.append(bell_inst, [0, 1])
main_qc.append(bell_inst, [1, 2])
print(main_qc.draw("text"))
```

#### Output
```text
     ┌───────────┐             
q_0: ┤0          ├─────────────
     │  BellPair │┌───────────┐
q_1: ┤1          ├┤0          ├
     └───────────┘│  BellPair │
q_2: ─────────────┤1          ├
                  └───────────┘
```

---

### 5. Dynamic Control Flow (`for`, `if_test`, `while_loop`)
Qiskit supports both **compile-time Python loops** (`for`) and **real-time dynamic control flow** (`if_test`, `while_loop`) that react to mid-circuit measurement results:
* **`if_test((c[i], 1))`:** Applies quantum operations conditionally based on a classical bit value (used in quantum teleportation and active reset).
* **`while_loop((c, 0))`:** Repeats a quantum block until a classical register condition changes.

#### Code
```python
q = QuantumRegister(1, "q")
c = ClassicalRegister(3, "c")
qc = QuantumCircuit(q, c)

# Generate 3 random bits on 1 qubit using a for-loop + if_test reset
for i in range(3):
    qc.h(q[0])
    qc.measure(q[0], c[i])
    with qc.if_test((c[i], 1)):
        qc.x(q[0])

print(qc.draw("text"))
```

#### Output
```text
     ┌───┐┌─┐   ┌──────┐   ┌───┐┌─┐   ┌──────┐   ┌───┐┌─┐   ┌──────┐
  q: ┤ H ├┤M├───┤ If-0 ├───┤ H ├┤M├───┤ If-0 ├───┤ H ├┤M├───┤ If-0 ├
     └───┘└╥┘   └──╥───┘   └───┘└╥┘   └──╥───┘   └───┘└╥┘   └──╥───┘
c: 3/══════╩═══════╬═════════════╩═══════╬═════════════╩═══════╬════
           0       ╚═c_0=1       1       ╚═c_1=1       2       ╚═c_2=1
```

---

### 6. Running Circuits as Jobs (`StatevectorSampler` & `StatevectorEstimator`)
In Qiskit V2 primitives, circuits are submitted as **Primitive Unified Blocs (PUBs)** via `.run()` to execute simulation or hardware jobs:
* **`StatevectorSampler`:** Samples bitstring counts over a specified number of `shots`.
* **`StatevectorEstimator`:** Computes exact or shot-based expectation values \(\langle \psi \vert{} O \vert{} \psi \rangle\) for Pauli observables.

#### Code
```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler, StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp

# Bell state circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# 1. Sampler Job (requires measurements)
qc_meas = qc.copy()
qc_meas.measure_all()
sampler = StatevectorSampler()
sampler_job = sampler.run([qc_meas], shots=1024)
counts = sampler_job.result()[0].data.meas.get_counts()
print("Sampler Counts:", counts)

# 2. Estimator Job (evaluates observable expectation value)
observable = SparsePauliOp("ZZ")
estimator = StatevectorEstimator()
est_job = estimator.run([(qc, observable)])
ev = est_job.result()[0].data.evs
print("Estimator <ZZ>:", round(float(ev), 4))
```

#### Output
```text
Sampler Counts: {'00': 518, '11': 506}
Estimator <ZZ>: 1.0
```
