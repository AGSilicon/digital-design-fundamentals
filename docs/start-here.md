# Start here

Digital circuits use signals that we read as **0** (low) or **1** (high). One such value is a **bit**. A circuit takes input bits and produces output bits. In this lesson, you’ll predict an output by reading the circuit from left to right. You only need a few minutes and a piece of paper.

## Your first circuit

Imagine a lamp that should turn on only when two switches are on. Let **A** and **B** be the switch signals and **Y** be the lamp signal. For each switch, 0 means off and 1 means on. The circuit uses an **AND gate**.

![Standard AND symbol with input wires A and B entering the flat side and output wire Y leaving the curved side](../images/and-gate.svg)

1. Find the inputs **A** and **B** on the left. Each line is a wire carrying one signal.
2. Follow both wires into the D-shaped **AND** symbol. The gate outputs a 1 only when both inputs are 1.
3. Follow the wire on the right to **Y**. For A = 1 and B = 0, the lamp stays off, so Y = 0.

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

Follow one row at a time. Open the linked section, work the checkpoint on paper, and then move on. Open **Jump to a section** within a chapter whenever you want more examples.

| Read | Before moving on |
| --- | --- |
| [1. Binary numbers](../01_Number_Systems/README.md#3-binary-number-system-base-2) | Explain why `101₂` is 5 using the place values 4, 2 and 1. |
| [2. Boolean operators](../02_Boolean_Algebra/README.md#4-boolean-operators) | Say what AND, OR and NOT do using a single example each. |
| [3. Gate symbols](../03_Logic_Gates/README.md#16-summary-of-basic-gates) | Find AND and OR in the figure and identify which symbols have an inversion bubble. |
| [4. Half adder](../04_Combinational_Logic/README.md#43-half-adder) | Trace Sum and Carry for A = B = 1. |
| [5. D flip-flop](../05_Sequential_Logic/README.md#28-d-flip-flop) | Find a rising clock edge in the waveform and say which D value is captured there. |
| [6. Overlapping sequence detector](../06_Finite_State_Machines/README.md#49-overlapping-sequence-detector) | Follow the arrows for input `10101` and mark the two detections. |
| [7. Setup and hold](../07_Timing_Analysis/README.md#14-setup-time) | Point to the setup window before the edge and the hold window after it. |
| [8. Counter project](../08_Mini_Projects/README.md#build-a-4-bit-counter) | Predict what happens on reset, and what follows count 15 when enabled. |

**[Continue to binary numbers](../01_Number_Systems/README.md#3-binary-number-system-base-2)**

## When a diagram looks unfamiliar

- **Circuit** · Start at an input label and follow its wire into the gate. A filled dot where wires meet means a connection. A small hollow circle on a gate output means inversion.
- **Waveform** · Read time from left to right. For each signal, a high line means 1 and a low line means 0. A rising clock edge is the transition from 0 to 1.
- **State diagram** · Start at the reset arrow. Read the current input, follow its matching arrow, then repeat from the new state. In a label such as `1 / 0`, the first digit is the input and the second is the output for that transition.
