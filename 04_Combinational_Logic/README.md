# Combinational Logic

## First pass

[Boolean Algebra](../02_Boolean_Algebra/README.md) lets you specify a gate’s behavior. Here you connect gates to make a circuit that selects a value, decodes a bit pattern, or adds two numbers. A counter needs both an adder and a way to select whether to keep the old value.

Start with the [2:1 MUX](#20-21-multiplexer) and [half adder](#43-half-adder). Then follow carry from a [full adder](#44-full-adder) to a [ripple-carry adder](#45-ripple-carry-adder).

The select wire S determines which data wire reaches the output. The diagram follows the upper and lower gates when S = 1.

![2:1 multiplexer traced at select one with the active route from input I1 through the lower AND and OR gates](../images/lesson-mux-trace.svg)

Try inputs I₀ = 1 and I₁ = 0. At S = 0, Y is 1. At S = 1, Y is 0. The selected value can be either bit, including 0.

<div data-digital-lab="mux"></div>

**From one wire to four.** A **bus** is a group of signals. A four-bit bus has four wires, one per bit. A diagram may draw the whole group as a single line. To select between two four-bit values, put one MUX on each bit and connect all four select pins to the same S. Bit 0 selects between the two bit-0 wires, bit 1 between the two bit-1 wires, and so on.

![Four one-bit multiplexers share S. With S = 1, all four select bits from 0100 rather than 0011](../images/lesson-four-bit-mux.svg)

For count `0011`, the incrementer computes `0100`. Wire the old count to MUX input 0 and the incremented count to input 1. With enable = 1, the MUX selects `0100`.

<details>
<summary>Predict the selected value when enable goes to 0</summary>

The MUX selects input 0, so its output is the current count, `0011`. Storing that selected value at a clock edge will hold the count steady.

</details>

Go deeper with the [2-to-4 decoder](#30-2-to-4-decoder), encoder, comparator and ALU sections using the chapter index.

**Next:** [store the selected value at a clock edge](../05_Sequential_Logic/README.md#first-pass).

## Overview

Combinational Logic is a type of digital logic circuit in which the output depends only on the **current input values**.

Unlike sequential circuits, combinational circuits do not normally store previous input information.

The basic relationship is:

```text
Current Inputs
      ↓
Combinational Logic
      ↓
Current Outputs
```

For a combinational circuit:

```text
Output = Function(Current Inputs)
```

There is no memory element required to determine the logical output.

Combinational logic is one of the most important foundations of digital design because larger digital systems are built by combining many small combinational blocks.

Combinational circuits are used in:

* Multiplexers
* Demultiplexers
* Encoders
* Decoders
* Priority Encoders
* Comparators
* Adders
* Subtractors
* Arithmetic Logic Units
* Parity Generators
* Parity Checkers
* Code Converters
* Address Decoders
* Data Selection Circuits
* Control Logic
* Datapaths
* Processor Design
* FPGA Design
* ASIC Design
* RTL Design

---

# Learning Objectives

After completing this chapter, you will be able to:

* Understand what combinational logic is.
* Differentiate combinational and sequential circuits.
* Understand the characteristics of combinational circuits.
* Understand the general design procedure.
* Convert a problem statement into a truth table.
* Derive Boolean expressions from truth tables.
* Simplify Boolean expressions.
* Implement combinational functions using logic gates.
* Understand MUX and DEMUX.
* Understand decoders and encoders.
* Understand priority encoders.
* Understand binary comparators.
* Design half adders.
* Design full adders.
* Understand ripple-carry adders.
* Understand carry propagation.
* Understand carry-lookahead addition.
* Design half subtractors.
* Design full subtractors.
* Understand binary subtractors.
* Understand BCD addition.
* Understand parity generators and checkers.
* Understand code converters.
* Understand ALU basics.
* Understand programmable combinational logic.
* Understand hazards and glitches.
* Understand propagation delay in combinational circuits.
* Write combinational RTL in Verilog.
* Write synthesizable `always_comb` logic.
* Avoid unintended latches.
* Simulate combinational circuits.
* Verify combinational circuits using testbenches and truth tables.
* Synthesize combinational RTL using Yosys.
* Understand the resulting gate-level netlist.

---

# Table of Contents

1. Introduction
2. What is Combinational Logic?
3. Mathematical Model
4. Characteristics of Combinational Circuits
5. Combinational vs Sequential Logic
6. Examples of Combinational Circuits
7. General Design Flow
8. Step 1 — Understand the Specification
9. Step 2 — Identify Inputs and Outputs
10. Step 3 — Create the Truth Table
11. Step 4 — Derive Boolean Expressions
12. Step 5 — Simplify the Logic
13. Step 6 — Implement the Circuit
14. Step 7 — Verify the Circuit
15. Step 8 — Synthesize the Circuit
16. SOP and POS Implementation
17. Minterm-Based Design
18. Maxterm-Based Design
19. Multiplexer
20. 2:1 Multiplexer
21. 4:1 Multiplexer
22. 8:1 Multiplexer
23. MUX as a Universal Function Generator
24. MUX Applications
25. Demultiplexer
26. 1:2 DEMUX
27. 1:4 DEMUX
28. DEMUX Applications
29. Decoder
30. 2-to-4 Decoder
31. 3-to-8 Decoder
32. Decoder with Enable
33. Decoder Applications
34. Encoder
35. 4-to-2 Encoder
36. Encoder Limitations
37. Priority Encoder
38. Encoder vs Priority Encoder
39. Comparator
40. 1-Bit Comparator
41. Multi-Bit Comparator
42. Magnitude Comparator
43. Half Adder
44. Full Adder
45. Ripple Carry Adder
46. Carry Propagation
47. Carry Lookahead Adder
48. Carry Select Adder
49. Binary Subtraction
50. Half Subtractor
51. Full Subtractor
52. Ripple Borrow Subtractor
53. Adder-Subtractor
54. Two's Complement Subtraction
55. BCD Adder
56. Parity
57. Parity Generator
58. Parity Checker
59. Even and Odd Parity
60. Code Converters
61. Binary to Gray Code
62. Gray to Binary
63. Binary to BCD
64. BCD to Binary
65. Seven-Segment Decoder
66. Character and Display Decoding
67. Arithmetic Logic Unit
68. ALU Structure
69. Programmable Logic
70. PLA
71. PAL
72. ROM as Combinational Logic
73. Barrel Shifter
74. Shifters and Combinational Datapaths
75. Tri-State and Bus Selection
76. Combinational Control Logic
77. Propagation Delay
78. Critical Path
79. Fan-In and Fan-Out
80. Hazards
81. Static Hazards
82. Dynamic Hazards
83. Glitches
84. Hazard-Free Logic
85. Combinational Loops
86. Verilog Combinational Logic
87. Continuous Assignment
88. `always_comb`
89. Blocking Assignment
90. Complete Assignment and Latch Prevention
91. `case` Statement
92. `if-else` Statement
93. `casez` and `casex`
94. Combinational Gate Modeling
95. Example Verilog Modules
96. Testbench Design
97. Simulation with Icarus Verilog
98. Waveform Analysis with GTKWave
99. Synthesis with Yosys
100. RTL vs Gate-Level Representation
101. Worked Example — MUX
102. Worked Example — Decoder
103. Worked Example — Full Adder
104. Worked Example — Comparator
105. Worked Example — Parity Generator
106. Worked Example — Seven-Segment Decoder
107. Common Mistakes
108. Interview Questions
109. Practice Problems
110. Summary
111. References
---

# 1. Introduction

Digital systems can broadly be divided into two major categories:

```text
Digital Logic
     │
     ├── Combinational Logic
     │
     └── Sequential Logic
```

The key difference is whether the circuit depends on previous information.

### Combinational Logic

```text
Output = Function(Current Inputs)
```

### Sequential Logic

```text
Output = Function(Current Inputs, Previous State)
```

For example, an AND gate is combinational:

```text
A ──┐
    AND ── Y
B ──┘
```

because `Y` depends only on the current values of `A` and `B`.

A register is sequential because its output depends on stored state.

---

# 2. What is Combinational Logic?

A combinational circuit is a digital circuit in which each output is determined by the current input combination.

General form:

```text
Y1 = F1(A, B, C, ...)
Y2 = F2(A, B, C, ...)
Y3 = F3(A, B, C, ...)
```

There is normally:

* No memory
* No feedback required for the logical function
* No clock required
* No stored state

The output changes when the inputs change, after the circuit's propagation delay.

---

# 3. Mathematical Model

Suppose a circuit has:

```text
n inputs
m outputs
```

Then the circuit implements:

```text
m Boolean functions
```

For example:

```text
Inputs:
A, B, C

Outputs:
Y1, Y2
```

The circuit may implement:

```text
Y1 = AB + C
Y2 = A'B + AC
```

Each output is a Boolean function of the current inputs.

---

# 4. Characteristics of Combinational Circuits

Important characteristics:

### 1. Output depends on current inputs

```text
Y = F(inputs)
```

### 2. No memory

The circuit does not intentionally store previous input values.

### 3. No clock is normally required

A combinational circuit can operate without a clock.

### 4. Multiple outputs are possible

A circuit can have many outputs.

### 5. Propagation delay exists

Physical gates require time to respond.

### 6. Feedback is normally absent

Combinational logic is generally modeled without feedback.

### 7. Truth tables can completely describe the function

For a finite Boolean combinational circuit, the truth table specifies the logical behavior.

---

# 5. Combinational vs Sequential Logic

| Feature                   | Combinational   | Sequential   |
| ------------------------- | --------------- | ------------ |
| Depends on current input  | Yes             | Yes          |
| Depends on previous state | No              | Yes          |
| Memory                    | No              | Yes          |
| Clock required            | Normally no     | Commonly yes |
| Feedback                  | Normally absent | Common       |
| Example                   | MUX             | Register     |
| Example                   | Adder           | Counter      |
| Example                   | Decoder         | FSM          |

Simple concept:

```text
Combinational:

Inputs ──→ Logic ──→ Outputs
```

Sequential:

```text
             ┌─────────────┐
Inputs ─────→│ Logic       │────→ Outputs
             └──────┬──────┘
                    ↓
                 Memory
                    │
                    └────────→ State
```

---

# 6. Examples of Combinational Circuits

Important combinational circuits include:

### Data Selection

* Multiplexer
* Demultiplexer

### Data Conversion

* Encoder
* Decoder
* Code Converter

### Arithmetic

* Half Adder
* Full Adder
* Subtractor
* Adder-Subtractor
* BCD Adder
* ALU

### Comparison

* Magnitude Comparator

### Error Detection

* Parity Generator
* Parity Checker

### Display

* Seven-Segment Decoder

### Programmable Logic

* PLA
* PAL
* ROM-based logic

---

# 7. General Design Flow

A standard combinational design process is:

```text
Problem Specification
        ↓
Identify Inputs
        ↓
Identify Outputs
        ↓
Truth Table
        ↓
Boolean Expressions
        ↓
Simplification
        ↓
Logic Circuit
        ↓
RTL / Verilog
        ↓
Simulation
        ↓
Synthesis
        ↓
Gate-Level Netlist
```

This flow is fundamental to RTL design.

---

# 8. Step 1 — Understand the Specification

Before writing any logic, understand what the circuit must do.

Example requirement:

> Design a circuit that outputs `1` when two input switches are ON.

Inputs:

```text
A
B
```

Output:

```text
Y
```

Condition:

```text
Y = 1 when A = 1 and B = 1
```

This immediately suggests:

```text
Y = AB
```

---

# 9. Step 2 — Identify Inputs and Outputs

Clearly define:

* Inputs
* Outputs
* Control signals
* Enable signals
* Conditions

Example:

```text
Inputs:
A
B
SEL

Output:
Y
```

For a MUX:

```text
SEL = 0 → select A
SEL = 1 → select B
```

---

# 10. Step 3 — Create the Truth Table

A truth table lists all possible input combinations.

For `n` inputs:

```text
Number of combinations = 2ⁿ
```

For three inputs:

```text
2³ = 8
```

Example:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

---

# 11. Step 4 — Derive Boolean Expressions

For every output, derive its Boolean expression.

From:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

The only `1` occurs for:

```text
A = 1
B = 1
```

Therefore:

```text
Y = AB
```

---

# 12. Step 5 — Simplify the Logic

Use:

* Boolean Algebra
* Karnaugh Maps
* Logic identities
* Don't-care conditions

Example:

```text
Y = AB + AB'
```

Factor:

```text
Y = A(B+B')
```

Since:

```text
B+B' = 1
```

therefore:

```text
Y = A
```

Simplification reduces hardware.

---

# 13. Step 6 — Implement the Circuit

After simplification, select suitable gates.

Example:

```text
Y = AB + C
```

requires:

```text
AND → OR
```

Implementation:

```text
A ──┐
    AND ──┐
B ──┘     │
          OR ── Y
C ────────┘
```

---

# 14. Step 7 — Verify the Circuit

Verification can be performed using:

* Truth tables
* Manual calculations
* Simulation
* Testbenches
* Assertions
* Waveforms

The design should produce the expected output for every valid input combination.

---

# 15. Step 8 — Synthesize the Circuit

RTL is converted into hardware logic.

```text
Verilog
   ↓
Elaboration
   ↓
Optimization
   ↓
Technology Mapping
   ↓
Gate-Level Netlist
```

Yosys can be used to understand this process.

---

# 16. SOP and POS Implementation

A combinational circuit can be implemented using:

### SOP

```text
AND gates → OR gate
```

Example:

```text
Y = AB + A'C
```

### POS

```text
OR gates → AND gate
```

Example:

```text
Y = (A+B)(A'+C)
```

The choice depends on the design and optimization requirements.

---

# 17. Minterm-Based Design

For a truth table, identify rows where:

```text
Y = 1
```

Write corresponding minterms.

Example:

```text
Y = Σm(1,3,5,7)
```

This is a canonical SOP representation.

The expression can then be simplified.

---

# 18. Maxterm-Based Design

Identify rows where:

```text
Y = 0
```

Write corresponding maxterms.

Example:

```text
Y = ΠM(0,2,4,6)
```

This is a canonical POS representation.

---

# 19. Multiplexer

A Multiplexer is commonly called:

```text
MUX
```

It selects one of several input signals and sends the selected input to the output.

Conceptually:

```text
          ┌─────────┐
I0 ──────→│         │
I1 ──────→│   MUX   │────→ Y
I2 ──────→│         │
I3 ──────→│         │
          └────┬────┘
               ↑
            Select
```

A MUX is a:

```text
Data Selector
```

---

# 20. 2:1 Multiplexer

A 2:1 MUX has:

* 2 data inputs
* 1 select input
* 1 output

Inputs:

```text
I0
I1
```

Select:

```text
S
```

Output:

```text
Y
```

### Truth Table

| S | Y  |
| - | -- |
| 0 | I0 |
| 1 | I1 |

### Boolean Expression

```text
Y = S'I0 + SI1
```

### Gate Implementation

![2:1 MUX schematic with a NOT triangle and inversion bubble, two D-shaped AND symbols, and an OR symbol feeding Y](../images/mux-gates.svg)

The filled dot splits the select signal S. The upper branch goes through the NOT gate, where the small hollow circle marks inversion. The lower branch carries S directly.

1. **S = 0.** The upper AND gets S′ = 1 and passes I₀. The lower AND gets S = 0 and produces 0. The OR passes I₀ to Y.
2. **S = 1.** The upper AND gets S′ = 0 and produces 0. The lower AND gets S = 1 and passes I₁. The OR passes I₁ to Y.

Try I₀ = 1 and I₁ = 0. Predict Y at S = 0 and again at S = 1, then check the table above.

---

# 21. 4:1 Multiplexer

A 4:1 MUX has:

```text
4 data inputs
2 select inputs
1 output
```

Inputs:

```text
I0 I1 I2 I3
```

Select:

```text
S1 S0
```

### Truth Table

| S1 | S0 | Y  |
| -- | -- | -- |
| 0  | 0  | I0 |
| 0  | 1  | I1 |
| 1  | 0  | I2 |
| 1  | 1  | I3 |

### Boolean Expression

```text
Y =
S1'S0'I0
+
S1'S0I1
+
S1S0'I2
+
S1S0I3
```

---

# 22. 8:1 Multiplexer

An 8:1 MUX has:

```text
8 data inputs
3 select inputs
1 output
```

Because:

```text
2³ = 8
```

Select inputs:

```text
S2 S1 S0
```

### Selection

| S2 | S1 | S0 | Selected Input |
| -- | -- | -- | -------------- |
| 0  | 0  | 0  | I0             |
| 0  | 0  | 1  | I1             |
| 0  | 1  | 0  | I2             |
| 0  | 1  | 1  | I3             |
| 1  | 0  | 0  | I4             |
| 1  | 0  | 1  | I5             |
| 1  | 1  | 0  | I6             |
| 1  | 1  | 1  | I7             |

---

# 23. MUX as a Universal Function Generator

A MUX can implement Boolean functions.

Suppose:

```text
F(A,B,C)
```

is given.

Some input variables can be connected to select lines, while data inputs are connected to:

```text
0
1
variable
variable'
```

This allows a MUX to implement complex Boolean functions.

This is an important digital-design technique.

---

# 24. MUX Applications

Multiplexers are used for:

* Data selection
* Bus selection
* CPU datapaths
* ALU input selection
* Register input selection
* Communication systems
* Control logic
* Signal routing
* Conditional data paths

Example:

```text
Register A ──┐
             │
Register B ──┼── MUX ──→ ALU
             │
Immediate ───┘
```

---

# 25. Demultiplexer

A Demultiplexer is commonly called:

```text
DEMUX
```

A DEMUX takes one input and routes it to one of multiple outputs.

It performs the opposite data-routing function of a MUX.

```text
             ┌─────────┐
Input ──────→│  DEMUX  │──→ Y0
             │         │──→ Y1
Select ─────→│         │──→ Y2
             │         │──→ Y3
             └─────────┘
```

---

# 26. 1:2 DEMUX

Inputs:

```text
D
S
```

Outputs:

```text
Y0
Y1
```

### Truth Table

| S | Y0 | Y1 |
| - | -- | -- |
| 0 | D  | 0  |
| 1 | 0  | D  |

### Boolean Expressions

```text
Y0 = D S'
```

```text
Y1 = D S
```

---

# 27. 1:4 DEMUX

A 1:4 DEMUX has:

```text
1 data input
2 select inputs
4 outputs
```

Inputs:

```text
D
S1
S0
```

Outputs:

```text
Y0 Y1 Y2 Y3
```

### Expressions

```text
Y0 = D S1' S0'
Y1 = D S1' S0
Y2 = D S1 S0'
Y3 = D S1 S0
```

Only one output receives the input for a given select combination.

---

# 28. DEMUX Applications

DEMUX circuits are used for:

* Data routing
* Communication systems
* Bus distribution
* Signal selection
* Memory systems
* Serial-to-parallel routing
* Control systems

---

# 29. Decoder

A decoder converts an `n`-bit binary input into up to:

```text
2ⁿ
```

output lines.

Only the output corresponding to the input code is normally asserted.

Conceptually:

```text
n Inputs
   ↓
Decoder
   ↓
2ⁿ Outputs
```

---

# 30. 2-to-4 Decoder

![Two inverters create A′ and B′. Four AND gates combine A and B with their inversions to produce Y0 through Y3](../images/decoder-2-to-4.svg)

Labels that repeat name the same signal. At A = 1 and B = 0, A and B′ are both 1, so only Y₂ is high. Compare that trace with the third row of the truth table.

Inputs:

```text
A
B
```

Outputs:

```text
Y0 Y1 Y2 Y3
```

### Truth Table

| A | B | Y0 | Y1 | Y2 | Y3 |
| - | - | -- | -- | -- | -- |
| 0 | 0 | 1  | 0  | 0  | 0  |
| 0 | 1 | 0  | 1  | 0  | 0  |
| 1 | 0 | 0  | 0  | 1  | 0  |
| 1 | 1 | 0  | 0  | 0  | 1  |

Expressions:

```text
Y0 = A'B'
Y1 = A'B
Y2 = AB'
Y3 = AB
```

Each output represents one minterm.

---

# 31. 3-to-8 Decoder

A 3-to-8 decoder has:

```text
3 inputs
8 outputs
```

because:

```text
2³ = 8
```

Inputs:

```text
A B C
```

Outputs:

```text
Y0 ... Y7
```

Each output corresponds to one minterm:

```text
Y0 = A'B'C'
Y1 = A'B'C
Y2 = A'BC'
Y3 = A'BC
Y4 = AB'C'
Y5 = AB'C
Y6 = ABC'
Y7 = ABC
```

---

# 32. Decoder with Enable

Many decoders contain an enable input.

Let:

```text
E = Enable
```

When:

```text
E = 0
```

the decoder is disabled.

When:

```text
E = 1
```

normal decoding occurs.

Enable signals are useful when multiple decoder blocks are combined.

---

# 33. Decoder Applications

Decoders are used in:

* Memory address decoding
* Instruction decoding
* Chip selection
* Register selection
* Display systems
* Control logic
* Demultiplexing
* Code conversion

A CPU instruction decoder is an important example.

---

# 34. Encoder

An encoder performs approximately the reverse operation of a decoder.

It converts:

```text
2ⁿ input lines
```

into:

```text
n output bits
```

Example:

```text
4 inputs
   ↓
Encoder
   ↓
2 outputs
```

---

# 35. 4-to-2 Encoder

Inputs:

```text
D0 D1 D2 D3
```

Outputs:

```text
A B
```

Assuming exactly one input is active:

| D3 | D2 | D1 | D0 | B | A |
| -- | -- | -- | -- | - | - |
| 0  | 0  | 0  | 1  | 0 | 0 |
| 0  | 0  | 1  | 0  | 0 | 1 |
| 0  | 1  | 0  | 0  | 1 | 0 |
| 1  | 0  | 0  | 0  | 1 | 1 |

The outputs encode which input is active.

---

# 36. Encoder Limitations

A basic encoder assumes:

```text
Only one input = 1
```

What happens if:

```text
D2 = 1
D1 = 1
```

at the same time?

The output becomes ambiguous.

Therefore, a basic encoder cannot reliably handle multiple active inputs.

This leads to the concept of the:

```text
Priority Encoder
```

---

# 37. Priority Encoder

A priority encoder assigns priority to inputs.

If multiple inputs are active, the highest-priority input is selected.

Example:

```text
D3 > D2 > D1 > D0
```

If:

```text
D3 = 1
D2 = 1
```

the encoder produces the code for `D3`.

A priority encoder commonly also provides a:

```text
Valid
```

output indicating whether any input is active.

---

# 38. Encoder vs Priority Encoder

| Feature                | Encoder                | Priority Encoder  |
| ---------------------- | ---------------------- | ----------------- |
| Multiple active inputs | Not normally supported | Supported         |
| Priority               | No                     | Yes               |
| Ambiguity              | Possible               | Resolved          |
| Valid output           | Optional               | Common            |
| Application            | Simple encoding        | Interrupt systems |

Priority encoders are widely used in:

* Interrupt controllers
* Arbitration
* CPU control
* Resource selection
* Scheduling logic

---

# 39. Comparator

A comparator determines the relationship between two binary numbers.

For two numbers:

```text
A
B
```

outputs may indicate:

```text
A > B
A = B
A < B
```

A magnitude comparator is therefore a combinational circuit.

---

# 40. 1-Bit Comparator

![XNOR comparator showing equality output for inputs 1 and 1 versus 1 and 0](../images/lesson-equality.svg)

This one-bit comparator raises its equality output only when the bits match. Predict its output for 0 and 0 before applying the same rule to each bit of a longer number.

For inputs:

```text
A
B
```

outputs:

```text
G = A > B
E = A = B
L = A < B
```

Truth table:

| A | B | A>B | A=B | A<B |
| - | - | --- | --- | --- |
| 0 | 0 | 0   | 1   | 0   |
| 0 | 1 | 0   | 0   | 1   |
| 1 | 0 | 1   | 0   | 0   |
| 1 | 1 | 0   | 1   | 0   |

Expressions:

```text
A > B = AB'
```

```text
A = B = A'B' + AB
```

```text
A < B = A'B
```

The equality function is XNOR:

```text
A = B = A ⊙ B
```

---

# 41. Multi-Bit Comparator

For two 4-bit numbers:

```text
A = A3 A2 A1 A0
B = B3 B2 B1 B0
```

Comparison starts from the most significant bit.

For example:

```text
A3 vs B3
```

If they differ, the result is already known.

If they are equal:

```text
A2 vs B2
```

and so on.

---

# 42. Magnitude Comparator

For two unsigned numbers:

```text
A = A[n-1:0]
B = B[n-1:0]
```

the comparison is determined by the most significant position at which they differ.

Equality can be expressed as:

```text
A = B
```

when every corresponding bit is equal.

For a 4-bit comparator:

```text
EQ =
(A3 XNOR B3)
·
(A2 XNOR B2)
·
(A1 XNOR B1)
·
(A0 XNOR B0)
```

---

# 43. Half Adder

Start by adding `1 + 1` by hand. The result `10₂` fits across two wires. XOR gives the right-hand bit, Sum = 0. AND gives the left-hand bit, Carry = 1.

![A and B each branch to an XOR gate for Sum and an AND gate for Carry](../images/half-adder.svg)

Test A = B = 1. The XOR outputs 0 and the AND outputs 1. Read the two-bit result as `{Carry, Sum} = 10₂`.

A half adder adds two one-bit binary numbers.

Inputs:

```text
A
B
```

Outputs:

```text
Sum
Carry
```

### Truth Table

| A | B | Sum | Carry |
| - | - | --- | ----- |
| 0 | 0 | 0   | 0     |
| 0 | 1 | 1   | 0     |
| 1 | 0 | 1   | 0     |
| 1 | 1 | 0   | 1     |

### Equations

Sum:

```text
Sum = A ⊕ B
```

Carry:

```text
Carry = AB
```

A half adder can therefore be constructed using:

```text
XOR + AND
```

---

# 44. Full Adder

![Full-adder circuit with two XOR gates for Sum and two AND gates feeding an OR for Carry-out](../images/full-adder.svg)

The first XOR computes A ⊕ B. Its output branches to the second XOR for Sum and to an AND for the carry. Filled dots mark connections. Wires crossing without a dot are separate signals.

Trace A = 0, B = 1 and Cᵢₙ = 1. The first XOR produces 1, the second XOR produces 0, and the carry AND fed by Cᵢₙ produces 1. The two-bit result is `10₂`.

A full adder adds:

```text
A
B
Cin
```

and produces:

```text
Sum
Cout
```

### Truth Table

| A | B | Cin | Sum | Cout |
| - | - | --- | --- | ---- |
| 0 | 0 | 0   | 0   | 0    |
| 0 | 0 | 1   | 1   | 0    |
| 0 | 1 | 0   | 1   | 0    |
| 0 | 1 | 1   | 0   | 1    |
| 1 | 0 | 0   | 1   | 0    |
| 1 | 0 | 1   | 0   | 1    |
| 1 | 1 | 0   | 0   | 1    |
| 1 | 1 | 1   | 1   | 1    |

### Sum Equation

```text
Sum = A ⊕ B ⊕ Cin
```

### Carry Equation

```text
Cout = AB + ACin + BCin
```

Another useful form:

```text
Cout = AB + Cin(A⊕B)
```

---

# 45. Ripple Carry Adder

![Four full-adder stages connected from bit zero to bit three, each passing its carry to the next stage](../images/ripple-carry.svg)

Each stage receives its own bits Aᵢ and Bᵢ and produces Sᵢ. For `0011 + 0001` with C₀ = 0, bit 0 produces a carry, bit 1 passes it on, and bit 2 produces Sum = 1 and Carry = 0. The result is `0100`.

To add multi-bit numbers, full adders can be connected together.

For a 4-bit adder:

```text
A3 A2 A1 A0
+
B3 B2 B1 B0
```

four full adders are connected.

```text
FA0 → FA1 → FA2 → FA3
```

The carry propagates from the least significant bit to the most significant bit.

This is called a:

```text
Ripple Carry Adder
```

---

# 46. Carry Propagation

Suppose:

```text
A0 + B0
```

generates:

```text
C1
```

Then:

```text
C1
```

becomes the input carry for the next stage.

```text
C0 → FA0 → C1 → FA1 → C2 → FA2 → C3 → FA3
```

The disadvantage is that each stage may have to wait for the previous carry.

Therefore, the delay increases with the number of bits.

---

# 47. Carry Lookahead Adder

A Carry Lookahead Adder reduces carry propagation delay.

Define:

### Generate

```text
Gi = AiBi
```

A carry is generated when both inputs are `1`.

### Propagate

```text
Pi = Ai ⊕ Bi
```

A carry is propagated when exactly one input is `1`.

Carry equation:

```text
Ci+1 = Gi + PiCi
```

For example:

```text
C1 = G0 + P0C0
```

```text
C2 = G1 + P1G0 + P1P0C0
```

This allows carry values to be calculated more quickly than waiting for a simple ripple chain.

---

# 48. Carry Select Adder

A Carry Select Adder calculates results for possible carry inputs in advance.

For each block:

```text
Assume Cin = 0
Assume Cin = 1
```

Both results are calculated.

When the actual carry arrives, a multiplexer selects the correct result.

Conceptually:

```text
             ┌─────────────┐
Cin = 0 ───→ │ Adder       │───┐
             └─────────────┘   │
                               MUX → Result
             ┌─────────────┐   │
Cin = 1 ───→ │ Adder       │───┘
             └─────────────┘
```

This trades additional hardware for improved speed.

---

# 49. Binary Subtraction

Binary subtraction can be performed using:

* Subtractor circuits
* Two's complement
* Adder-subtractor architecture

For example:

```text
A - B
```

can be calculated as:

```text
A + two's_complement(B)
```

This allows addition hardware to also perform subtraction.

---

# 50. Half Subtractor

A half subtractor subtracts:

```text
B from A
```

Inputs:

```text
A
B
```

Outputs:

```text
Difference
Borrow
```

### Truth Table

| A | B | Difference | Borrow |
| - | - | ---------- | ------ |
| 0 | 0 | 0          | 0      |
| 0 | 1 | 1          | 1      |
| 1 | 0 | 1          | 0      |
| 1 | 1 | 0          | 0      |

### Equations

```text
Difference = A ⊕ B
```

```text
Borrow = A'B
```

---

# 51. Full Subtractor

A full subtractor considers:

```text
A
B
Bin
```

and produces:

```text
Difference
Bout
```

### Difference

```text
Difference = A ⊕ B ⊕ Bin
```

### Borrow

One useful expression is:

```text
Bout = A'B + A'Bin + BBin
```

The full subtractor can also be constructed using two half subtractors and an OR gate.

---

# 52. Ripple Borrow Subtractor

Multiple full subtractors can be connected for multi-bit subtraction.

The borrow propagates from lower bits toward higher bits.

```text
FS0 → FS1 → FS2 → FS3
```

The same propagation-delay problem exists as in ripple-carry addition.

---

# 53. Adder-Subtractor

A single circuit can perform both:

```text
Addition
Subtraction
```

using a control signal.

Let:

```text
M = Mode
```

For:

```text
M = 0
```

perform:

```text
A + B
```

For:

```text
M = 1
```

perform:

```text
A - B
```

Use XOR gates:

```text
B'i = Bi ⊕ M
```

and:

```text
Cin = M
```

Therefore:

```text
M = 0:
B'i = Bi
Cin = 0
```

so:

```text
A + B
```

For:

```text
M = 1:
B'i = Bi'
Cin = 1
```

so:

```text
A + B' + 1
```

which is:

```text
A - B
```

---

# 54. Two's Complement Subtraction

For:

```text
A - B
```

perform:

```text
A + (~B) + 1
```

Example:

```text
A = 0101
B = 0011
```

Complement `B`:

```text
1100
```

Add 1:

```text
1101
```

Then:

```text
0101
+
1101
-----
0010
```

Ignoring the final carry:

```text
0010 = 2
```

Therefore:

```text
5 - 3 = 2
```

---

# 55. BCD Adder

BCD represents each decimal digit using four binary bits.

Valid BCD digits are:

```text
0000 → 0
0001 → 1
...
1001 → 9
```

Values:

```text
1010
1011
1100
1101
1110
1111
```

are invalid BCD digit representations.

When adding two BCD digits, a correction may be required.

If the binary sum is greater than `1001` or produces a carry, add:

```text
0110
```

to correct the result.

---

# 56. Parity

Parity is a simple error-detection technique.

A parity bit is added to a group of data bits.

Two common types:

```text
Even Parity
Odd Parity
```

---

# 57. Parity Generator

For data:

```text
D3 D2 D1 D0
```

an even parity bit can be generated using XOR.

For example:

```text
P = D3 ⊕ D2 ⊕ D1 ⊕ D0
```

The parity bit is selected so that the total number of `1`s is even.

---

# 58. Parity Checker

A parity checker checks whether the received data has the expected parity.

For even parity:

```text
Error = D3 ⊕ D2 ⊕ D1 ⊕ D0 ⊕ P
```

If:

```text
Error = 0
```

the parity is correct under the assumed convention.

If:

```text
Error = 1
```

a parity error is detected.

Parity can detect many single-bit errors but cannot reliably detect all multi-bit errors.

---

# 59. Even and Odd Parity

### Even Parity

Total number of `1`s should be even.

### Odd Parity

Total number of `1`s should be odd.

Parity is simple but limited.

It does not identify which bit is wrong.

---

# 60. Code Converters

A code converter changes data from one coding scheme to another.

Examples:

* Binary → Gray
* Gray → Binary
* Binary → BCD
* BCD → Binary
* BCD → Seven Segment
* Excess-3 converters

Code converters are combinational circuits.

---

# 61. Binary to Gray Code

For binary:

```text
B3 B2 B1 B0
```

Gray code:

```text
G3 G2 G1 G0
```

Conversion:

```text
G3 = B3
```

```text
G2 = B3 ⊕ B2
```

```text
G1 = B2 ⊕ B1
```

```text
G0 = B1 ⊕ B0
```

Gray code has the property that adjacent values differ by only one bit.

---

# 62. Gray to Binary

For:

```text
G3 G2 G1 G0
```

binary:

```text
B3 B2 B1 B0
```

Conversion:

```text
B3 = G3
```

```text
B2 = B3 ⊕ G2
```

```text
B1 = B2 ⊕ G1
```

```text
B0 = B1 ⊕ G0
```

---

# 63. Binary to BCD

Binary-to-BCD conversion converts a binary number into decimal digits represented in BCD.

For example:

```text
Binary:
00001111
```

represents:

```text
15
```

BCD representation:

```text
0001 0101
```

where:

```text
0001 = 1
0101 = 5
```

For larger binary values, algorithms such as:

```text
Double Dabble
```

are commonly used.

---

# 64. BCD to Binary

BCD digits can be converted back into a binary representation.

For example:

```text
BCD:
0010 0101
```

represents:

```text
25
```

which can then be represented in binary as:

```text
11001
```

---

# 65. Seven-Segment Decoder

A seven-segment display contains seven LED segments:

```text
   a
  ---
f |   | b
  -g-
e |   | c
  ---
   d
```

Segments:

```text
a b c d e f g
```

A decoder converts a binary or BCD input into the required segment-control signals.

For example, decimal `0` generally activates:

```text
a b c d e f
```

and leaves:

```text
g
```

off.

The exact logic depends on whether the display is:

```text
Common Anode
```

or:

```text
Common Cathode
```

and on the active polarity of the segment signals.

---

# 66. Character and Display Decoding

Combinational logic can be used to decode:

* Numeric digits
* Alphabetic characters
* Symbols
* Control codes

Examples include:

* Seven-segment displays
* LED matrices
* LCD control
* Display multiplexing logic
* Address decoding

---

# 67. Arithmetic Logic Unit

An ALU is a major combinational block used in processors.

ALU stands for:

```text
Arithmetic Logic Unit
```

It performs operations such as:

### Arithmetic

```text
ADD
SUB
INC
DEC
```

### Logical

```text
AND
OR
XOR
NOT
```

### Comparison

```text
Equal
Less Than
Greater Than
```

---

# 68. ALU Structure

A simplified ALU can be represented as:

```text
        A ─────────────┐
                       │
                       ↓
                 ┌───────────┐
        B ──────→│    ALU    │────→ Result
                 │           │
Control ────────→│           │
                 └───────────┘
                       │
                       ├── Zero
                       ├── Carry
                       ├── Overflow
                       └── Flags
```

Internally, an ALU may contain:

* Adders
* Subtractors
* AND logic
* OR logic
* XOR logic
* Multiplexers
* Comparators
* Shifters

A practical CPU ALU may be more complex and may interact with sequential elements elsewhere in the processor.

---

# 69. Programmable Logic

Instead of manually connecting gates, some combinational functions can be implemented using programmable structures.

Examples:

* ROM
* PLA
* PAL
* FPGA LUTs

These structures implement Boolean functions in configurable hardware.

---

# 70. PLA

PLA stands for:

```text
Programmable Logic Array
```

A PLA contains:

```text
Programmable AND plane
        ↓
Programmable OR plane
```

Conceptually:

```text
Inputs
  ↓
AND Plane
  ↓
OR Plane
  ↓
Outputs
```

PLAs can implement multiple SOP Boolean functions.

---

# 71. PAL

PAL stands for:

```text
Programmable Array Logic
```

A traditional PAL generally has:

```text
Programmable AND plane
Fixed OR plane
```

This provides programmable logic implementation with a more constrained architecture than a PLA.

---

# 72. ROM as Combinational Logic

A ROM can be viewed as a combinational lookup table.

Inputs act as:

```text
Address
```

The stored word becomes:

```text
Output
```

Conceptually:

```text
Address
   ↓
 ROM
   ↓
Data
```

Therefore:

```text
Output = Stored_Function(Input)
```

This makes ROMs useful for implementing lookup-based combinational functions.

---

# 73. Barrel Shifter

A barrel shifter is a combinational circuit capable of shifting or rotating data by a variable number of positions in a single operation.

For example:

```text
Input:
10110010
```

A left shift by 2:

```text
11001000
```

A barrel shifter is commonly constructed using multiple layers of multiplexers.

For an `N`-bit word, the shift amount controls which MUX paths are selected.

Barrel shifters are widely used in CPUs and DSP systems.

---

# 74. Shifters and Combinational Datapaths

Common combinational datapath operations include:

* Logical shift left
* Logical shift right
* Arithmetic shift right
* Rotate left
* Rotate right

These are often implemented using MUX networks.

For example:

```text
Data
 ↓
MUX Layer
 ↓
MUX Layer
 ↓
MUX Layer
 ↓
Shifted Data
```

---

# 75. Tri-State and Bus Selection

Combinational circuits can also be used to control data buses.

A tri-state output can have:

```text
0
1
Z
```

where `Z` represents high impedance.

However, modern FPGA architectures generally use dedicated multiplexing/routing resources rather than internal tri-state buses.

Tri-state behavior is still common at:

* I/O pins
* External buses
* Certain ASIC interfaces

---

# 76. Combinational Control Logic

Control logic often uses combinational circuits to generate control signals.

Example:

```text
Opcode
   ↓
Decoder
   ↓
Control Signals
```

For a processor:

```text
Instruction
     ↓
Instruction Decoder
     ↓
Control Logic
     ↓
MUX Select
Register Enable
ALU Operation
Memory Control
```

The decoder and associated control logic may be combinational, while registers hold the processor's state.

---

# 77. Propagation Delay

Combinational circuits have propagation delay.

Consider:

```text
A → Gate1 → Gate2 → Gate3 → Y
```

Each gate contributes delay.

If each gate has approximately:

```text
10 ns
```

then a simple three-level path may have approximately:

```text
30 ns
```

of combinational delay, ignoring other effects.

Therefore, reducing logic depth can improve performance.

---

# 78. Critical Path

The critical path is the longest delay path through a combinational circuit.

Example:

```text
Input
 ↓
Gate
 ↓
Gate
 ↓
Gate
 ↓
Output
```

If another path has fewer gates, the longer path may determine the maximum operating frequency of the surrounding synchronous system.

Conceptually:

```text
Critical Path Delay = Maximum combinational path delay
```

For a clocked system:

```text
Maximum Frequency
      ↓
Limited by
      ↓
Clock-to-Q + Combinational Delay + Setup Time
```

---

# 79. Fan-In and Fan-Out

### Fan-In

Number of inputs to a gate.

Example:

```text
4-input AND
```

has:

```text
Fan-in = 4
```

### Fan-Out

Number of loads driven by an output.

High fan-out can increase:

* Delay
* Capacitance
* Power
* Routing complexity

Synthesis tools may insert buffers or restructure logic to manage these effects.

---

# 80. Hazards

A hazard is an unwanted temporary transition caused by unequal propagation delays.

A Boolean expression may be logically correct but the physical circuit can briefly produce an incorrect output during transitions.

Example:

```text
Expected:

1 ───────────────

Actual:

1 ─────┐ ┌──────
       └─┘
```

The short unwanted pulse is a:

```text
Glitch
```

---

# 81. Static Hazards

A static hazard occurs when the output should remain at a constant value but briefly changes.

### Static-1 Hazard

Expected:

```text
1
```

but briefly:

```text
1 → 0 → 1
```

### Static-0 Hazard

Expected:

```text
0
```

but briefly:

```text
0 → 1 → 0
```

---

# 82. Dynamic Hazards

A dynamic hazard occurs when the output is supposed to transition once but instead changes multiple times.

For example:

```text
0 → 1
```

might physically become:

```text
0 → 1 → 0 → 1
```

Dynamic hazards are associated with multi-level logic and unequal propagation delays.

---

# 83. Glitches

A glitch is a short unwanted pulse in a digital signal.

Glitches can occur because:

```text
Different logic paths
       ↓
Different propagation delays
       ↓
Temporary incorrect output
```

Glitches are especially important in:

* Asynchronous control signals
* Clock-related logic
* Reset logic
* Handshake signals
* High-speed circuits

---

# 84. Hazard-Free Logic

One method of reducing static hazards is adding redundant logic terms.

Example:

```text
F = AB + A'C
```

During a transition of `A`, a glitch may occur depending on delays.

A consensus term can sometimes be added:

```text
F = AB + A'C + BC
```

The additional term does not change the steady-state Boolean function but can provide a continuous logic path.

Hazard elimination must be performed carefully because additional hardware affects:

* Area
* Power
* Delay
* Timing

---

# 85. Combinational Loops

A combinational loop occurs when combinational logic feeds back into itself without a storage element.

Example:

```text
A → NOT → A
```

This does not form a normal stable combinational function.

Unintended combinational loops can cause:

* Oscillation
* Unpredictable simulation
* Synthesis warnings
* Timing-analysis problems

Therefore, combinational RTL should normally have an acyclic data flow.

---

# 86. Verilog Combinational Logic

Combinational logic can be described using:

### Continuous assignments

```verilog
assign Y = A & B;
```

### `always_comb`

```verilog
always_comb begin
    Y = A & B;
end
```

### Gate primitives

```verilog
and (Y, A, B);
```

For modern RTL design, continuous assignments and `always_comb` are commonly used.

---

# 87. Continuous Assignment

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

The output continuously follows the Boolean expression.

Another example:

```verilog
assign Y = (A & B) | C;
```

---

# 88. `always_comb`

`always_comb` is intended specifically for combinational logic.

Example:

```verilog
always_comb begin
    Y = A & B;
end
```

For multiple outputs:

```verilog
always_comb begin
    Y1 = A & B;
    Y2 = A | B;
end
```

The sensitivity behavior is automatically handled by SystemVerilog.

---

# 89. Blocking Assignment

Blocking assignment uses:

```verilog
=
```

Example:

```verilog
always_comb begin
    X = A & B;
    Y = X | C;
end
```

For combinational procedural logic, blocking assignments are commonly used because statements execute sequentially within the procedural block.

---

# 90. Complete Assignment and Latch Prevention

A major rule in combinational RTL is:

> Every output must be assigned for every possible execution path.

Bad example:

```verilog
always_comb begin
    if (SEL)
        Y = A;
end
```

When:

```text
SEL = 0
```

there is no assignment to `Y`.

This implies storage behavior and can lead to latch inference.

Correct:

```verilog
always_comb begin
    if (SEL)
        Y = A;
    else
        Y = B;
end
```

Another approach is to assign defaults first:

```verilog
always_comb begin

    Y = 0;

    if (SEL)
        Y = A;

end
```

---

# 91. `case` Statement

`case` is useful for MUXes, decoders, ALUs, and control logic.

Example:

```verilog
always_comb begin

    case (SEL)

        2'b00: Y = A;
        2'b01: Y = B;
        2'b10: Y = C;
        2'b11: Y = D;

    endcase

end
```

This describes a 4:1 MUX.

A default assignment is often included:

```verilog
default: Y = 0;
```

This makes the intended behavior explicit.

---

# 92. `if-else` Statement

An `if-else` structure can describe combinational selection.

Example:

```verilog
always_comb begin

    if (SEL == 1'b0)
        Y = A;
    else
        Y = B;

end
```

This describes a 2:1 MUX.

Nested conditions can describe priority logic.

---

# 93. `casez` and `casex`

`casez` allows `z` and `?`-style don't-care matching in appropriate contexts.

Example:

```verilog
casez (A)

    4'b1???: Y = 3;
    4'b01??: Y = 2;
    4'b001?: Y = 1;
    default: Y = 0;

endcase
```

This style can be useful for priority encoders and pattern matching.

`casex` treats `X` and `Z` as don't-care values and can hide unknown-state problems in simulation.

For robust RTL verification, `casez` or explicit logic is generally preferred over careless use of `casex`.

---

# 94. Combinational Gate Modeling

Example:

```verilog
module combinational_example (
    input  A,
    input  B,
    input  C,
    output Y
);

wire X;

assign X = A & B;
assign Y = X | C;

endmodule
```

This corresponds to:

```text
X = AB
Y = X + C
```

Therefore:

```text
Y = AB + C
```

---

# 95. Example Verilog Modules

## 2:1 MUX

```verilog
module mux2to1 (
    input  I0,
    input  I1,
    input  S,
    output Y
);

assign Y = S ? I1 : I0;

endmodule
```

Equivalent Boolean expression:

```text
Y = S'I0 + SI1
```

---

## 4:1 MUX

```verilog
module mux4to1 (
    input  I0,
    input  I1,
    input  I2,
    input  I3,
    input  [1:0] S,
    output logic Y
);

always_comb begin

    case (S)

        2'b00: Y = I0;
        2'b01: Y = I1;
        2'b10: Y = I2;
        2'b11: Y = I3;

        default: Y = 1'b0;

    endcase

end

endmodule
```

---

## 2-to-4 Decoder

```verilog
module decoder2to4 (
    input  [1:0] A,
    output logic [3:0] Y
);

always_comb begin

    Y = 4'b0000;

    case (A)

        2'b00: Y = 4'b0001;
        2'b01: Y = 4'b0010;
        2'b10: Y = 4'b0100;
        2'b11: Y = 4'b1000;

        default: Y = 4'b0000;

    endcase

end

endmodule
```

---

## Half Adder

```verilog
module half_adder (
    input  A,
    input  B,
    output Sum,
    output Carry
);

assign Sum   = A ^ B;
assign Carry = A & B;

endmodule
```

---

## Full Adder

```verilog
module full_adder (
    input  A,
    input  B,
    input  Cin,
    output Sum,
    output Cout
);

assign Sum  = A ^ B ^ Cin;
assign Cout = (A & B) | (A & Cin) | (B & Cin);

endmodule
```

---

## Comparator

```verilog
module comparator1bit (
    input  A,
    input  B,
    output GT,
    output EQ,
    output LT
);

assign GT = A & ~B;
assign EQ = ~(A ^ B);
assign LT = ~A & B;

endmodule
```

---

## Parity Generator

```verilog
module parity_generator (
    input  [3:0] D,
    output P
);

assign P = D[3] ^ D[2] ^ D[1] ^ D[0];

endmodule
```

---

# 96. Testbench Design

A testbench applies input combinations to the DUT.

DUT means:

```text
Design Under Test
```

Example:

```verilog
module tb;

reg A;
reg B;
wire Y;

and_gate dut (
    .A(A),
    .B(B),
    .Y(Y)
);

initial begin

    A = 0;
    B = 0;
    #10;

    A = 0;
    B = 1;
    #10;

    A = 1;
    B = 0;
    #10;

    A = 1;
    B = 1;
    #10;

    $finish;

end

endmodule
```

For a small combinational circuit, exhaustive testing can cover every input combination.

---

# 97. Simulation with Icarus Verilog

Typical workflow:

```text
RTL
 ↓
Testbench
 ↓
iverilog
 ↓
Simulation
 ↓
VCD
```

Compile:

```bash
iverilog -g2012 -o sim design.sv tb.sv
```

Run:

```bash
vvp sim
```

Generate waveform using:

```verilog
$dumpfile("wave.vcd");
$dumpvars(0, tb);
```

---

# 98. Waveform Analysis with GTKWave

Open:

```bash
gtkwave wave.vcd
```

Check:

* Inputs
* Outputs
* Select signals
* Intermediate signals
* Timing relationships
* Unexpected glitches

For a combinational circuit, verify that every output corresponds to the expected function.

---

# 99. Synthesis with Yosys

A basic Yosys flow:

```text
Read RTL
   ↓
Elaborate
   ↓
Process
   ↓
Optimize
   ↓
Technology-independent logic
   ↓
Inspect
   ↓
Write netlist
```

Example commands:

```text
read_verilog design.v
hierarchy -top design
proc
opt
techmap
opt
show
write_verilog netlist.v
```

For a simple combinational circuit, Yosys can show how RTL is transformed into logic gates.

---

# 100. RTL vs Gate-Level Representation

### RTL

```verilog
assign Y = (A & B) | C;
```

This describes behavior structurally at a high level.

### Gate-Level

```text
A ──┐
    AND ──┐
B ──┘     │
          OR ── Y
C ────────┘
```

### Netlist

The synthesized representation may contain library cells such as:

```text
AND2
OR2
INV
MUX
```

The exact cells depend on the target technology.

---

# 101. Worked Example — MUX

## Problem

Design a 2:1 MUX.

Inputs:

```text
I0
I1
S
```

Output:

```text
Y
```

### Step 1 — Understand the Requirement

If:

```text
S = 0
```

then:

```text
Y = I0
```

If:

```text
S = 1
```

then:

```text
Y = I1
```

### Step 2 — Truth Table

| S | Y  |
| - | -- |
| 0 | I0 |
| 1 | I1 |

### Step 3 — Boolean Expression

```text
Y = S'I0 + SI1
```

### Step 4 — Gate Implementation

Use:

```text
1 NOT
2 AND
1 OR
```

### Step 5 — Verilog

```verilog
assign Y = (~S & I0) | (S & I1);
```

---

# 102. Worked Example — Decoder

## Problem

Design a 2-to-4 decoder.

Inputs:

```text
A
B
```

Outputs:

```text
Y0
Y1
Y2
Y3
```

### Truth Table

| A | B | Y0 | Y1 | Y2 | Y3 |
| - | - | -- | -- | -- | -- |
| 0 | 0 | 1  | 0  | 0  | 0  |
| 0 | 1 | 0  | 1  | 0  | 0  |
| 1 | 0 | 0  | 0  | 1  | 0  |
| 1 | 1 | 0  | 0  | 0  | 1  |

### Equations

```text
Y0 = A'B'
Y1 = A'B
Y2 = AB'
Y3 = AB
```

Each output corresponds to one minterm.

---

# 103. Worked Example — Full Adder

## Problem

Add:

```text
A
B
Cin
```

### Outputs

```text
Sum
Cout
```

### Sum

```text
Sum = A ⊕ B ⊕ Cin
```

### Carry

```text
Cout = AB + ACin + BCin
```

### Verilog

```verilog
module full_adder (
    input  A,
    input  B,
    input  Cin,
    output Sum,
    output Cout
);

assign Sum  = A ^ B ^ Cin;
assign Cout = (A & B) |
              (A & Cin) |
              (B & Cin);

endmodule
```

---

# 104. Worked Example — Comparator

For one-bit inputs:

```text
A
B
```

we need:

```text
A > B
A = B
A < B
```

### Equations

```text
GT = AB'
```

```text
EQ = AB + A'B'
```

```text
LT = A'B
```

### Verilog

```verilog
assign GT = A & ~B;
assign EQ = ~(A ^ B);
assign LT = ~A & B;
```

---

# 105. Worked Example — Parity Generator

Suppose:

```text
D = D3 D2 D1 D0
```

For an even-parity generator:

```text
P = D3 ⊕ D2 ⊕ D1 ⊕ D0
```

Example:

```text
D = 1011
```

Number of ones:

```text
3
```

Therefore:

```text
P = 1
```

Total number of ones:

```text
3 + 1 = 4
```

which is even.

---

# 106. Worked Example — Seven-Segment Decoder

Suppose the input is BCD:

```text
A B C D
```

The output controls:

```text
a b c d e f g
```

For each decimal digit:

1. Determine which segments should be ON.
2. Create the truth table.
3. Mark invalid BCD combinations as don't-care when appropriate.
4. Derive Boolean equations.
5. Simplify using K-Maps.
6. Implement using logic or RTL.
7. Verify all valid digits.

This is a complete example of a practical combinational design process.

---

# 107. Common Mistakes

## Mistake 1 — Confusing MUX and DEMUX

MUX:

```text
Many inputs → One output
```

DEMUX:

```text
One input → Many outputs
```

---

## Mistake 2 — Confusing Decoder and Encoder

Decoder:

```text
n → 2ⁿ
```

Encoder:

```text
2ⁿ → n
```

---

## Mistake 3 — Ignoring invalid inputs

For an encoder, multiple active inputs may create an ambiguous result.

Use a priority encoder when priority is required.

---

## Mistake 4 — Forgetting carry input

A half adder has:

```text
A
B
```

A full adder has:

```text
A
B
Cin
```

---

## Mistake 5 — Confusing carry and borrow

Addition uses:

```text
Carry
```

Subtraction uses:

```text
Borrow
```

---

## Mistake 6 — Forgetting BCD correction

BCD addition may require adding:

```text
0110
```

when the binary result is not a valid BCD digit.

---

## Mistake 7 — Incomplete combinational assignments

Bad:

```verilog
always_comb begin
    if (S)
        Y = A;
end
```

This can infer a latch.

Correct:

```verilog
always_comb begin
    if (S)
        Y = A;
    else
        Y = B;
end
```

---

## Mistake 8 — Using nonblocking assignments unnecessarily

For combinational procedural logic, blocking assignment is normally preferred:

```verilog
=
```

Sequential logic generally uses:

```verilog
<=
```

---

## Mistake 9 — Ignoring propagation delay

A Boolean expression describes ideal logic.

Physical gates have:

```text
Delay
```

Therefore, timing must also be considered.

---

## Mistake 10 — Assuming simulation proves everything

Functional simulation checks behavior under the applied test cases.

It does not automatically prove:

* Timing correctness
* Physical implementation correctness
* All possible input combinations
* Hardware constraints

Good verification requires appropriate test coverage and design checks.

---

# 108. Interview Questions

## Basic Concepts

1. What is combinational logic?
2. What is the difference between combinational and sequential logic?
3. Does a combinational circuit require a clock?
4. Does combinational logic contain memory?
5. What is the general equation for a combinational circuit?
6. How many input combinations are possible for `n` inputs?
7. What is a truth table?
8. What is the general design procedure for a combinational circuit?

## Multiplexer

9. What is a multiplexer?
10. Why is a MUX called a data selector?
11. How many select lines are required for a 4:1 MUX?
12. How many select lines are required for an 8:1 MUX?
13. Write the Boolean expression for a 2:1 MUX.
14. How can a MUX implement a Boolean function?
15. What are the applications of a MUX?

## Demultiplexer

16. What is a DEMUX?
17. What is the difference between MUX and DEMUX?
18. How many outputs does a 1:4 DEMUX have?
19. What are the applications of a DEMUX?

## Decoder

20. What is a decoder?
21. How many outputs does an `n-to-2ⁿ` decoder have?
22. What is the purpose of an enable input?
23. What is a 3-to-8 decoder?
24. What are decoder applications?
25. How is a decoder related to minterms?

## Encoder

26. What is an encoder?
27. What is the limitation of a basic encoder?
28. What is a priority encoder?
29. Why is priority encoding required?
30. What is a valid output in a priority encoder?

## Comparator

31. What does a magnitude comparator do?
32. What are the outputs of a comparator?
33. How does a multi-bit comparator compare numbers?
34. Why is the MSB important in unsigned comparison?

## Adders

35. What is a half adder?
36. What is a full adder?
37. What is the difference between a half adder and a full adder?
38. Write the Sum equation of a full adder.
39. Write the Carry equation of a full adder.
40. What is a ripple-carry adder?
41. What is carry propagation?
42. What is a carry-lookahead adder?
43. What is carry generation?
44. What is carry propagation?
45. What is a carry-select adder?

## Subtractors

46. What is a half subtractor?
47. What is a full subtractor?
48. What is the difference between carry and borrow?
49. How can subtraction be implemented using an adder?
50. Explain two's-complement subtraction.
51. What is an adder-subtractor?

## Parity

52. What is parity?
53. What is even parity?
54. What is odd parity?
55. What is a parity generator?
56. What is a parity checker?
57. What errors can parity detect?
58. What are the limitations of parity?

## Code Conversion

59. What is Gray code?
60. Why is Gray code useful?
61. How do you convert binary to Gray?
62. How do you convert Gray to binary?
63. What is BCD?
64. What is a seven-segment decoder?

## RTL

65. How do you write combinational logic in Verilog?
66. What is `always_comb`?
67. Why are blocking assignments commonly used in combinational logic?
68. What causes latch inference?
69. How can a latch be avoided in combinational RTL?
70. What is the difference between `if-else` and `case`?
71. What is the purpose of a default case?
72. What is a continuous assignment?
73. What is a gate primitive?

## Timing

74. What is propagation delay?
75. What is a critical path?
76. What is a hazard?
77. What is a glitch?
78. What is a static-1 hazard?
79. What is a static-0 hazard?
80. What is a dynamic hazard?

## Synthesis

81. What does synthesis do?
82. What is a gate-level netlist?
83. How does Yosys synthesize combinational logic?
84. Why can synthesis optimize Boolean logic?
85. What is technology mapping?

---

# 109. Practice Problems

## Basic

1. Define combinational logic.
2. List five examples of combinational circuits.
3. Explain the difference between combinational and sequential logic.
4. Calculate the number of truth-table rows for:

   * 2 inputs
   * 3 inputs
   * 4 inputs
   * 8 inputs

---

## Boolean Design

5. Design a circuit for:

```text
Y = AB + C
```

6. Design a circuit for:

```text
Y = A'B + BC
```

7. Derive the truth table for:

```text
Y = AB + C
```

8. Simplify a three-variable Boolean function using a K-Map.

---

## Multiplexer

9. Draw the block diagram of a 2:1 MUX.

10. Write its truth table.

11. Derive its Boolean expression.

12. Implement a 2:1 MUX using AND, OR, and NOT gates.

13. Design a 4:1 MUX.

14. Determine the number of select lines required for a 16:1 MUX.

15. Implement a Boolean function using a 4:1 MUX.

---

## Demultiplexer

16. Design a 1:2 DEMUX.

17. Design a 1:4 DEMUX.

18. Explain the difference between a MUX and DEMUX.

19. List three applications of a DEMUX.

---

## Decoder

20. Design a 2-to-4 decoder.

21. Design a 3-to-8 decoder.

22. Add an enable input to a decoder.

23. Explain how a decoder can implement minterms.

24. Design an address decoder for a simple memory system.

---

## Encoder

25. Design a 4-to-2 encoder.

26. Explain what happens when two inputs are active.

27. Design a 4-to-2 priority encoder.

28. Add a valid output to the priority encoder.

---

## Comparator

29. Design a 1-bit comparator.

30. Derive equations for:

```text
A > B
A = B
A < B
```

31. Design a 2-bit comparator.

32. Design a 4-bit magnitude comparator.

---

## Adders

33. Design a half adder.

34. Derive its truth table.

35. Derive its equations.

36. Design a full adder.

37. Derive the full-adder truth table.

38. Derive the Sum equation.

39. Derive the Carry equation.

40. Design a 4-bit ripple-carry adder.

41. Explain its propagation delay.

42. Explain carry-lookahead addition.

43. Compare ripple-carry and carry-lookahead adders.

---

## Subtractors

44. Design a half subtractor.

45. Derive the Difference equation.

46. Derive the Borrow equation.

47. Design a full subtractor.

48. Design a 4-bit subtractor.

49. Implement subtraction using two's complement.

50. Design an adder-subtractor circuit.

---

## BCD

51. Explain BCD.

52. Perform:

```text
5 + 3
```

using BCD.

53. Perform:

```text
7 + 8
```

using BCD.

54. Explain why BCD correction is required.

---

## Parity

55. Design a 4-bit even parity generator.

56. Design a 4-bit parity checker.

57. Explain the limitations of parity.

58. Determine the parity bit for:

```text
101101
```

for even parity.

---

## Code Converters

59. Convert binary:

```text
1011
```

to Gray code.

60. Convert Gray:

```text
1110
```

to binary.

61. Convert decimal `25` into BCD.

62. Design a binary-to-Gray converter.

63. Design a Gray-to-binary converter.

---

## Seven Segment

64. Draw a seven-segment display.

65. Identify segments required for digits:

```text
0
1
2
3
4
5
6
7
8
9
```

66. Create the BCD-to-seven-segment truth table.

67. Simplify the segment equations.

68. Write Verilog RTL for a seven-segment decoder.

---

## Verilog

69. Write a 2:1 MUX in Verilog.

70. Write a 4:1 MUX in Verilog.

71. Write a 2-to-4 decoder in Verilog.

72. Write a priority encoder in Verilog.

73. Write a 4-bit comparator in Verilog.

74. Write a half adder in Verilog.

75. Write a full adder in Verilog.

76. Write a 4-bit ripple-carry adder in Verilog.

77. Write a half subtractor in Verilog.

78. Write a full subtractor in Verilog.

79. Write a parity generator in Verilog.

80. Write a seven-segment decoder in Verilog.

---

## Simulation

81. Create a testbench for a 2:1 MUX.

82. Simulate all input combinations.

83. Generate a VCD file.

84. Inspect the waveform in GTKWave.

85. Verify the waveform against the truth table.

---

## Synthesis

86. Synthesize a MUX using Yosys.

87. Inspect the synthesized logic.

88. Generate the gate-level netlist.

89. Compare RTL and gate-level representations.

90. Identify the logic cells used in the synthesized circuit.

---

# 110. Summary

Combinational logic is one of the most important foundations of digital design.

The basic concept is:

```text
Current Inputs
      ↓
Combinational Logic
      ↓
Current Outputs
```

Unlike sequential logic, combinational circuits do not intentionally store previous state.

The general design process is:

```text
Specification
      ↓
Inputs / Outputs
      ↓
Truth Table
      ↓
Boolean Expression
      ↓
Simplification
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

Important combinational blocks include:

```text
                 Combinational Logic
                        │
        ┌───────────────┼────────────────┐
        │               │                │
     Selection       Conversion       Arithmetic
        │               │                │
      MUX             Decoder          Adder
      DEMUX           Encoder          Subtractor
                      Comparator        ALU
                      Code Converter
        │
        └───────────────┐
                        │
                    Error Detection
                        │
                     Parity
```

### Data Selection

```text
MUX
DEMUX
```

### Encoding and Decoding

```text
Encoder
Priority Encoder
Decoder
```

### Comparison

```text
Magnitude Comparator
```

### Arithmetic

```text
Half Adder
Full Adder
Ripple Carry Adder
Carry Lookahead Adder
Carry Select Adder
Half Subtractor
Full Subtractor
Adder-Subtractor
BCD Adder
```

### Error Detection

```text
Parity Generator
Parity Checker
```

### Code Conversion

```text
Binary → Gray
Gray → Binary
Binary → BCD
BCD → Binary
BCD → Seven Segment
```

### Datapath Components

```text
ALU
Barrel Shifter
MUX Networks
Comparators
Arithmetic Units
```

### Programmable Logic

```text
ROM
PLA
PAL
FPGA LUTs
```

### Important Physical Concepts

```text
Propagation Delay
Critical Path
Fan-In
Fan-Out
Hazards
Glitches
Noise
```

### RTL Concepts

```text
assign
always_comb
if-else
case
casez
Blocking Assignment
Latch Prevention
```

A very important rule for combinational RTL is:

```text
Every output must receive a value
for every possible input/control condition.
```

Otherwise, unintended storage such as a latch may be inferred.

---

# 111. References

* Digital Design — M. Morris Mano
* Digital Fundamentals — Thomas L. Floyd
* Digital Design and Computer Architecture — David Harris and Sarah Harris
* Computer Organization and Design — Patterson & Hennessy
* CMOS VLSI Design — Weste & Harris
* Verilog HDL References
* SystemVerilog IEEE Standard
* Yosys Open SYnthesis Suite Documentation
