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
