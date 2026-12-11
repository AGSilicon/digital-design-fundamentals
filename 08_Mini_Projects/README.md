# Mini Projects

## Build a 4-bit counter

The counter samples `reset` and `enable` on each rising clock edge. Reset has priority. When enabled, the counter advances modulo 16, wrapping from 15 to 0.

| Reset | Enable | Count after rising edge |
| --- | --- | --- |
| 1 | Either | 0 |
| 0 | 0 | Previous count |
| 0 | 1 | (Previous count + 1) modulo 16 |

### Design

Save as `counter.v`.

```verilog
module counter(
    input wire clk,
    input wire reset,
    input wire enable,
    output reg [3:0] count
);
    always @(posedge clk) begin
        if (reset)
            count <= 4'd0;
        else if (enable)
            count <= count + 4'd1;
    end
endmodule
```

The 4-bit width naturally discards the carry when adding 1 to 15. Predict the next value before stepping through each rising edge.

### Self-checking testbench

Save as `counter_tb.v`. Change the inputs at the falling edge and check the outputs one time unit after the rising edge. This leaves the nonblocking assignment time to update the count.

```verilog
`timescale 1ns/1ps
module counter_tb;
    reg clk = 0;
    reg reset = 0;
    reg enable = 0;
    wire [3:0] count;
    integer step;

    counter dut(.clk(clk), .reset(reset), .enable(enable), .count(count));
    always #5 clk = ~clk;

    task check_edge;
        input reset_value;
        input enable_value;
        input [3:0] expected;
        begin
            @(negedge clk);
            reset = reset_value;
            enable = enable_value;
            @(posedge clk);
            #1;
            if (count !== expected)
                $fatal(1, "Expected %0d, got %0d at %0t", expected, count, $time);
        end
    endtask

    initial begin
        $dumpfile("counter.vcd");
        $dumpvars(0, counter_tb);

        check_edge(1, 1, 4'd0);
        check_edge(0, 1, 4'd1);
        check_edge(0, 0, 4'd1);
        for (step = 2; step <= 15; step = step + 1)
            check_edge(0, 1, step[3:0]);
        check_edge(0, 1, 4'd0);
        check_edge(0, 1, 4'd1);
        check_edge(1, 1, 4'd0);
        $display("PASS: reset, enable, hold and wraparound");
        $finish;
    end
endmodule
```

### Run and inspect the waveform

```sh
iverilog -g2012 -s counter_tb -o counter.vvp counter.v counter_tb.v
vvp counter.vvp
gtkwave counter.vcd
```

In GTKWave, add `clk`, `reset`, `enable` and `count` to the trace. Look for the hold at 1, the rollover from 15 to 0, and the final reset while enable remains high.

### Extend the design

- Change the counter to wrap at 9. Update the testbench to demonstrate that 9 is followed by 0.
- Add an up/down input. Verify rollover from 15 to 0 when counting up and from 0 to 15 when counting down.
