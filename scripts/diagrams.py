"""Regenerate course SVGs with Graphviz and schemdraw==0.21."""

from html import escape
from pathlib import Path
import subprocess

import schemdraw
import schemdraw.elements as elements
import schemdraw.logic as logic

IMAGES = Path(__file__).resolve().parents[1] / "images"
schemdraw.use("svg")
schemdraw.config(fontsize=15, color="#15334a", bgcolor="white")


def graph(name, body):
    source = f"""
digraph {{
    graph [bgcolor="white", pad=0.25, ranksep=0.45, nodesep=0.4]
    node [shape=box, style="rounded,filled", fillcolor="#e9f7f4", color="#167267",
          fontname="DejaVu Sans", fontsize=13, margin="0.18,0.12"]
    edge [color="#34556a", fontname="DejaVu Sans", fontsize=11]
    {body}
}}
"""
    subprocess.run(["dot", "-Tsvg", "-o", str(IMAGES / f"{name}.svg")],
                   input=source, text=True, check=True)


def gates():
    symbols = [
        ("AND", logic.And), ("OR", logic.Or), ("NOT", logic.Not),
        ("NAND", logic.Nand), ("NOR", logic.Nor), ("XOR", logic.Xor),
        ("XNOR", logic.Xnor), ("Buffer", logic.Buf),
    ]
    with schemdraw.Drawing(show=False, file=IMAGES / "gate-symbols.svg"):
        for index, (name, symbol) in enumerate(symbols):
            gate = symbol().right().at((index % 2 * 4, -(index // 2) * 1.8)).label(name, loc="top")
            if name in {"NOT", "Buffer"}:
                elements.Label().at(gate.start).label("A", loc="left")
            else:
                elements.Label().at(gate.in1).label("A", loc="left")
                elements.Label().at(gate.in2).label("B", loc="left")
            elements.Label().at(gate.end).label("Y", loc="right")


def and_gate():
    with schemdraw.Drawing(show=False, file=IMAGES / "and-gate.svg"):
        gate = logic.And().right().at((0, 0))
        for label, pin in (("A", gate.in1), ("B", gate.in2)):
            elements.Line().at((-0.7, pin.y)).to(pin)
            elements.Label().at((-0.95, pin.y)).label(label, ofst=(0, 0))
        elements.Line().at(gate.end).right().length(0.7).label("Y", loc="right")


def multiplexer():
    with schemdraw.Drawing(show=False, file=IMAGES / "mux-gates.svg"):
        upper = logic.And().right().at((3.6, 1.2))
        lower = logic.And().right().at((3.6, -1.2))
        combine = logic.Or().right().at((6.5, 0))
        inverter = logic.Not().right().length(1.45).anchor("start").at((1.15, upper.in2.y))

        top_wire_y = upper.in1.y + 0.6
        elements.Line().at((0, top_wire_y)).to((upper.in1.x - 0.35, top_wire_y))
        elements.Line().to((upper.in1.x - 0.35, upper.in1.y))
        elements.Line().to(upper.in1)
        elements.Line().at((0, lower.in2.y)).to(lower.in2)
        for label, y in (("I₀", top_wire_y), ("S", 0), ("I₁", lower.in2.y)):
            elements.Label().at((-0.27, y)).label(label, ofst=(0, 0))

        junction = (0.72, 0)
        elements.Line().at((0, 0)).to(junction)
        elements.Dot().at(junction)
        elements.Line().at(junction).to((junction[0], inverter.start.y))
        elements.Line().to(inverter.start)
        elements.Line().at(inverter.end).to(upper.in2)
        elements.Label().at((2.95, upper.in2.y - 0.28)).label("S′", ofst=(0, 0))
        elements.Line().at(junction).to((junction[0], lower.in1.y))
        elements.Line().to(lower.in1)

        for gate, pin in ((upper, combine.in1), (lower, combine.in2)):
            bend_x = (gate.end.x + pin.x) / 2
            elements.Line().at(gate.end).to((bend_x, gate.end.y))
            elements.Line().to((bend_x, pin.y))
            elements.Line().to(pin)
        elements.Line().at(combine.end).right().length(0.5).label("Y", loc="right")


def half_adder():
    with schemdraw.Drawing(show=False, file=IMAGES / "half-adder.svg"):
        total = logic.Xor().right().at((0, 0)).label("XOR", loc="top")
        carry = logic.And().right().at((0, -1.65)).label("AND", loc="top")
        for pin, name, x in [("in1", "A", -1.1), ("in2", "B", -0.55)]:
            top = getattr(total, pin)
            bottom = getattr(carry, pin)
            elements.Line().at(top).to((x, top.y))
            elements.Dot()
            elements.Line().to((x, bottom.y))
            elements.Line().to(bottom)
            elements.Line().at((x, top.y)).up().length(0.55).label(name, loc="top")
        elements.Line().at(total.end).right().length(0.45).label("Sum", loc="right")
        elements.Line().at(carry.end).right().length(0.45).label("Carry", loc="right")


def wire(start, *points):
    elements.Line().at(start).to(points[0])
    for point in points[1:]:
        elements.Line().to(point)


def input_wire(pin, name, x):
    wire((x, pin.y), pin)
    elements.Label().at((x - 0.33, pin.y)).label(name, ofst=(0, 0))


def output_wire(pin, name):
    elements.Line().at(pin).right().length(0.55).label(name, loc="right")


def and_or():
    with schemdraw.Drawing(show=False, file=IMAGES / "and-or.svg"):
        product = logic.And().right().at((0, 0.25))
        total = logic.Or().right().at((3, 0))
        input_wire(product.in1, "A", -1)
        input_wire(product.in2, "B", -1)
        wire((-1, -0.68), (2.5, -0.68), (2.5, total.in2.y), total.in2)
        elements.Label().at((-1.33, -0.68)).label("C", ofst=(0, 0))
        wire(product.end, total.in1)
        elements.Label().at((2.44, 0.52)).label("X", ofst=(0, 0))
        output_wire(total.end, "Y")


def terminal_count():
    with schemdraw.Drawing(show=False, file=IMAGES / "terminal-count.svg"):
        gate = logic.And(inputs=4).right().at((0, 0))
        for number, bit in enumerate("₃₂₁₀", start=1):
            input_wire(getattr(gate, f"in{number}"), f"Q{bit}", -0.85)
        output_wire(gate.end, "Count = 15")


def nand_and():
    with schemdraw.Drawing(show=False, file=IMAGES / "nand-and.svg"):
        first = logic.Nand().right().at((0, 0))
        second = logic.Nand().right().at((3.65, 0))
        input_wire(first.in1, "A", -0.8)
        input_wire(first.in2, "B", -0.8)
        branch = (2.95, 0)
        wire(first.end, branch)
        elements.Dot().at(branch)
        for pin in (second.in1, second.in2):
            wire(branch, (branch[0], pin.y), pin)
        output_wire(second.end, "Y")


def full_adder():
    with schemdraw.Drawing(show=False, file=IMAGES / "full-adder.svg"):
        parity = logic.Xor().right().at((0, 1.65))
        total = logic.Xor().right().at((3.6, 1.9))
        transfer = logic.And().right().at((3.6, -0.2))
        generate = logic.And().right().at((0, -1.65))
        carry = logic.Or().right().at((6.8, -0.95))

        for top, bottom, name, x in [
            (parity.in1, generate.in1, "A", -1.5),
            (parity.in2, generate.in2, "B", -0.65),
        ]:
            junction = (x, top.y)
            wire((x, 2.7), junction, (x, bottom.y), bottom)
            wire(junction, top)
            elements.Dot().at(junction)
            elements.Label().at((x, 2.99)).label(name, ofst=(0, 0))

        x_junction = (2.35, total.in2.y)
        wire(parity.end, x_junction, total.in2)
        wire(x_junction, (x_junction[0], transfer.in1.y), transfer.in1)
        elements.Dot().at(x_junction)

        cin_x = 3.03
        cin_junction = (cin_x, total.in1.y)
        wire((cin_x, 2.7), cin_junction, total.in1)
        wire(cin_junction, (cin_x, transfer.in2.y), transfer.in2)
        elements.Dot().at(cin_junction)
        elements.Label().at((cin_x, 2.99)).label("Cᵢₙ", ofst=(0, 0))

        wire(transfer.end, (6.2, transfer.end.y), (6.2, carry.in1.y), carry.in1)
        wire(generate.end, (6.2, generate.end.y), (6.2, carry.in2.y), carry.in2)
        output_wire(total.end, "Sum")
        output_wire(carry.end, "Cₒᵤₜ")


def nor_latch():
    with schemdraw.Drawing(show=False, file=IMAGES / "nor-sr-latch.svg"):
        q = logic.Nor().right().at((0, 1.35))
        q_bar = logic.Nor().right().at((0, -1.35))
        input_wire(q.in1, "R", -1.45)
        input_wire(q_bar.in2, "S", -1.45)
        for source, destination, label in [(q, q_bar.in1, "Q"), (q_bar, q.in2, "Q̅")]:
            junction = (2.8, source.end.y)
            wire(source.end, junction)
            elements.Dot().at(junction)
            wire(junction, (-0.55, destination.y), destination)
            output_wire(junction, label)


def cmos_inverter():
    with schemdraw.Drawing(show=False, file=IMAGES / "cmos-inverter.svg"):
        pmos = elements.PMos().at((0, 2.45))
        nmos = elements.NMos().at((0, 0))
        drain_junction = (0, 0.39)
        wire(pmos.drain, drain_junction, nmos.drain)
        elements.Dot().at(drain_junction)
        elements.Line().at(drain_junction).right().length(1.15).label("Y", loc="right")
        elements.Line().at(pmos.source).up().length(0.42).label("VDD", loc="top")
        elements.Ground().at(nmos.source)
        gate_junction = (-1.44, 0.39)
        wire((-2.11, gate_junction[1]), gate_junction)
        elements.Label().at((-2.43, gate_junction[1])).label("A", ofst=(0, 0))
        elements.Dot().at(gate_junction)
        for gate in (pmos, nmos):
            wire(gate_junction, (gate_junction[0], gate.gate.y), gate.gate)
        elements.Label().at((0.75, 1.62)).label("PMOS", ofst=(0, 0))
        elements.Label().at((0.75, -0.84)).label("NMOS", ofst=(0, 0))


def decoder():
    with schemdraw.Drawing(show=False, file=IMAGES / "decoder-2-to-4.svg"):
        for row, (a, b) in enumerate([("A′", "B′"), ("A′", "B"), ("A", "B′"), ("A", "B")]):
            gate = logic.And().at((3.2, -1.1 * row)).right()
            input_wire(gate.in1, a, 2.45)
            input_wire(gate.in2, b, 2.45)
            output_wire(gate.end, f"Y{'₀₁₂₃'[row]}")
        for row, label in enumerate(("A", "B")):
            inverter = logic.Not().right().length(1.25).anchor("start").at((-0.9, -0.9 - 1.45 * row))
            input_wire(inverter.start, label, -1.5)
            output_wire(inverter.end, label + "′")


def waveform(name, traces, ticks=(), bands=(), edges=()):
    """Each trace gives (time, value) samples held until the following sample."""
    end = max(points[-1][0] for _, points in traces)
    left, right = 100, 660
    height = 82 + 59 * len(traces)

    def x(time):
        return left + (right - left) * time / end

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 {height}">',
        '<rect width="100%" height="100%" rx="12" fill="white"/>',
        '<g font-family="DejaVu Sans,sans-serif" font-size="14" fill="#15334a">',
    ]
    for start, stop, label in bands:
        parts.append(f'<rect x="{x(start)}" y="35" width="{x(stop)-x(start)}" height="{height-86}" fill="#fbe9b5"/>')
        parts.append(f'<text x="{x((start+stop)/2)}" y="24" text-anchor="middle">{escape(label)}</text>')
    for time in edges:
        parts.append(f'<path d="M{x(time)} 36 V{height-48}" stroke="#967249" stroke-dasharray="5 4"/>')
    for row, (label, points) in enumerate(traces):
        base = 73 + 59 * row
        parts.append(f'<text x="22" y="{base-7}">{escape(label)}</text>')
        path = f"M{x(points[0][0])} {base - 22 * points[0][1]}"
        for time, value in points[1:]:
            path += f" H{x(time)} V{base - 22 * value}"
        parts.append(f'<path d="{path}" fill="none" stroke="#057366" stroke-width="3"/>')
    axis = height - 37
    parts.append(f'<path d="M{left} {axis} H{right}" stroke="#34556a"/>')
    for time, label in ticks:
        parts.append(f'<path d="M{x(time)} {axis-4} v8" stroke="#34556a"/>')
        parts.append(f'<text x="{x(time)}" y="{axis+22}" text-anchor="middle">{escape(label)}</text>')
    parts.append("</g></svg>")
    (IMAGES / f"{name}.svg").write_text("\n".join(parts), encoding="utf-8")


def main():
    and_or()
    terminal_count()
    nand_and()
    nor_latch()
    cmos_inverter()
    full_adder()
    decoder()
    graph("ripple-carry", """
      rankdir=LR
      c0 [label="C₀", shape=plaintext, style=""]
      s0 [label="Bit 0 full adder"]
      s1 [label="Bit 1 full adder"]
      s2 [label="Bit 2 full adder"]
      s3 [label="Bit 3 full adder"]
      out [label="C₄", shape=plaintext, style=""]
      c0 -> s0
      s0 -> s1 [label="C₁"]
      s1 -> s2 [label="C₂"]
      s2 -> s3 [label="C₃"]
      s3 -> out
    """)
    graph("counter-feedback", """
      rankdir=LR
      reg [label="4-bit register"]
      inc [label="+1 incrementer"]
      sel [label="Enable MUX"]
      rst [label="Reset MUX"]
      clk [label="Clock ↑", shape=plaintext, style=""]
      out [label="Count", shape=plaintext, style=""]
      zero [label="0000", shape=plaintext, style=""]
      enable [label="Enable", shape=plaintext, style=""]
      reset [label="Reset", shape=plaintext, style=""]
      enable -> sel [label="Select"]
      reset -> rst [label="Select"]
      reg -> inc [label="Q"]
      inc -> sel [label="1"]
      reg -> sel [label="0"]
      sel -> rst [label="0"]
      zero -> rst [label="1"]
      rst -> reg [label="D", constraint=false]
      clk -> reg
      reg -> out
    """)
    graph("fsm-architecture", """
      rankdir=LR
      input [label="Inputs", shape=plaintext, style=""]
      next [label="Next-state logic"]
      reg [label="State register"]
      output [label="Output logic"]
      y [label="Outputs", shape=plaintext, style=""]
      input -> next
      next -> reg [label="Next state"]
      reg -> next [label="Current state", constraint=false]
      reg -> output [label="Current state"]
      output -> y
      input -> output [label="Mealy only", style=dashed]
    """)
    graph("wait-done-fsm", """
      rankdir=LR
      reset [label="Reset", shape=plaintext, style=""]
      wait [label="WAIT"]
      done [label="DONE"]
      reset -> wait
      wait -> wait [label="Count ≠ 15"]
      wait -> done [label="Count = 15"]
      done -> done [label="Until reset"]
    """)
    waveform("latch-vs-dff", [
        ("CLK / EN", [(0, 0), (2, 1), (6, 0), (8, 1), (12, 0)]),
        ("D", [(0, 0), (1, 1), (4, 0), (7, 1), (10, 0), (12, 0)]),
        ("Latch Q", [(0, 0), (2, 1), (4, 0), (8, 1), (10, 0), (12, 0)]),
        ("DFF Q", [(0, 0), (2, 1), (12, 1)]),
    ], ticks=[(2, "edge 1"), (6, "latch closes"), (8, "edge 2"), (12, "time →")], edges=[2, 6, 8])
    waveform("counter-project-trace", [
        ("CLK", [(0, 0), (1, 1), (2, 0), (3, 1), (4, 0), (5, 1),
                 (6, 0), (7, 1), (8, 0), (9, 1), (10, 1)]),
        ("Reset", [(0, 0), (8, 1), (10, 1)]),
        ("Enable", [(0, 1), (10, 1)]),
        ("Count[3]", [(0, 1), (5, 0), (10, 0)]),
        ("Count[2]", [(0, 1), (5, 0), (10, 0)]),
        ("Count[1]", [(0, 0), (1, 1), (5, 0), (10, 0)]),
        ("Count[0]", [(0, 1), (1, 0), (3, 1), (5, 0), (7, 1), (9, 0), (10, 0)]),
    ], ticks=[(1, "14"), (3, "15"), (5, "0"), (7, "1"), (9, "0")], edges=[1, 3, 5, 7, 9])
    waveform("setup-violation", [
        ("CLK", [(0, 0), (6, 1), (10, 1)]),
        ("D (pass)", [(0, 0), (3, 1), (10, 1)]),
        ("D (fail)", [(0, 0), (5.6, 1), (10, 1)]),
    ], ticks=[(4.5, "setup starts"), (6, "capture"), (10, "time →")],
        bands=[(4.5, 6, "setup")], edges=[4.5, 6])
    gates()
    half_adder()
    graph("binary-conversion", """
      input [label="Start with integer N ≥ 0"]
      divide [label="Divide N by 2\nRecord the remainder"]
      done [label="Quotient = 0?", shape=diamond]
      next [label="Use quotient as the new N"]
      read [label="Read remainders from last to first"]
      input -> divide -> done
      done -> next [label="No"]
      next -> divide
      done -> read [label="Yes"]
    """)
    and_gate()
    multiplexer()
    graph("mealy-101", """
      rankdir=LR
      reset [label="Reset", shape=plaintext, style=""]
      a [label="S₀\nno prefix"]
      b [label="S₁\nseen 1"]
      c [label="S₂\nseen 10"]
      reset -> a
      a -> a [label="0 / 0"]
      a -> b [label="1 / 0"]
      b -> b [label="1 / 0"]
      b -> c [label="0 / 0"]
      c -> a [label="0 / 0", constraint=false]
      c -> b [label="1 / 1", constraint=false]
    """)
    graph("timing-path", """
      rankdir=LR
      a [label="Launch FF"]
      b [label="Combinational logic"]
      c [label="Capture FF"]
      a -> b [label="Q"]
      b -> c [label="D"]
    """)
    waveform("d-flip-flop", [
        ("CLK", [(0, 0), (2, 1), (4, 0), (6, 1), (8, 0), (10, 0)]),
        ("D", [(0, 0), (1, 1), (3, 0), (7, 1), (10, 1)]),
        ("Q", [(0, 0), (2.3, 1), (6.3, 0), (10, 0)]),
    ], ticks=[(2, "edge 1"), (6, "edge 2"), (10, "time →")], edges=[2, 6])
    waveform("setup-hold-window", [
        ("CLK", [(0, 0), (5, 1), (9, 0), (10, 0)]),
        ("D", [(0, 0), (2, 1), (8, 0), (10, 0)]),
        ("Q", [(0, 0), (5.7, 1), (10, 1)]),
    ], ticks=[(3.5, "setup starts"), (5, "capture"), (6.2, "hold ends"), (10, "time →")],
        bands=[(3.5, 5, "setup"), (5, 6.2, "hold")], edges=[3.5, 5, 6.2])
    waveform("gate-delay", [
        ("A", [(0, 0), (2, 1), (7, 0), (10, 0)]),
        ("Y = ¬A", [(0, 1), (3, 0), (8, 1), (10, 1)]),
    ], ticks=[(2, "A ↑"), (3, "Y ↓"), (7, "A ↓"), (8, "Y ↑"), (10, "time →")],
        edges=[2, 3, 7, 8])


if __name__ == "__main__":
    main()
