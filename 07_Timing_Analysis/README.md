# Timing Analysis

## First pass

The [counter’s feedback circuit](../05_Sequential_Logic/README.md#64-counter-design) has a real delay. After one clock edge, the register output changes, then the incrementer and MUX respond. The updated input must reach the register before the next capture edge.

Start with [setup](#14-setup-time), [hold](#15-hold-time), and the [launch-to-capture path](#21-launch-and-capture-flip-flops). Assume a 10 ns period, 1 ns clock-to-Q delay, 6 ns of combinational delay and a 1 ns setup requirement, with no skew or uncertainty. The data arrives 7 ns after launch and is required at 9 ns, giving 2 ns setup slack.

![Worked launch at 0 ns, clock-to-Q at 1 ns, data arrival at 7 ns, setup deadline at 9 ns and capture at 10 ns, compared with a 7 ns failing period](../images/lesson-timing-budget.svg)

The **setup deadline** is the capture time minus setup time. **Slack** is deadline minus arrival. Positive slack is time left over. Zero slack meets the requirement exactly in this model. Negative slack means the path is late.

<div data-digital-lab="timing"></div>

A **hold** check asks whether the *new* value arrives too soon after the same edge. It uses the earliest delay, while setup uses the latest delay for the intended capture edge. Use the [hold waveform](#15-hold-time) to point out the interval after capture.

<details>
<summary>Predict setup slack if the same circuit uses a 7 ns period</summary>

The data still arrives at 7 ns. It is now required at 6 ns, so slack is −1 ns and setup fails in this simplified case.

</details>

Go deeper with [slack](#25-timing-slack), clock skew, constraints and clock-domain crossings. A functional simulation checks behavior for the applied inputs. Static timing analysis checks the delays against the design’s timing constraints.

**Next:** [verify the counter’s behavior in simulation](../08_Mini_Projects/README.md#first-pass).

## Overview

Timing analysis is the study of **when signals change, how long they take to propagate, and whether a synchronous digital circuit can operate correctly at a given clock frequency**.

A digital circuit is not ideal. Gates and flip-flops require finite amounts of time to respond.

For example:

```text
Input changes
     ↓
Propagation delay
     ↓
Logic output changes
     ↓
Flip-flop captures data
```

Timing analysis answers questions such as:

- How fast can this circuit operate?
- Will the next flip-flop receive stable data before the clock edge?
- Will the data remain stable long enough after the clock edge?
- What is the maximum clock frequency?
- Is there a setup-time violation?
- Is there a hold-time violation?
- What is the critical path?
- How much timing margin or slack is available?

Timing analysis is fundamental to:

```text
Digital Logic
RTL Design
FPGA Design
ASIC Design
VLSI
Processor Design
Memory Systems
High-Speed Interfaces
```

---

# Learning Objectives

After completing this chapter, you should be able to:

- Understand propagation delay.
- Understand contamination delay.
- Understand flip-flop timing parameters.
- Understand setup time and hold time.
- Understand clock-to-Q delay.
- Understand recovery and removal time.
- Understand clock skew and jitter.
- Understand synchronous timing.
- Derive the basic setup-time equation.
- Derive the hold-time equation.
- Calculate maximum clock frequency.
- Understand critical paths.
- Understand timing slack.
- Understand positive and negative slack.
- Understand timing violations.
- Understand metastability.
- Understand race conditions.
- Understand combinational and sequential timing.
- Understand Static Timing Analysis (STA).
- Understand FPGA timing reports.
- Understand ASIC timing analysis.
- Understand timing constraints.
- Understand multicycle and false paths.
- Understand pipelining for timing improvement.
- Understand timing optimization.
- Solve GATE-style timing questions.
- Analyze timing diagrams.
- Debug timing failures.

---

# Table of Contents

1. Introduction
2. Why Timing Analysis Is Required
3. Ideal vs Real Digital Circuits
4. Propagation Delay
5. Contamination Delay
6. Propagation vs Contamination Delay
7. Rise Time
8. Fall Time
9. Gate Delay
10. Combinational Circuit Delay
11. Sequential Circuit Timing
12. Flip-Flop Timing Parameters
13. Clock-to-Q Delay
14. Setup Time
15. Hold Time
16. Recovery Time
17. Removal Time
18. Aperture Concept
19. Timing Diagram
20. Synchronous Timing
21. Launch and Capture Flip-Flops
22. Setup-Time Analysis
23. Hold-Time Analysis
24. Maximum Clock Frequency
25. Timing Slack
26. Setup Slack
27. Hold Slack
28. Positive and Negative Slack
29. Critical Path
30. Shortest Path
31. Clock Skew
32. Positive Clock Skew
33. Negative Clock Skew
34. Clock Jitter
35. Clock Uncertainty
36. Clock Latency
37. Clock Tree
38. Data Path
39. Timing Path
40. Data Arrival Time
41. Data Required Time
42. Setup Timing Example
43. Hold Timing Example
44. Timing Violation
45. Setup Violation
46. Hold Violation
47. Fixing Setup Violations
48. Fixing Hold Violations
49. Metastability
50. Synchronizers
51. Asynchronous Inputs
52. Button Debouncing
53. Clock Domain Crossing
54. CDC Synchronization
55. Pulse Synchronization
56. FIFO and CDC
57. Race Conditions
58. Hazards and Glitches
59. Combinational Timing
60. Sequential Timing
61. FSM Timing
62. Counter Timing
63. Register-to-Register Timing
64. Input-to-Register Timing
65. Register-to-Output Timing
66. Input-to-Output Timing
67. Static Timing Analysis
68. Dynamic Timing Analysis
69. Timing Constraints
70. Clock Constraints
71. Input Delay Constraints
72. Output Delay Constraints
73. False Paths
74. Multicycle Paths
75. Max Delay
76. Min Delay
77. Timing Corners
78. PVT
79. Process Variation
80. Voltage Variation
81. Temperature Variation
82. Best and Worst Cases
83. FPGA Timing
84. ASIC Timing
85. Timing Reports
86. Critical Path Report
87. Slack Report
88. Timing Optimization
89. Logic Optimization
90. Pipelining
91. Retiming
92. Buffering
93. Fanout
94. Load Capacitance
95. Clock Gating and Timing
96. Clock Enable vs Gated Clock
97. Reset Timing
98. Recovery and Removal Violations
99. Timing Closure
100. Common Timing Mistakes
101. Timing Debugging
102. GATE-Oriented Concepts
103. GATE Numerical Problems
104. Interview Questions
105. Practice Problems
106. Quick Revision
107. Formula Sheet
108. Complete Timing Analysis Flow
109. Summary
110. References
---

# 1. Introduction

A digital designer often starts with:

```text
Logic Function
```

But a real hardware system also needs:

```text
Correct Logic
+
Correct Timing
```

A circuit may have a logically correct Boolean function but still fail because signals do not arrive at the required time.

Example:

```text
FF1 → Logic → FF2
```

If the logic is too slow:

```text
FF1 launches data
        ↓
     logic
        ↓
Data arrives too late
        ↓
FF2 misses the correct value
```

Therefore:

```text
Functional Correctness
+
Timing Correctness
=
Reliable Digital Circuit
```

---

# 2. Why Timing Analysis Is Required

Consider two flip-flops connected through combinational logic:

```text
       Combinational Logic
FF1 --------------------------> FF2
 |                              |
 |                              |
 +---- CLK ---------------------+
```

At one clock edge, FF1 launches data.

The data travels through the logic.

Before the next clock edge, FF2 must receive stable data.

If not:

```text
Setup violation
```

If the new data arrives too soon after the capture edge:

```text
Hold violation
```

Timing analysis ensures both conditions are satisfied.

---

# 3. Ideal vs Real Digital Circuits

In ideal Boolean logic:

```text
Input changes
     ↓
Output changes instantly
```

In real hardware:

```text
Input changes
     ↓
Gate delay
     ↓
Output changes
```

Every physical component has finite delay.

Sources include:

- Transistor switching
- Interconnect resistance
- Interconnect capacitance
- Load capacitance
- Gate architecture
- Process variation
- Voltage
- Temperature

---

# 4. Propagation Delay

Propagation delay is the time required for a change at a circuit input to produce the corresponding change at the output.

Usually written:

```text
tpd
```

Conceptually:

```text
Input  ______/‾‾‾‾‾
              |
              |<---- tpd ---->
              |
Output _________/‾‾‾‾‾
```

A common approximation is:

```text
tpd = time(output changes) - time(input changes)
```

---

# 5. Contamination Delay

Contamination delay is the **minimum time after an input changes before the output can begin to change**.

Usually written:

```text
tcd
```

Propagation delay is concerned with when the output becomes valid.

Contamination delay is concerned with when the old output can no longer be guaranteed.

---

# 6. Propagation vs Contamination Delay

| Parameter | Meaning |
|---|---|
| Propagation delay | Maximum time for output to respond |
| Contamination delay | Minimum time before output may start changing |

For a reliable combinational path:

```text
tcd ≤ actual response delay ≤ tpd
```

Both are important.

---

# 7. Rise Time

Rise time is the time required for a signal to transition from low to high over a specified voltage range.

Conceptually:

```text
LOW ______
          \
           \
            ‾‾‾‾ HIGH
```

Real transitions are not instantaneous.

---

# 8. Fall Time

Fall time is the time required for a signal to transition from high to low over a specified voltage range.

```text
HIGH ‾‾‾‾
          \
           \
            ______ LOW
```

Rise and fall times affect high-speed timing and signal integrity.

---

# 9. Gate Delay

A logic gate has a propagation delay.

Example:

```text
A ----\
       AND ---- Y
B ----/
```

If:

```text
A changes at t = 10 ns
```

and:

```text
AND delay = 2 ns
```

then approximately:

```text
Y changes at t = 12 ns
```

---

# 10. Combinational Circuit Delay

For a chain of logic:

```text
A → Gate1 → Gate2 → Gate3 → Y
```

If delays are:

```text
Gate1 = 2 ns
Gate2 = 3 ns
Gate3 = 1 ns
```

then a simple worst-case estimate is:

```text
Total delay = 2 + 3 + 1
            = 6 ns
```

In real STA, library timing arcs, slew, load, routing, and other effects are considered.

---

# 11. Sequential Circuit Timing

Sequential circuits contain storage elements.

Typical path:

```text
FF1
 |
 | Clock
 v
Data
 |
 v
Combinational Logic
 |
 v
FF2
```

The timing problem is:

```text
Can data travel from FF1 to FF2
within one clock period?
```

---

# 12. Flip-Flop Timing Parameters

Important parameters include:

```text
tCQ  = clock-to-Q delay
tSU  = setup time
tH   = hold time
tREC = recovery time
tREM = removal time
```

These parameters determine whether a flip-flop can reliably capture data.

---

# 13. Clock-to-Q Delay

Clock-to-Q delay is the time between the active clock edge and the corresponding change at Q.

```text
CLK
____/‾‾‾‾

       ↑
       |
       |<--- tCQ --->

Q
________/‾‾‾‾
```

There may be different values for:

```text
tCQ(max)
tCQ(min)
```

depending on the timing analysis.

---

# 14. Setup Time

![Timing diagram highlighting the setup window before the capture edge and the hold window after it](../images/setup-hold-window.svg)

D stays stable through both shaded windows. Q changes after the capture edge by the clock-to-Q delay.

Setup time is the minimum time before the active clock edge during which the data input must remain stable.

```text
             Setup Time
        <---------------->
DATA ____stable____________
                         |
                         | CLK
                         ↑
```

If data changes too close to the clock edge:

```text
Setup violation
```

may occur.

---

# 15. Hold Time

![Hold waveform with capture at zero, hold deadline at one nanosecond, and separate data transitions at 0.5 and 1.5 nanoseconds](../images/lesson-hold-budget.svg)

In this example the destination requires its input to stay stable until 1 ns after capture. A new transition at 0.5 ns violates hold. A transition at 1.5 ns is outside the required window and meets hold. Follow each data line from the same capture edge.

Hold time is the minimum time after the active clock edge during which data must remain stable.

```text
                Hold Time
CLK             ↑<-------->
                |
DATA ___________stable________
```

If data changes too soon after the clock edge:

```text
Hold violation
```

may occur.

---

# 16. Recovery Time

Recovery time is associated with asynchronous control signals such as asynchronous reset.

It is similar conceptually to setup time, but for the deassertion of an asynchronous control relative to the clock.

If recovery is violated, the flip-flop may behave unpredictably.

---

# 17. Removal Time

Removal time is associated with asynchronous control signal deassertion after the active clock edge.

It is conceptually similar to hold time.

Therefore:

```text
Setup ↔ Recovery
Hold  ↔ Removal
```

for the corresponding synchronous and asynchronous-control timing concepts.

---

# 18. Aperture Concept

A flip-flop has a time window around the active clock edge during which data must satisfy stability requirements.

Conceptually:

```text
       Setup       Hold
<--------------|------------>
               ↑
           Clock edge
```

If data changes inside the prohibited region, correct capture is not guaranteed.

---

# 19. Timing Diagram

Timing diagrams show signal values versus time.

Example:

```text
CLK   ___/‾‾‾\___/‾‾‾\___
          ↑       ↑
        edge    edge

DATA  ____/‾‾‾‾‾‾‾‾____

Q     ________/‾‾‾‾‾‾____
              ↑
             tCQ
```

Timing diagrams are extremely important for understanding sequential circuits.

---

# 20. Synchronous Timing

A synchronous system uses a common timing reference.

Typical structure:

```text
Clock
  |
  +------------------+
  |                  |
 FF1                FF2
  |                  ^
  +--> Logic --------+
```

The clock defines when data is launched and captured.

---

# 21. Launch and Capture Flip-Flops

![The launch flip-flop drives combinational logic, whose result feeds the capture flip-flop](../images/timing-path.svg)

Setup checks the latest arrival for the intended capture edge. Hold checks the earliest arrival of newly launched data against the capture register’s hold window.

Consider:

```text
FF1 → Combinational Logic → FF2
```

FF1 is called the:

```text
Launch Flip-Flop
```

FF2 is called the:

```text
Capture Flip-Flop
```

At a clock edge:

```text
FF1 launches data
```

The data travels through the path.

At the next relevant clock edge:

```text
FF2 captures data
```

---

# 22. Setup-Time Analysis

For a basic register-to-register path:

```text
FF1 → Combinational Logic → FF2
```

The simplified setup condition is:

```text
Tclk ≥ tCQ(max) + tCOMB(max) + tSETUP
```

Define `tSKEW = capture clock arrival − launch clock arrival` for corresponding clock edges. For a next-edge setup check, the capture edge occurs at `Tclk + tSKEW` relative to launch. Setting aside clock uncertainty, this gives:

```text
Tclk ≥ tCQ(max) + tCOMB(max) + tSETUP − tSKEW
```

Positive skew gives the data more time. If the analysis uses setup uncertainty, subtract that margin from the available time.

---

# 23. Hold-Time Analysis

For a basic register-to-register path, the data must not arrive too early.

A common simplified condition is:

```text
tCQ(min) + tCOMB(min) ≥ tH
```

With the same skew convention, the same-cycle capture edge is at `tSKEW` relative to launch. The hold window ends at `tSKEW + tH`.

```text
tCQ(min) + tCD(min) ≥ tH + tSKEW
```

Positive skew pushes the hold deadline later, so it can make hold harder to meet.

Hold analysis uses **minimum delays**, while setup analysis uses **maximum delays**.

Memory trick:

```text
SETUP → MAX delay
HOLD  → MIN delay
```

---

# 24. Maximum Clock Frequency

If:

```text
Tclk ≥ tCQ + tCOMB + tSETUP
```

then:

```text
Fmax = 1 / Tclk(min)
```

Example:

```text
tCQ = 1 ns
tCOMB = 6 ns
tSETUP = 1 ns
```

Then:

```text
Tclk(min) = 1 + 6 + 1
          = 8 ns
```

Therefore:

```text
Fmax = 1 / 8 ns
     = 125 MHz
```

---

# 25. Timing Slack

Slack tells us how much timing margin exists.

```text
Slack = Required Time - Arrival Time
```

If:

```text
Slack > 0
```

the path meets the requirement.

If:

```text
Slack = 0
```

the path exactly meets the requirement.

If:

```text
Slack < 0
```

the path violates the requirement.

---

# 26. Setup Slack

For setup timing:

```text
Setup Slack
=
Required Arrival Time
-
Actual Arrival Time
```

Positive:

```text
Pass
```

Negative:

```text
Fail
```

Example:

```text
Required = 10 ns
Arrival  = 8 ns

Slack = 10 - 8
      = +2 ns
```

---

# 27. Hold Slack

Hold slack compares the earliest allowed arrival against the actual earliest arrival.

A simplified expression is:

```text
Hold Slack
=
Actual Earliest Arrival
-
Required Earliest Arrival
```

Positive slack means the minimum-delay path is sufficiently long.

Negative slack means data is arriving too early.

---

# 28. Positive and Negative Slack

```text
+2 ns → Timing passes
 0 ns → Exactly meets timing
-2 ns → Timing violation
```

In timing closure, designers generally aim for:

```text
Worst Slack ≥ 0
```

subject to all relevant timing constraints.

---

# 29. Critical Path

The critical path is the path with the most difficult timing requirement, often the path with the worst slack.

For setup timing, it is typically the longest delay path.

Example:

```text
FF1
 ↓
AND
 ↓
OR
 ↓
MUX
 ↓
FF2
```

If this path is slower than all others, it may determine:

```text
Maximum clock frequency
```

---

# 30. Shortest Path

The shortest path is important for hold timing.

Example:

```text
FF1 → small logic → FF2
```

If the data path is too fast, the capture flip-flop may see the new data too soon after its clock edge.

Therefore:

```text
Long paths → Setup concern
Short paths → Hold concern
```

---

# 31. Clock Skew

Clock skew is the difference in clock arrival times at two sequential elements.

Example:

```text
Clock source
     |
     +------> FF1
     |
     +----------> FF2
```

If clock arrives at FF1 and FF2 at different times:

```text
Clock skew ≠ 0
```

Skew can affect both setup and hold timing.

---

# 32. Positive Clock Skew

Suppose the capture clock arrives later than the launch clock.

```text
Launch clock → earlier
Capture clock → later
```

This can provide more time for setup.

However, it can make hold timing worse.

So:

```text
Positive skew:
Setup → potentially helps
Hold  → potentially hurts
```

This is a simplified interpretation.

---

# 33. Negative Clock Skew

Suppose the capture clock arrives earlier than the launch clock.

```text
Launch clock → later
Capture clock → earlier
```

This can reduce setup margin but may help hold timing.

Therefore:

```text
Negative skew:
Setup → potentially hurts
Hold  → potentially helps
```

---

# 34. Clock Jitter

Clock jitter is variation in the timing of clock edges relative to their ideal positions.

Conceptually:

```text
Ideal:

|----|----|----|----|

Actual:

|---|-----|---|-----|
```

Jitter reduces available timing margin.

---

# 35. Clock Uncertainty

Clock uncertainty accounts for timing uncertainty from effects such as:

- Jitter
- Clock skew uncertainty
- Modeling uncertainty
- Other clock variation

A simplified setup relationship can include uncertainty:

```text
Tclk ≥ tCQ + tCOMB + tSETUP + uncertainty
```

---

# 36. Clock Latency

Clock latency is the delay from the clock source to the clock pin of a sequential element.

There are often:

```text
Source latency
Network latency
```

Clock tree synthesis attempts to distribute the clock with controlled skew and latency.

---

# 37. Clock Tree

In ASICs, the clock is distributed through a clock network.

Conceptually:

```text
                 Clock Source
                      |
              +-------+-------+
              |       |       |
             BUF     BUF     BUF
              |       |       |
             FF      FF      FF
```

The goal is to control:

- Skew
- Insertion delay
- Slew
- Power
- Reliability

---

# 38. Data Path

A data path is the route taken by data between source and destination elements.

Example:

```text
FF
 ↓
MUX
 ↓
AND
 ↓
OR
 ↓
FF
```

The data path delay is affected by:

- Logic delay
- Routing delay
- Fanout
- Load
- Signal slew

---

# 39. Timing Path

A timing path is a path analyzed for timing requirements.

Common paths:

```text
Register → Register
Input → Register
Register → Output
Input → Output
```

The most important synchronous path is often:

```text
Register → Register
```

---

# 40. Data Arrival Time

Arrival time is the time at which data reaches the destination.

For a simple register-to-register path:

```text
Arrival
=
Launch edge
+
tCQ
+
Combinational delay
+
Routing delay
```

---

# 41. Data Required Time

Required time is the latest or earliest time by which data must arrive depending on the timing check.

For setup:

```text
Data must arrive before required time.
```

For hold:

```text
Data must not arrive before the minimum required time.
```

---

# 42. Setup Timing Example

![Two data traces around a capture edge. The passing trace settles before the setup window; the failing trace changes inside it](../images/setup-violation.svg)

Both data signals are high at the capture edge. Only the passing trace has stayed stable for the full setup window. The failing trace violates the requirement, so the captured value is not guaranteed by the timing specification.

Given:

```text
tCQ(max) = 2 ns
tCOMB(max) = 5 ns
tSETUP = 1 ns
```

Find minimum clock period.

```text
Tclk ≥ 2 + 5 + 1
     ≥ 8 ns
```

Therefore:

```text
Fmax = 1 / 8 ns
     = 125 MHz
```

---

# 43. Hold Timing Example

Given:

```text
tCQ(min) = 0.5 ns
tCOMB(min) = 0.8 ns
tH = 1 ns
```

Check:

```text
tCQ(min) + tCOMB(min)
= 0.5 + 0.8
= 1.3 ns
```

Since:

```text
1.3 ns ≥ 1 ns
```

the simplified hold condition passes.

---

# 44. Timing Violation

A timing violation occurs when a timing requirement is not satisfied.

Major categories:

```text
Setup violation
Hold violation
Recovery violation
Removal violation
```

---

# 45. Setup Violation

A setup violation occurs when data does not arrive early enough before the capture edge.

Example:

```text
Required = 10 ns
Arrival  = 10.5 ns

Slack = -0.5 ns
```

Therefore:

```text
Setup violation
```

---

# 46. Hold Violation

A hold violation occurs when data changes too soon after the capture edge.

Example:

```text
Required minimum = 1.0 ns
Actual minimum   = 0.6 ns

Slack = -0.4 ns
```

Therefore:

```text
Hold violation
```

---

# 47. Fixing Setup Violations

Typical techniques:

### Reduce combinational delay

```text
Remove unnecessary logic
```

### Optimize logic

```text
Simplify Boolean logic
```

### Reduce fanout

```text
Use buffering / restructuring
```

### Improve placement

Move related cells closer.

### Increase clock period

If architecture allows:

```text
Lower frequency
```

### Pipeline

Split a long path:

```text
Before:

FF → Logic1 → Logic2 → Logic3 → FF

After:

FF → Logic1 → FF → Logic2 → Logic3 → FF
```

---

# 48. Fixing Hold Violations

Hold violations generally require making the minimum data path slower or changing clock timing.

Possible techniques:

- Add delay/buffer cells.
- Adjust placement and routing.
- Change clock skew where appropriate.
- Use dedicated hold-fix cells.
- Modify the physical implementation.

Important:

> Adding delay can fix hold timing but can hurt setup timing.

---

# 49. Metastability

Metastability occurs when a flip-flop samples a signal that violates its timing requirements.

The output may temporarily enter an uncertain analog state.

Conceptually:

```text
Input
  |
  v
+---------+
| Flip-Flop|
+---------+
     |
     v
Uncertain / metastable
```

Eventually the flip-flop resolves to a logic level, but the resolution time is unpredictable.

---

# 50. Synchronizers

An asynchronous input should generally not be connected directly to control logic in a synchronous clock domain.

A common technique is a two-flip-flop synchronizer:

```text
Async Input
    |
    v
+-------+     +-------+
| FF1   | --> | FF2   | --> Synchronized signal
+-------+     +-------+
    ^             ^
    |             |
   CLK           CLK
```

FF1 may become metastable.

FF2 provides additional time for the metastability to resolve before the signal is used.

---

# 51. Asynchronous Inputs

Examples:

- Push buttons
- External sensors
- Interrupt signals
- Signals from another clock domain
- External communication signals

These signals may not be aligned to the local clock.

Therefore:

```text
Asynchronous input
       ↓
Synchronizer
       ↓
Synchronous logic
```

---

# 52. Button Debouncing

Mechanical switches can produce multiple rapid transitions when pressed.

Instead of:

```text
0 → 1
```

the hardware may produce:

```text
0 → 1 → 0 → 1 → 0 → 1
```

This is called:

```text
Bounce
```

A debouncer can use:

```text
Synchronizer
+
Counter
+
FSM
```

Example states:

```text
RELEASED
CHECKING
PRESSED
```

---

# 53. Clock Domain Crossing

Clock Domain Crossing (CDC) occurs when a signal moves between different clock domains.

```text
Clock A domain
      |
      | signal
      v
Clock B domain
```

Problems can include:

- Metastability
- Data corruption
- Missing pulses
- Inconsistent multi-bit values

CDC requires appropriate synchronization architecture.

---

# 54. CDC Synchronization

For a single-bit level:

```text
Source
  |
  v
FF1 → FF2 → Destination
```

For multi-bit data, simply placing two synchronizers on every bit may not be sufficient because the bits can be sampled inconsistently.

Possible solutions include:

- Handshake
- Asynchronous FIFO
- Gray-coded counters/pointers
- Source-synchronous transfer
- Protocol-based transfer

---

# 55. Pulse Synchronization

A narrow pulse in one clock domain may be missed by another clock domain.

Instead of directly crossing the pulse, use a suitable protocol such as:

```text
Toggle synchronizer
Handshake
Pulse stretcher + synchronizer
```

The correct method depends on the application.

---

# 56. FIFO and CDC

Asynchronous FIFOs are commonly used to transfer data between clock domains.

Conceptually:

```text
Clock A
   |
Write
   ↓
+---------+
| Async   |
| FIFO    |
+---------+
   ↓
Read
   |
Clock B
```

Gray-coded read/write pointers are commonly used to reduce ambiguity when pointer values cross clock domains.

---

# 57. Race Conditions

A race condition occurs when circuit behavior depends on relative timing between signals.

In RTL, poor coding can create simulation races.

In hardware, races can occur due to:

- Multiple clock domains
- Asynchronous feedback
- Unequal propagation delays
- Poorly controlled clocking

Synchronous design reduces many race-related problems.

---

# 58. Hazards and Glitches

A hazard is an unwanted temporary transition caused by unequal propagation delays.

Example:

```text
Expected:

0 -------- 1

Actual:

0 ---- 1 ---- 0 ---- 1
```

Glitches can be dangerous when signals are used as:

- Clocks
- Resets
- Enables
- Control pulses

Registered control signals are often safer.

---

# 59. Combinational Timing

For combinational logic:

```text
Input → Logic → Output
```

Important parameters:

```text
tPD
tCD
```

Maximum delay determines when output becomes valid.

Minimum delay determines how soon output may begin changing.

---

# 60. Sequential Timing

Sequential timing involves storage elements.

Typical path:

```text
FF → Combinational Logic → FF
```

Important parameters:

```text
tCQ
tPD
tSU
tH
Clock period
Clock skew
Clock uncertainty
```

---

# 61. FSM Timing

An FSM typically has:

```text
State FF
   ↓
Next-State Logic
   ↓
State FF
```

Therefore its critical path may be:

```text
Current State
      ↓
Decode
      ↓
Logic
      ↓
Next State
```

A complex FSM can have deep combinational logic and therefore limit clock frequency.

---

# 62. Counter Timing

A synchronous counter has:

```text
Flip-Flops
+
Increment Logic
```

A ripple-carry structure may have longer combinational delay.

High-speed counters can use more efficient architectures.

---

# 63. Register-to-Register Timing

This is the most common synchronous timing path.

```text
Launch FF
    |
    v
Combinational Logic
    |
    v
Capture FF
```

Setup:

```text
Maximum delay
```

Hold:

```text
Minimum delay
```

---

# 64. Input-to-Register Timing

An external input enters a design and is captured by a register.

```text
Input Port
    ↓
Logic
    ↓
Register
```

Timing constraints define when the external input is expected to become valid relative to the clock.

---

# 65. Register-to-Output Timing

A register drives an output port.

```text
Register
   ↓
Logic
   ↓
Output Port
```

The output must meet the external device's timing requirements.

---

# 66. Input-to-Output Timing

A purely combinational path can be:

```text
Input Port
    ↓
Logic
    ↓
Output Port
```

This is analyzed as an input-to-output timing path.

---

# 67. Static Timing Analysis

Static Timing Analysis (STA) analyzes timing paths mathematically without requiring exhaustive functional simulation.

STA checks:

- Setup
- Hold
- Recovery
- Removal
- Maximum delay
- Minimum delay
- Clock relationships
- Timing constraints

It can analyze huge numbers of paths efficiently.

---

# 68. Dynamic Timing Analysis

Dynamic timing analysis uses actual simulation vectors.

Examples:

```text
RTL simulation
Gate-level simulation
Timing simulation
```

Simulation checks behavior for applied input sequences.

STA and simulation serve different purposes.

---

# 69. Timing Constraints

Timing tools need to know the design requirements.

Typical constraints specify:

- Clock period
- Clock waveform
- Input delays
- Output delays
- Generated clocks
- False paths
- Multicycle paths

Without correct constraints, timing analysis may be meaningless.

---

# 70. Clock Constraints

A basic clock constraint specifies period.

Example concept:

```text
Clock period = 10 ns
```

Therefore:

```text
Frequency = 100 MHz
```

Relationship:

```text
F = 1 / T
```

---

# 71. Input Delay Constraints

Input delay describes when an external signal is expected to arrive relative to the clock.

Conceptually:

```text
External device
      ↓
Input Port
      ↓
Internal logic
```

The timing tool needs the external timing assumption.

---

# 72. Output Delay Constraints

Output delay describes the timing requirement for a signal leaving the design.

```text
Internal register
      ↓
Output port
      ↓
External device
```

The output must be valid within the required external timing window.

---

# 73. False Paths

A false path is a path that exists structurally but is not required to meet a particular timing relationship.

Examples can include:

- Mutually exclusive modes
- Test-only paths
- Asynchronous control paths
- Paths intentionally not functionally active

False paths must be specified carefully.

Incorrectly declaring a real path false can hide a genuine timing failure.

---

# 74. Multicycle Paths

Some paths are intentionally allowed more than one clock cycle.

Example:

```text
Launch
  ↓
Logic
  ↓
Capture after 2 cycles
```

If the architecture guarantees this behavior, a multicycle constraint can be used.

Do not use multicycle constraints simply to hide a failing single-cycle path.

---

# 75. Max Delay

Maximum-delay analysis asks:

> What is the latest time the signal can arrive?

It is strongly related to setup timing.

```text
MAX delay → Setup
```

---

# 76. Min Delay

Minimum-delay analysis asks:

> What is the earliest time the signal can arrive?

It is strongly related to hold timing.

```text
MIN delay → Hold
```

---

# 77. Timing Corners

Timing varies under different operating conditions.

Examples:

```text
Fast corner
Slow corner
```

Different corners can affect:

- Cell delay
- Interconnect delay
- Setup
- Hold
- Power

---

# 78. PVT

PVT stands for:

```text
Process
Voltage
Temperature
```

These conditions influence transistor and circuit behavior.

---

# 79. Process Variation

Manufacturing variation causes transistor parameters to differ from their nominal values.

Examples:

```text
Fast silicon
Slow silicon
Typical silicon
```

---

# 80. Voltage Variation

Lower or higher supply voltage can affect transistor speed.

Generally, lower voltage can reduce drive strength and increase delay.

Power integrity and voltage droop can therefore affect timing.

---

# 81. Temperature Variation

Temperature affects semiconductor behavior.

Timing libraries provide characterized values at specified conditions.

Timing signoff considers the required operating corners.

---

# 82. Best and Worst Cases

For setup:

```text
Slow data path
+
Slow cell behavior
```

is generally critical.

For hold:

```text
Fast data path
+
Fast cell behavior
```

is generally critical.

However, real signoff uses characterized corners and complete timing models rather than simplistic rules alone.

---

# 83. FPGA Timing

FPGA timing depends on:

- LUT delay
- Flip-flop delay
- Routing delay
- Clock network
- Fanout
- Placement
- Device speed grade

FPGA tools perform timing analysis after synthesis and implementation.

---

# 84. ASIC Timing

ASIC timing involves:

```text
RTL
 ↓
Synthesis
 ↓
Placement
 ↓
Clock Tree Synthesis
 ↓
Routing
 ↓
Parasitic Extraction
 ↓
Static Timing Analysis
```

Timing must be checked throughout implementation.

---

# 85. Timing Reports

A timing report commonly includes:

```text
Startpoint
Endpoint
Path type
Clock
Data arrival time
Data required time
Slack
Cell delays
Net delays
```

Example:

```text
Startpoint: FF1/Q
Endpoint:   FF2/D

Data Arrival Time: 8.2 ns
Data Required Time: 10.0 ns

Slack: +1.8 ns
```

---

# 86. Critical Path Report

A critical path report identifies the worst paths.

Example:

```text
FF_A/Q
  ↓
MUX
  ↓
AND
  ↓
OR
  ↓
FF_B/D
```

The designer can optimize this path.

---

# 87. Slack Report

Example:

```text
Path 1: +2.1 ns
Path 2: +0.8 ns
Path 3: -0.4 ns
```

Path 3 fails timing.

The worst slack is:

```text
WNS = -0.4 ns
```

WNS means:

```text
Worst Negative Slack
```

---

# 88. Timing Optimization

Common optimization methods:

### Logic optimization

Reduce logic depth.

### Boolean simplification

Remove unnecessary gates.

### Fanout optimization

Reduce excessive loads.

### Buffer insertion

Improve signal drive.

### Placement optimization

Reduce physical distance.

### Pipelining

Break long paths.

### Retiming

Move registers to balance combinational delays.

### Architecture changes

Redesign the datapath when necessary.

---

# 89. Logic Optimization

Suppose:

```text
A → AND → OR → MUX → FF
```

can be simplified to:

```text
A → MUX → FF
```

Reducing logic depth can improve timing.

But logic optimization must preserve functionality.

---

# 90. Pipelining

Pipelining divides a long combinational path into shorter stages.

Before:

```text
FF → Logic1 → Logic2 → Logic3 → FF
```

After:

```text
FF → Logic1 → FF → Logic2 → Logic3 → FF
```

Advantages:

- Higher clock frequency
- Shorter combinational paths

Disadvantages:

- More registers
- Increased latency
- More control complexity
- Possible changes to data alignment

---

# 91. Retiming

Retiming moves registers across combinational logic while preserving the intended sequential behavior.

Example:

```text
Before:

FF → LogicA → LogicB → FF
```

may become:

```text
FF → LogicA → FF → LogicB → FF
```

Retiming attempts to balance path delays.

---

# 92. Buffering

Buffers can improve drive strength and reduce the effect of heavy loads.

Example:

```text
Driver → Large Load
```

may become:

```text
Driver → Buffer → Load
```

However, buffers add delay and area, so they must be used intelligently.

---

# 93. Fanout

Fanout is the number of loads driven by a signal.

Example:

```text
       +--> FF1
       |
Signal +--> FF2
       |
       +--> FF3
       |
       +--> FF4
```

High fanout can increase:

- Delay
- Power
- Routing complexity

Buffer trees can distribute high-fanout signals.

---

# 94. Load Capacitance

A driver must charge and discharge the capacitance of its loads and interconnect.

Higher capacitance generally increases delay.

Simplified concept:

```text
More load
   ↓
More charging time
   ↓
Higher delay
```

---

# 95. Clock Gating and Timing

Clock gating is used to reduce dynamic power.

However, poorly designed clock gating can create:

- Glitches
- Clock skew problems
- Timing failures

Use proper library clock-gating cells or FPGA-specific clocking resources when required.

---

# 96. Clock Enable vs Gated Clock

Instead of:

```verilog
assign gated_clk = clk & enable;
```

a synchronous design often uses:

```verilog
always_ff @(posedge clk) begin

    if (enable)
        q <= d;

end
```

This is a clock-enable approach.

It avoids creating an ordinary combinationally generated clock.

For ASIC power optimization, dedicated clock-gating structures may still be used.

---

# 97. Reset Timing

Reset signals can be:

```text
Synchronous
Asynchronous
```

Asynchronous resets introduce recovery/removal timing requirements.

A common robust architecture is:

```text
Asynchronous assert
+
Synchronous deassert
```

when appropriate for the technology and reset strategy.

---

# 98. Recovery and Removal Violations

For asynchronous reset:

```text
RESET ----> Flip-Flop
CLK   ----> Flip-Flop
```

Reset deassertion must satisfy recovery and removal timing.

Violations can cause:

- Metastability
- Unpredictable state
- Different flip-flops leaving reset inconsistently

---

# 99. Timing Closure

Timing closure means meeting all required timing constraints.

A design is typically considered timing-clean when required timing checks pass at all required signoff conditions.

Typical goals:

```text
Setup slack ≥ 0
Hold slack ≥ 0
Recovery slack ≥ 0
Removal slack ≥ 0
```

subject to the project's exact signoff methodology.

---

# 100. Common Timing Mistakes

## Mistake 1

Using only propagation delay and ignoring setup time.

## Mistake 2

Using maximum delay for hold analysis.

Remember:

```text
Setup → Maximum
Hold  → Minimum
```

## Mistake 3

Ignoring clock skew.

## Mistake 4

Ignoring clock jitter/uncertainty.

## Mistake 5

Assuming simulation proves timing correctness.

Functional simulation alone does not replace STA.

## Mistake 6

Using a raw asynchronous input.

Use synchronization when appropriate.

## Mistake 7

Treating all multi-bit CDC signals as independent single-bit signals.

Use a proper CDC protocol.

## Mistake 8

Fixing setup by blindly adding delay.

Adding delay can make hold worse or vice versa.

## Mistake 9

Declaring false paths without architectural justification.

## Mistake 10

Ignoring physical routing delay.

At advanced nodes and high frequencies, interconnect can be a major part of total delay.

---

# 101. Timing Debugging

When timing fails:

```text
1. Identify failing path
        ↓
2. Check startpoint
        ↓
3. Check endpoint
        ↓
4. Check clock relationship
        ↓
5. Check data path
        ↓
6. Check cell delays
        ↓
7. Check routing delays
        ↓
8. Check fanout
        ↓
9. Check constraints
        ↓
10. Optimize
        ↓
11. Re-run timing
```

Never optimize before confirming that the timing constraint itself is correct.

---

# 102. GATE-Oriented Concepts

Important GATE concepts include:

### Propagation delay

```text
Output response time
```

### Setup time

```text
Data stable BEFORE clock
```

### Hold time

```text
Data stable AFTER clock
```

### Clock-to-Q

```text
Clock edge → Q change
```

### Setup equation

```text
Tclk ≥ tCQ(max) + tPD(max) + tSU
```

### Hold equation

```text
tCQ(min) + tCD(min) ≥ tH
```

### Maximum frequency

```text
Fmax = 1 / Tmin
```

### Critical path

```text
Longest relevant timing path
```

### Setup vs hold

```text
Setup → too slow
Hold  → too fast
```

---

# 103. GATE Numerical Problems

## Problem 1

Given:

```text
tCQ = 2 ns
tPD = 6 ns
tSU = 1 ns
```

Find minimum clock period.

Solution:

```text
Tmin = 2 + 6 + 1
     = 9 ns
```

Therefore:

```text
Fmax = 1 / 9 ns
     ≈ 111.11 MHz
```

---

## Problem 2

Given:

```text
tCQ(min) = 0.5 ns
tCD = 0.4 ns
tH = 0.7 ns
```

Check hold:

```text
0.5 + 0.4
= 0.9 ns
```

Since:

```text
0.9 > 0.7
```

hold passes in the simplified model.

---

## Problem 3

A circuit has:

```text
tCQ = 1 ns
tPD = 4 ns
tSU = 1 ns
```

Find maximum frequency.

```text
Tmin = 1 + 4 + 1
     = 6 ns

Fmax = 1 / 6 ns
     ≈ 166.67 MHz
```

---

## Problem 4

A path has:

```text
Required = 12 ns
Arrival = 14 ns
```

Slack:

```text
Slack = 12 - 14
      = -2 ns
```

Therefore:

```text
Timing violation
```

---

## Problem 5

A path has:

```text
Required = 15 ns
Arrival = 12 ns
```

Slack:

```text
15 - 12
= +3 ns
```

Therefore timing passes.

---

# 104. Interview Questions

## Fundamentals

1. What is timing analysis?
2. Why is timing analysis required?
3. What is propagation delay?
4. What is contamination delay?
5. What is the difference between propagation and contamination delay?
6. What is rise time?
7. What is fall time?
8. What is gate delay?

## Flip-Flops

9. What is clock-to-Q delay?
10. What is setup time?
11. What is hold time?
12. What is recovery time?
13. What is removal time?
14. Why can setup violations cause metastability?
15. Why can hold violations cause incorrect data capture?

## Timing Equations

16. Derive the setup-time equation.
17. Derive the hold-time equation.
18. How do you calculate Fmax?
19. Why does setup use maximum delay?
20. Why does hold use minimum delay?

## Clock

21. What is clock skew?
22. What is positive skew?
23. What is negative skew?
24. What is clock jitter?
25. What is clock uncertainty?
26. What is clock latency?
27. What is clock tree synthesis?

## STA

28. What is Static Timing Analysis?
29. What is a timing path?
30. What is slack?
31. What is critical path?
32. What is WNS?
33. What is TNS?
34. What is a false path?
35. What is a multicycle path?
36. What are timing constraints?

## CDC

37. What is metastability?
38. What is CDC?
39. Why are two flip-flops used in a synchronizer?
40. Why can't a multi-bit bus always be synchronized bit-by-bit?
41. What is an asynchronous FIFO?
42. Why are Gray codes used in asynchronous FIFOs?

## Optimization

43. How do you fix setup violations?
44. How do you fix hold violations?
45. How does pipelining improve timing?
46. What is retiming?
47. How does fanout affect timing?
48. How does buffering affect timing?

---

# 105. Practice Problems

## Level 1

### Problem 1

Define:

```text
Propagation delay
Contamination delay
Setup time
Hold time
Clock-to-Q delay
```

### Problem 2

Explain:

```text
Setup → data too late
Hold  → data too early
```

### Problem 3

Why does an FSM need timing analysis?

### Problem 4

Why does a synchronous circuit use a clock?

---

## Level 2

### Problem 5

Given:

```text
tCQ = 1 ns
tPD = 7 ns
tSU = 2 ns
```

Find Fmax.

### Problem 6

Given:

```text
tCQ(min) = 0.3 ns
tCD = 0.6 ns
tH = 0.8 ns
```

Check hold timing.

### Problem 7

A path has:

```text
Required = 10 ns
Arrival = 13 ns
```

Find slack.

### Problem 8

A path has:

```text
Required = 15 ns
Arrival = 11 ns
```

Find slack.

---

## Level 3

### Problem 9

Explain how positive skew affects setup and hold.

### Problem 10

Explain how negative skew affects setup and hold.

### Problem 11

A design fails setup by 1.5 ns. Give three possible solutions.

### Problem 12

A design fails hold by 0.5 ns. Give three possible solutions.

---

## Level 4

### Problem 13

Design a two-flip-flop synchronizer for an asynchronous input.

### Problem 14

Design a button debouncer using an FSM and counter.

### Problem 15

Design a timing-safe request/acknowledge CDC interface.

### Problem 16

Explain how an asynchronous FIFO transfers data safely between two clock domains.

---

# 106. Quick Revision

```text
Propagation Delay
=
Maximum response delay
```

```text
Contamination Delay
=
Minimum time before output may start changing
```

```text
Setup Time
=
Data stable BEFORE clock edge
```

```text
Hold Time
=
Data stable AFTER clock edge
```

```text
Clock-to-Q
=
Clock edge → Q transition
```

```text
Setup
=
Maximum delay problem
```

```text
Hold
=
Minimum delay problem
```

```text
Critical Path
=
Path with worst timing margin
```

```text
Slack
=
Required Time - Arrival Time
```

```text
Positive Slack
=
Pass
```

```text
Negative Slack
=
Fail
```

```text
Metastability
=
Uncertain temporary flip-flop state caused by timing violation
```

```text
CDC
=
Clock Domain Crossing
```

---

# 107. Formula Sheet

## Frequency

```text
F = 1 / T
```

## Period

```text
T = 1 / F
```

## Setup

Simplified:

```text
Tclk ≥ tCQ(max) + tPD(max) + tSU
```

With additional clock effects:

```text
Tclk ≥ tCQ(max)
      + tPD(max)
      + tSU
      + uncertainty
      - useful_skew
```

Use the exact sign convention defined by the timing methodology.

## Hold

Simplified:

```text
tCQ(min) + tCD(min) ≥ tH
```

With skew:

```text
tCQ(min) + tCD(min)
≥
tH + harmful_skew
```

## Setup Slack

```text
Slack = Required - Arrival
```

## Fmax

```text
Fmax = 1 / Tmin
```

---

# 108. Complete Timing Analysis Flow

```text
                RTL DESIGN
                    |
                    v
               Synthesis
                    |
                    v
             Logic Netlist
                    |
                    v
               Placement
                    |
                    v
            Clock Tree / Clocking
                    |
                    v
                Routing
                    |
                    v
          Parasitic Information
                    |
                    v
             Static Timing
               Analysis
                    |
          +---------+---------+
          |                   |
          v                   v
       Setup                Hold
          |                   |
          +---------+---------+
                    |
                    v
             Timing Report
                    |
                    v
             Identify Failure
                    |
                    v
                Optimize
                    |
                    v
             Re-run Timing
                    |
                    v
             Timing Closure
```

---

# 109. Summary

Timing analysis determines whether a digital circuit can operate reliably at its required speed.

The most important concepts are:

```text
Propagation Delay
Contamination Delay
Clock-to-Q
Setup Time
Hold Time
Clock Skew
Clock Jitter
Slack
Critical Path
Metastability
CDC
Static Timing Analysis
Timing Constraints
Timing Closure
```

For a simple register-to-register path:

```text
FF1
 ↓
Combinational Logic
 ↓
FF2
```

setup timing is primarily controlled by:

```text
Maximum data-path delay
```

while hold timing is primarily controlled by:

```text
Minimum data-path delay
```

The most important memory rule is:

```text
SETUP → Data must not arrive too late
HOLD  → Data must not arrive too early
```

and:

```text
SETUP → MAX delay
HOLD  → MIN delay
```

Timing analysis connects digital logic theory to real hardware implementation.

A circuit is not complete merely because its logic function is correct.

It must also satisfy:

```text
FUNCTIONAL CORRECTNESS
+
TIMING CORRECTNESS
+
IMPLEMENTATION CONSTRAINTS
=
RELIABLE HARDWARE
```

---

# 110. References

1. M. Morris Mano — *Digital Design*
2. Thomas L. Floyd — *Digital Fundamentals*
3. Stephen Brown and Zvonko Vranesic — *Fundamentals of Digital Logic with Verilog Design*
4. David Harris and Sarah Harris — *Digital Design and Computer Architecture*
5. Jan M. Rabaey — *Digital Integrated Circuits*
6. Neil H. E. Weste and David Harris — *CMOS VLSI Design*
7. Sutherland, Sproull, and Molnar — *Logical Effort*
8. IEEE SystemVerilog documentation
9. FPGA vendor timing-analysis documentation
10. Yosys and open-source synthesis documentation
