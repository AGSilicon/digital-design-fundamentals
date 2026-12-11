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
    graph("mux-gates", """
      rankdir=LR
      d0 [label="D₀", shape=plaintext, style=""]
      d1 [label="D₁", shape=plaintext, style=""]
      s [label="S", shape=plaintext, style=""]
      inv [label="NOT"]
      a [label="AND"]
      b [label="AND"]
      join [label="OR"]
      y [label="Y", shape=plaintext, style=""]
      d0 -> a
      s -> inv -> a
      s -> b
      d1 -> b
      a -> join
      b -> join
      join -> y
    """)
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
