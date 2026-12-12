# Course visual plan

A figure belongs next to the first decision it helps the learner make. Place the prompt before the activity and explain the result after it. Use labeled gate shapes to trace connections, tables to compare discrete cases, waveforms to order events, and state arrows to show a conditional transition. Each image has alternate text and a nearby explanation that states the important result in words.

## Guided sequence

| Placement | Question the learner should be able to answer | Figure and activity |
| --- | --- | --- |
| [Start here · Your first circuit](start-here.md#your-first-circuit) | Which switch combinations light the lamp? | Place the AND symbol by the wire-reading steps. Predict 00 → 10 → 11 in the two-switch lab and compare with the truth table. |
| [Number Systems · First pass](../01_Number_Systems/README.md#first-pass) | What is the bit pattern worth, and where does a carry go? | Place the 8–4–2–1 weights beside the bit picker. Follow the worked carry SVG before predicting the stored result of 1111 + 1. |
| [Logic Gates · First pass](../03_Logic_Gates/README.md#first-pass) | How do AND, OR, XOR and NOT respond to these inputs? | Put worked gate symbols before the gate tester. Repeat the same inputs across gates, then trace the four-input terminal-count detector. |
| [Boolean Algebra · First pass](../02_Boolean_Algebra/README.md#first-pass) | How does one circuit become a row of a truth table? | Use the AND-to-OR circuit for both the worked rows and browser trace. Expose the intermediate wire X before Y. Contrast OR notation with binary addition here. |
| [Combinational Logic · First pass](../04_Combinational_Logic/README.md#first-pass) | Which data input is selected by S? How does that work for four bits? | Highlight the selected path through gate symbols just before the MUX exercise. Use the four-slice MUX schematic to follow the shared S and read the selected output bus before the counter example. |
| [Sequential Logic · First pass](../05_Sequential_Logic/README.md#first-pass) | When does Q take a new value? | Introduce D/Q/CLK and align the same event on three traces. Predict one between-edge change and one capture in the browser before tracing the counter register. |
| [Finite State Machines · First pass](../06_Finite_State_Machines/README.md#first-pass) | What will the controller remember after the next edge? | Trace the WAIT/DONE diagram and matching transition table before the controller lab. Then advance to the sequence detector as a second worked state machine. |
| [Timing Analysis · First pass](../07_Timing_Analysis/README.md#first-pass) | Does the data arrive before the deadline? | Align clock-to-Q, arrival, deadline and capture on the worked timeline. Change the period and logic delay in the setup lab, then read hold separately. |
| [Mini Projects · First pass](../08_Mini_Projects/README.md#first-pass) | Does the counter hold, increment, wrap and reset as predicted? | Offer a no-install clock stepper before Verilog. Place the expected table and annotated signal trace after the compile/run commands so students can compare the simulator trace. |

## Topic placement in the full reference

| Chapter | Reference placement and purpose |
| --- | --- |
| Number Systems | **Conversion** uses repeated division and four-bit hex grouping. **Binary Arithmetic** uses the worked carry from First pass. **Overflow** compares the same four bits under signed and unsigned interpretations. |
| Logic Gates | **AND Gate** introduces its symbol before the truth table. **Summary of Basic Gates** compares the standard symbol shapes. **NAND as Universal Gate** uses two NAND symbols to implement AND. **Logic Circuit from Boolean Expression** traces X from AND to OR. **Gate Delay** uses an inverter waveform and **CMOS Inverter** shows the transistor schematic. |
| Boolean Algebra | **Boolean Expression from Truth Table** links back to the worked intermediate wire and table. **NAND as Universal Gate** shows the tied-input inverter. **3-Variable K-Map** pairs the Gray-order table with a wraparound group. |
| Combinational Logic | **2:1 Multiplexer** puts the general schematic beside the selection table. **2-to-4 Decoder** pairs the standard-gate wiring with its one-hot table. **1-Bit Comparator** uses XNOR with two cases. **Half Adder**, **Full Adder** and **Ripple Carry Adder** progress from two output bits to a carry traced across stages. |
| Sequential Logic | **NOR SR Latch** shows cross-coupled gates and the set/hold trace. **D Latch** compares level and edge sampling using the same input. **D Flip-Flop** isolates two captures, and **Counter Design** shows the register feeding its own next-value computation. |
| Finite State Machines | **Basic FSM Architecture** separates state storage, next-state logic and output logic. **Overlapping Sequence Detector** aligns five input steps with the transition table and state arrows so the reused bit is visible. |
| Timing Analysis | **Setup Time** introduces the shaded setup and hold windows. **Launch and Capture Flip-Flops** connects the clocked registers through logic. **Setup Timing Example** contrasts pass and fail on the same time scale. **Hold Time** compares the earliest post-edge transition against a marked hold deadline. |
| Mini Projects | **Compare the expected trace** marks reset, hold and rollover. The Verilog source and testbench use the same controls and expected values as the chapter activities. |

For additional topics, extend the closest existing figure when the new term describes the same circuit or trace. Keep direct links back to the first explanation. Detailed definitions, applications and interview lists can be read after the relevant worked example.

## Feedback applied during review

- Learner got from binary addition to Boolean OR without a notation cue. The Boolean activity now distinguishes the two meanings of the plus sign.
- Learner saw four-bit counter values after a one-bit MUX diagram. The chapter now explains the shared select and the four bit slices before the counter example.
- Learner met D, Q and the clock edge before tracing a flip-flop. The first pass now defines the pins and lets the learner apply between-edge and rising-edge events.
- Learner hit an overlapping detector before understanding a state arrow. The first FSM exercise now uses WAIT/DONE and follows it with the 10101 trace.
- The timing explanation named exact delays without a matching scale. The new figure and exercise use the same values.
- The project started with tool commands and the hold event was outside the displayed excerpt. The project now has a browser exercise, two ready-to-use source files, and a note about the earlier hold check.
