# Quantum-Hubb
This is my total study under the Quantum field 

All the topics handled are in time-sequence manner as its a proof of what i have worked on:--

## Realizing the Bloch Sphere
All of us studying this repository , know that The Bloch Sphere forms the basic of the Quantum field , the Hilbert space it holds and on a loose terms every aspect related to quantum is expressed through this Bloch sphere


So on a loose term we can say that , This section is about realizing the Introduction/ basics to QML and which will further integrate into fields of ERC and PQC in the coming future

It all starts with representing qubits' states analytically as partial mathematical distinct objects with its own characteristic property , borrowed from quantum mechanics , the notation used is the Dirac Notation , This notation gives a easy to understand method of viewing the quantum state as a matrix of complex number , and together they form the vector in a Hilbert space / Hilbert field 

                        The ket representation->    |1> = [0 1]  |0> = [1 0]
                        The Bra representation ->  <1| = [0      <0| = [1
                                                          1]            0]

Further curiosity to this field , function and its mechanism can be easily entertained through structural access to the internet

On my understanding , and according to the better scope of this documentation , let us focus on the visualization and realising the Hilbert space along with the Bloch sphere with the help of qubit manipulation (using quantum gates).



Long concept in crisp , ket are the quantum state representation of the qubit in matrix form and are subject to matrix transformations , such that the transformed matrices/output formed serves any purpose as the state declares. This can be explored further like linking the qubit to certain state and then linking it to any data , and actually having a structured probabilistic way to end up in a state , through multiple circuits (series of qubit manipulation either using gates or programmed logic) 



These matrix transformations are brought upon as Analogical to the gates used in (Classical) Bit manipulation , and hence have there name as "Quantum gates" 

The [Quantum Gates](https://github.com/ADI-bot-png/Quantum-Hubb/blob/main/Important%20concept%20documents/Quantum%20Gates.md) form the base of Quantum ML
But the Quantum gates Are , after all the simple operations on the multi-state possible Qubit , which will hardly be the case when dealing with Important algorithms , It will on its own be a a series of many Quantum gates applied in some predefined right order , ,, But how is such Circuit is formed 


This Circuit is Formed by series of transformations which will transform them through and into simple gates , this breakdown of any process into simpler gates and so as to make Quantum Circuit is brought about by [SVD and Polar Decomposition](https://github.com/ADI-bot-png/Quantum-Hubb/blob/main/Important%20concept%20documents/Operations%20(or)%20Operators.md)  which breaks down a larger matrix transformation into its easier constituent to be applied about. On a larger scale , These form one of the important tricks in field of QML , where the features are scaled / compressed or encoded into more useful and efficient fields and spaces. 

Okay , now we have applied the Qubit through multiple gates , and then we have the vector space with different weights of each state , which on squared gives the total probability (for a normalized space) , but how do we measure it ? We measure it through the method of [Expectation values](https://github.com/ADI-bot-png/Quantum-Hubb/blob/main/Important%20concept%20documents/ExpectationValue.md) and getting them on [Projectors](https://github.com/ADI-bot-png/Quantum-Hubb/blob/main/Important%20concept%20documents/Projectors.md)


Projectors and expectation values operate as two halves of the same measurement pipeline—one isolates outcome probabilities, while the other aggregates them into a single statistical readout:

* **Projectors Extract Individual Probabilities ($\langle P_i \rangle$):** Evaluating the expectation value of a single orthogonal projector $P_i = \vert{}e_i\rangle\langle e_i\vert{}$ yields the exact Born's rule probability $p(i)$ of collapsing into basis state $\vert{}e_i\rangle$:

$$\langle P_i \rangle = \langle \psi \vert{} P_i \vert{} \psi \rangle = \vert{}\langle e_i \vert{} \psi \rangle\vert{}^2 = p(i)$$

Okay after all of this , the whole of working must be completed as a sequence of operations , where the qubits are represented by wires and the certain transformations are brought by co-ordinated entangling gates , and through different workflows that are brought into light through [this file ](https://github.com/ADI-bot-png/Quantum-Hubb/blob/main/Important%20concept%20documents/Finalnail.md)

And hence we have covered the Introduction to this field about how circuits are formed and how we can actually manipulate qubits and then measure it to find the value based on matrix manipulations (matrix operations) to bring about the probabilistic approach of presenting any state in a quantum state 


## Travelling the Hilbert Space

