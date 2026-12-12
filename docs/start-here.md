# Start here

Digital circuits use signals that we read as **0** (low) or **1** (high). One such value is a **bit**. A circuit takes input bits and produces output bits. In this lesson, you’ll predict an output by reading the circuit from left to right. You only need a few minutes and a piece of paper.

## Your first circuit

Imagine a lamp that should turn on only when two switches are on. Let **A** and **B** be the switch signals and **Y** be the lamp signal. For each switch, 0 means off and 1 means on. The circuit uses an **AND gate**.

![Standard AND symbol with input wires A and B entering the flat side and output wire Y leaving the curved side](../images/and-gate.svg)

1. Find the inputs **A** and **B** on the left. Each line is a wire carrying one signal.
2. Follow both wires into the D-shaped **AND** symbol. The gate outputs a 1 only when both inputs are 1.
3. Follow the wire on the right to **Y**. For A = 1 and B = 0, the lamp stays off, so Y = 0.

Try A = 0 and B = 0, then change A to 1 and finally B to 1. Predict the lamp after each change. You can do the same three steps on paper.

<div data-digital-lab="lamp"></div>

A **truth table** lists the output for every input combination. The expression `Y = A · B` is another way to write the same rule. Here the dot means AND.

| A | B | Y |
| :-: | :-: | :-: |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

### Predict before opening the answer

A starts at 0 and B starts at 1. You turn A on, then turn B off. Write down Y at the start and after each change.

<details>
<summary>Check your answer</summary>

Y starts at **0**. When A turns on, both inputs are 1 and Y becomes **1**. When B turns off, Y goes back to **0**.

</details>

## Your first pass through the course

Follow the route below. Each chapter opens with a **First pass** section that tells you why the topic matters, then lets you trace a worked example and test your own inputs in the browser. Use **Jump to a section** for the full reference and advanced topics.

The course follows a 4-bit counter. You’ll learn how to read its bits, detect its last count, compute its next value, store that value at a clock edge, and test the result.

| Go to | What you’ll use it for |
| --- | --- |
| [Number Systems](../01_Number_Systems/README.md#first-pass) | Read the stored bits as a number and predict why 15 wraps to 0. |
| [Logic Gates](../03_Logic_Gates/README.md#first-pass) | Read the standard symbols and detect when all count bits are 1. |
| [Boolean Algebra](../02_Boolean_Algebra/README.md#first-pass) | Describe gate behavior with a truth table and an expression. |
| [Combinational Logic](../04_Combinational_Logic/README.md#first-pass) | Add 1 and choose between the current and next count. |
| [Sequential Logic](../05_Sequential_Logic/README.md#first-pass) | Store the chosen count at a clock edge. |
| [Finite State Machines](../06_Finite_State_Machines/README.md#first-pass) | Use the last count to move a controller from WAIT to DONE. |
| [Timing Analysis](../07_Timing_Analysis/README.md#first-pass) | Check whether the new value can arrive before the next edge. |
| [Mini Projects](../08_Mini_Projects/README.md#first-pass) | Compare your predictions with a testbench and waveform. |

**[Continue to Number Systems](../01_Number_Systems/README.md#first-pass)**

## When a diagram looks unfamiliar

- **Circuit** · Start at an input label and follow its wire into the gate. A filled dot where wires meet means a connection. A small hollow circle on a gate output means inversion.
- **Waveform** · Read time from left to right. For each signal, a high line means 1 and a low line means 0. A rising clock edge is the transition from 0 to 1.
- **State diagram** · Start at the reset arrow. Read the current input, follow its matching arrow, then repeat from the new state. In a label such as `1 / 0`, the first digit is the input and the second is the output for that transition.
