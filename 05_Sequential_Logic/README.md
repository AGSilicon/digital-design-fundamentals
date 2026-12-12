# Sequential Logic

## First pass

A [combinational MUX](../04_Combinational_Logic/README.md#20-21-multiplexer) computes what the next count should be. A register stores it, so the counter can use the stored value to compute the following count.

Start with the [D flip-flop](#28-d-flip-flop). Compare its waveform to the [D latch](#18-d-latch), then trace the [counter feedback loop](#64-counter-design).

**D** is the value waiting at the input. **Q** is the stored output. **CLK** is the clock. A positive-edge D flip-flop takes a snapshot of D when CLK goes from 0 to 1. Between rising edges, Q holds.

![Clock, D, and Q traces showing D changing between rising clock edges while Q holds](../images/lesson-sample-and-hold.svg)

Trace one edge before moving to the four-bit circuit. With Q = 0, set D to 1 between edges. Q stays 0. At the rising edge, Q becomes 1. Now set D back to 0 between edges and predict whether Q changes.

<div data-digital-lab="flipflop"></div>

For count 15 with enable = 1 and reset = 0, the incrementer presents 0 at the register input. The stored count stays 15 until the next rising clock edge. It becomes 0 after that edge.

<details>
<summary>What if reset and enable are both 1 at the rising edge?</summary>

The project counter gives reset priority. The register stores 0, regardless of what the incrementer produced.

</details>

Go deeper with [latches](#12-latches), [synchronous and ripple counters](#54-ripple-counter), and the register examples in the chapter index.

**Next:** [store a controller’s state instead of a numeric count](../06_Finite_State_Machines/README.md#first-pass).

## Overview

Sequential Logic is a type of digital logic in which the output depends not only on the current inputs but also on the **previous state of the circuit**.

This is the key difference between combinational and sequential logic.

### Combinational Logic

```text
Output = Function(Current Inputs)
```

### Sequential Logic

```text
Output = Function(Current Inputs, Previous State)
```

Sequential logic introduces the concept of **memory** into digital systems.

Without sequential logic, a digital system could calculate results, but it could not:

* Remember previous events
* Count events
* Store data
* Remember which state it is in
* Execute operations step by step
* Maintain a program counter
* Store processor registers
* Build timers
* Build counters
* Implement finite state machines
* Synchronize digital systems
* Build memories and storage structures

Sequential logic is therefore the foundation of:

* Registers
* Counters
* Shift Registers
* Timers
* Memory
* Finite State Machines
* CPU Registers
* Program Counters
* Control Units
* Pipelines
* Digital Communication Systems
* Processors
* Microcontrollers
* FPGAs
* ASICs

---

# Why Do We Need Sequential Logic?

This is one of the most important questions in digital design.

Suppose we build a combinational circuit:

```text
A ───────→
          Logic ─────→ Y
B ───────→
```

The output depends only on the current inputs.

Suppose:

```text
A = 1
B = 1
```

and:

```text
Y = A AND B
```

then:

```text
Y = 1
```

But what if we want the circuit to **remember that an event happened**?

For example:

> A button is pressed once. The system should remember that the button was pressed even after the button is released.

Combinational logic cannot do this by itself.

We need:

```text
Input Event
    ↓
Memory
    ↓
Stored State
```

This is the purpose of sequential logic.

---

# Real-World Need for Sequential Logic

Consider a simple counter.

Suppose we want:

```text
0
1
2
3
4
5
...
```

The output at the current moment depends on the previous value.

For example:

```text
Current = 3
Next = 4
```

The circuit must remember:

```text
3
```

before it can produce:

```text
4
```

Therefore:

```text
Counter = Combinational Logic + Memory
```

Similarly, a CPU must remember:

* Program Counter
* Register values
* Current instruction state
* Pipeline state
* Control state

This is why sequential logic is essential.

---

# Learning Objectives

After completing this chapter, you will be able to:

* Understand sequential logic.
* Explain why sequential logic is required.
* Differentiate combinational and sequential logic.
* Understand state and memory.
* Understand feedback in sequential circuits.
* Understand latches.
* Understand flip-flops.
* Understand the difference between latch and flip-flop.
* Understand SR latch.
* Understand gated SR latch.
* Understand D latch.
* Understand SR flip-flop.
* Understand JK flip-flop.
* Understand D flip-flop.
* Understand T flip-flop.
* Understand truth tables and excitation tables.
* Understand characteristic equations.
* Understand edge triggering.
* Understand positive-edge and negative-edge triggering.
* Understand master-slave flip-flops.
* Understand asynchronous and synchronous inputs.
* Understand reset and preset.
* Understand synchronous reset.
* Understand asynchronous reset.
* Understand registers.
* Understand parallel registers.
* Understand shift registers.
* Understand SISO, SIPO, PISO, and PIPO.
* Understand universal shift registers.
* Understand counters.
* Understand asynchronous counters.
* Understand synchronous counters.
* Understand up counters.
* Understand down counters.
* Understand up/down counters.
* Understand ring counters.
* Understand Johnson counters.
* Understand mod-N counters.
* Understand clock division.
* Understand timing parameters.
* Understand setup time.
* Understand hold time.
* Understand clock-to-Q delay.
* Understand propagation delay.
* Understand clock skew.
* Understand clock jitter.
* Understand metastability.
* Understand synchronizers.
* Understand clock-domain crossing.
* Understand race conditions.
* Understand state machines.
* Understand Moore and Mealy machines.
* Understand state diagrams.
* Understand state tables.
* Understand state encoding.
* Write synthesizable sequential RTL.
* Use `always_ff`.
* Understand nonblocking assignments.
* Avoid unintended latches.
* Design registers, counters, and FSMs in Verilog/SystemVerilog.
* Simulate sequential circuits.
* Analyze waveforms.
* Synthesize sequential RTL using Yosys.
* Understand how flip-flops appear in a gate-level netlist.

---

# Table of Contents

1. Introduction
2. Why Sequential Logic is Required
3. Memory and State
4. Feedback
5. Sequential Logic Model
6. Characteristics of Sequential Circuits
7. Combinational vs Sequential Logic
8. Synchronous and Asynchronous Sequential Logic
9. Clock
10. Clocked Sequential Logic
11. Unclocked Sequential Logic
12. Latches
13. SR Latch
14. NOR SR Latch
15. NAND SR Latch
16. Invalid State in SR Latch
17. Gated SR Latch
18. D Latch
19. Transparent Latch
20. Latch Applications
21. Flip-Flops
22. Latch vs Flip-Flop
23. Edge Triggering
24. Positive-Edge Triggered Flip-Flop
25. Negative-Edge Triggered Flip-Flop
26. SR Flip-Flop
27. JK Flip-Flop
28. D Flip-Flop
29. T Flip-Flop
30. Flip-Flop Comparison
31. Characteristic Tables
32. Excitation Tables
33. Characteristic Equations
34. Master-Slave Flip-Flop
35. Preset and Clear
36. Synchronous Reset
37. Asynchronous Reset
38. Reset Comparison
39. Initialization
40. Registers
41. Register Structure
42. Parallel Register
43. Register Enable
44. Loadable Register
45. Shift Registers
46. SISO
47. SIPO
48. PISO
49. PIPO
50. Universal Shift Register
51. Shift Register Applications
52. Counters
53. Asynchronous Counter
54. Ripple Counter
55. Synchronous Counter
56. Up Counter
57. Down Counter
58. Up/Down Counter
59. Mod-N Counter
60. Decade Counter
61. Ring Counter
62. Johnson Counter
63. Frequency Division
64. Counter Design
65. Timing in Sequential Circuits
66. Setup Time
67. Hold Time
68. Clock-to-Q Delay
69. Propagation Delay
70. Clock Period
71. Maximum Clock Frequency
72. Clock Skew
73. Clock Jitter
74. Timing Diagram
75. Timing Violations
76. Metastability
77. Synchronizers
78. Two-Flip-Flop Synchronizer
79. Clock Domain Crossing
80. Pulse Synchronization
81. Handshake Synchronization
82. FIFO-Based CDC
83. Race Conditions
84. State
85. Finite State Machines
86. Moore Machine
87. Mealy Machine
88. Moore vs Mealy
89. State Diagram
90. State Table
91. State Transition
92. State Encoding
93. Binary Encoding
94. One-Hot Encoding
95. Gray Encoding
96. FSM Design Flow
97. Sequential RTL
98. always_ff
99. Nonblocking Assignment
100. Reset Coding
101. Enable Coding
102. Register Coding
103. Counter Coding
104. Shift Register Coding
105. FSM Coding
106. Blocking vs Nonblocking
107. Common RTL Mistakes
108. Simulation
109. Testbench
110. GTKWave
111. Synthesis
112. Sequential Netlist
113. Practical Example — D Flip-Flop
114. Practical Example — Register
115. Practical Example — Counter
116. Practical Example — Shift Register
117. Practical Example — FSM
118. Common Mistakes
119. Interview Questions
120. Practice Problems
121. Summary
122. References
---

# 1. Introduction

Digital systems can broadly be divided into:

```text
Digital Logic
     │
     ├── Combinational Logic
     │
     └── Sequential Logic
```

Combinational logic calculates results.

Sequential logic allows a system to **remember**.

For example:

```text
Combinational:
Y = A + B
```

There is no memory.

Sequential:

```text
Q(next) = Function(D, Q(current))
```

The circuit uses its current state to determine what happens next.

This gives digital systems the ability to operate over time.

---

# 2. Why Sequential Logic is Required

Imagine a traffic light controller.

It needs to remember:

```text
Current State = RED
```

After some event:

```text
RED → GREEN
```

Then:

```text
GREEN → YELLOW
```

Then:

```text
YELLOW → RED
```

The system cannot determine its next behavior using only the current sensor inputs.

It must remember its current state.

Therefore:

```text
Traffic Controller
=
Combinational Logic
+
State Memory
```

This is the fundamental reason sequential logic exists.

---

# 3. Memory and State

A sequential circuit contains a state.

State means:

> Information about the circuit that represents its history or current condition.

For example, a 2-bit counter can have states:

```text
00
01
10
11
```

If the current state is:

```text
10
```

the next state may be:

```text
11
```

The state is stored using memory elements such as:

* Latches
* Flip-flops
* Registers

---

# 4. Feedback

Sequential circuits commonly use feedback.

Example:

```text
          ┌──────────────┐
Input ───→│ Logic         │───→ Output
          └──────┬───────┘
                 │
                 ↓
              Memory
                 │
                 └─────────→ State
```

The stored state is fed back into the logic.

Therefore:

```text
Next State = F(Current Input, Current State)
```

and:

```text
Output = G(Current Input, Current State)
```

This is the fundamental mathematical model of sequential systems.

---

# 5. Sequential Logic Model

A general sequential circuit can be represented as:

```text
                 ┌───────────────────┐
Inputs ─────────→│ Combinational     │────→ Outputs
                 │ Logic             │
                 └─────────┬─────────┘
                           │
                       Next State
                           ↓
                    ┌────────────┐
Clock ─────────────→│ Memory     │
                    │ Elements   │
                    └─────┬──────┘
                          │
                     Current State
                          │
                          └────────→ Combinational Logic
```

Mathematically:

```text
Next State = F(Current State, Inputs)
```

```text
Output = G(Current State, Inputs)
```

---

# 6. Characteristics of Sequential Circuits

Sequential circuits generally have:

* Memory
* State
* Feedback
* Time dependency
* Storage elements
* Often a clock
* Timing requirements

The output may depend on:

```text
Current Input
+
Previous State
```

---

# 7. Combinational vs Sequential Logic

| Feature                | Combinational | Sequential |
| ---------------------- | ------------- | ---------- |
| Current inputs matter  | Yes           | Yes        |
| Previous state matters | No            | Yes        |
| Memory                 | No            | Yes        |
| Feedback               | Normally no   | Common     |
| Clock                  | Normally no   | Common     |
| State                  | No            | Yes        |
| Example                | Adder         | Counter    |
| Example                | MUX           | Register   |
| Example                | Decoder       | FSM        |

Simple rule:

```text
No memory → Combinational
Memory/state → Sequential
```

---

# 8. Synchronous and Asynchronous Sequential Logic

Sequential logic can be classified into:

```text
Sequential Logic
      │
      ├── Synchronous
      │
      └── Asynchronous
```

## Synchronous Sequential Logic

State changes are coordinated with a clock.

Example:

```text
Clock ↑
   ↓
Flip-Flop
   ↓
State Update
```

Most modern digital systems use synchronous design.

## Asynchronous Sequential Logic

State can change without waiting for a global clock.

Asynchronous circuits can be faster in some situations but are significantly more difficult to design and verify.

---

# 9. Clock

A clock is a periodic digital signal used to coordinate state changes.

Typical waveform:

```text
      ┌───┐     ┌───┐
CLK ──┘   └─────┘   └────
      ↑     ↑
    Edge   Edge
```

Important clock properties include:

* Frequency
* Period
* Duty cycle
* Rising edge
* Falling edge
* Jitter
* Skew

---

# 10. Clocked Sequential Logic

In synchronous systems, flip-flops commonly update on a clock edge.

Example:

```text
        ┌─────────┐
D ─────→│   D FF  │────→ Q
CLK ───→│         │
        └─────────┘
```

At the active clock edge:

```text
Q(next) = D
```

This means the flip-flop captures the input and stores it.

---

# 11. Unclocked Sequential Logic

Latches are examples of storage elements that can operate based on a level-sensitive enable rather than an edge.

Example:

```text
Enable = 1
```

may allow the output to follow the input.

When:

```text
Enable = 0
```

the value is held.

Asynchronous sequential circuits can also use feedback without a conventional clock.

---

# 12. Latches

A latch is a level-sensitive storage element.

Unlike an edge-triggered flip-flop, a latch can respond during an active level of its enable signal.

For example, a D latch may behave as:

```text
Enable = 1 → transparent
Enable = 0 → hold
```

A latch stores one bit.

---

# 13. SR Latch

SR stands for:

```text
Set
Reset
```

The basic SR latch has:

```text
S
R
Q
Q'
```

Its purpose is to store one bit.

Conceptually:

```text
S ─────→ Set
          │
          ↓
        Latch ───→ Q
          ↑
          │
R ─────→ Reset
```

---

# 14. NOR SR Latch

An SR latch can be constructed using two cross-coupled NOR gates.

![Cross-coupled NOR latch. The top NOR receives R and Q-bar and outputs Q. The bottom NOR receives S and Q and outputs Q-bar.](../images/nor-sr-latch.svg)

Follow S = 1 and R = 0. The lower gate forces Q̅ = 0. The upper gate then sees two zeros, so Q = 1. When S returns to 0, the feedback keeps Q at 1. The diagonal wires cross without a junction dot, so they carry separate signals.

The outputs feed back into the opposite gate.

This feedback creates storage.

---

# 15. NAND SR Latch

An SR latch can also be built using NAND gates.

NAND-based SR latches commonly use active-low inputs:

```text
S'
R'
```

The meaning of the control inputs is therefore different from the NOR implementation.

Always check the signal polarity before using the latch.

---

# 16. Invalid State in SR Latch

For the NOR SR latch:

| S | R | Q       |
| - | - | ------- |
| 0 | 0 | Hold    |
| 0 | 1 | Reset   |
| 1 | 0 | Set     |
| 1 | 1 | Invalid |

The condition:

```text
S = 1
R = 1
```

is invalid for the basic NOR implementation.

This is one reason the D latch and D flip-flop are often preferred for normal synchronous storage.

---

# 17. Gated SR Latch

A gated SR latch adds an enable signal.

```text
Enable = 0
```

The latch holds its state.

```text
Enable = 1
```

the latch responds to S and R.

This provides controlled storage.

---

# 18. D Latch

![An active-high latch changes when D changes during an enable-high interval, while a positive-edge D flip-flop changes only at rising edges](../images/latch-vs-dff.svg)

Assume both outputs start at 0 and ignore propagation delay. At edge 1 both capture D = 1. When D falls while EN is high, the latch output falls immediately. The flip-flop keeps 1. The same distinction appears after edge 2.

The D latch solves the invalid-input problem of the SR latch by deriving:

```text
S = D
R = D'
```

with appropriate gating.

Inputs:

```text
D
Enable
```

Output:

```text
Q
```

Behavior:

| Enable | D | Q    |
| ------ | - | ---- |
| 0      | X | Hold |
| 1      | 0 | 0    |
| 1      | 1 | 1    |

When enabled:

```text
Q = D
```

When disabled:

```text
Q = Previous Q
```

---

# 19. Transparent Latch

A D latch is called transparent while its enable is active.

For example:

```text
Enable = 1
```

means:

```text
Q follows D
```

If:

```text
D changes:
0 → 1 → 0 → 1
```

while the latch is transparent, `Q` can follow those changes subject to propagation delay.

When the latch closes:

```text
Enable = 0
```

the last value is stored.

---

# 20. Latch Applications

Latches can be used in:

* Data storage
* Low-power circuits
* Timing-sensitive designs
* Pipeline structures
* Certain ASIC architectures
* Temporary storage

However, unintended latches in RTL are often a design bug.

---

# 21. Flip-Flops

A flip-flop is an edge-triggered storage element.

It normally changes state only around a clock edge.

Common flip-flops are:

* SR
* JK
* D
* T

The D flip-flop is especially important in modern RTL design.

---

# 22. Latch vs Flip-Flop

| Feature            | Latch         | Flip-Flop   |
| ------------------ | ------------- | ----------- |
| Sensitive to       | Level         | Edge        |
| Control            | Enable        | Clock       |
| Transparent period | Yes           | No          |
| Storage            | 1 bit         | 1 bit       |
| Common RTL use     | Special cases | Very common |

Simple idea:

```text
Latch:
Enable level controls transparency.
```

```text
Flip-Flop:
Clock edge controls capture.
```

---

# 23. Edge Triggering

A flip-flop can trigger on:

```text
Rising edge
```

or:

```text
Falling edge
```

### Rising Edge

```text
0 → 1
```

represented conceptually by:

```text
↑
```

### Falling Edge

```text
1 → 0
```

represented by:

```text
↓
```

---

# 24. Positive-Edge Triggered Flip-Flop

A positive-edge triggered flip-flop captures data on:

```text
CLK ↑
```

Example:

```text
D ─────→┌─────────┐
        │ D Flip  │──→ Q
CLK ─↑─→│ Flop    │
        └─────────┘
```

At the rising edge:

```text
Q(next) = D
```

---

# 25. Negative-Edge Triggered Flip-Flop

A negative-edge triggered flip-flop captures data on:

```text
CLK ↓
```

At the falling edge:

```text
Q(next) = D
```

Negative-edge triggered storage is useful in certain timing architectures.

---

# 26. SR Flip-Flop

An SR flip-flop has:

```text
S
R
CLK
```

and stores one bit.

Typical behavior:

| S | R | Q(next) |
| - | - | ------- |
| 0 | 0 | Q       |
| 0 | 1 | 0       |
| 1 | 0 | 1       |
| 1 | 1 | Invalid |

The exact behavior depends on implementation and polarity.

---

# 27. JK Flip-Flop

The JK flip-flop improves on the SR flip-flop.

Inputs:

```text
J
K
CLK
```

Truth table:

| J | K | Q(next) |
| - | - | ------- |
| 0 | 0 | Q       |
| 0 | 1 | 0       |
| 1 | 0 | 1       |
| 1 | 1 | Q'      |

When:

```text
J = 1
K = 1
```

the flip-flop toggles.

This makes JK flip-flops useful for counter designs.

---

# 28. D Flip-Flop

![A positive-edge clock samples D as 1 at the first edge and 0 at the second edge](../images/d-flip-flop.svg)

Assume Q starts at 0. At the first rising edge D is 1, so Q becomes 1 after clock-to-Q delay. D falls between edges, but Q holds the sampled value until the second rising edge.

The D flip-flop is one of the most important storage elements in digital design.

Input:

```text
D
```

Output:

```text
Q
```

At the active clock edge:

```text
Q(next) = D
```

Truth table:

| D | Q(next) |
| - | ------- |
| 0 | 0       |
| 1 | 1       |

The D flip-flop eliminates the invalid input condition found in a basic SR flip-flop.

D flip-flops are widely used for:

* Registers
* Counters
* Pipelines
* State machines
* Synchronizers
* Processor state

---

# 29. T Flip-Flop

T stands for:

```text
Toggle
```

Truth table:

| T | Q(next) |
| - | ------- |
| 0 | Q       |
| 1 | Q'      |

Characteristic equation:

```text
Q(next) = T ⊕ Q
```

T flip-flops are useful in:

* Counters
* Frequency dividers
* Toggle circuits

---

# 30. Flip-Flop Comparison

| Flip-Flop | Inputs | Main Function    |
| --------- | ------ | ---------------- |
| SR        | S, R   | Set/Reset        |
| JK        | J, K   | Set/Reset/Toggle |
| D         | D      | Data storage     |
| T         | T      | Toggle           |

For modern RTL design:

```text
D Flip-Flop
```

is the most commonly used abstraction.

---

# 31. Characteristic Tables

A characteristic table describes the next state for each input condition.

### D Flip-Flop

| D | Q(next) |
| - | ------- |
| 0 | 0       |
| 1 | 1       |

### T Flip-Flop

| T | Q(next) |
| - | ------- |
| 0 | Q       |
| 1 | Q'      |

### JK Flip-Flop

| J | K | Q(next) |
| - | - | ------- |
| 0 | 0 | Q       |
| 0 | 1 | 0       |
| 1 | 0 | 1       |
| 1 | 1 | Q'      |

---

# 32. Excitation Tables

An excitation table tells us which input values are required to produce a desired state transition.

### D Flip-Flop

| Q | Q(next) | D |
| - | ------- | - |
| 0 | 0       | 0 |
| 0 | 1       | 1 |
| 1 | 0       | 0 |
| 1 | 1       | 1 |

Therefore:

```text
D = Q(next)
```

### T Flip-Flop

| Q | Q(next) | T |
| - | ------- | - |
| 0 | 0       | 0 |
| 0 | 1       | 1 |
| 1 | 0       | 1 |
| 1 | 1       | 0 |

---

# 33. Characteristic Equations

Characteristic equations describe next-state behavior.

### D Flip-Flop

```text
Q(next) = D
```

### T Flip-Flop

```text
Q(next) = T ⊕ Q
```

### JK Flip-Flop

```text
Q(next) = JQ' + K'Q
```

These equations are useful when designing counters and state machines.

---

# 34. Master-Slave Flip-Flop

A master-slave flip-flop can be built from two latches.

Conceptually:

```text
D
↓
Master Latch
↓
Slave Latch
↓
Q
```

The two latches operate on opposite clock phases.

This architecture helps create edge-triggered behavior.

The concept is historically important for understanding how flip-flops can be constructed from latches.

---

# 35. Preset and Clear

Many flip-flops have additional inputs:

```text
Preset
Clear
```

Preset forces:

```text
Q = 1
```

Clear forces:

```text
Q = 0
```

These inputs may be:

* Synchronous
* Asynchronous
* Active-high
* Active-low

Always check the implementation.

---

# 36. Synchronous Reset

A synchronous reset is applied only at the active clock edge.

Example:

```verilog
always_ff @(posedge clk) begin

    if (reset)
        Q <= 1'b0;
    else
        Q <= D;

end
```

If reset changes between clock edges, the flip-flop does not immediately change state.

It waits for the clock edge.

---

# 37. Asynchronous Reset

An asynchronous reset can change the state independently of the clock.

Example:

```verilog
always_ff @(posedge clk or posedge reset) begin

    if (reset)
        Q <= 1'b0;
    else
        Q <= D;

end
```

When:

```text
reset = 1
```

the output is reset immediately, subject to the physical reset behavior.

---

# 38. Reset Comparison

| Feature             | Synchronous Reset          | Asynchronous Reset        |
| ------------------- | -------------------------- | ------------------------- |
| Requires clock edge | Yes                        | No                        |
| Immediate response  | No                         | Yes                       |
| Timing analysis     | Simpler                    | Requires care             |
| Common use          | Standard synchronous logic | Startup/emergency reset   |
| Deassertion         | Clock-controlled           | Must be handled carefully |

A common engineering practice is:

```text
Asynchronous assertion
+
Synchronous deassertion
```

when supported by the target architecture.

---

# 39. Initialization

Hardware initialization is different from simulation initialization.

A simulator may allow:

```verilog
initial Q = 0;
```

but synthesis and actual hardware behavior depend on the target technology.

For ASICs, explicit reset structures are generally used when deterministic startup is required.

Some FPGAs provide defined power-up initialization for certain registers.

Always understand the target hardware.

---

# 40. Registers

A register is a collection of flip-flops used to store multiple bits.

A 4-bit register contains:

```text
4 flip-flops
```

Conceptually:

```text
D3 → FF → Q3
D2 → FF → Q2
D1 → FF → Q1
D0 → FF → Q0
```

All flip-flops may share the same clock.

---

# 41. Register Structure

A register stores a binary word.

For example:

```text
4-bit Register

Input:
D = 1011

Clock edge

Output:
Q = 1011
```

If the input later changes to:

```text
D = 0101
```

the register continues holding:

```text
Q = 1011
```

until the next active clock edge.

This is the fundamental purpose of a register.

---

# 42. Parallel Register

A parallel register loads multiple bits simultaneously.

For an 8-bit register:

```text
D[7:0]
```

is captured together.

```text
Clock edge
     ↓
┌─────────────┐
│ 8 Flip-Flops│
└─────────────┘
     ↓
Q[7:0]
```

---

# 43. Register Enable

A register can have an enable signal.

Example:

```text
EN = 1
```

means:

```text
Load new data
```

while:

```text
EN = 0
```

means:

```text
Hold current data
```

RTL:

```verilog
always_ff @(posedge clk) begin

    if (en)
        Q <= D;

end
```

This is extremely common in processor datapaths.

---

# 44. Loadable Register

A register may have:

* Clock
* Reset
* Enable
* Load
* Data

Example:

```text
if reset:
    Q = 0

else if load:
    Q = D

else:
    Q = Q
```

The explicit `Q <= Q` is usually unnecessary in RTL because a flip-flop naturally holds its value when not assigned.

---

# 45. Shift Registers

A shift register moves stored bits from one position to another.

Example:

```text
Q3 ← Q2 ← Q1 ← Q0
```

On each clock:

```text
1011
 ↓
0110
 ↓
1100
```

depending on the shift direction and serial input.

Shift registers are built from flip-flops.

---

# 46. SISO

SISO means:

```text
Serial-In Serial-Out
```

Data enters one bit at a time and exits one bit at a time.

```text
Serial In
    ↓
FF → FF → FF → FF
              ↓
          Serial Out
```

Applications:

* Serial delay
* Data transfer
* Communication

---

# 47. SIPO

SIPO means:

```text
Serial-In Parallel-Out
```

Serial data enters one bit at a time.

After enough clock cycles, the complete word is available in parallel.

Applications:

* Serial-to-parallel conversion
* GPIO expansion
* Communication interfaces

---

# 48. PISO

PISO means:

```text
Parallel-In Serial-Out
```

A parallel word is loaded and then shifted out serially.

Applications:

* Parallel-to-serial conversion
* Communication
* Data transmission

---

# 49. PIPO

PIPO means:

```text
Parallel-In Parallel-Out
```

Data is loaded and read in parallel.

This is essentially a parallel register.

---

# 50. Universal Shift Register

A universal shift register can typically perform:

* Hold
* Shift left
* Shift right
* Parallel load

Control inputs select the operation.

Example:

| S1 | S0 | Operation     |
| -- | -- | ------------- |
| 0  | 0  | Hold          |
| 0  | 1  | Shift right   |
| 1  | 0  | Shift left    |
| 1  | 1  | Parallel load |

The exact operation depends on the implementation.

---

# 51. Shift Register Applications

Shift registers are used in:

* Serial communication
* Data conversion
* Delay lines
* Digital signal processing
* LED control
* I/O expansion
* Data serialization
* Deserialization

---

# 52. Counters

A counter is a sequential circuit that moves through a predefined sequence of states.

Example:

```text
0000
0001
0010
0011
0100
...
```

A counter needs memory because:

```text
Next Count
```

depends on:

```text
Current Count
```

Therefore:

```text
Counter
=
Flip-Flops
+
Combinational Next-State Logic
```

---

# 53. Asynchronous Counter

In an asynchronous counter, the clock is applied directly to the first flip-flop and subsequent flip-flops are triggered by outputs of previous stages.

This is also called a:

```text
Ripple Counter
```

Conceptually:

```text
CLK → FF0 → FF1 → FF2 → FF3
```

The state transition ripples through the stages.

---

# 54. Ripple Counter

A 4-bit ripple counter can count:

```text
0000
0001
0010
0011
0100
...
1111
```

The main disadvantage is accumulated propagation delay.

Each flip-flop waits for the previous stage.

Therefore, ripple counters are slower than properly designed synchronous counters.

---

# 55. Synchronous Counter

In a synchronous counter, all flip-flops receive the same clock.

```text
             ┌→ FF0
CLK ─────────┼→ FF1
             ├→ FF2
             └→ FF3
```

Combinational logic determines which flip-flops should change.

Advantages:

* Better timing
* Higher speed
* Predictable clocking
* Easier timing analysis

---

# 56. Up Counter

An up counter increments:

```text
0
1
2
3
4
5
...
```

For a 4-bit counter:

```text
0000
0001
0010
0011
0100
0101
...
1111
0000
```

After the maximum value, it wraps around.

---

# 57. Down Counter

A down counter decrements:

```text
15
14
13
12
...
0
15
```

For a 4-bit counter:

```text
1111
1110
1101
1100
...
0000
1111
```

---

# 58. Up/Down Counter

An up/down counter can count in either direction.

A control signal selects the direction.

For example:

```text
DIR = 1 → Up
DIR = 0 → Down
```

Such counters are useful in:

* Position control
* Timers
* Digital measurement
* Frequency systems

---

# 59. Mod-N Counter

A Mod-N counter contains:

```text
N unique states
```

Example:

```text
MOD-4
```

has:

```text
4 states
```

A MOD-10 counter has:

```text
10 states
```

The number of flip-flops required must satisfy:

```text
2ⁿ ≥ N
```

For MOD-10:

```text
2³ = 8 < 10
```

so:

```text
n = 4
```

because:

```text
2⁴ = 16
```

Some of the 16 possible states are unused.

---

# 60. Decade Counter

A decade counter is a:

```text
MOD-10
```

counter.

It cycles:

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
0
```

Decade counters are used in:

* Digital clocks
* Frequency counters
* Decimal displays
* Measurement systems

---

# 61. Ring Counter

A ring counter is a shift register where one output is fed back to the input.

For a 4-bit one-hot ring counter:

```text
1000
0100
0010
0001
1000
...
```

Only one bit is `1` at a time.

A ring counter with `n` flip-flops normally has:

```text
n states
```

when initialized correctly.

---

# 62. Johnson Counter

A Johnson counter is also called a:

```text
Twisted Ring Counter
```

The inverted output of the last flip-flop is fed back to the first.

For four flip-flops, it can produce:

```text
0000
1000
1100
1110
1111
0111
0011
0001
0000
```

A Johnson counter with `n` flip-flops can produce up to:

```text
2n states
```

---

# 63. Frequency Division

A flip-flop can divide the clock frequency.

For a T flip-flop with:

```text
T = 1
```

the output toggles on every active clock edge.

Therefore:

```text
fQ = fCLK / 2
```

A chain of flip-flops can produce:

```text
fCLK / 2
fCLK / 4
fCLK / 8
fCLK / 16
...
```

This principle is used in:

* Clock division
* Timers
* Frequency counters
* Digital systems

Modern synchronous systems generally use dedicated clock-management resources rather than arbitrary logic-generated clocks for distributing clocks.

---

# 64. Counter Design

![Counter feedback path from count register through incrementer, enable multiplexer, reset multiplexer and back to D](../images/counter-feedback.svg)

The 0 and 1 labels next to MUX inputs are select values. Enable selects current count or count + 1. Reset selects that result or `0000`. The last MUX drives D, and the count register updates on the rising clock edge. The reset MUX comes last so reset takes priority.

A general counter design process is:

```text
Define Required Sequence
        ↓
Determine Number of States
        ↓
Choose Number of Flip-Flops
        ↓
Create State Table
        ↓
Determine Next-State Logic
        ↓
Simplify Logic
        ↓
Implement Flip-Flops
        ↓
Add Reset
        ↓
Simulate
        ↓
Synthesize
```

---

# 65. Timing in Sequential Circuits

Timing is one of the most important topics in sequential logic.

A flip-flop does not capture data perfectly instantaneously.

The input must satisfy timing requirements around the clock edge.

Important timing parameters include:

* Setup time
* Hold time
* Clock-to-Q delay
* Propagation delay
* Clock period
* Clock skew
* Clock jitter

---

# 66. Setup Time

Setup time is the minimum amount of time that the input data must be stable **before** the active clock edge.

Conceptually:

```text
        Setup
      <------>

D ───────────────
             ↑
             CLK
```

If data changes too close to the clock edge, the flip-flop may not capture it correctly.

---

# 67. Hold Time

Hold time is the minimum amount of time that the input data must remain stable **after** the active clock edge.

```text
             Hold
           <------>

D ───────────────
             ↑
             CLK
```

Violating hold time can cause incorrect capture or metastability.

---

# 68. Clock-to-Q Delay

After the clock edge, the flip-flop output does not change instantaneously.

The delay from:

```text
Clock edge
```

to:

```text
Q output change
```

is called:

```text
Clock-to-Q delay
```

Often represented as:

```text
tCQ
```

---

# 69. Propagation Delay

Combinational logic between two flip-flops also introduces delay.

Example:

```text
FF1
 ↓
Combinational Logic
 ↓
FF2
```

The data must travel from FF1 through the combinational logic before FF2 captures it.

---

# 70. Clock Period

The clock period is:

```text
T = 1 / f
```

where:

```text
T = Clock Period
f = Clock Frequency
```

Example:

```text
f = 100 MHz
```

then:

```text
T = 1 / 100 MHz
T = 10 ns
```

---

# 71. Maximum Clock Frequency

For a simple synchronous path:

```text
FF1 → Combinational Logic → FF2
```

a simplified setup constraint is:

```text
Tclk ≥ tCQ + tcomb + tsetup + tskew
```

Therefore:

```text
fmax ≈ 1 / Tclk
```

A more precise timing equation depends on clock skew, uncertainty, margins, and library timing models.

The key idea is:

```text
Longer combinational path
        ↓
Longer required clock period
        ↓
Lower maximum frequency
```

---

# 72. Clock Skew

Clock skew is the difference in clock arrival time between two sequential elements.

Example:

```text
Clock source
    │
    ├────→ FF1
    │
    └────→ FF2
```

If the clock reaches FF1 and FF2 at different times:

```text
Clock arrival difference = Clock Skew
```

Clock skew can affect:

* Setup timing
* Hold timing
* Maximum frequency
* Reliability

---

# 73. Clock Jitter

Clock jitter is variation in the timing of clock edges.

Instead of every clock edge occurring exactly at the expected time:

```text
↑    ↑    ↑    ↑
```

the edges may shift slightly:

```text
↑   ↑     ↑   ↑
```

Jitter reduces the available timing margin.

Sources include:

* PLL noise
* Power-supply noise
* Oscillator instability
* External interference

---

# 74. Timing Diagram

A timing diagram shows how signals change over time.

Example:

```text
CLK  ──┐   ┌───┐   ┌───┐
       └───┘   └───┘   └──

D    ────────┐────────────
             └────────────

Q    ────────┐────────────
             └────────────
              ↑
          Captured here
```

Timing diagrams are essential for understanding:

* Flip-flops
* Registers
* Counters
* FSMs
* Handshakes
* Communication protocols

---

# 75. Timing Violations

Two major flip-flop timing violations are:

```text
Setup Violation
Hold Violation
```

### Setup Violation

Data changes too close to or before the clock edge.

### Hold Violation

Data changes too soon after the clock edge.

Both can cause unpredictable behavior.

---

# 76. Metastability

Metastability occurs when a storage element receives an input transition that violates its timing requirements.

The flip-flop output may temporarily enter an uncertain analog state before resolving to `0` or `1`.

Conceptually:

```text
Expected:

0 ─────────
1 ─────────

Metastable:

0 ────╱╲────
      uncertain
```

Metastability cannot be completely eliminated in asynchronous sampling systems, but its probability can be reduced to an acceptably low level.

---

# 77. Synchronizers

A synchronizer is used when an asynchronous signal enters a clock domain.

The most common basic structure is a two-flip-flop synchronizer.

```text
Async Input
    ↓
   FF1
    ↓
   FF2
    ↓
Synchronized Signal
```

The first flip-flop may become metastable.

The second flip-flop provides additional time for the metastability to resolve before the signal is used by downstream synchronous logic.

---

# 78. Two-Flip-Flop Synchronizer

Example:

```verilog
always_ff @(posedge clk) begin

    sync1 <= async_signal;
    sync2 <= sync1;

end
```

The downstream logic uses:

```text
sync2
```

rather than:

```text
async_signal
```

This is commonly used for single-bit level signals.

It is not sufficient by itself for arbitrary multi-bit data transfer.

---

# 79. Clock Domain Crossing

Clock Domain Crossing is commonly abbreviated:

```text
CDC
```

It occurs when information moves between different clock domains.

Example:

```text
Clock A Domain
      │
      ↓
    CDC
      │
      ↓
Clock B Domain
```

The clocks may have:

* Different frequencies
* Different phases
* No fixed relationship

CDC must be designed carefully.

---

# 80. Pulse Synchronization

A short pulse generated in one clock domain may be missed by another clock domain if it is shorter than the receiving clock's sampling interval.

Possible techniques include:

* Pulse stretching
* Toggle synchronizer
* Handshake
* Asynchronous FIFO

A two-flop synchronizer alone does not guarantee reliable transfer of a narrow pulse.

---

# 81. Handshake Synchronization

A handshake uses signals such as:

```text
Request
Acknowledge
```

Conceptually:

```text
Source
  │
  │ Request
  ↓
Destination
  │
  │ Acknowledge
  ↓
Source
```

The handshake ensures that the receiver has recognized the transfer.

This is useful for reliable control/event transfer across clock domains.

---

# 82. FIFO-Based CDC

For multi-bit data crossing clock domains, asynchronous FIFOs are commonly used.

Conceptually:

```text
Clock A
   ↓
Write Logic
   ↓
┌──────────┐
│ Async FIFO│
└──────────┘
   ↓
Read Logic
   ↓
Clock B
```

Asynchronous FIFOs commonly use Gray-coded pointers to safely communicate pointer information between clock domains.

---

# 83. Race Conditions

A race condition occurs when the behavior depends on the relative timing of events.

In RTL, careless use of blocking assignments in sequential logic can create simulation-order dependencies.

For example:

```verilog
always @(posedge clk)
    A = B;

always @(posedge clk)
    B = A;
```

can produce simulation behavior dependent on execution ordering.

For clocked sequential RTL, nonblocking assignments are normally used:

```verilog
always_ff @(posedge clk) begin
    A <= B;
    B <= A;
end
```

This models simultaneous state updates more accurately.

---

# 84. State

State represents the information stored by a sequential system.

For a traffic controller:

```text
RED
GREEN
YELLOW
```

are states.

For a CPU:

```text
FETCH
DECODE
EXECUTE
MEMORY
WRITEBACK
```

may represent conceptual control states.

The state is stored in registers or flip-flops.

---

# 85. Finite State Machines

A Finite State Machine is a sequential system with a finite number of states.

FSM:

```text
Finite
State
Machine
```

An FSM consists of:

* States
* Inputs
* Outputs
* State transition logic
* State memory

General model:

```text
Current State + Inputs
          ↓
   Next-State Logic
          ↓
      Next State
          ↓
       Register
          ↓
    Current State
```

---

# 86. Moore Machine

A Moore machine's output depends only on the current state.

```text
Output = G(Current State)
```

Conceptually:

```text
Inputs
  ↓
Next-State Logic
  ↓
State Register
  ↓
Current State
  ↓
Output Logic
  ↓
Output
```

Moore outputs usually change when the state changes.

---

# 87. Mealy Machine

A Mealy machine's output depends on:

```text
Current State + Current Inputs
```

Equation:

```text
Output = G(Current State, Inputs)
```

Conceptually:

```text
State ─────┐
           ↓
        Output Logic ──→ Output
           ↑
Inputs ────┘
```

Mealy machines can respond to input changes without waiting for a state transition.

---

# 88. Moore vs Mealy

| Feature                          | Moore                             | Mealy                   |
| -------------------------------- | --------------------------------- | ----------------------- |
| Output depends on state          | Yes                               | Yes                     |
| Output depends directly on input | No                                | Yes                     |
| Output timing                    | Often easier to control           | Can respond faster      |
| States                           | May require more                  | May require fewer       |
| Glitch concern                   | Lower in many synchronous designs | More care may be needed |

---

# 89. State Diagram

A state diagram represents:

* States
* Transitions
* Inputs
* Outputs

Example:

```text
        input=1
    ┌─────────────┐
    ↓             │
  ┌─────┐      ┌─────┐
  │ S0  │ ───→ │ S1  │
  └─────┘      └─────┘
    ↑             │
    └─────────────┘
        input=0
```

State diagrams are useful before writing RTL.

---

# 90. State Table

A state table describes:

| Current State | Input | Next State | Output |
| ------------- | ----- | ---------- | ------ |
| S0            | 0     | S0         | 0      |
| S0            | 1     | S1         | 0      |
| S1            | 0     | S0         | 1      |
| S1            | 1     | S1         | 1      |

The state table can be converted into Boolean equations and RTL.

---

# 91. State Transition

A state transition occurs when the system moves from:

```text
Current State
```

to:

```text
Next State
```

For a synchronous FSM, the state normally changes on a clock edge.

Example:

```text
S0 --input=1--> S1
```

At the next active clock edge:

```text
S0 → S1
```

---

# 92. State Encoding

State encoding assigns binary values to symbolic states.

Suppose:

```text
S0
S1
S2
S3
```

Binary encoding:

```text
S0 = 00
S1 = 01
S2 = 10
S3 = 11
```

Other encoding methods are possible.

---

# 93. Binary Encoding

Binary encoding uses the minimum number of flip-flops.

For `N` states:

```text
Number of flip-flops = ceil(log2(N))
```

For example:

```text
8 states
```

requires:

```text
3 flip-flops
```

because:

```text
2³ = 8
```

Advantages:

* Fewer flip-flops
* Lower state-storage area

Disadvantages:

* More combinational decoding may be required.

---

# 94. One-Hot Encoding

In one-hot encoding, each state gets one flip-flop.

For four states:

```text
S0 = 0001
S1 = 0010
S2 = 0100
S3 = 1000
```

Only one bit is normally `1`.

Advantages:

* Simple next-state logic
* Often efficient on FPGAs with abundant flip-flops

Disadvantages:

* More flip-flops required

---

# 95. Gray Encoding

Gray encoding assigns states so that adjacent states differ by one bit.

Example:

```text
00
01
11
10
```

Gray encoding can reduce multiple-bit transitions in appropriate applications.

It is especially important in:

* Asynchronous FIFO pointers
* Certain counters
* Position encoders

---

# 96. FSM Design Flow

A systematic FSM design process is:

```text
Problem Specification
        ↓
Identify States
        ↓
Draw State Diagram
        ↓
Create State Table
        ↓
Choose State Encoding
        ↓
Determine Next-State Logic
        ↓
Determine Output Logic
        ↓
Write RTL
        ↓
Simulate
        ↓
Synthesize
        ↓
Verify
```

---

# 97. Sequential RTL

Sequential RTL describes storage and state updates.

Example:

```verilog
always_ff @(posedge clk) begin
    Q <= D;
end
```

This represents a D flip-flop.

The important concept is:

```text
State updates at a clock edge.
```

---

# 98. `always_ff`

SystemVerilog provides:

```text
always_ff
```

for sequential logic.

Example:

```verilog
always_ff @(posedge clk) begin
    Q <= D;
end
```

With reset:

```verilog
always_ff @(posedge clk) begin

    if (reset)
        Q <= 1'b0;
    else
        Q <= D;

end
```

---

# 99. Nonblocking Assignment

Sequential RTL normally uses:

```text
<=
```

Example:

```verilog
always_ff @(posedge clk) begin
    A <= B;
    B <= C;
end
```

Both updates represent state changes occurring at the same clock event.

This is one of the most important RTL coding rules:

```text
Sequential logic → Nonblocking assignment
```

---

# 100. Reset Coding

### Synchronous Reset

```verilog
always_ff @(posedge clk) begin

    if (reset)
        Q <= 0;
    else
        Q <= D;

end
```

### Asynchronous Reset

```verilog
always_ff @(posedge clk or posedge reset) begin

    if (reset)
        Q <= 0;
    else
        Q <= D;

end
```

The correct reset style depends on the architecture and target technology.

---

# 101. Enable Coding

Example:

```verilog
always_ff @(posedge clk) begin

    if (reset)
        Q <= 0;

    else if (enable)
        Q <= D;

end
```

When `enable = 0`, the flip-flop retains its previous state.

This synthesizes to a register with an enable or equivalent logic.

---

# 102. Register Coding

Example 8-bit register:

```verilog
module register8 (
    input logic       clk,
    input logic       reset,
    input logic       enable,
    input logic [7:0] D,
    output logic [7:0] Q
);

always_ff @(posedge clk) begin

    if (reset)
        Q <= 8'b0;

    else if (enable)
        Q <= D;

end

endmodule
```

Behavior:

```text
Reset → Q = 0
Enable → Load D
Otherwise → Hold
```

---

# 103. Counter Coding

Example 4-bit up counter:

```verilog
module counter4 (
    input logic       clk,
    input logic       reset,
    output logic [3:0] count
);

always_ff @(posedge clk) begin

    if (reset)
        count <= 4'b0000;

    else
        count <= count + 4'b0001;

end

endmodule
```

The register stores the current count.

The addition logic determines the next count.

Therefore:

```text
Counter
=
Register
+
Combinational Increment Logic
```

---

# 104. Shift Register Coding

Example 4-bit shift register:

```verilog
module shift_register (
    input logic       clk,
    input logic       reset,
    input logic       serial_in,
    output logic [3:0] Q
);

always_ff @(posedge clk) begin

    if (reset)
        Q <= 4'b0000;

    else
        Q <= {Q[2:0], serial_in};

end

endmodule
```

Each clock shifts the stored bits.

---

# 105. FSM Coding

A common FSM coding style separates:

1. State register
2. Next-state logic
3. Output logic

### State Register

```verilog
always_ff @(posedge clk) begin

    if (reset)
        state <= IDLE;
    else
        state <= next_state;

end
```

### Next-State Logic

```verilog
always_comb begin

    next_state = state;

    case (state)

        IDLE: begin
            if (start)
                next_state = RUN;
        end

        RUN: begin
            if (done)
                next_state = IDLE;
        end

        default:
            next_state = IDLE;

    endcase

end
```

This separation makes the design easier to understand and verify.

---

# 106. Blocking vs Nonblocking

A common rule:

### Combinational

```text
=
```

Example:

```verilog
always_comb begin
    Y = A & B;
end
```

### Sequential

```text
<=
```

Example:

```verilog
always_ff @(posedge clk) begin
    Q <= D;
end
```

This distinction is fundamental to clean RTL design.

---

# 107. Common RTL Mistakes

## Mistake 1 — Using blocking assignment for sequential state

Avoid:

```verilog
always_ff @(posedge clk)
    Q = D;
```

Prefer:

```verilog
always_ff @(posedge clk)
    Q <= D;
```

---

## Mistake 2 — Missing reset behavior

If a design requires deterministic startup, provide an appropriate reset.

---

## Mistake 3 — Incorrect sensitivity list

Prefer:

```verilog
always_ff @(posedge clk)
```

or:

```verilog
always_comb
```

rather than manually maintaining sensitivity lists in SystemVerilog.

---

## Mistake 4 — Creating unintended latches

Incomplete combinational assignments can infer latches.

---

## Mistake 5 — Mixing combinational and sequential logic carelessly

Keep state storage and next-state logic conceptually separate.

---

## Mistake 6 — Ignoring setup and hold timing

Functional simulation may look correct even when the physical design violates timing.

---

## Mistake 7 — Using asynchronous signals directly

An asynchronous input should generally be synchronized before being used as ordinary synchronous logic.

---

## Mistake 8 — Treating a two-flop synchronizer as a universal CDC solution

Two-flop synchronization is suitable for many single-bit level crossings but not arbitrary multi-bit transfers or narrow pulses.

---

# 108. Simulation

Sequential circuits must be tested over time.

Unlike a simple combinational truth table, the testbench must control:

* Clock
* Reset
* Inputs
* Enable
* Load
* State transitions

Example clock:

```verilog
always #5 clk = ~clk;
```

This creates a clock with a 10 ns period.

---

# 109. Testbench

Example D flip-flop testbench:

```verilog
module tb;

logic clk;
logic reset;
logic D;
logic Q;

dff dut (
    .clk(clk),
    .reset(reset),
    .D(D),
    .Q(Q)
);

initial begin
    clk = 0;
end

always #5 clk = ~clk;

initial begin

    reset = 1;
    D = 0;

    #12;

    reset = 0;
    D = 1;

    #10;

    D = 0;

    #10;

    D = 1;

    #10;

    $finish;

end

endmodule
```

The waveform should show that `Q` changes according to the clock edge rather than immediately following every input change.

---

# 110. GTKWave

GTKWave can be used to inspect:

* Clock
* Reset
* D
* Q
* Enable
* Counter values
* State
* Next state
* Outputs

For sequential circuits, timing relationships are especially important.

You should check:

```text
Clock edge
     ↓
Input sampled
     ↓
Q changes after clock-to-Q delay
```

---

# 111. Synthesis

Sequential RTL is synthesized into:

* Flip-flops
* Latches
* Combinational logic
* Buffers
* Technology-specific cells

Example:

```verilog
always_ff @(posedge clk)
    Q <= D;
```

may synthesize to:

```text
D ───→ D Flip-Flop ───→ Q
          ↑
         CLK
```

---

# 112. Sequential Netlist

A synthesized netlist may contain:

```text
DFF
MUX
AND
OR
INV
BUF
```

Example conceptually:

```text
MUX → DFF → Q
```

For a register with enable:

```text
D ──┐
    MUX ──→ DFF ──→ Q
Q ──┘
      ↑
     EN
```

This demonstrates how RTL control logic becomes actual hardware.

---

# 113. Practical Example — D Flip-Flop

## Requirement

Store one bit on the rising edge of the clock.

### RTL

```verilog
module dff (
    input  logic clk,
    input  logic D,
    output logic Q
);

always_ff @(posedge clk) begin
    Q <= D;
end

endmodule
```

### Behavior

Before the edge:

```text
D = 1
```

At:

```text
CLK ↑
```

the flip-flop captures:

```text
Q = 1
```

If `D` later changes without another clock edge:

```text
Q remains 1
```

This demonstrates memory.

---

# 114. Practical Example — Register

## Requirement

Store an 8-bit value.

Inputs:

```text
D[7:0]
CLK
```

Output:

```text
Q[7:0]
```

RTL:

```verilog
module register8 (
    input  logic       clk,
    input  logic [7:0] D,
    output logic [7:0] Q
);

always_ff @(posedge clk) begin
    Q <= D;
end

endmodule
```

The eight flip-flops capture the eight bits simultaneously.

---

# 115. Practical Example — Counter

## Requirement

Create a 4-bit up counter.

Sequence:

```text
0000
0001
0010
0011
0100
...
1111
0000
```

RTL:

```verilog
module counter4 (
    input  logic       clk,
    input  logic       reset,
    output logic [3:0] count
);

always_ff @(posedge clk) begin

    if (reset)
        count <= 4'b0000;
    else
        count <= count + 1'b1;

end

endmodule
```

The register stores the current state.

The incrementer calculates the next state.

---

# 116. Practical Example — Shift Register

## Requirement

Shift serial input into a 4-bit register.

```verilog
module shift_register (
    input  logic       clk,
    input  logic       reset,
    input  logic       serial_in,
    output logic [3:0] Q
);

always_ff @(posedge clk) begin

    if (reset)
        Q <= 4'b0000;
    else
        Q <= {Q[2:0], serial_in};

end

endmodule
```

Example:

Initial:

```text
0000
```

Input sequence:

```text
1
0
1
1
```

After four clock edges, the register contains:

```text
1011
```

depending on the defined shift direction and input ordering.

---

# 117. Practical Example — FSM

Consider a simple two-state controller:

```text
IDLE
RUN
```

Transition rules:

```text
IDLE + start → RUN
RUN + done   → IDLE
```

State diagram:

```text
        start
   ┌─────────────┐
   ↓             │
 ┌──────┐      ┌──────┐
 │ IDLE │ ───→ │ RUN  │
 └──────┘      └──────┘
   ↑             │
   └─────────────┘
        done
```

State register:

```verilog
always_ff @(posedge clk) begin

    if (reset)
        state <= IDLE;
    else
        state <= next_state;

end
```

Next-state logic:

```verilog
always_comb begin

    next_state = state;

    case (state)

        IDLE:
            if (start)
                next_state = RUN;

        RUN:
            if (done)
                next_state = IDLE;

        default:
            next_state = IDLE;

    endcase

end
```

This simple example demonstrates the fundamental FSM structure:

```text
State Register
      +
Next-State Logic
      +
Output Logic
```

---

# 118. Common Mistakes

## Mistake 1 — Thinking sequential logic always means a clock

Most modern sequential systems are synchronous, but asynchronous sequential circuits also exist.

---

## Mistake 2 — Confusing latch and flip-flop

Latch:

```text
Level sensitive
```

Flip-flop:

```text
Edge sensitive
```

---

## Mistake 3 — Confusing register and flip-flop

A flip-flop stores:

```text
1 bit
```

A register is generally a collection of flip-flops storing:

```text
Multiple bits
```

---

## Mistake 4 — Forgetting that state is stored

A counter does not simply calculate:

```text
count + 1
```

It must store the current count.

---

## Mistake 5 — Ignoring reset

Many practical systems require a known initial state.

---

## Mistake 6 — Ignoring setup and hold time

Correct Boolean logic does not guarantee correct timing.

---

## Mistake 7 — Using asynchronous signals directly

Asynchronous signals can cause metastability.

Use an appropriate synchronization technique.

---

## Mistake 8 — Using two-flop synchronization for multi-bit buses

A two-flop synchronizer is not a general solution for transferring a multi-bit word.

Use suitable CDC architecture such as:

* Handshake
* Asynchronous FIFO
* Protocol-based transfer

---

## Mistake 9 — Creating unintended latches

Incomplete combinational logic can infer storage.

---

## Mistake 10 — Using blocking assignments for sequential logic

Prefer:

```verilog
<=
```

for clocked sequential state.

---

# 119. Interview Questions

## Fundamentals

1. What is sequential logic?
2. Why do we need sequential logic?
3. What is the difference between combinational and sequential logic?
4. What is state?
5. What is memory in digital logic?
6. Why is feedback used in sequential circuits?
7. What is the difference between synchronous and asynchronous sequential logic?
8. Is a clock always required for sequential logic?

## Latches

9. What is a latch?
10. What is an SR latch?
11. Why does an SR latch have an invalid state?
12. What is a D latch?
13. What does transparent mean in a latch?
14. What is the difference between a latch and a flip-flop?

## Flip-Flops

15. What is a flip-flop?
16. What is edge triggering?
17. What is a positive-edge triggered flip-flop?
18. What is a negative-edge triggered flip-flop?
19. Explain SR flip-flop.
20. Explain JK flip-flop.
21. Explain D flip-flop.
22. Explain T flip-flop.
23. Why is D flip-flop widely used in RTL?
24. What is a master-slave flip-flop?

## Reset

25. What is reset?
26. What is synchronous reset?
27. What is asynchronous reset?
28. What are the advantages and disadvantages of asynchronous reset?
29. What is preset?
30. What is clear?
31. Why is reset important?

## Registers

32. What is a register?
33. How many flip-flops are required for an 8-bit register?
34. What is register enable?
35. What is a loadable register?
36. What is a parallel register?

## Shift Registers

37. What is a shift register?
38. What is SISO?
39. What is SIPO?
40. What is PISO?
41. What is PIPO?
42. What is a universal shift register?
43. What are shift-register applications?

## Counters

44. What is a counter?
45. What is a ripple counter?
46. What is an asynchronous counter?
47. What is a synchronous counter?
48. What is the difference between synchronous and asynchronous counters?
49. What is an up counter?
50. What is a down counter?
51. What is an up/down counter?
52. What is a MOD-N counter?
53. How many flip-flops are required for a MOD-10 counter?
54. What is a decade counter?
55. What is a ring counter?
56. What is a Johnson counter?
57. How does a flip-flop divide frequency?

## Timing

58. What is setup time?
59. What is hold time?
60. What is clock-to-Q delay?
61. What is propagation delay?
62. What is clock period?
63. What determines maximum clock frequency?
64. What is clock skew?
65. What is clock jitter?
66. What is a timing violation?
67. What happens when setup or hold time is violated?

## Metastability and CDC

68. What is metastability?
69. Why does metastability occur?
70. Can metastability be completely eliminated?
71. What is a synchronizer?
72. What is a two-flip-flop synchronizer?
73. What is CDC?
74. Why can't a two-flop synchronizer safely transfer an arbitrary multi-bit bus?
75. What is a handshake synchronizer?
76. What is an asynchronous FIFO?
77. Why is Gray code useful in asynchronous FIFOs?

## FSM

78. What is an FSM?
79. What is a state?
80. What is a state diagram?
81. What is a state table?
82. What is a Moore machine?
83. What is a Mealy machine?
84. What is the difference between Moore and Mealy FSMs?
85. What is state encoding?
86. What is binary encoding?
87. What is one-hot encoding?
88. What is Gray encoding?

## RTL

89. What is `always_ff`?
90. Why are nonblocking assignments used in sequential logic?
91. What is the difference between `=` and `<=`?
92. How do you write a D flip-flop in Verilog?
93. How do you write a counter?
94. How do you write a register with enable?
95. How do you write an FSM?
96. How do you avoid unintended latches?
97. How do you synchronize an asynchronous input?

## Synthesis

98. What does a sequential RTL construct synthesize into?
99. What is a DFF cell?
100. How does Yosys identify flip-flops?
101. What is a gate-level sequential netlist?
102. How does synthesis optimize sequential logic?

---

# 120. Practice Problems

## Basic Concepts

1. Define sequential logic.

2. Explain why sequential logic is required.

3. Give five real-world examples that require memory.

4. Explain the difference between:

```text
Current Input
```

and:

```text
Current State
```

5. Explain the difference between combinational and sequential logic.

---

## Latches

6. Draw an SR latch using NOR gates.

7. Create the truth table of an SR latch.

8. Explain the invalid state of an SR latch.

9. Design a gated SR latch.

10. Design a D latch.

11. Explain why the D latch avoids the SR invalid condition.

12. Explain the term transparent latch.

---

## Flip-Flops

13. Draw the block diagram of a D flip-flop.

14. Create the characteristic table of a D flip-flop.

15. Create the characteristic table of a JK flip-flop.

16. Create the characteristic table of a T flip-flop.

17. Write the characteristic equations for:

```text
D
JK
T
```

18. Create excitation tables for D and T flip-flops.

19. Explain positive-edge triggering.

20. Explain negative-edge triggering.

---

## Registers

21. Design a 4-bit register.

22. Design an 8-bit register with enable.

23. Design an 8-bit register with reset and enable.

24. Explain how many flip-flops are required for a 32-bit register.

---

## Shift Registers

25. Design a 4-bit SISO shift register.

26. Design a 4-bit SIPO shift register.

27. Design a 4-bit PISO shift register.

28. Design a 4-bit PIPO register.

29. Design a universal shift register.

---

## Counters

30. Design a 3-bit up counter.

31. Design a 3-bit down counter.

32. Design a 4-bit up/down counter.

33. Design a MOD-8 counter.

34. Design a MOD-10 counter.

35. Explain why a MOD-10 counter needs four flip-flops.

36. Design a decade counter.

37. Design a ring counter.

38. Design a Johnson counter.

39. Explain how a T flip-flop divides frequency.

---

## Timing

40. Define setup time.

41. Define hold time.

42. Define clock-to-Q delay.

43. Given:

```text
tCQ = 2 ns
tcomb = 5 ns
tsetup = 1 ns
```

calculate the minimum ideal clock period ignoring skew and uncertainty.

44. Calculate the corresponding maximum frequency.

45. Explain clock skew.

46. Explain clock jitter.

47. Explain setup violation.

48. Explain hold violation.

---

## Metastability

49. Explain metastability.

50. Explain why asynchronous inputs are dangerous.

51. Design a two-flip-flop synchronizer.

52. Explain why the second flip-flop reduces metastability risk.

53. Explain why a two-flop synchronizer is not sufficient for arbitrary multi-bit data.

54. Explain handshake synchronization.

55. Explain asynchronous FIFO.

---

## FSM

56. Design a two-state FSM.

57. Draw its state diagram.

58. Create its state table.

59. Select a state encoding.

60. Derive next-state equations.

61. Write Verilog RTL.

62. Simulate the FSM.

63. Inspect its waveform in GTKWave.

---

## Verilog

64. Write a D flip-flop.

65. Write a D flip-flop with synchronous reset.

66. Write a D flip-flop with asynchronous reset.

67. Write an 8-bit register.

68. Write a register with enable.

69. Write a 4-bit counter.

70. Write a MOD-10 counter.

71. Write a shift register.

72. Write an up/down counter.

73. Write a ring counter.

74. Write a Johnson counter.

75. Write a simple Moore FSM.

76. Write a simple Mealy FSM.

---

## Simulation

77. Create a clock in a testbench.

78. Apply reset.

79. Apply input data.

80. Observe Q after the clock edge.

81. Verify setup/hold behavior conceptually.

82. Generate a VCD file.

83. Open the waveform using GTKWave.

84. Verify the state transitions.

---

## Synthesis

85. Synthesize a D flip-flop using Yosys.

86. Inspect the synthesized design.

87. Generate a gate-level netlist.

88. Identify the flip-flop cell.

89. Synthesize a counter.

90. Compare the RTL and synthesized structure.

---

# 121. Summary

Sequential logic introduces **memory and state** into digital systems.

The fundamental difference is:

```text
Combinational Logic:

Output = F(Current Inputs)
```

while:

```text
Sequential Logic:

Next State = F(Current Inputs, Current State)
```

This allows digital systems to remember and operate over time.

---

## Why Sequential Logic is Needed

Without sequential logic, a digital system cannot naturally:

```text
Store Data
Count Events
Remember State
Execute Sequences
Build Registers
Build Counters
Build FSMs
Build Processor State
Build Pipelines
```

Therefore:

```text
Sequential Logic
      ↓
Memory
      ↓
State
      ↓
Time-dependent Behavior
      ↓
Complex Digital Systems
```

---

# Fundamental Storage Elements

### Latch

```text
Level Sensitive
```

### Flip-Flop

```text
Edge Sensitive
```

### Register

```text
Multiple Flip-Flops
```

---

# Fundamental Flip-Flops

```text
SR
JK
D
T
```

The most important for modern RTL design is:

```text
D Flip-Flop
```

because:

```text
Q(next) = D
```

---

# Registers

Registers store multi-bit values.

```text
1 Flip-Flop  → 1 bit
8 Flip-Flops → 8-bit Register
32 Flip-Flops → 32-bit Register
64 Flip-Flops → 64-bit Register
```

---

# Shift Registers

```text
SISO
SIPO
PISO
PIPO
Universal Shift Register
```

They are useful for:

```text
Serialization
Deserialization
Data Delay
Communication
I/O Expansion
```

---

# Counters

Counters use sequential logic to move through a sequence of states.

Important types:

```text
Ripple Counter
Synchronous Counter
Up Counter
Down Counter
Up/Down Counter
MOD-N Counter
Decade Counter
Ring Counter
Johnson Counter
```

---

# Timing

A sequential circuit must satisfy timing requirements.

Important parameters:

```text
Setup Time
Hold Time
Clock-to-Q Delay
Propagation Delay
Clock Period
Clock Frequency
Clock Skew
Clock Jitter
```

A simplified synchronous timing relationship is:

```text
Tclk ≥ tCQ + tcomb + tsetup + timing margins
```

Therefore:

```text
Longer Combinational Delay
          ↓
Longer Clock Period
          ↓
Lower Maximum Frequency
```

---

# Metastability

Asynchronous signals can violate flip-flop timing requirements.

This can cause:

```text
Metastability
```

A common solution for single-bit level synchronization is:

```text
Async Signal
     ↓
   FF1
     ↓
   FF2
     ↓
Synchronized Signal
```

For more complex CDC requirements, use appropriate techniques such as:

```text
Handshake
Asynchronous FIFO
Toggle Synchronizer
Pulse Synchronization
```

---

# FSM

Finite State Machines are one of the most important applications of sequential logic.

An FSM contains:

```text
State Register
      +
Next-State Logic
      +
Output Logic
```

Two major types are:

```text
Moore
Mealy
```

---

# RTL Design

Typical SystemVerilog sequential RTL:

```verilog
always_ff @(posedge clk) begin

    if (reset)
        Q <= 0;

    else
        Q <= D;

end
```

Important rule:

```text
Sequential Logic
      ↓
always_ff
      ↓
Nonblocking Assignment <=
```

Combinational logic:

```text
always_comb
```

with:

```text
Blocking Assignment =
```

---

# Complete Digital Design Relationship

At this stage, the complete learning path becomes:

```text
Number Systems
      ↓
Boolean Algebra
      ↓
Logic Gates
      ↓
Combinational Logic
      ↓
Sequential Logic
      ↓
Finite State Machines
      ↓
Datapath + Control
      ↓
Processor Architecture
      ↓
RTL Design
      ↓
Synthesis
      ↓
Gate-Level Netlist
      ↓
Physical Hardware
```

The most important conceptual transition is:

```text
Combinational Logic
        ↓
"Calculate something"
        ↓
Sequential Logic
        ↓
"Remember something"
```

And complex digital systems combine both:

```text
                ┌──────────────────┐
Inputs ────────→│ Combinational    │
                │ Next-State Logic │
                └────────┬─────────┘
                         ↓
                    ┌─────────┐
Clock ─────────────→│ Memory  │
                    │ / DFFs  │
                    └────┬────┘
                         ↓
                    Current State
                         │
                         └────────────→ Output Logic
```

This structure is the foundation of:

```text
Registers
Counters
FSMs
Control Units
Datapaths
Pipelines
CPUs
Microcontrollers
FPGAs
ASICs
```

---

# 122. References

* Digital Design — M. Morris Mano
* Digital Fundamentals — Thomas L. Floyd
* Digital Design and Computer Architecture — David Harris and Sarah Harris
* Computer Organization and Design — Patterson & Hennessy
* CMOS VLSI Design — Weste & Harris
* Verilog HDL References
* SystemVerilog IEEE Standard
* Yosys Open SYnthesis Suite Documentation
