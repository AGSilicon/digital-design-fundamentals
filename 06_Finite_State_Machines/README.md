# Finite State Machines (FSM)

## First pass

The [counter](../05_Sequential_Logic/README.md#64-counter-design) stores a number. A state machine stores which step of a process it is in. Both use combinational logic to compute what the register should store next.

Begin with the two states below. A **state** is the step the controller currently remembers. A loop means stay in that state. A transition arrow points to the state the register will store at the next rising edge if the label's condition is true.

The same idea can control a timed operation. A controller in WAIT can watch the counter’s terminal-count flag `count == 15`. If the flag is 0, WAIT is its next state. If the flag is 1, DONE is its next state. The state register captures that decision on a rising edge.

![Reset starts in WAIT; the controller stays there while Count is below 15, then enters DONE until reset](../images/wait-done-fsm.svg)

| Current state | Count = 15 | Next state with reset off |
| --- | --- | --- |
| WAIT | 0 | WAIT |
| WAIT | 1 | DONE |
| DONE | Either | DONE |

Try count 14 and then 15 while starting in WAIT. Once DONE is stored, apply count 0, as happens after wraparound.

<div data-digital-lab="fsm"></div>

<details>
<summary>Trace two edges: the controller starts in WAIT, and the count before each edge is 14 then 15</summary>

The first edge stores WAIT again because the flag is 0. The second edge stores DONE because the flag is 1. If the counter also wraps at that edge, the state decision still came from the count of 15 before the edge.

</details>

Go deeper with Moore and Mealy outputs and state encoding once you can trace the current state, input and next state by hand.

**Next:** [check that a next-state or next-count value reaches its register in time](../07_Timing_Analysis/README.md#first-pass).

## Overview

A **Finite State Machine (FSM)** is a sequential digital system that can exist in a finite number of defined states and move from one state to another according to input conditions and clock events.

FSMs are one of the most important concepts in digital design because many real-world digital systems do not simply perform calculations. They must:

- Remember what happened previously
- Decide what to do next
- Perform operations in a specific sequence
- Wait for events
- Respond to control signals
- Generate control outputs

Examples include traffic light controllers, vending machines, elevators, washing machines, digital locks, sequence detectors, UART/SPI/I2C controllers, CPU control units, memory controllers, and communication protocol controllers.

The fundamental idea is:

```text
              Current State
                    +
                  Inputs
                    |
                    v
            +----------------+
            | Next-State     |
            | Logic          |
            +-------+--------+
                    |
                    v
               Next State
                    |
                    v
              State Register
                    |
                 Clock
                    |
                    v
              Current State
```

---

# Learning Objectives

After completing this chapter, you should be able to:

- Understand what an FSM is and why it is needed.
- Understand states, inputs, outputs, transitions, current state, and next state.
- Understand the relationship between combinational and sequential logic.
- Design and interpret state diagrams and state tables.
- Design Moore and Mealy FSMs.
- Understand synchronous and asynchronous FSMs.
- Understand reset behavior.
- Understand binary, one-hot, and Gray state encoding.
- Understand state minimization, equivalent states, unreachable states, illegal states, and recovery.
- Design sequence detectors, traffic controllers, vending machines, elevator controllers, digital locks, UART controllers, and handshake controllers.
- Understand FSM/datapath architecture.
- Write FSMs in Verilog/SystemVerilog.
- Use `always_ff`, `always_comb`, `case`, `typedef enum`, blocking and nonblocking assignments.
- Verify FSMs using simulation, assertions, and waveforms.
- Debug FSMs using GTKWave.
- Understand synthesis and FPGA/ASIC implementation.
- Prepare for digital-design and GATE/interview questions involving FSMs.

---

# Table of Contents

1. Introduction
2. Why Do We Need FSMs?
3. FSM in Everyday Life
4. Relationship Between Combinational and Sequential Logic
5. State
6. Input
7. Output
8. Transition
9. Current State
10. Next State
11. State Register
12. Next-State Logic
13. Output Logic
14. Basic FSM Architecture
15. Mathematical Model
16. Synchronous FSM
17. Asynchronous FSM
18. Moore FSM
19. Mealy FSM
20. Moore vs Mealy
21. State Diagram
22. State Diagram Components
23. Transition Conditions
24. State Table
25. Transition Table
26. Output Table
27. Simple FSM Example
28. FSM Design Procedure
29. State Identification
30. State Assignment
31. State Encoding
32. Binary Encoding
33. One-Hot Encoding
34. Gray Encoding
35. Encoding Comparison
36. State Minimization
37. Equivalent States
38. Reachable and Unreachable States
39. Illegal States
40. Default State
41. State Recovery
42. Reset
43. Synchronous Reset
44. Asynchronous Reset
45. Initial State
46. Moore FSM Design Flow
47. Mealy FSM Design Flow
48. Sequence Detector
49. Overlapping Sequence Detector
50. Non-Overlapping Sequence Detector
51. Moore Sequence Detector
52. Mealy Sequence Detector
53. Traffic Light Controller
54. Vending Machine
55. Elevator Controller
56. Digital Lock
57. UART Controller
58. Handshake Controller
59. Protocol Controller
60. FSM and Counters
61. FSM and Datapath
62. Control Path and Datapath
63. FSM in CPU Design
64. FSM in RISC-V Processor
65. FSM Outputs
66. Registered Outputs
67. Combinational Outputs
68. Output Glitches
69. FSM Timing
70. State Transition Timing
71. Setup Time
72. Hold Time
73. Clock-to-Q Delay
74. FSM Critical Path
75. FSM Optimization
76. RTL Coding Styles
77. Three-Process FSM
78. Two-Process FSM
79. One-Process FSM
80. SystemVerilog `typedef enum`
81. `always_ff`
82. `always_comb`
83. Blocking Assignment
84. Nonblocking Assignment
85. Default Assignments
86. `case`
87. `unique case`
88. Complete FSM RTL Example
89. Moore FSM RTL Example
90. Mealy FSM RTL Example
91. Sequence Detector RTL
92. Traffic Controller RTL
93. Vending Machine Design
94. Illegal-State Handling
95. FSM Verification
96. Testbench
97. Assertions
98. Waveform Analysis
99. GTKWave
100. FSM Synthesis
101. Yosys FSM Processing
102. Gate-Level FSM
103. FPGA Implementation
104. ASIC Implementation
105. Common FSM Mistakes
106. FSM Debugging
107. Design Checklist
108. Interview Questions
109. Practice Problems
110. Key Formulas
111. Important Concepts at a Glance
112. Complete FSM Design Flow
113. Summary
114. References
---

# 1. Introduction

Digital circuits are broadly divided into:

```text
Digital Logic
│
├── Combinational Logic
│
└── Sequential Logic
```

Combinational logic produces outputs based only on current inputs.

Sequential logic has memory.

An FSM is a structured way of designing sequential control logic.

For example, a traffic light controller must remember whether it is currently:

```text
RED
GREEN
YELLOW
```

It cannot decide its complete behavior from the current input alone. It must remember its previous situation.

Therefore:

```text
Memory
+
Decision Logic
+
Control Sequence
=
FSM
```

---

# 2. Why Do We Need FSMs?

Consider a traffic light:

```text
RED
 ↓
GREEN
 ↓
YELLOW
 ↓
RED
```

The controller must remember:

```text
"What state am I currently in?"
```

If it is currently `GREEN`, the next state may be `YELLOW`.

Therefore:

```text
Next State = Function(Current State, Inputs)
```

A purely combinational circuit cannot remember the current state.

An FSM adds memory to the decision process.

---

# 3. FSM in Everyday Life

FSMs can be understood through everyday examples.

## Traffic Signal

```text
RED → GREEN → YELLOW → RED
```

## Elevator

```text
IDLE
 ↓
MOVING_UP
 ↓
ARRIVED
 ↓
DOOR_OPEN
 ↓
DOOR_CLOSE
 ↓
IDLE
```

## Washing Machine

```text
IDLE
 ↓
FILL
 ↓
WASH
 ↓
RINSE
 ↓
SPIN
 ↓
DONE
```

## Vending Machine

```text
WAIT
 ↓
MONEY_RECEIVED
 ↓
CHECK
 ↓
DISPENSE
 ↓
WAIT
```

## Digital Lock

```text
WAIT_FOR_DIGIT
 ↓
CHECK_DIGIT
 ↓
NEXT_DIGIT
 ↓
UNLOCK
```

The system's behavior depends on what happened previously. That is exactly where FSMs are useful.

---

# 4. Relationship Between Combinational and Sequential Logic

An FSM combines both types of logic.

### Combinational Logic

Answers:

```text
"What should happen next?"
```

### Sequential Logic

Answers:

```text
"What happened before?"
```

Together:

```text
Current State
      +
    Input
      ↓
Combinational Logic
      ↓
Next State
      ↓
Flip-Flops
      ↓
Current State
```

Therefore:

```text
FSM = Combinational Logic + Sequential Logic
```

---

# 5. State

A **state** represents a specific condition or situation of the system.

Examples:

Traffic controller:

```text
RED
GREEN
YELLOW
```

Washing machine:

```text
IDLE
FILL
WASH
RINSE
SPIN
```

Processor controller:

```text
FETCH
DECODE
EXECUTE
MEMORY
WRITEBACK
```

A state tells the system:

> "Where am I in the sequence?"

---

# 6. Input

An input is information received by the FSM.

Examples:

```text
start
stop
done
coin
button
sensor
timer_done
request
acknowledge
valid
ready
```

Inputs influence the next state and, for a Mealy FSM, may also influence the output.

Example:

```text
Current State = IDLE
start = 1

Next State = RUN
```

---

# 7. Output

An output is an action or control signal generated by the FSM.

Examples:

```text
motor_enable
red_light
green_light
yellow_light
dispense
door_open
ready
busy
valid
mem_read
mem_write
```

For Moore:

```text
Output = Function(Current State)
```

For Mealy:

```text
Output = Function(Current State, Input)
```

---

# 8. Transition

A transition is movement from one state to another.

Example:

```text
IDLE → RUN
```

A transition occurs when a condition is satisfied.

```text
IDLE
  |
  | start = 1
  v
RUN
```

---

# 9. Current State

The **current state** represents the state in which the FSM currently exists.

Example:

```text
Current State = RUN
```

The current state is stored in the state register.

---

# 10. Next State

The **next state** is the state the FSM should enter at the next active clock edge.

Example:

```text
Current State = IDLE
start = 1

Next State = RUN
```

The next state is calculated by combinational logic.

---

# 11. State Register

The state register stores the current state and is usually implemented using flip-flops.

```text
             +----------------+
Next State ->| State Register |----> Current State
             +----------------+
                     ^
                     |
                    CLK
```

At the active clock edge:

```text
Current State <= Next State
```

---

# 12. Next-State Logic

Next-state logic determines which state should come next.

It depends on:

```text
Current State
+
Inputs
```

Mathematically:

```text
Next State = F(Current State, Inputs)
```

Example:

```text
if state == IDLE and start == 1
    next_state = RUN
```

---

# 13. Output Logic

Output logic determines the FSM's outputs.

For a Moore machine:

```text
Output = F(Current State)
```

For a Mealy machine:

```text
Output = F(Current State, Inputs)
```

---

# 14. Basic FSM Architecture

![Next-state logic feeds a state register, whose current state feeds back and goes to the output logic. A dashed input path applies to Mealy outputs](../images/fsm-architecture.svg)

The register remembers the current state. The next-state logic uses that state and the inputs to compute its replacement. Moore outputs depend on the current state. Mealy outputs can also depend directly on the inputs.

```text
                         Inputs
                           |
                           v
                 +--------------------+
                 |   Next-State Logic |
                 +---------+----------+
                           |
                           v
                      Next State
                           |
                           v
                    +-------------+
              CLK ->| State       |
            RESET ->| Register    |
                    +------+------+
                           |
                           v
                     Current State
                           |
                 +---------+---------+
                 |                   |
                 v                   v
        Next-State Logic       Output Logic
                                   |
                                   v
                                 Output
```

The fundamental loop is:

```text
Current State
      ↓
Decision
      ↓
Next State
      ↓
Clock
      ↓
New Current State
      ↓
Decision
      ↓
...
```

---

# 15. Mathematical Model

An FSM can be represented using:

```text
S = Set of States
I = Set of Inputs
O = Set of Outputs
```

The next-state function is:

```text
S(next) = F(S, I)
```

For Moore:

```text
O = G(S)
```

For Mealy:

```text
O = G(S, I)
```

Therefore:

### Moore

```text
State + Input → Next State
State → Output
```

### Mealy

```text
State + Input → Next State
State + Input → Output
```

---

# 16. Synchronous FSM

A synchronous FSM uses a clock. State changes occur at defined clock edges.

```text
CLK:

___/‾‾\___/‾‾\___/‾‾\___/‾‾\___
     ↑       ↑       ↑       ↑
   Update  Update  Update  Update
```

Most RTL FSMs used in modern digital systems are synchronous.

---

# 17. Asynchronous FSM

An asynchronous FSM does not rely on a single global clock to determine every state transition.

Asynchronous sequential circuits are more difficult because timing depends strongly on:

- Propagation delays
- Race conditions
- Hazards
- Metastability
- Signal arrival times

Therefore synchronous FSMs are generally preferred in modern RTL unless asynchronous operation is specifically required.

---

# 18. Moore FSM

A Moore FSM has outputs that depend only on the current state.

```text
Output = F(Current State)
```

Example:

```text
State = RED

red    = 1
yellow = 0
green  = 0
```

Architecture:

```text
Inputs
   |
   v
Next-State Logic
   |
   v
State Register
   |
   v
Current State
   |
   v
Output Logic
   |
   v
Output
```

---

# 19. Mealy FSM

A Mealy FSM has outputs that depend on:

```text
Current State + Current Input
```

Equation:

```text
Output = F(Current State, Input)
```

Architecture:

```text
Current State ----+
                  |
                  v
             +---------+
Inputs ------>| Output  |----> Output
             |  Logic  |
             +---------+
```

A Mealy machine can respond directly to an input change, but output timing and glitches become important.

---

# 20. Moore vs Mealy

| Feature | Moore FSM | Mealy FSM |
|---|---|---|
| Output depends on state | Yes | Yes |
| Output depends directly on input | No | Yes |
| Output can change when input changes | No | Yes |
| Usually easier to reason about | Yes | Sometimes |
| Can respond immediately to input | No | Yes |
| May require more states | Sometimes | Often fewer |
| Glitch sensitivity | Lower | Higher |
| Output timing | State dependent | State + input dependent |

Memory trick:

```text
MOORE = State
MEALY = State + Input
```

---

# 21. State Diagram

A state diagram is a graphical representation of an FSM.

```text
             start
        +-------------+
        |             |
        v             |
     +------+      +------+
     | IDLE |----->| RUN  |
     +------+      +------+
        ^             |
        |    done     |
        +-------------+
```

State diagrams should normally be created before RTL because they make behavior easy to reason about.

---

# 22. State Diagram Components

A state diagram contains:

### States

```text
+-------+
| IDLE  |
+-------+
```

### Transitions

```text
IDLE ----------> RUN
```

### Conditions

```text
IDLE --start--> RUN
```

### Mealy Output

For a Mealy FSM, output may be written on the transition:

```text
IDLE --start / ready=1--> RUN
```

The notation is commonly:

```text
input / output
```

---

# 23. Transition Conditions

A transition occurs when its condition is true.

```text
IDLE --start=1--> RUN
```

If:

```text
start = 0
```

the FSM remains in IDLE.

A self-loop represents staying in the same state:

```text
       start=0
       +-------+
       |       |
       v       |
    +------+
    | IDLE |
    +------+
       |
       | start=1
       v
     RUN
```

---

# 24. State Table

A state table represents FSM behavior in tabular form.

| Current State | Start | Next State | Busy |
|---|---:|---|---:|
| IDLE | 0 | IDLE | 0 |
| IDLE | 1 | RUN | 0 |
| RUN | 0 | RUN | 1 |
| RUN | 1 | RUN | 1 |

A state table contains:

- Current state
- Input conditions
- Next state
- Outputs

---

# 25. Transition Table

A transition table focuses on state changes.

| Current State | Input | Next State |
|---|---|---|
| S0 | 0 | S0 |
| S0 | 1 | S1 |
| S1 | 0 | S0 |
| S1 | 1 | S1 |

This table can be converted into next-state logic.

---

# 26. Output Table

For Moore:

| State | Output |
|---|---|
| IDLE | 0 |
| RUN | 1 |

For Mealy:

| State | Input | Output |
|---|---:|---:|
| IDLE | 0 | 0 |
| IDLE | 1 | 1 |
| RUN | 0 | 0 |
| RUN | 1 | 0 |

---

# 27. Simple FSM Example

Required behavior:

```text
Initial state = IDLE

If start = 1:
    IDLE → RUN

While RUN:
    stay RUN

If done = 1:
    RUN → IDLE
```

States:

```text
IDLE
RUN
```

State diagram:

```text
                 start
              +---------+
              |         v
           +------+   +------+
           | IDLE |-->| RUN  |
           +------+   +------+
              ^          |
              |          |
              +-- done --+
```

State table:

| Current State | start | done | Next State |
|---|---:|---:|---|
| IDLE | 0 | X | IDLE |
| IDLE | 1 | X | RUN |
| RUN | X | 0 | RUN |
| RUN | X | 1 | IDLE |

---

# 28. FSM Design Procedure

A systematic design process is:

```text
1. Understand specification
             ↓
2. Identify inputs
             ↓
3. Identify outputs
             ↓
4. Identify states
             ↓
5. Draw state diagram
             ↓
6. Create state table
             ↓
7. Choose state encoding
             ↓
8. Derive next-state logic
             ↓
9. Derive output logic
             ↓
10. Write RTL
             ↓
11. Simulate
             ↓
12. Verify
             ↓
13. Synthesize
             ↓
14. Analyze hardware
```

---

# 29. State Identification

Ask:

> Does the system need to remember this situation?

If different situations require different future behavior, they usually require different states.

Example:

```text
Washing Machine

IDLE
FILL
WASH
RINSE
SPIN
DONE
```

Each state represents a different phase.

---

# 30. State Assignment

After identifying states, assign symbolic names.

Example:

```text
IDLE
START
PROCESS
DONE
ERROR
```

Then assign binary values if required:

```text
IDLE    = 000
START   = 001
PROCESS = 010
DONE    = 011
ERROR   = 100
```

---

# 31. State Encoding

State encoding determines how symbolic states are represented using flip-flops.

Common approaches:

1. Binary encoding
2. One-hot encoding
3. Gray encoding

Encoding affects:

- Number of flip-flops
- Logic complexity
- Timing
- Power
- Area
- FPGA utilization
- ASIC implementation

---

# 32. Binary Encoding

For `N` states, the minimum number of bits is:

```text
Number of bits = ceil(log2(N))
```

Example:

```text
4 states
ceil(log2(4)) = 2 bits
```

```text
S0 = 00
S1 = 01
S2 = 10
S3 = 11
```

Advantages:

- Fewer flip-flops
- Compact representation

Disadvantages:

- Decoding may be more complex
- Combinational logic can become deeper

---

# 33. One-Hot Encoding

Each state gets one flip-flop.

For four states:

```text
S0 = 0001
S1 = 0010
S2 = 0100
S3 = 1000
```

Only one bit should normally be `1`.

Advantages:

- Simple decoding
- Often fast
- Frequently effective on FPGAs

Disadvantages:

- More flip-flops
- More state bits

---

# 34. Gray Encoding

Gray encoding is designed so adjacent states differ by one bit.

Example:

```text
00
01
11
10
```

Only one bit changes between neighboring codes.

Gray encoding is useful when minimizing simultaneous bit changes matters, including Gray counters and some clock-domain-crossing structures such as asynchronous FIFO pointers.

---

# 35. Encoding Comparison

| Feature | Binary | One-Hot | Gray |
|---|---|---|---|
| Flip-flops | Low | High | Low |
| State bits | `log2(N)` | `N` | Usually `log2(N)` |
| Decoding | More | Simple | Moderate |
| FPGA usefulness | Good | Often excellent | Application dependent |
| ASIC area | Often efficient | More registers | Application dependent |
| Switching | Multiple bits possible | Often one active bit | One bit between adjacent codes |

Synthesis tools may automatically choose or optimize state encoding.

---

# 36. State Minimization

State minimization attempts to reduce the number of states without changing external behavior.

If two states have equivalent behavior, they may be merged.

Advantages:

- Fewer states
- Potentially fewer flip-flops
- Less logic
- Simpler design

---

# 37. Equivalent States

Two states are equivalent when they produce identical observable behavior for all relevant input sequences.

For a Moore FSM, equivalent states generally have:

```text
Same output
+
Equivalent future behavior
```

Equivalent states can be merged during FSM minimization.

---

# 38. Reachable and Unreachable States

Suppose an FSM has:

```text
00 = S0
01 = S1
10 = S2
```

and:

```text
11
```

can never be entered through any valid transition.

Then:

```text
11 = unreachable state
```

Unexpected state values can still occur because of reset problems, faults, initialization, or other abnormal conditions.

---

# 39. Illegal States

An illegal state is not part of the intended FSM operation.

Example:

```text
Valid:

00 = IDLE
01 = RUN
10 = DONE

Illegal:

11
```

Robust RTL should define an appropriate response.

A common strategy is:

```text
Illegal State → IDLE
```

---

# 40. Default State

A `default` branch can provide safe handling:

```verilog
always_comb begin
    next_state = IDLE;

    case (state)

        IDLE:
            ...

        RUN:
            ...

        DONE:
            ...

        default:
            next_state = IDLE;

    endcase
end
```

---

# 41. State Recovery

State recovery means returning to a known valid state after an illegal state occurs.

Example:

```text
Illegal
   |
   v
 IDLE
```

The recovery state should be chosen according to system safety requirements.

---

# 42. Reset

Reset establishes a known initial state.

Typical behavior:

```text
RESET → IDLE
```

Reset prevents an FSM from starting in an unknown state.

---

# 43. Synchronous Reset

With synchronous reset, reset is sampled with the clock.

```verilog
always_ff @(posedge clk) begin

    if (reset)
        state <= IDLE;
    else
        state <= next_state;

end
```

The state changes to IDLE on the active clock edge when reset is asserted.

---

# 44. Asynchronous Reset

With asynchronous reset, reset can change the state independently of the clock.

```verilog
always_ff @(posedge clk or posedge reset) begin

    if (reset)
        state <= IDLE;
    else
        state <= next_state;

end
```

The choice depends on the architecture and technology.

---

# 45. Initial State

Every FSM should have a defined initial state.

Usually:

```text
RESET
  ↓
IDLE
```

Examples:

```text
Traffic controller → RED
Vending machine → WAIT
CPU controller → FETCH
UART transmitter → IDLE
```

---

# 46. Moore FSM Design Flow

```text
Specification
     ↓
Identify states
     ↓
Draw state diagram
     ↓
Create state table
     ↓
Assign encoding
     ↓
Design next-state logic
     ↓
Design state-based output logic
     ↓
Write RTL
     ↓
Verify
```

Important:

```text
Output = Function(State)
```

---

# 47. Mealy FSM Design Flow

```text
Specification
     ↓
Identify states
     ↓
Identify inputs
     ↓
Define transitions
     ↓
Define input-dependent outputs
     ↓
Assign encoding
     ↓
Write RTL
     ↓
Verify
```

Important:

```text
Output = Function(State, Input)
```

---

# 48. Sequence Detector

A sequence detector detects a particular pattern in a stream of bits.

Suppose the pattern is:

```text
1011
```

Input:

```text
1 0 1 1
```

When the pattern occurs:

```text
detect = 1
```

The FSM remembers how much of the sequence has already matched.

Possible states:

```text
S0 = Nothing matched
S1 = 1 matched
S2 = 10 matched
S3 = 101 matched
```

The next `1` completes:

```text
1011
```

---

# 49. Overlapping Sequence Detector

![Five steps through a Mealy detector on 10101, including detections at bits three and five and reuse of the third bit](../images/lesson-sequence-trace.svg)

Read one input per step. At bit 3 the detector outputs 1, then keeps that same 1 as the beginning of a potential new match. At bit 5 it detects the second match. In the state diagram below, an arrow marked `1 / 1` means input 1 and detection output 1.

![Mealy state diagram for overlapping 101, with a detection output on the S2 to S1 transition](../images/mealy-101.svg)

Each arrow is labeled `input / detection`. The three states track the longest prefix of `101` seen at the end of the input so far.

| Current state | Input 0 → next / output | Input 1 → next / output |
| --- | --- | --- |
| S₀ · no prefix | S₀ / 0 | S₁ / 0 |
| S₁ · seen `1` | S₂ / 0 | S₁ / 0 |
| S₂ · seen `10` | S₀ / 0 | S₁ / 1 |

Try `10101` from reset. The outputs are `0, 0, 1, 0, 1`. The final `1` of the first match is retained as the prefix of the next match.

An overlapping detector allows part of a detected sequence to be reused.

Pattern:

```text
101
```

Input:

```text
10101
```

The pattern appears twice:

```text
10101
^^^
  ^^^
```

The final `1` of the first occurrence can also be the first `1` of the next occurrence.

Therefore, after detection, the FSM may transition to a partially matched state rather than returning to the initial state.

---

# 50. Non-Overlapping Sequence Detector

A non-overlapping detector does not reuse bits from the previous detected sequence.

For:

```text
Pattern = 101
Input   = 10101
```

the first `101` is detected, and the FSM then begins a fresh search.

---

# 51. Moore Sequence Detector

In a Moore detector, detection is represented by a state.

```text
S0
 |
 | 1
 v
S1
 |
 | 0
 v
S2
 |
 | 1
 v
S3
```

When the FSM enters `S3`:

```text
detect = 1
```

Therefore:

```text
detect = Function(State)
```

---

# 52. Mealy Sequence Detector

A Mealy detector can generate detection on a transition:

```text
S2 --1 / detect=1--> S1
```

This means:

```text
Current state = S2
Input = 1
Output = 1
Next state = S1
```

Advantages:

- Often fewer states
- Can respond without a separate output state

Disadvantages:

- Output depends directly on input
- More sensitive to glitches and input timing

---

# 53. Traffic Light Controller

A basic traffic controller can use:

```text
RED
GREEN
YELLOW
```

Transitions:

```text
RED
 ↓ timer_done
GREEN
 ↓ timer_done
YELLOW
 ↓ timer_done
RED
```

Outputs:

```text
RED:
red = 1
yellow = 0
green = 0

GREEN:
red = 0
yellow = 0
green = 1

YELLOW:
red = 0
yellow = 1
green = 0
```

A timer/counter can determine how long each state lasts.

A real intersection controller can be expanded with pedestrian requests, emergency vehicles, sensor inputs, multiple roads, and safety interlocks.

---

# 54. Vending Machine

Suppose a product costs ₹10 and the machine accepts ₹5 and ₹10.

States:

```text
S0 = ₹0
S5 = ₹5
```

Possible transitions:

```text
S0 + ₹5  → S5
S0 + ₹10 → DISPENSE

S5 + ₹5  → DISPENSE
S5 + ₹10 → DISPENSE + CHANGE
```

The FSM remembers the amount inserted.

A complete vending controller may also include:

- Multiple products
- Change return
- Cancel
- Out-of-stock
- Error handling
- Coin validation

---

# 55. Elevator Controller

Possible states:

```text
IDLE
MOVING_UP
MOVING_DOWN
DOOR_OPEN
DOOR_CLOSE
```

Inputs:

```text
floor_request
at_target
door_sensor
emergency
```

Outputs:

```text
motor_up
motor_down
door_open
door_close
```

Example:

```text
IDLE
 |
 | request higher floor
 v
MOVING_UP
 |
 | target reached
 v
DOOR_OPEN
 |
 v
DOOR_CLOSE
 |
 v
IDLE
```

---

# 56. Digital Lock

Suppose the password is:

```text
1011
```

States:

```text
S0 = Nothing matched
S1 = 1
S2 = 10
S3 = 101
S4 = 1011
```

When S4 is reached:

```text
unlock = 1
```

The FSM remembers the previous digits.

A practical lock can also include timeout, retry count, error, and lockout states.

---

# 57. UART Controller

A UART transmitter can conceptually use:

```text
IDLE
 ↓
START
 ↓
DATA0
 ↓
DATA1
 ↓
DATA2
 ↓
...
 ↓
DATA7
 ↓
STOP
 ↓
IDLE
```

A practical UART controller often combines:

```text
FSM
+
Counter
+
Shift Register
```

The FSM controls the sequence while the datapath stores and shifts data.

---

# 58. Handshake Controller

A request/acknowledge system can use:

```text
IDLE
 ↓ request
WAIT_ACK
 ↓ acknowledge
COMPLETE
 ↓
IDLE
```

Common signals:

```text
request
acknowledge
busy
done
```

Handshake FSMs are widely used in interfaces and control protocols.

---

# 59. Protocol Controller

Communication protocols naturally contain sequences.

Examples:

```text
UART
SPI
I2C
APB
AXI
Ethernet
USB
Memory interfaces
```

A controller might perform:

```text
IDLE
 ↓
START
 ↓
SEND_ADDRESS
 ↓
TRANSFER
 ↓
STOP
 ↓
IDLE
```

FSMs provide a natural representation of protocol behavior.

---

# 60. FSM and Counters

FSMs often work with counters.

Example:

```text
FSM:

IDLE
 ↓ start
RUN
 ↓ counter == 999
DONE
 ↓
IDLE
```

Architecture:

```text
             +-----------+
Inputs ----->|    FSM    |
             +-----+-----+
                   |
              control
                   |
                   v
             +-----------+
             |  Counter  |
             +-----------+
                   |
              count_done
                   |
                   v
                  FSM
```

The FSM decides what the counter should do; the counter can tell the FSM when a time or count requirement is complete.

---

# 61. FSM and Datapath

Complex digital systems often consist of:

```text
Control
+
Datapath
```

The FSM is usually part of the control logic.

```text
                 +-------------+
                 |     FSM     |
                 | Controller  |
                 +------+------+
                        |
                  Control Signals
                        |
                        v
                 +-------------+
                 |   Datapath  |
                 |             |
                 | ALU         |
                 | Registers   |
                 | MUXes       |
                 | Counters    |
                 +-------------+
```

---

# 62. Control Path and Datapath

### Datapath

Performs operations:

```text
ADD
SUB
AND
OR
SHIFT
COMPARE
LOAD
STORE
```

### Control Path

Determines:

```text
When to perform an operation
Which operation to perform
Which register to select
Which MUX input to select
Whether memory should be read
Whether memory should be written
```

FSMs are commonly used to implement control paths.

---

# 63. FSM in CPU Design

A CPU controller can use states such as:

```text
FETCH
DECODE
EXECUTE
MEMORY
WRITEBACK
```

The controller generates control signals.

```text
FETCH
 ↓
DECODE
 ↓
EXECUTE
 ↓
MEMORY
 ↓
WRITEBACK
 ↓
FETCH
```

Actual processors may use more complex control structures, but the FSM principle remains the same.

---

# 64. FSM in RISC-V Processor

A simple multi-cycle RISC-V processor can use:

```text
FETCH
 ↓
DECODE
 ↓
EXECUTE
 ↓
MEMORY
 ↓
WRITEBACK
```

A load instruction may follow:

```text
FETCH
 ↓
DECODE
 ↓
ADDRESS_CALC
 ↓
MEMORY_READ
 ↓
WRITEBACK
```

A store instruction may follow:

```text
FETCH
 ↓
DECODE
 ↓
ADDRESS_CALC
 ↓
MEMORY_WRITE
 ↓
FETCH
```

The FSM determines which control signals are active during each phase.

---

# 65. FSM Outputs

FSM outputs can be implemented as:

- Moore outputs
- Mealy outputs
- Combinational outputs
- Registered outputs

The choice depends on:

- Timing requirements
- Glitch requirements
- Latency
- Architecture
- FPGA/ASIC target
- Interface requirements

---

# 66. Registered Outputs

A registered output is stored in a flip-flop.

```verilog
always_ff @(posedge clk) begin

    if (reset)
        ready <= 1'b0;
    else
        ready <= next_ready;

end
```

Advantages:

- Predictable timing
- Reduced combinational glitches
- Synchronous behavior

Disadvantage:

- May introduce additional latency.

---

# 67. Combinational Outputs

An output can be generated directly from current state.

```verilog
always_comb begin

    ready = 1'b0;

    if (state == IDLE)
        ready = 1'b1;

end
```

This is common in Moore FSMs.

---

# 68. Output Glitches

Combinational outputs can experience glitches because real gates have propagation delays.

This is especially important for Mealy FSMs because:

```text
Output = F(State, Input)
```

An input transition can directly change the output.

If an output drives a critical control signal, registering the output may be safer.

---

# 69. FSM Timing

A synchronous FSM generally follows:

```text
Clock Edge
    ↓
State Register Updates
    ↓
Current State Changes
    ↓
Combinational Logic Evaluates
    ↓
Next State Becomes Stable
    ↓
Next Clock Edge
```

The next-state logic must settle before the next active clock edge.

---

# 70. State Transition Timing

Conceptually:

```text
CLK       ↑       ↑       ↑
          |       |       |
STATE     A-------B-------C
              transition
```

The state register changes at the active clock edge.

---

# 71. Setup Time

Setup time is the minimum time before the active clock edge during which the flip-flop input must remain stable.

```text
        Setup Time
<------------------->
                |
                v
Data ----------stable---------->
                           Clock ↑
```

Violation can cause incorrect capture or metastability.

---

# 72. Hold Time

Hold time is the minimum time after the clock edge during which the input must remain stable.

```text
Clock ↑
      |
      |<--- Hold Time --->
Data  --------stable-------
```

Both setup and hold requirements must be satisfied.

---

# 73. Clock-to-Q Delay

Clock-to-Q delay is the time between the active clock edge and the corresponding change at the flip-flop output.

```text
Clock ↑
       |
       |---- tCQ ----|
                    State changes
```

---

# 74. FSM Critical Path

A common FSM critical path is:

```text
State Flip-Flop
      ↓
Next-State Logic
      ↓
State Flip-Flop
```

A simplified timing relationship is:

```text
Tclk ≥ tCQ + tCOMB + tSETUP + tSKEW
```

Therefore:

```text
Fmax ≈ 1 / Tclk
```

The exact timing analysis also depends on implementation, clock uncertainty, routing, and library timing.

---

# 75. FSM Optimization

Optimization can include:

- State minimization
- Efficient state encoding
- Simplifying transition conditions
- Simplifying output logic
- Reducing unnecessary states
- Registering critical outputs
- Reducing combinational depth
- Using synthesis optimization
- Partitioning large controllers
- Pipelining surrounding datapath when appropriate

Optimization should consider:

```text
Timing
Area
Power
Reliability
FPGA/ASIC target
```

---

# 76. RTL Coding Styles

Common FSM coding styles:

1. Three-process FSM
2. Two-process FSM
3. One-process FSM

All can synthesize correctly when properly written.

---

# 77. Three-Process FSM

Three separate processes are used.

### Process 1: State Register

```verilog
always_ff @(posedge clk)
    state <= next_state;
```

### Process 2: Next-State Logic

```verilog
always_comb
    next_state = ...;
```

### Process 3: Output Logic

```verilog
always_comb
    output = ...;
```

Advantages:

- Very clear
- Easy to learn
- Easy to debug
- Good for large controllers

---

# 78. Two-Process FSM

Two processes are used:

```text
Process 1:
State Register

Process 2:
Next State + Output Logic
```

Example:

```verilog
always_ff @(posedge clk) begin
    state <= next_state;
end

always_comb begin
    next_state = state;
    output = 0;

    case (state)
        ...
    endcase
end
```

---

# 79. One-Process FSM

State transitions and outputs can be handled inside one clocked process.

```verilog
always_ff @(posedge clk) begin

    if (reset)
        state <= IDLE;

    else begin

        case (state)

            IDLE:
                if (start)
                    state <= RUN;

            RUN:
                if (done)
                    state <= IDLE;

            default:
                state <= IDLE;

        endcase

    end

end
```

Advantages:

- Compact

Disadvantages:

- Can become difficult to read for large FSMs
- Registered outputs and latency need careful consideration

---

# 80. SystemVerilog `typedef enum`

SystemVerilog supports readable state declarations.

```verilog
typedef enum logic [1:0] {
    IDLE,
    RUN,
    DONE
} state_t;

state_t state, next_state;
```

This is more readable than repeatedly using:

```verilog
2'b00
2'b01
2'b10
```

---

# 81. `always_ff`

Use `always_ff` for sequential logic.

```verilog
always_ff @(posedge clk) begin

    if (reset)
        state <= IDLE;
    else
        state <= next_state;

end
```

The state register is clocked logic.

---

# 82. `always_comb`

Use `always_comb` for combinational logic.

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

---

# 83. Blocking Assignment

Blocking assignment:

```verilog
=
```

is normally used for combinational logic.

```verilog
always_comb begin
    next_state = state;
end
```

---

# 84. Nonblocking Assignment

Nonblocking assignment:

```verilog
<=
```

is normally used for sequential logic.

```verilog
always_ff @(posedge clk) begin
    state <= next_state;
end
```

Simple rule:

```text
always_ff   → <=
always_comb → =
```

---

# 85. Default Assignments

A safe combinational style starts with default assignments.

```verilog
always_comb begin

    next_state = state;
    busy = 1'b0;

    case (state)

        IDLE:
            ...

        RUN:
            busy = 1'b1;

    endcase

end
```

This helps ensure that all combinational outputs receive values on every path and prevents unintended latches.

---

# 86. `case`

FSM state decoding commonly uses `case`.

```verilog
case (state)

    IDLE: begin
        ...
    end

    RUN: begin
        ...
    end

    DONE: begin
        ...
    end

    default: begin
        ...
    end

endcase
```

A `default` branch is recommended for robust state handling.

---

# 87. `unique case`

SystemVerilog supports:

```verilog
unique case (state)
```

Example:

```verilog
unique case (state)

    IDLE:
        ...

    RUN:
        ...

    DONE:
        ...

    default:
        ...

endcase
```

It communicates that the state values are intended to be mutually exclusive and can help simulation tools detect unexpected conditions.

---

# 88. Complete FSM RTL Example

```verilog
module controller (
    input  logic clk,
    input  logic reset,
    input  logic start,
    input  logic done,
    output logic busy
);

    typedef enum logic [1:0] {
        IDLE,
        RUN,
        COMPLETE
    } state_t;

    state_t state, next_state;

    // State Register
    always_ff @(posedge clk) begin

        if (reset)
            state <= IDLE;
        else
            state <= next_state;

    end

    // Next-State and Output Logic
    always_comb begin

        next_state = state;
        busy = 1'b0;

        case (state)

            IDLE: begin

                if (start)
                    next_state = RUN;

            end

            RUN: begin

                busy = 1'b1;

                if (done)
                    next_state = COMPLETE;

            end

            COMPLETE: begin

                next_state = IDLE;

            end

            default: begin

                next_state = IDLE;

            end

        endcase

    end

endmodule
```

---

# 89. Moore FSM RTL Example

```verilog
module moore_fsm (
    input  logic clk,
    input  logic reset,
    input  logic start,
    input  logic done,
    output logic busy
);

    typedef enum logic {
        IDLE,
        RUN
    } state_t;

    state_t state, next_state;

    always_ff @(posedge clk) begin

        if (reset)
            state <= IDLE;
        else
            state <= next_state;

    end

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

    // Moore output
    always_comb begin

        case (state)

            IDLE:
                busy = 1'b0;

            RUN:
                busy = 1'b1;

            default:
                busy = 1'b0;

        endcase

    end

endmodule
```

Here:

```text
busy = Function(state)
```

so it is a Moore output.

---

# 90. Mealy FSM RTL Example

A Mealy output depends on state and input.

```verilog
always_comb begin

    next_state = state;
    done_pulse = 1'b0;

    case (state)

        WAIT: begin

            if (done) begin
                done_pulse = 1'b1;
                next_state = IDLE;
            end

        end

        IDLE: begin

            if (start)
                next_state = WAIT;

        end

        default:
            next_state = IDLE;

    endcase

end
```

Here:

```text
done_pulse = Function(state, done)
```

---

# 91. Sequence Detector RTL

Example: detect the sequence `101`.

```verilog
module sequence_detector (
    input  logic clk,
    input  logic reset,
    input  logic din,
    output logic detect
);

    typedef enum logic [1:0] {
        S0,
        S1,
        S2
    } state_t;

    state_t state, next_state;

    always_ff @(posedge clk) begin

        if (reset)
            state <= S0;
        else
            state <= next_state;

    end

    always_comb begin

        next_state = state;
        detect = 1'b0;

        case (state)

            S0: begin
                if (din)
                    next_state = S1;
                else
                    next_state = S0;
            end

            S1: begin
                if (din)
                    next_state = S1;
                else
                    next_state = S2;
            end

            S2: begin

                if (din) begin
                    detect = 1'b1;
                    next_state = S1;
                end
                else begin
                    next_state = S0;
                end

            end

            default:
                next_state = S0;

        endcase

    end

endmodule
```

This example allows overlapping detection.

---

# 92. Traffic Controller RTL

```verilog
module traffic_controller (
    input  logic clk,
    input  logic reset,
    input  logic timer_done,

    output logic red,
    output logic yellow,
    output logic green
);

    typedef enum logic [1:0] {
        RED,
        GREEN,
        YELLOW
    } state_t;

    state_t state, next_state;

    always_ff @(posedge clk) begin

        if (reset)
            state <= RED;
        else
            state <= next_state;

    end

    always_comb begin

        next_state = state;

        case (state)

            RED: begin
                if (timer_done)
                    next_state = GREEN;
            end

            GREEN: begin
                if (timer_done)
                    next_state = YELLOW;
            end

            YELLOW: begin
                if (timer_done)
                    next_state = RED;
            end

            default:
                next_state = RED;

        endcase

    end

    always_comb begin

        red = 1'b0;
        yellow = 1'b0;
        green = 1'b0;

        case (state)

            RED:
                red = 1'b1;

            GREEN:
                green = 1'b1;

            YELLOW:
                yellow = 1'b1;

            default:
                red = 1'b1;

        endcase

    end

endmodule
```

---

# 93. Vending Machine Design

A simplified vending machine can use:

```text
S0 = ₹0
S5 = ₹5
DISPENSE = Product delivery
```

Conceptual transition diagram:

```text
              coin5
       +---------------->
       |                 S5
       |                  |
       |                  | coin5
       |                  v
      S0                DISPENSE
       |
       | coin10
       v
    DISPENSE
```

A complete design can add:

- ₹5, ₹10, ₹20 inputs
- Product selection
- Change return
- Cancel
- Out-of-stock
- Invalid coin
- Error state

---

# 94. Illegal-State Handling

Example:

```verilog
always_comb begin

    next_state = state;

    case (state)

        IDLE:
            ...

        RUN:
            ...

        DONE:
            ...

        default:
            next_state = IDLE;

    endcase

end
```

This gives unexpected state values a defined recovery path.

---

# 95. FSM Verification

Verification should check:

### Reset

```text
Reset → Correct Initial State
```

### State transitions

```text
Current State + Input
        ↓
Correct Next State
```

### Outputs

```text
State/Input
    ↓
Correct Output
```

### Illegal states

```text
Illegal State
    ↓
Correct Recovery
```

### Timing

Verify that state changes occur at expected clock edges.

---

# 96. Testbench

A basic FSM testbench should:

1. Generate the clock.
2. Assert reset.
3. Release reset.
4. Apply inputs.
5. Wait for clock edges.
6. Observe state.
7. Observe outputs.
8. Test every state.
9. Test every transition.
10. Test corner cases.
11. Test error conditions.
12. Compare actual and expected behavior.

Clock generation:

```verilog
always #5 clk = ~clk;
```

---

# 97. Assertions

Assertions can automatically check FSM behavior.

Example:

```verilog
assert property (
    @(posedge clk)
    state == IDLE && start |=> state == RUN
);
```

Meaning:

```text
If the FSM is in IDLE
and start is asserted,
then on the next clock
the FSM should be in RUN.
```

Assertions are particularly valuable for larger controllers.

---

# 98. Waveform Analysis

Important waveform signals:

```text
CLK
RESET
INPUTS
CURRENT STATE
NEXT STATE
OUTPUTS
COUNTERS
CONTROL SIGNALS
```

Conceptual waveform:

```text
CLK
___/‾‾\___/‾‾\___/‾‾\___

RESET
‾‾‾\_______________

START
_______/‾‾‾\_______

STATE
IDLE | RUN | RUN | IDLE

BUSY
0    | 1   | 1   | 0
```

Important debugging question:

> Is `next_state` correct before the clock edge?

If yes but current state is wrong, inspect:

```text
State Register
Clock
Reset
```

If next state is wrong:

```text
Next-State Logic
```

If state is correct but output is wrong:

```text
Output Logic
```

---

# 99. GTKWave

GTKWave can be used to inspect simulation waveforms.

For FSM debugging, add:

```text
clk
reset
inputs
state
next_state
outputs
```

A typical simulation workflow is:

```text
RTL
 ↓
Icarus Verilog / simulator
 ↓
VCD waveform
 ↓
GTKWave
```

Waveforms are especially useful for detecting:

- Wrong transitions
- Missing reset
- One-cycle latency errors
- Incorrect Mealy outputs
- Counter/FSM synchronization problems

---

# 100. FSM Synthesis

FSM RTL is converted into physical hardware by synthesis.

Conceptually:

```text
FSM RTL
   ↓
Synthesis
   ↓
State Flip-Flops
+
Combinational Logic
```

The resulting hardware contains structures such as:

```text
Flip-Flops
AND gates
OR gates
NOT gates
MUXes
Decoders
```

Therefore:

```text
FSM = State Memory + Decision Logic
```

---

# 101. Yosys FSM Processing

Yosys can identify and optimize FSM structures.

A simplified flow can be:

```text
read_verilog -sv controller.s
hierarchy -top controller
proc
opt
fsm
opt
techmap
opt
```

The exact flow depends on the target technology.

Conceptually:

```text
RTL
 ↓
Processes
 ↓
Combinational + Sequential Logic
 ↓
FSM Optimization
 ↓
Technology Mapping
 ↓
Gate-Level Netlist
```

---

# 102. Gate-Level FSM

An FSM ultimately becomes flip-flops and combinational logic.

```text
                 +----------------+
Inputs --------->|                |
                 | Next-State     |
Current State -->| Logic          |
                 +-------+--------+
                         |
                         v
                      D inputs
                         |
                         v
                  +-------------+
CLK ------------->| Flip-Flops  |
                  +------+------+
                         |
                         v
                   Current State
```

---

# 103. FPGA Implementation

FPGAs contain:

- LUTs
- Flip-flops
- Routing resources
- Clock networks

FSMs are implemented using these resources.

One-hot encoding can often be effective on FPGAs because LUT-based logic can decode individual state bits efficiently.

However, the synthesis tool may automatically select an appropriate implementation.

Always verify actual:

```text
Timing
Area
Power
```

instead of assuming one encoding is always best.

---

# 104. ASIC Implementation

ASIC implementation considers:

- Standard cells
- Flip-flops
- Area
- Timing
- Power
- Clock tree
- Reset architecture
- Reliability

Binary encoding may reduce the number of flip-flops.

One-hot encoding may simplify logic but require more flip-flops.

The optimal encoding depends on the design and technology.

---

# 105. Common FSM Mistakes

## Mistake 1: No reset state

An FSM should have a known initial state.

## Mistake 2: Missing transitions

Every valid input condition should have defined behavior.

## Mistake 3: Missing default handling

Unexpected states should have defined behavior when required.

## Mistake 4: Incomplete combinational assignments

This can cause unintended latch inference.

## Mistake 5: Wrong assignment operator

Sequential logic:

```verilog
<=
```

Combinational logic:

```verilog
=
```

## Mistake 6: Confusing Moore and Mealy

Remember:

```text
Moore = State
Mealy = State + Input
```

## Mistake 7: Ignoring glitches

Mealy outputs can be affected directly by input transitions.

## Mistake 8: Ignoring illegal states

Unexpected state values should have an appropriate recovery strategy.

## Mistake 9: Testing only the normal path

Test reset, every state, every transition, boundaries, invalid inputs, and error conditions.

## Mistake 10: Too many states

Check whether states can be combined.

## Mistake 11: Unnecessary complexity

Simplify conditions and transitions where possible.

## Mistake 12: Forgetting state timing

A synchronous FSM normally changes state at the active clock edge.

---

# 106. FSM Debugging

Use this sequence:

```text
1. Check Clock
       ↓
2. Check Reset
       ↓
3. Check Inputs
       ↓
4. Check Current State
       ↓
5. Check Next State
       ↓
6. Check State Transition
       ↓
7. Check Outputs
```

### Case 1: Current state is wrong

Check:

```text
Clock
Reset
State Register
```

### Case 2: Next state is wrong

Check:

```text
Next-State Logic
```

### Case 3: State is correct but output is wrong

Check:

```text
Output Logic
```

### Case 4: Output changes unexpectedly

Check:

```text
Combinational paths
Mealy logic
Glitches
Input timing
```

---

# 107. Design Checklist

## Specification

- [ ] Requirements understood
- [ ] Inputs identified
- [ ] Outputs identified
- [ ] Initial state identified
- [ ] Error conditions identified

## State Design

- [ ] All states identified
- [ ] State diagram created
- [ ] State table created
- [ ] All transitions defined
- [ ] Moore/Mealy selected
- [ ] State encoding selected
- [ ] Illegal states considered

## RTL

- [ ] State register implemented
- [ ] Next-state logic implemented
- [ ] Output logic implemented
- [ ] Reset implemented
- [ ] Default assignments included
- [ ] Default state handled
- [ ] Correct assignment operators used
- [ ] No unintended latches

## Verification

- [ ] Testbench created
- [ ] Clock tested
- [ ] Reset tested
- [ ] Every state tested
- [ ] Every transition tested
- [ ] Outputs tested
- [ ] Corner cases tested
- [ ] Error cases tested
- [ ] Assertions added where useful
- [ ] Waveforms inspected

## Synthesis

- [ ] RTL synthesized
- [ ] FSM structure checked
- [ ] No unintended latches
- [ ] No combinational loops
- [ ] Timing checked
- [ ] Area checked
- [ ] Power considered where required

---

# 108. Interview Questions

## Fundamentals

1. What is an FSM?
2. Why are FSMs required?
3. What is a state?
4. What is a state transition?
5. What is current state?
6. What is next state?
7. What is a state register?
8. What is next-state logic?
9. What is output logic?
10. How is an FSM related to sequential logic?

## Moore and Mealy

11. What is a Moore machine?
12. What is a Mealy machine?
13. What is the difference between Moore and Mealy machines?
14. Which machine's output depends only on state?
15. Which machine's output depends on state and input?
16. Which machine can respond directly to input changes?
17. Why can Mealy outputs glitch?
18. Why might a Moore machine require more states?
19. When would you prefer Moore over Mealy?
20. When would you prefer Mealy over Moore?

## State Encoding

21. What is state encoding?
22. What is binary encoding?
23. What is one-hot encoding?
24. What is Gray encoding?
25. What are the advantages of one-hot encoding?
26. Why is one-hot encoding often useful on FPGAs?
27. What are the disadvantages of one-hot encoding?
28. How many flip-flops are required for 16 binary-encoded states?
29. How many flip-flops are required for 16 one-hot states?
30. Why might a synthesis tool change FSM encoding?

## State Minimization

31. What is state minimization?
32. What are equivalent states?
33. What is an unreachable state?
34. What is an illegal state?
35. Why should illegal states be handled?
36. What is state recovery?

## Reset

37. Why does an FSM need reset?
38. What is synchronous reset?
39. What is asynchronous reset?
40. What is the difference between synchronous and asynchronous reset?

## RTL

41. How do you implement an FSM in SystemVerilog?
42. Why use `always_ff`?
43. Why use `always_comb`?
44. Why use nonblocking assignments in sequential logic?
45. Why use blocking assignments in combinational logic?
46. What is `typedef enum`?
47. What is the purpose of a `default` branch?
48. What causes unintended latches?
49. What is a three-process FSM?
50. What is a two-process FSM?
51. What is a one-process FSM?

## Timing

52. When does a synchronous FSM change state?
53. What is clock-to-Q delay?
54. What is setup time?
55. What is hold time?
56. What is the critical path in an FSM?
57. How can FSM timing be improved?

## Practical Design

58. Design a traffic light controller.
59. Design a vending machine.
60. Design an elevator controller.
61. Design a digital lock.
62. Design a sequence detector.
63. Design an overlapping sequence detector.
64. Design a non-overlapping sequence detector.
65. Design a UART controller.
66. Design a request/acknowledge controller.
67. Design a CPU controller.

## Verification

68. How do you verify an FSM?
69. What signals should be viewed in GTKWave?
70. How do you debug a stuck FSM?
71. How do assertions help FSM verification?
72. How do you test illegal states?
73. How do you verify every state transition?

---

# 109. Practice Problems

## Level 1 — Fundamentals

### Problem 1

Define:

```text
FSM
State
Input
Output
Transition
Current State
Next State
```

### Problem 2

Explain why combinational logic alone cannot implement a general sequential controller.

### Problem 3

Explain the difference between:

```text
Moore FSM
Mealy FSM
```

### Problem 4

Create a state diagram for:

```text
IDLE → RUN → DONE → IDLE
```

### Problem 5

Create a state table for a two-state controller:

```text
IDLE + start = 1 → RUN
RUN  + stop  = 1 → IDLE
```

---

## Level 2 — State Design

### Problem 6

How many flip-flops are required for:

```text
2 states
4 states
8 states
10 states
16 states
32 states
```

using binary encoding?

### Problem 7

How many flip-flops are required for the same states using one-hot encoding?

### Problem 8

Identify unreachable states in an FSM whose valid states are:

```text
000
001
010
011
```

when the state register has three bits.

### Problem 9

Explain how an illegal state can be recovered safely.

---

## Level 3 — Moore and Mealy

### Problem 10

Design a Moore FSM that detects:

```text
101
```

### Problem 11

Design a Mealy FSM that detects:

```text
101
```

### Problem 12

Compare the number of states required by your Moore and Mealy implementations.

### Problem 13

Design an overlapping sequence detector for:

```text
1101
```

### Problem 14

Design a non-overlapping sequence detector for:

```text
1101
```

---

## Level 4 — Practical Controllers

### Problem 15

Design a traffic light controller:

```text
RED → GREEN → YELLOW → RED
```

with a timer.

### Problem 16

Design a vending machine for a ₹15 product accepting:

```text
₹5
₹10
```

### Problem 17

Design an elevator controller for three floors.

### Problem 18

Design a digital lock with password:

```text
101101
```

### Problem 19

Design a washing machine controller:

```text
IDLE
FILL
WASH
RINSE
SPIN
DONE
```

### Problem 20

Design a UART transmitter controller.

---

# 110. Key Formulas

## Number of State Bits

For binary encoding:

```text
Nbits = ceil(log2(Nstates))
```

Example:

```text
Nstates = 10

Nbits = ceil(log2(10))
     = 4
```

Therefore four flip-flops are required for a 10-state binary encoding.

---

## One-Hot Encoding

```text
Nflip-flops = Nstates
```

For 10 states:

```text
10 flip-flops
```

---

## Timing

Simplified synchronous path:

```text
Tclk ≥ tCQ + tCOMB + tSETUP + tSKEW
```

Maximum frequency:

```text
Fmax ≈ 1 / Tclk
```

---

# 111. Important Concepts at a Glance

```text
FSM
│
├── States
│
├── Inputs
│
├── Outputs
│
├── Transitions
│
├── State Register
│
├── Next-State Logic
│
└── Output Logic
```

### Moore

```text
Output = Function(State)
```

### Mealy

```text
Output = Function(State, Input)
```

### Synchronous FSM

```text
State changes at clock edge
```

### State Register

```text
Stores current state
```

### Next-State Logic

```text
Determines future state
```

### Binary Encoding

```text
ceil(log2(N)) flip-flops
```

### One-Hot Encoding

```text
N flip-flops
```

### State Minimization

```text
Equivalent states → merge
```

### Illegal State

```text
Unexpected state → defined recovery
```

---

# 112. Complete FSM Design Flow

A complete real-world workflow is:

```text
                  REQUIREMENT
                       |
                       v
              Understand Behavior
                       |
                       v
                 Identify Inputs
                       |
                       v
                Identify Outputs
                       |
                       v
                 Identify States
                       |
                       v
                 State Diagram
                       |
                       v
                  State Table
                       |
                       v
              Choose Moore / Mealy
                       |
                       v
                State Minimization
                       |
                       v
                 State Encoding
                       |
                       v
              Next-State Equations
                       |
                       v
                Output Equations
                       |
                       v
                    RTL
                       |
                       v
                  Simulation
                       |
                       v
                   Waveforms
                       |
                       v
                   Verification
                       |
                       v
                    Synthesis
                       |
                       v
              Gate-Level Netlist
                       |
                       v
              Timing / Area / Power
                       |
                       v
                 FPGA / ASIC
```

This flow connects theoretical FSM design with actual RTL and hardware implementation.

---

# 113. Summary

A Finite State Machine is a structured method for designing sequential control systems.

The key idea is:

```text
Current State
      +
     Input
      ↓
Next-State Logic
      ↓
Next State
      ↓
Clock
      ↓
Current State
```

An FSM contains:

```text
State Register
+
Next-State Logic
+
Output Logic
```

The two major FSM types are:

```text
Moore:
Output = Function(State)

Mealy:
Output = Function(State, Input)
```

Common state encodings are:

```text
Binary
One-Hot
Gray
```

A good FSM design process is:

```text
Specification
→ States
→ State Diagram
→ State Table
→ Encoding
→ RTL
→ Simulation
→ Verification
→ Synthesis
```

FSMs are fundamental to:

```text
Digital Electronics
RTL Design
FPGA Design
ASIC Design
Processor Design
Embedded Systems
Communication Protocols
Computer Architecture
VLSI Design
```

Understanding FSMs deeply is essential for becoming proficient in RTL and digital system design.

---

# 114. References

1. M. Morris Mano — *Digital Design*
2. Thomas L. Floyd — *Digital Fundamentals*
3. Stephen Brown and Zvonko Vranesic — *Fundamentals of Digital Logic with Verilog Design*
4. Samir Palnitkar — *Verilog HDL*
5. Michael D. Ciletti — *Advanced Digital Design with the Verilog HDL*
6. David Harris and Sarah Harris — *Digital Design and Computer Architecture*
7. Weste & Harris — *CMOS VLSI Design*
8. Patterson & Hennessy — *Computer Organization and Design*
9. IEEE SystemVerilog language references
10. Yosys documentation and RTL synthesis resources
