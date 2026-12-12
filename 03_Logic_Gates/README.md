# Logic Gates

## First pass

[Number Systems](../01_Number_Systems/README.md) uses bits to represent a number. Here each bit is also a signal on a wire. The gate shape tells you how the output depends on those signals.

Start with [AND, OR and NOT](#16-summary-of-basic-gates), then [follow an AND output into an OR gate](#23-logic-circuit-from-boolean-expression). Read each input wire before trying to predict the final output.

![Standard NOT, AND, and OR symbols with worked input and output values](../images/lesson-gate-read.svg)

Compare AND and OR at A = 1 and B = 0. AND gives 0 because the second condition is missing. OR gives 1 because one condition is enough. XOR gives 1 when the two inputs differ. Try again with both inputs at 1, where OR and XOR differ.

<div data-digital-lab="gates"></div>

The counter lesson uses the same idea to detect its maximum. A four-input AND gate can read the four count bits and output 1 exactly at `1111`.

![Four counter bits enter a four-input AND symbol. Its output flags count 15.](../images/terminal-count.svg)

<details>
<summary>Will a four-input AND flag the count 1110?</summary>

No. Bit 0 is 0, so the AND output is 0. At `1111` each input is 1 and the output is 1.

</details>

Go deeper by [building AND using NAND gates](#20-nand-as-universal-gate), then use [CMOS gates](#40-cmos-logic-gates) to explore the transistor implementation.

**Next:** [write gate behavior as a Boolean expression](../02_Boolean_Algebra/README.md#first-pass).

## Overview

Logic Gates are the fundamental building blocks of digital electronic circuits.

A logic gate is a digital circuit that performs a logical operation on one or more binary inputs and produces a binary output.

Logic gates operate on two logic levels:

```text
0 → LOW / FALSE
1 → HIGH / TRUE
```

Every digital system is ultimately constructed from combinations of logic gates.

Logic gates are used in:

* Digital Electronics
* Combinational Logic
* Sequential Logic
* Arithmetic Circuits
* Multiplexers
* Demultiplexers
* Encoders
* Decoders
* Comparators
* ALUs
* Registers
* Memory
* CPUs
* Microcontrollers
* FPGAs
* ASICs
* RTL Design
* Processor Design

Understanding logic gates is essential before learning combinational circuits, sequential circuits, RTL design, and processor architecture.

---

# Learning Objectives

After completing this chapter, you will be able to:

* Understand what a logic gate is.
* Understand digital logic levels.
* Identify different types of logic gates.
* Understand AND, OR, NOT, NAND, NOR, XOR, and XNOR gates.
* Construct truth tables.
* Write Boolean expressions for logic gates.
* Understand standard logic-gate symbols.
* Understand universal gates.
* Implement basic gates using NAND and NOR.
* Understand multi-input gates.
* Understand cascaded logic gates.
* Understand gate propagation delay.
* Understand fan-in and fan-out.
* Understand active-high and active-low logic.
* Understand tri-state buffers.
* Understand buffers and inverters.
* Understand wired logic concepts.
* Understand positive and negative logic.
* Understand gate-level implementation of Boolean expressions.
* Translate Boolean expressions into logic circuits.
* Translate logic circuits into Boolean expressions.
* Understand logic-gate implementation in Verilog.
* Simulate gates using Icarus Verilog and GTKWave.
* Understand how synthesis converts RTL into gates.
* Understand gate-level netlists.
* Understand basic CMOS implementation of logic gates.

---

# Table of Contents

1. Introduction
2. Digital Logic
3. Logic Levels
4. Logic Gate Definition
5. Logic Gate Representation
6. Truth Tables
7. Boolean Expressions
8. AND Gate
9. OR Gate
10. NOT Gate
11. Buffer
12. NAND Gate
13. NOR Gate
14. XOR Gate
15. XNOR Gate
16. Summary of Basic Gates
17. Multi-Input Logic Gates
18. Cascaded Gates
19. Universal Gates
20. NAND as Universal Gate
21. NOR as Universal Gate
22. Gate Implementation Using Basic Gates
23. Logic Circuit from Boolean Expression
24. Boolean Expression from Logic Circuit
25. Gate-Level Design Procedure
26. Positive and Negative Logic
27. Active-High and Active-Low Signals
28. Bubble Logic
29. Tri-State Buffer
30. Enable and Disable Logic
31. Propagation Delay
32. Rise Time and Fall Time
33. Gate Delay
34. Fan-In
35. Fan-Out
36. Noise Margin
37. Logic Families
38. TTL
39. CMOS
40. CMOS Logic Gates
41. CMOS Inverter
42. CMOS NAND
43. CMOS NOR
44. Open-Collector and Open-Drain Outputs
45. Wired-AND and Wired-OR Concepts
46. Schmitt Trigger
47. Logic Gate Parameters
48. Static and Dynamic Power
49. Logic Gate Hazards
50. Gate-Level Verilog
51. Verilog Logic Operators
52. Verilog Gate Primitives
53. Gate Simulation
54. GTKWave
55. RTL to Gate-Level Flow
56. Logic Synthesis
57. Gate-Level Netlist
58. Practical Example
59. Worked Examples
60. Common Mistakes
61. Interview Questions
62. Practice Problems
63. Summary
64. References
---

# 1. Introduction

Digital systems process information using discrete logic states.

The basic states are:

```text
0
1
```

Logic gates perform operations on these states.

For example, an AND gate produces `1` only when all of its inputs are `1`.

```text
A ──┐
    AND ── Y
B ──┘
```

The Boolean expression is:

```text
Y = A · B
```

Logic gates provide the physical implementation of Boolean Algebra.

The relationship is:

```text
Boolean Algebra
       ↓
Boolean Expression
       ↓
Logic Gates
       ↓
Digital Circuit
```

---

# 2. Digital Logic

Digital logic deals with discrete values rather than continuously varying values.

A binary digital system uses:

```text
0
1
```

For example:

```text
0 → OFF
1 → ON
```

However, in an actual electronic circuit, `0` and `1` correspond to voltage ranges rather than perfect mathematical values.

---

# 3. Logic Levels

Digital circuits use voltage levels to represent logic values.

Conceptually:

```text
LOW  → 0
HIGH → 1
```

The actual voltage depends on the technology.

For example, a particular digital system may use:

```text
0 V       → LOW
3.3 V     → HIGH
```

Another system may use:

```text
0 V       → LOW
5 V       → HIGH
```

Therefore, logic `0` and logic `1` should be understood as logical states, not fixed voltages.

---

# 4. Logic Gate Definition

A logic gate is a digital circuit that performs a logical operation.

A gate can have:

* One input
* Two inputs
* Multiple inputs

and generally produces:

* One output

Example:

```text
A ──┐
    AND ── Y
B ──┘
```

The output depends on the input combination.

---

# 5. Logic Gate Representation

A logic gate can be represented in several ways:

1. Logic symbol
2. Boolean expression
3. Truth table
4. Timing waveform
5. Hardware circuit
6. HDL description

For example, an AND gate can be represented as:

### Symbol

```text
A ──┐
    AND ── Y
B ──┘
```

### Boolean Expression

```text
Y = AB
```

### Truth Table

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

---

# 6. Truth Tables

A truth table shows every possible input combination and the corresponding output.

For `n` binary inputs:

```text
Number of combinations = 2ⁿ
```

Examples:

| Inputs | Combinations |
| -----: | -----------: |
|      1 |            2 |
|      2 |            4 |
|      3 |            8 |
|      4 |           16 |
|      5 |           32 |

For two inputs:

```text
2² = 4
```

Therefore, a two-input gate requires four truth-table rows.

---

# 7. Boolean Expressions

Each logic gate can be represented using Boolean Algebra.

Common operators:

| Gate | Boolean Expression |
| ---- | ------------------ |
| AND  | `AB`               |
| OR   | `A+B`              |
| NOT  | `A'`               |
| NAND | `(AB)'`            |
| NOR  | `(A+B)'`           |
| XOR  | `A⊕B`              |
| XNOR | `(A⊕B)'`           |

These expressions describe the mathematical behavior of the gates.

---

# 8. AND Gate

The AND gate produces `1` only when **all inputs are `1`**.

![D-shaped AND symbol with two input wires, A and B, and one output wire, Y](../images/and-gate.svg)

Read the wires into the flat side and the result from the curved side.

### Boolean Expression

For two inputs:

```text
Y = A · B
```

or:

```text
Y = AB
```

### Truth Table

| A | B | Y = AB |
| - | - | ------ |
| 0 | 0 | 0      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 1      |

### Logical Interpretation

Think of an AND gate as:

```text
A AND B must both be TRUE.
```

### Applications

AND gates are used in:

* Enable circuits
* Control logic
* Address decoding
* Arithmetic circuits
* Masking
* Conditional logic

---

# 9. OR Gate

The OR gate produces `1` when **at least one input is `1`**.

### Boolean Expression

```text
Y = A + B
```

### Truth Table

| A | B | Y = A+B |
| - | - | ------- |
| 0 | 0 | 0       |
| 0 | 1 | 1       |
| 1 | 0 | 1       |
| 1 | 1 | 1       |

### Applications

OR gates are used in:

* Alarm systems
* Interrupt logic
* Control logic
* Decision circuits
* Status generation

---

# 10. NOT Gate

A NOT gate is also called an:

```text
Inverter
```

It produces the opposite logic value.

### Boolean Expression

```text
Y = A'
```

### Truth Table

| A | Y |
| - | - |
| 0 | 1 |
| 1 | 0 |

### Applications

NOT gates are used for:

* Signal inversion
* Complement generation
* Control logic
* CMOS circuits
* Clock inversion

---

# 11. Buffer

A buffer produces the same output as its input.

### Boolean Expression

```text
Y = A
```

### Truth Table

| A | Y |
| - | - |
| 0 | 0 |
| 1 | 1 |

A buffer does not logically change the signal.

It is useful for:

* Increasing drive capability
* Isolating circuits
* Signal distribution
* Reducing loading
* Driving long interconnects

---

# 12. NAND Gate

NAND means:

```text
NOT AND
```

The output is the complement of AND.

### Boolean Expression

```text
Y = (AB)'
```

### Truth Table

| A | B | AB | Y |
| - | - | -- | - |
| 0 | 0 | 0  | 1 |
| 0 | 1 | 0  | 1 |
| 1 | 0 | 0  | 1 |
| 1 | 1 | 1  | 0 |

The NAND gate produces `0` only when all inputs are `1`.

NAND is a **universal gate**.

---

# 13. NOR Gate

NOR means:

```text
NOT OR
```

### Boolean Expression

```text
Y = (A+B)'
```

### Truth Table

| A | B | A+B | Y |
| - | - | --- | - |
| 0 | 0 | 0   | 1 |
| 0 | 1 | 1   | 0 |
| 1 | 0 | 1   | 0 |
| 1 | 1 | 1   | 0 |

NOR produces `1` only when all inputs are `0`.

NOR is a **universal gate**.

---

# 14. XOR Gate

XOR means:

```text
Exclusive OR
```

The output is `1` when the inputs are different.

### Boolean Expression

```text
Y = A ⊕ B
```

Equivalent Boolean expression:

```text
Y = A'B + AB'
```

### Truth Table

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

### Applications

XOR is widely used in:

* Half adders
* Full adders
* Parity generators
* Parity checkers
* Comparators
* Error detection
* Cryptographic circuits

---

# 15. XNOR Gate

XNOR means:

```text
Exclusive NOR
```

The output is `1` when the inputs are equal.

### Boolean Expression

```text
Y = A ⊙ B
```

or:

```text
Y = (A⊕B)'
```

Equivalent expression:

```text
Y = AB + A'B'
```

### Truth Table

| A | B | Y |
| - | - | - |
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

### Applications

XNOR is commonly used in:

* Equality comparators
* Error detection
* Digital comparison
* Parity circuits

---

# 16. Summary of Basic Gates

![Eight logic symbols with labeled inputs and outputs for AND, OR, NOT, NAND, NOR, XOR, XNOR and buffer](../images/gate-symbols.svg)

A small circle at the output indicates inversion. XOR adds a curved line on the input side of the OR symbol.

| Gate   | Expression | Output `1` When           |
| ------ | ---------- | ------------------------- |
| AND    | `AB`       | All inputs are `1`        |
| OR     | `A+B`      | At least one input is `1` |
| NOT    | `A'`       | Input is `0`              |
| NAND   | `(AB)'`    | Not all inputs are `1`    |
| NOR    | `(A+B)'`   | All inputs are `0`        |
| XOR    | `A⊕B`      | Inputs are different      |
| XNOR   | `(A⊕B)'`   | Inputs are equal          |
| Buffer | `A`        | Same as input             |

---

# 17. Multi-Input Logic Gates

Logic gates can have more than two inputs.

For example, a three-input AND gate:

```text
Y = ABC
```

Truth table:

| A | B | C | Y |
| - | - | - | - |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 |

A three-input OR gate:

```text
Y = A+B+C
```

produces `1` whenever at least one input is `1`.

---

# 18. Cascaded Gates

Multiple gates can be connected together.

Example:

```text
A ──┐
    AND ── X ──┐
B ──┘          OR ── Y
C ─────────────┘
```

Boolean expression:

```text
X = AB
```

Therefore:

```text
Y = AB + C
```

This is called a cascaded or multi-level logic circuit.

---

# 19. Universal Gates

A universal gate can be used to implement any Boolean function.

The two universal gates are:

```text
NAND
NOR
```

For example, using NAND gates alone, we can construct:

```text
NOT
AND
OR
```

Similarly, using NOR gates alone, we can construct:

```text
NOT
AND
OR
```

---

# 20. NAND as Universal Gate

![Two NAND gates implement AND by feeding the first gate’s output to both inputs of the second](../images/nand-and.svg)

The filled junction shows that the first result reaches both pins of the last NAND. Trace A = B = 1. The first gate gives 0, then the tied-input NAND gives 1.

## NOT Using NAND

Connect both NAND inputs to the same signal:

```text
Y = (AA)'
```

Since:

```text
AA = A
```

therefore:

```text
Y = A'
```

---

## AND Using NAND

First NAND:

```text
X = (AB)'
```

Then invert `X`:

```text
Y = (XX)'
```

Therefore:

```text
Y = AB
```

Two NAND gates implement AND.

---

## OR Using NAND

Using De Morgan's theorem:

```text
A+B = (A'B')'
```

Generate:

```text
A' = (AA)'
```

```text
B' = (BB)'
```

Then:

```text
Y = (A'B')'
```

Therefore OR can be implemented using NAND gates only.

---

# 21. NOR as Universal Gate

## NOT Using NOR

Connect both inputs together:

```text
Y = (A+A)'
```

Therefore:

```text
Y = A'
```

---

## OR Using NOR

First:

```text
X = (A+B)'
```

Then invert:

```text
Y = (X+X)'
```

Therefore:

```text
Y = A+B
```

---

## AND Using NOR

Using De Morgan:

```text
AB = (A'+B')'
```

Generate:

```text
A' = (A+A)'
```

```text
B' = (B+B)'
```

Then:

```text
Y = (A'+B')'
```

Therefore AND can be implemented using NOR gates only.

---

# 22. Gate Implementation Using Basic Gates

A complex gate can be constructed using simpler gates.

## NAND from AND + NOT

```text
Y = (AB)'
```

Therefore:

```text
AND → NOT
```

## NOR from OR + NOT

```text
Y = (A+B)'
```

Therefore:

```text
OR → NOT
```

## XOR from AND, OR, and NOT

```text
Y = A'B + AB'
```

This requires:

* Two NOT gates
* Two AND gates
* One OR gate

## XNOR from XOR + NOT

```text
Y = (A⊕B)'
```

---

# 23. Logic Circuit from Boolean Expression

A Boolean expression can be converted into a logic circuit.

Example:

```text
Y = AB + C
```

### Step 1

Identify the AND operation:

```text
AB
```

### Step 2

Implement it using an AND gate.

### Step 3

OR the result with `C`.

![The AND gate combines A and B into X. The OR gate combines X and C into Y](../images/and-or.svg)

Trace A = 1, B = 0, C = 1. The AND produces X = 0, but C = 1 drives the OR output high.

---

# 24. Boolean Expression from Logic Circuit

A circuit can also be converted back into a Boolean expression.

Example:

```text
A ──┐
    AND ── X ──┐
B ──┘          OR ── Y
C ─────────────┘
```

First gate:

```text
X = AB
```

Second gate:

```text
Y = X+C
```

Substitute:

```text
Y = AB+C
```

Therefore, the circuit represents:

```text
Y = AB+C
```

---

# 25. Gate-Level Design Procedure

A typical gate-level design process is:

```text
Problem Specification
        ↓
Identify Inputs
        ↓
Identify Outputs
        ↓
Create Truth Table
        ↓
Derive Boolean Expression
        ↓
Simplify Boolean Expression
        ↓
Select Logic Gates
        ↓
Draw Logic Circuit
        ↓
Write RTL
        ↓
Simulate
        ↓
Synthesize
        ↓
Inspect Netlist
```

---

# 26. Positive and Negative Logic

The meaning of a voltage level depends on the logic convention.

## Positive Logic

Higher voltage represents `1`.

```text
HIGH → 1
LOW  → 0
```

## Negative Logic

Lower voltage represents `1`.

```text
LOW  → 1
HIGH → 0
```

Positive logic is commonly used in modern digital systems, but the concept of logic polarity is important when interfacing different circuits.

---

# 27. Active-High and Active-Low Signals

A signal is **active-high** when the function is enabled or asserted by logic `1`.

Example:

```text
ENABLE = 1
```

means enabled.

An active-low signal is asserted by logic `0`.

Active-low signals are often indicated by:

```text
RESET_N
RESET_B
RESET_L
```

or by a bar over the signal name.

For example:

```text
RESET_N = 0
```

means reset is active.

The `_N` convention generally indicates active-low.

---

# 28. Bubble Logic

A small circle, called a **bubble**, on a logic-gate input or output indicates inversion.

For example:

```text
A ──○──
```

represents an inverted signal.

A NAND gate can be viewed as:

```text
AND + output inversion
```

A NOR gate can be viewed as:

```text
OR + output inversion
```

Bubbles are useful for understanding active-low logic and gate transformations.

---

# 29. Tri-State Buffer

A tri-state buffer has three possible output states:

```text
0
1
Z
```

where:

```text
Z = High Impedance
```

A simplified tri-state buffer:

```text
          ┌─────────┐
A ───────►│ Buffer  │──── Y
EN ──────►│ Enable  │
          └─────────┘
```

Behavior:

| EN | Y |
| -- | - |
| 0  | Z |
| 1  | A |

When disabled, the output is electrically disconnected from the signal path.

Tri-state buffers are commonly associated with:

* Shared buses
* Memory interfaces
* I/O interfaces
* Bus architectures

---

# 30. Enable and Disable Logic

Many digital circuits contain an enable input.

For example:

```text
Y = A · EN
```

If:

```text
EN = 0
```

then:

```text
Y = 0
```

If:

```text
EN = 1
```

then:

```text
Y = A
```

This is one of the simplest examples of control logic.

---

# 31. Propagation Delay

A real logic gate does not respond instantaneously.

When an input changes, the output changes after a small amount of time.

This is called:

```text
Propagation Delay
```

Conceptually:

```text
Input changes
     ↓
Gate processing
     ↓
Output changes
```

Propagation delay affects:

* Maximum operating frequency
* Timing
* Critical paths
* Setup and hold analysis
* Processor performance

---

# 32. Rise Time and Fall Time

## Rise Time

Time required for a signal to transition from LOW to HIGH.

```text
0 → 1
```

## Fall Time

Time required for a signal to transition from HIGH to LOW.

```text
1 → 0
```

These are physical characteristics of digital signals.

---

# 33. Gate Delay

![Inverter waveform showing Y falling shortly after A rises and Y rising shortly after A falls](../images/gate-delay.svg)

The horizontal gap between an input transition and the corresponding output transition is the propagation delay in this simplified waveform. An inverter can have different rise and fall propagation delays.

Gate delay is the time between a change at the input and the corresponding change at the output.

Common terms include:

```text
tPLH
```

Propagation delay from:

```text
LOW → HIGH
```

and:

```text
tPHL
```

Propagation delay from:

```text
HIGH → LOW
```

Often:

```text
tpd = (tPLH + tPHL) / 2
```

is used as an approximate average propagation delay.

---

# 34. Fan-In

Fan-in is the number of inputs connected to a logic gate.

Examples:

```text
2-input AND → fan-in = 2
```

```text
4-input AND → fan-in = 4
```

Higher fan-in can affect:

* Delay
* Area
* Power
* Circuit complexity

---

# 35. Fan-Out

Fan-out is the number of standard logic inputs that a gate output can reliably drive.

For example, if one output drives four inputs:

```text
        ┌── Gate
Output ─┼── Gate
        ├── Gate
        └── Gate
```

the fan-out is 4.

Fan-out affects signal integrity and timing.

In practical digital technologies, the maximum fan-out depends on the technology and electrical characteristics.

---

# 36. Noise Margin

Noise margin describes how much unwanted voltage disturbance a digital signal can tolerate while still being interpreted correctly.

Two important quantities are:

```text
Noise Margin High
Noise Margin Low
```

For a logic family:

```text
NMH = VOH(min) - VIH(min)
```

```text
NML = VIL(max) - VOL(max)
```

where:

* `VOH` = output HIGH voltage
* `VOL` = output LOW voltage
* `VIH` = input voltage recognized as HIGH
* `VIL` = input voltage recognized as LOW

Higher noise margins generally provide better tolerance to electrical noise.

---

# 37. Logic Families

A logic family is a technology used to implement digital logic circuits.

Important historical and modern logic families include:

* RTL
* DTL
* TTL
* ECL
* CMOS
* BiCMOS

Modern digital systems are dominated by CMOS-based technologies.

---

# 38. TTL

TTL stands for:

```text
Transistor-Transistor Logic
```

TTL traditionally uses bipolar junction transistors.

Common characteristics historically associated with TTL include:

* 5 V operation
* Relatively high speed
* Higher static power than CMOS
* Widely used in older digital systems

TTL remains important for understanding the evolution of digital logic.

---

# 39. CMOS

CMOS stands for:

```text
Complementary Metal-Oxide-Semiconductor
```

CMOS logic uses:

* PMOS transistors
* NMOS transistors

The complementary arrangement provides low static power consumption in ideal steady-state operation.

CMOS is widely used in:

* Microprocessors
* Microcontrollers
* Memory
* FPGAs
* ASICs
* SoCs

---

# 40. CMOS Logic Gates

CMOS logic is based on two transistor networks:

### Pull-Up Network

Uses PMOS transistors to connect the output to:

```text
VDD
```

### Pull-Down Network

Uses NMOS transistors to connect the output to:

```text
GND
```

The two networks are designed to provide the required Boolean function.

Conceptually:

```text
        VDD
         |
 Pull-Up Network
         |
         +---- Output
         |
 Pull-Down Network
         |
        GND
```

---

# 41. CMOS Inverter

A CMOS inverter contains:

* One PMOS
* One NMOS

![CMOS inverter schematic with PMOS from VDD to Y, NMOS from Y to ground, and A driving both gates](../images/cmos-inverter.svg)

Follow A to the two transistor gates. The drains meet at Y, where the PMOS can pull the output up to VDD and the NMOS can pull it down to ground.

Operation:

### A = 0

```text
PMOS → ON
NMOS → OFF
Y = 1
```

### A = 1

```text
PMOS → OFF
NMOS → ON
Y = 0
```

Therefore:

```text
Y = A'
```

---

# 42. CMOS NAND

For a CMOS NAND gate:

```text
Y = (AB)'
```

The pull-down network uses NMOS transistors in series.

The pull-up network uses PMOS transistors in parallel.

Conceptually:

```text
NAND:

Pull-Up:
PMOS || PMOS

Pull-Down:
NMOS -- NMOS
```

The output becomes `0` only when both inputs are `1`.

---

# 43. CMOS NOR

For a CMOS NOR gate:

```text
Y = (A+B)'
```

The pull-down network uses NMOS transistors in parallel.

The pull-up network uses PMOS transistors in series.

Conceptually:

```text
NOR:

Pull-Up:
PMOS -- PMOS

Pull-Down:
NMOS || NMOS
```

The output becomes `1` only when both inputs are `0`.

---

# 44. Open-Collector and Open-Drain Outputs

Some digital outputs are designed so they can actively pull a signal LOW but cannot actively drive it HIGH.

These are commonly called:

```text
Open-Collector
```

in bipolar logic and:

```text
Open-Drain
```

in MOS logic.

A pull-up resistor is generally required to obtain the HIGH state.

Applications include:

* Shared signaling
* Interrupt lines
* I²C
* Wired logic
* Bus interfaces

---

# 45. Wired-AND and Wired-OR Concepts

Open-drain or open-collector outputs can be connected together under appropriate electrical conditions.

With active-low signaling and pull-up behavior, multiple devices can share a line.

I²C is a well-known example where open-drain outputs and pull-up resistors are used.

The exact logical interpretation depends on the signal polarity.

---

# 46. Schmitt Trigger

A Schmitt trigger is a logic input circuit with hysteresis.

It uses two different threshold voltages:

```text
Upper Threshold
Lower Threshold
```

This helps prevent noisy or slowly changing signals from causing multiple unwanted transitions.

Applications include:

* Switch debouncing
* Noisy signals
* Wave shaping
* Slow input transitions
* Oscillator circuits

---

# 47. Logic Gate Parameters

Important parameters of a logic gate include:

| Parameter         | Meaning                                |
| ----------------- | -------------------------------------- |
| Propagation Delay | Time taken for output to respond       |
| Rise Time         | LOW → HIGH transition time             |
| Fall Time         | HIGH → LOW transition time             |
| Fan-In            | Number of inputs                       |
| Fan-Out           | Number of loads driven                 |
| Power Consumption | Energy used by circuit                 |
| Noise Margin      | Noise tolerance                        |
| Supply Voltage    | Required operating voltage             |
| Input Threshold   | Voltage required for logic recognition |
| Output Drive      | Ability to drive connected loads       |

---

# 48. Static and Dynamic Power

Digital circuits consume power.

Two important components are:

## Static Power

Power consumed when the circuit is not switching.

CMOS ideally has very low static power, although real CMOS circuits have leakage currents.

## Dynamic Power

Power consumed during switching.

A simplified relationship is:

```text
Pdynamic ≈ α C V² f
```

where:

* `α` = switching activity
* `C` = capacitance
* `V` = supply voltage
* `f` = switching frequency

This is one reason reducing unnecessary switching activity is important in digital design.

---

# 49. Logic Gate Hazards

A hazard is an unwanted temporary transition caused by unequal propagation delays.

Example:

A circuit theoretically remains:

```text
Y = 1
```

but due to gate delays it may briefly become:

```text
1 → 0 → 1
```

This temporary pulse is called a glitch.

Types include:

* Static-1 hazard
* Static-0 hazard
* Dynamic hazard

Hazards are particularly important in:

* Asynchronous circuits
* High-speed circuits
* Control logic
* Clock-related circuits

---

# 50. Gate-Level Verilog

Verilog can describe logic gates using Boolean operators.

Example:

```verilog
module and_gate (
    input  A,
    input  B,
    output Y
);

assign Y = A & B;

endmodule
```

This describes:

```text
Y = AB
```

---

# 51. Verilog Logic Operators

Common Verilog operators:

| Operation | Operator     |   |
| --------- | ------------ | - |
| AND       | `&`          |   |
| OR        | `            | ` |
| NOT       | `~`          |   |
| XOR       | `^`          |   |
| XNOR      | `~^` or `^~` |   |
| NAND      | `~&`         |   |
| NOR       | `~           | ` |

Example:

```verilog
assign Y_and  = A & B;
assign Y_or   = A | B;
assign Y_not  = ~A;
assign Y_xor  = A ^ B;
assign Y_xnor = A ~^ B;
assign Y_nand = ~(A & B);
assign Y_nor  = ~(A | B);
```

---

# 52. Verilog Gate Primitives

Verilog also provides built-in gate primitives.

## AND

```verilog
and (Y, A, B);
```

## OR

```verilog
or (Y, A, B);
```

## NOT

```verilog
not (Y, A);
```

## NAND

```verilog
nand (Y, A, B);
```

## NOR

```verilog
nor (Y, A, B);
```

## XOR

```verilog
xor (Y, A, B);
```

## XNOR

```verilog
xnor (Y, A, B);
```

## Buffer

```verilog
buf (Y, A);
```

These primitives are useful for learning gate-level modeling.

---

# 53. Gate Simulation

A logic-gate design can be simulated using:

```text
Verilog
   ↓
Icarus Verilog
   ↓
VCD waveform
   ↓
GTKWave
```

Example:

```verilog
module and_gate (
    input A,
    input B,
    output Y
);

assign Y = A & B;

endmodule
```

Testbench:

```verilog
`timescale 1ns/1ps

module tb;

reg A;
reg B;
wire Y;

and_gate uut (
    .A(A),
    .B(B),
    .Y(Y)
);

initial begin

    $dumpfile("and_gate.vcd");
    $dumpvars(0, tb);

    A = 0; B = 0;
    #10;

    A = 0; B = 1;
    #10;

    A = 1; B = 0;
    #10;

    A = 1; B = 1;
    #10;

    $finish;

end

endmodule
```

Compile:

```bash
iverilog -o and_gate_sim and_gate.v tb.v
```

Run:

```bash
vvp and_gate_sim
```

Open waveform:

```bash
gtkwave and_gate.vcd
```

---

# 54. GTKWave

GTKWave is a waveform viewer used to inspect simulation results.

A typical workflow is:

```text
Write Verilog
      ↓
Write Testbench
      ↓
Compile
      ↓
Run Simulation
      ↓
Generate VCD
      ↓
Open GTKWave
      ↓
Verify Truth Table
```

For an AND gate, the waveform should confirm:

```text
A B | Y
----+---
0 0 | 0
0 1 | 0
1 0 | 0
1 1 | 1
```

Simulation verifies functional correctness before synthesis.

---

# 55. RTL to Gate-Level Flow

A typical digital design flow is:

```text
Specification
      ↓
Boolean Logic
      ↓
RTL / Verilog
      ↓
Simulation
      ↓
Synthesis
      ↓
Logic Optimization
      ↓
Technology Mapping
      ↓
Gate-Level Netlist
      ↓
Physical Implementation
```

Logic gates form the bridge between Boolean expressions and physical hardware.

---

# 56. Logic Synthesis

Logic synthesis converts RTL into a gate-level representation.

For example:

```verilog
assign Y = (A & B) | C;
```

may be synthesized into:

```text
A ──┐
    AND ──┐
B ──┘     │
          OR ── Y
C ────────┘
```

A synthesis tool may optimize the design depending on the target technology and constraints.

---

# 57. Gate-Level Netlist

A netlist describes the connections between hardware components.

Example:

```verilog
AND2_X1 U1 (
    .A(A),
    .B(B),
    .Y(n1)
);

OR2_X1 U2 (
    .A(n1),
    .B(C),
    .Y(Y)
);
```

The exact cell names depend on the target technology library.

Conceptually:

```text
RTL
 ↓
Synthesis
 ↓
Optimized Logic
 ↓
Technology Mapping
 ↓
Gate-Level Netlist
```

The netlist is closer to the actual hardware implementation than RTL.

---

# 58. Practical Example

## Problem

Design a circuit whose output is `1` when either:

* `A` and `B` are both `1`, or
* `C` is `1`.

### Step 1: Boolean Expression

```text
Y = AB + C
```

### Step 2: Identify Gates

Required:

```text
1 × AND
1 × OR
```

### Step 3: Gate Diagram

```text
A ──┐
    AND ── X ──┐
B ──┘          OR ── Y
C ─────────────┘
```

### Step 4: Verilog

```verilog
module logic_circuit (
    input  A,
    input  B,
    input  C,
    output Y
);

assign Y = (A & B) | C;

endmodule
```

### Step 5: Verification

Create the truth table:

| A | B | C | AB | Y |
| - | - | - | -- | - |
| 0 | 0 | 0 | 0  | 0 |
| 0 | 0 | 1 | 0  | 1 |
| 0 | 1 | 0 | 0  | 0 |
| 0 | 1 | 1 | 0  | 1 |
| 1 | 0 | 0 | 0  | 0 |
| 1 | 0 | 1 | 0  | 1 |
| 1 | 1 | 0 | 1  | 1 |
| 1 | 1 | 1 | 1  | 1 |

---

# 59. Worked Examples

## Example 1: AND Gate

Given:

```text
A = 1
B = 0
```

For:

```text
Y = AB
```

Therefore:

```text
Y = 1·0
Y = 0
```

---

## Example 2: OR Gate

Given:

```text
A = 0
B = 1
```

```text
Y = A+B
```

Therefore:

```text
Y = 0+1
Y = 1
```

---

## Example 3: NOT Gate

Given:

```text
A = 1
```

```text
Y = A'
```

Therefore:

```text
Y = 0
```

---

## Example 4: NAND Gate

Given:

```text
A = 1
B = 1
```

```text
Y = (AB)'
```

Therefore:

```text
Y = (1·1)'
Y = 0
```

---

## Example 5: NOR Gate

Given:

```text
A = 0
B = 0
```

```text
Y = (A+B)'
```

Therefore:

```text
Y = (0+0)'
Y = 1
```

---

## Example 6: XOR Gate

Given:

```text
A = 1
B = 0
```

The inputs are different.

Therefore:

```text
A⊕B = 1
```

---

## Example 7: XNOR Gate

Given:

```text
A = 1
B = 1
```

The inputs are equal.

Therefore:

```text
A⊙B = 1
```

---

## Example 8: Multi-Level Circuit

Given:

```text
Y = (A+B)C
```

Implementation:

```text
A ──┐
    OR ── X ──┐
B ──┘         AND ── Y
C ────────────┘
```

Intermediate signal:

```text
X = A+B
```

Final output:

```text
Y = XC
```

Therefore:

```text
Y = (A+B)C
```

---

# 60. Common Mistakes

## Mistake 1: Confusing OR and XOR

OR:

```text
1 OR 1 = 1
```

XOR:

```text
1 XOR 1 = 0
```

---

## Mistake 2: Confusing NAND and NOR

NAND:

```text
(AB)'
```

NOR:

```text
(A+B)'
```

---

## Mistake 3: Forgetting inversion

NAND is:

```text
AND + NOT
```

NOR is:

```text
OR + NOT
```

---

## Mistake 4: Assuming gates have zero delay

Real gates have:

```text
Propagation Delay
```

Therefore output transitions are not instantaneous.

---

## Mistake 5: Confusing fan-in and fan-out

```text
Fan-in  → Number of inputs
Fan-out → Number of loads driven
```

---

## Mistake 6: Treating Boolean values as exact voltage values

`0` and `1` represent logic states.

The actual voltage ranges depend on the technology.

---

## Mistake 7: Ignoring active-low signals

A signal such as:

```text
RESET_N
```

usually means:

```text
RESET is active when signal = 0
```

---

## Mistake 8: Assuming XOR means "OR"

XOR means:

```text
Inputs are different
```

OR means:

```text
At least one input is 1
```

---

## Mistake 9: Writing incorrect Verilog operators

Correct:

```verilog
assign Y = A & B;
```

for bitwise AND.

Correct:

```verilog
assign Y = A | B;
```

for bitwise OR.

Correct:

```verilog
assign Y = ~A;
```

for bitwise NOT.

For multi-bit RTL, always distinguish between bitwise operators and logical operators according to the intended design.

---

# 61. Interview Questions

## Basic Concepts

1. What is a logic gate?
2. What are the basic logic gates?
3. What is a truth table?
4. How many combinations are possible for `n` inputs?
5. What is the difference between digital and analog signals?
6. What is a logic level?
7. What is a Boolean expression?
8. What is a buffer?
9. What is an inverter?

## Individual Gates

10. Explain the operation of an AND gate.
11. Explain the operation of an OR gate.
12. Explain the operation of a NOT gate.
13. Explain the operation of a NAND gate.
14. Explain the operation of a NOR gate.
15. Explain the operation of an XOR gate.
16. Explain the operation of an XNOR gate.
17. What is the difference between OR and XOR?
18. What is the difference between NAND and AND?
19. What is the difference between NOR and OR?

## Universal Gates

20. What is a universal gate?
21. Why is NAND called a universal gate?
22. Why is NOR called a universal gate?
23. Implement NOT using NAND.
24. Implement AND using NAND.
25. Implement OR using NAND.
26. Implement NOT using NOR.
27. Implement AND using NOR.
28. Implement OR using NOR.

## Digital Design

29. What is fan-in?
30. What is fan-out?
31. What is propagation delay?
32. What is rise time?
33. What is fall time?
34. What is noise margin?
35. What is a logic hazard?
36. What is a glitch?
37. What is an active-high signal?
38. What is an active-low signal?
39. What is a tri-state buffer?
40. What is high impedance?
41. What is an open-drain output?
42. What is an open-collector output?
43. What is a Schmitt trigger?

## CMOS

44. What is CMOS?
45. What are PMOS and NMOS transistors?
46. How does a CMOS inverter work?
47. Why does CMOS consume low static power?
48. How is a CMOS NAND gate constructed?
49. How is a CMOS NOR gate constructed?
50. What is the difference between TTL and CMOS?

## RTL and Verilog

51. How do you describe an AND gate in Verilog?
52. What operator represents AND in Verilog?
53. What operator represents OR?
54. What operator represents NOT?
55. What operator represents XOR?
56. What is a Verilog gate primitive?
57. What is the difference between RTL and gate-level representation?
58. How do you simulate a logic gate?
59. What is a VCD file?
60. What is GTKWave?
61. What does synthesis do?
62. What is a gate-level netlist?
63. Why is logic optimization important?

---

# 62. Practice Problems

## Truth Tables

1. Draw the truth table for a 2-input AND gate.
2. Draw the truth table for a 2-input OR gate.
3. Draw the truth table for a NOT gate.
4. Draw the truth table for a NAND gate.
5. Draw the truth table for a NOR gate.
6. Draw the truth table for XOR.
7. Draw the truth table for XNOR.

---

## Boolean Expressions

8. Write the Boolean expression for an AND gate.

9. Write the Boolean expression for an OR gate.

10. Write the Boolean expression for a NAND gate.

11. Write the Boolean expression for a NOR gate.

12. Write XOR using only AND, OR, and NOT.

13. Write XNOR using only AND, OR, and NOT.

---

## Circuit Design

14. Implement:

```text
Y = AB
```

using basic gates.

15. Implement:

```text
Y = A+B
```

using basic gates.

16. Implement:

```text
Y = AB+C
```

using AND and OR gates.

17. Implement:

```text
Y = (A+B)C
```

using OR and AND gates.

18. Implement:

```text
Y = A'B + AB'
```

using AND, OR, and NOT gates.

19. Implement XOR using only NAND gates.

20. Implement XNOR using only NOR gates.

---

## Universal Gates

21. Implement NOT using NAND.

22. Implement AND using NAND.

23. Implement OR using NAND.

24. Implement NOT using NOR.

25. Implement AND using NOR.

26. Implement OR using NOR.

---

## Verilog

27. Write Verilog RTL for an AND gate.

28. Write Verilog RTL for an OR gate.

29. Write Verilog RTL for a NOT gate.

30. Write Verilog RTL for a NAND gate.

31. Write Verilog RTL for a NOR gate.

32. Write Verilog RTL for an XOR gate.

33. Write Verilog RTL for an XNOR gate.

34. Write a testbench for an AND gate.

35. Generate a VCD file and inspect it using GTKWave.

36. Synthesize the AND gate using Yosys.

37. Inspect the synthesized design.

38. Generate the gate-level netlist.

---

## Analysis

39. Calculate the number of input combinations for a 4-input gate.

40. Explain the difference between fan-in and fan-out.

41. Explain propagation delay.

42. Explain active-high and active-low signals.

43. Explain why NAND and NOR are universal gates.

44. Explain how CMOS implements an inverter.

45. Explain why CMOS NAND and NOR gates have different transistor arrangements.

46. Explain what happens when a tri-state buffer is disabled.

47. Explain the purpose of a Schmitt trigger.

48. Explain why glitches can occur in combinational logic.

---

# 63. Summary

Logic gates are the fundamental building blocks of digital hardware.

The basic gates are:

```text
AND
OR
NOT
NAND
NOR
XOR
XNOR
BUFFER
```

Their relationships are:

```text
AND
 ↓
Y = AB
```

```text
OR
 ↓
Y = A+B
```

```text
NOT
 ↓
Y = A'
```

```text
NAND
 ↓
Y = (AB)'
```

```text
NOR
 ↓
Y = (A+B)'
```

```text
XOR
 ↓
Y = A⊕B
```

```text
XNOR
 ↓
Y = (A⊕B)'
```

The complete digital-design relationship is:

```text
Boolean Algebra
       ↓
Logic Gates
       ↓
Combinational Logic
       ↓
Sequential Logic
       ↓
RTL Design
       ↓
Simulation
       ↓
Synthesis
       ↓
Gate-Level Netlist
       ↓
Physical Hardware
```

The most important concepts to remember are:

### Basic Gates

```text
AND  → All inputs must be 1
OR   → At least one input must be 1
NOT  → Inverts the input
NAND → NOT AND
NOR  → NOT OR
XOR  → Inputs are different
XNOR → Inputs are equal
```

### Universal Gates

```text
NAND → Universal
NOR  → Universal
```

### Physical Concepts

```text
Propagation Delay
Fan-In
Fan-Out
Noise Margin
Rise Time
Fall Time
Power
Logic Thresholds
```

### Hardware Concepts

```text
CMOS
PMOS
NMOS
Tri-State
Open-Drain
Open-Collector
Schmitt Trigger
```

### Design Concepts

```text
Truth Table
      ↓
Boolean Expression
      ↓
Logic Circuit
      ↓
Verilog RTL
      ↓
Simulation
      ↓
Synthesis
      ↓
Gate-Level Netlist
```

A strong understanding of logic gates provides the foundation for the next stages of digital design:

```text
Logic Gates
     ↓
Combinational Logic
     ↓
Sequential Logic
     ↓
Finite State Machines
     ↓
Datapath
     ↓
Control Unit
     ↓
ALU
     ↓
Processor / CPU
```

---

# 64. References

* Digital Design — M. Morris Mano
* Digital Fundamentals — Thomas L. Floyd
* Digital Design and Computer Architecture — David Harris and Sarah Harris
* Computer Organization and Design — Patterson & Hennessy
* CMOS VLSI Design — Weste & Harris
* Verilog HDL References
* Yosys Open SYnthesis Suite Documentation
