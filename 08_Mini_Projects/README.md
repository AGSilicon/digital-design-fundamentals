# Mini Projects

## First pass

Use the skills together. [Read the count bits](../01_Number_Systems/README.md), [trace the MUX](../04_Combinational_Logic/README.md#20-21-multiplexer), then [follow the register at each edge](../05_Sequential_Logic/README.md#64-counter-design). The testbench below checks that the counter resets, increments, holds and wraps.

Before running it, predict one rising edge with `count = 15`, reset = 0 and enable = 1. Compare your prediction with the expected trace below.

<details>
<summary>Check your prediction</summary>

The incrementer produces 0 in four bits. Enable selects that value, and the register stores 0 at the rising edge. When enable is 0, the register keeps 15 instead.

</details>

### Simulate in your browser

Start at 14. Use enable = 1 for two rising edges. Then try enable = 0 while count is 0, and try reset = 1 with enable = 1. After checking each result, predict another edge with your own inputs.

<div data-digital-lab="counter"></div>

The browser exercise models the same reset, enable and wraparound rules as the Verilog below. On paper you can use the same rules and compare with the trace after the commands.

## Build a 4-bit counter

The counter samples `reset` and `enable` on each rising clock edge. Reset has priority. When enabled, the counter advances modulo 16, wrapping from 15 to 0.

| Reset | Enable | Count after rising edge |
| --- | --- | --- |
| 1 | Either | 0 |
| 0 | 0 | Previous count |
| 0 | 1 | (Previous count + 1) modulo 16 |

### Design

Open or save [counter.v](counter.v). The module is the design under test. Its inputs arrive from the outside, and its output `count` remembers the current value.

```verilog
always @(posedge clk) begin
    if (reset)
        count <= 4'd0;
    else if (enable)
        count <= count + 4'd1;
end
```

- `posedge clk` means a rising edge.
- `4'd0` means decimal zero written in four bits.
- `<=` schedules a register update. Values read on the right-hand side come from before the update.
- With reset and enable both low, the register holds its previous count. The four-bit width naturally discards the carry when adding 1 to 15.

### Self-checking testbench

Open or save [counter_tb.v](counter_tb.v) in the same folder. The testbench changes the inputs at a falling edge and checks the result one time unit after the next rising edge. That gives the scheduled register update time to take effect. It stops if the count differs from its prediction.

### Run and inspect the waveform

With Icarus Verilog installed, run these commands from the folder containing both files.

1. Compile the design and testbench.

    ```sh
    iverilog -g2012 -s counter_tb -o counter.vvp counter.v counter_tb.v
    ```

2. Run the simulation.

    ```sh
    vvp counter.vvp
    ```

    Look for `PASS: reset, enable, hold and wraparound`. The run also writes `counter.vcd`, a file of signal changes over time.

3. If GTKWave is available, open the recorded signals.

    ```sh
    gtkwave counter.vcd
    ```

### Compare the expected trace

Read count immediately after each rising edge. These are the final five checked edges in the testbench. The labels under the waveform give the count after each edge.

![Clock, reset, enable and count-bit waveforms show 14, 15, 0, 1 and then reset to 0](../images/counter-project-trace.svg)

| Rising edge | Reset | Enable | Count before edge | Count after edge |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 13 | 14 |
| 2 | 0 | 1 | 14 | 15 |
| 3 | 0 | 1 | 15 | 0 |
| 4 | 0 | 1 | 0 | 1 |
| 5 | 1 | 1 | 1 | 0 |

The hold at count 1 is checked earlier in the testbench. This earlier excerpt shows the four edges from initial reset through the hold.

![The first four checked edges show reset to 0, increment to 1, hold at 1, and increment to 2](../images/lesson-counter-checks.svg)

In GTKWave, add `clk`, `reset`, `enable` and `count` to the trace. Look for the hold at 1, the rollover from 15 to 0, and the final reset while enable remains high.

### Extend the design

- Change the counter to wrap at 9. Update the testbench to demonstrate that 9 is followed by 0.
- Add an up/down input. Verify rollover from 15 to 0 when counting up and from 0 to 15 when counting down.
