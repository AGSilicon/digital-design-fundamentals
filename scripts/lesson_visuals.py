"""Generate the annotated SVG figures used in the lesson pages."""

from html import escape
from pathlib import Path


IMAGES = Path(__file__).resolve().parents[1] / "images"
INK = "#193249"
MUTED = "#435c6f"
GRID = "#b8c9d5"
PAPER = "#ffffff"
PALE = "#f0f5f9"
GREEN = "#087468"
GREEN_PALE = "#e2f3ef"
RED = "#a23f25"
RED_PALE = "#fff1eb"


class Figure:
    def __init__(self, slug, width, height, title, description):
        self.slug = slug
        self.width = width
        self.height = height
        self.title = title
        self.description = description
        self.elements = []
        self.rect(0, 0, width, height, PAPER, radius=14)

    def text(self, x, y, label, *, size=21, color=INK, anchor="middle", bold=False):
        weight = 700 if bold else 400
        self.elements.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(label))}</text>'
        )

    def rect(self, x, y, width, height, fill, *, stroke="none", radius=8):
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        )

    def path(self, commands, *, color=INK, width=2.5, fill="none", dashed=False):
        dash = ' stroke-dasharray="5 5"' if dashed else ""
        self.elements.append(
            f'<path d="{commands}" fill="{fill}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
        )

    def line(self, x1, y1, x2, y2, **style):
        self.path(f"M{x1} {y1} L{x2} {y2}", **style)

    def dot(self, x, y, *, color=INK, radius=4, filled=True):
        fill = color if filled else PAPER
        self.elements.append(
            f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" '
            f'stroke="{color}" stroke-width="2.5"/>'
        )

    def arrow(self, x1, y1, x2, y2, *, color=INK):
        self.line(x1, y1, x2, y2, color=color)
        direction = 1 if x2 > x1 else -1
        self.path(f"M{x2 - 8 * direction} {y2 - 5} L{x2} {y2} L{x2 - 8 * direction} {y2 + 5}", color=color)

    def heading(self, label):
        self.text(24, 38, label, anchor="start", size=24, bold=True)

    def save(self):
        body = "\n  ".join(self.elements)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" '
            f'height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" '
            f'aria-labelledby="title description">\n'
            f'  <title id="title">{escape(self.title)}</title>\n'
            f'  <desc id="description">{escape(self.description)}</desc>\n'
            f'  <g font-family="system-ui, sans-serif">\n  {body}\n  </g>\n</svg>\n'
        )
        (IMAGES / f"lesson-{self.slug}.svg").write_text(svg, encoding="utf-8")


def binary_carry():
    figure = Figure("binary-carry", 540, 343, "Binary addition with a carry",
                    "For 0111 plus 0001, carries travel left across three ones. The result is 1000.")
    figure.heading("Binary addition: 0111 + 0001")
    columns = [213, 296, 379, 462]
    for x, index in zip(columns, (3, 2, 1, 0)):
        figure.text(x, 73, f"bit {index}", size=16, color=MUTED)
    rows = [
        (113, "Carry in", "1110", GREEN, GREEN_PALE),
        (167, "A", "0111", INK, PALE),
        (211, "+ B", "0001", INK, PALE),
        (275, "Sum", "1000", INK, GREEN_PALE),
    ]
    for y, label, values, color, background in rows:
        figure.text(131, y, label, anchor="end", bold=True)
        for x, value in zip(columns, values):
            figure.rect(x - 28, y - 30, 56, 40, background)
            figure.text(x, y, value, size=24, color=color, bold=True)
    figure.line(151, 232, 503, 232)
    figure.arrow(460, 304, 213, 304, color=GREEN)
    figure.text(336, 331, "Work from right to left", size=17, color=GREEN, bold=True)
    figure.save()


def hex_groups():
    figure = Figure("hex-groups", 540, 235, "From binary to hex",
                    "Separate 10100111 into the four-bit groups 1010 and 0111. The groups become A and 7.")
    figure.heading("One hexadecimal digit per 4 bits")
    for x, bit_group, decimal, hexadecimal in ((137, "1010", "10", "A"), (403, "0111", "7", "7")):
        figure.rect(x - 114, 64, 228, 132, GREEN_PALE, stroke=GRID)
        figure.text(x, 106, bit_group, size=28, bold=True)
        figure.text(x, 141, f"decimal {decimal}", size=18, color=MUTED)
        figure.text(x, 177, f"hex {hexadecimal}", size=26, color=GREEN, bold=True)
    figure.text(270, 222, "1010 0111₂ = A7₁₆", bold=True)
    figure.save()


def kmap_group():
    figure = Figure("kmap-group", 540, 301, "K-map wraparound group",
                    "The first and last columns touch. The four marked ones have C=0; A and B vary. F is NOT C.")
    figure.heading("K-map: group the four corner 1s")
    columns = [160, 258, 356, 454]
    figure.text(50, 84, "A ↓", size=18)
    figure.text(50, 111, "BC →", size=18)
    for x, label in zip(columns, ("00", "01", "11", "10")):
        figure.text(x, 98, label, bold=True)
    for row, y in enumerate((144, 199)):
        figure.text(66, y + 8, row, bold=True)
        for index, x in enumerate(columns):
            corner = index in (0, 3)
            figure.rect(x - 47, y - 26, 94, 52, GREEN_PALE if corner else PALE,
                        stroke=GREEN if corner else GRID, radius=3)
            figure.text(x, y + 8, int(corner), color=GREEN if corner else INK, bold=True)
    figure.path("M112 145 H96 V245 H507 V145 H502", color=GREEN, dashed=True)
    figure.text(297, 277, "Wrap left to right. Only C stays 0.", size=19, color=GREEN, bold=True)
    figure.save()


def gate_symbol(figure, x, y, kind, *, color=INK):
    if kind == "AND":
        shape = f"M{x} {y-21} H{x+27} A21 21 0 0 1 {x+27} {y+21} H{x} Z"
        figure.path(shape, color=color, fill=PAPER)
        return x + 48
    if kind in ("OR", "XNOR"):
        shape = (
            f"M{x-6} {y-21} Q{x+30} {y-22} {x+51} {y} "
            f"Q{x+30} {y+22} {x-6} {y+21} Q{x+13} {y} {x-6} {y-21} Z"
        )
        figure.path(shape, color=color, fill=PAPER)
        if kind == "XNOR":
            figure.path(f"M{x-14} {y-21} Q{x+5} {y} {x-14} {y+21}", color=color)
            figure.dot(x + 57, y, color=color, filled=False, radius=5)
            return x + 62
        return x + 51
    if kind == "NOT":
        figure.path(f"M{x} {y-21} L{x+41} {y} L{x} {y+21} Z", color=color, fill=PAPER)
        figure.dot(x + 47, y, color=color, filled=False, radius=5)
        return x + 52
    raise ValueError(f"Unsupported gate {kind}")


def gate_read():
    figure = Figure("gate-read", 540, 371, "Read three gate symbols",
                    "With A=1 and B=0, AND outputs 0 and OR outputs 1. NOT takes only A, so its output is 0.")
    figure.heading("Same inputs, different gate rules")
    for y, name, output, note in [
        (98, "AND", 0, "Both inputs must be 1"),
        (195, "OR", 1, "At least one input must be 1"),
        (292, "NOT", 0, "Flip the single input"),
    ]:
        figure.rect(21, y - 41, 498, 81, PALE)
        figure.text(84, y + 7, name, bold=True)
        if name == "NOT":
            figure.text(174, y + 6, "1", bold=True)
            figure.line(190, y, 222, y)
        else:
            pin_x = 222 if name == "AND" else 230
            for offset, value in ((-11, 1), (11, 0)):
                figure.text(174, y + offset + 5, value, size=17, bold=True)
                figure.line(190, y + offset, pin_x, y + offset)
        right = gate_symbol(figure, 222, y, name)
        figure.line(right, y, 334, y, color=GREEN)
        figure.text(363, y + 6, f"Y = {output}", color=GREEN, size=18, bold=True)
        figure.text(274, y + 51, note, color=MUTED, size=17)
    figure.save()


def mux_trace():
    figure = Figure("mux-trace", 590, 284, "Trace a 2:1 MUX with select 1",
                    "I0 is zero; I1 is one. A selected value of one enables the lower AND, so Y is one.")
    figure.heading("MUX trace when S = 1")
    figure.text(102, 79, "I₀ = 0", anchor="end", bold=True)
    figure.text(102, 169, "S = 1", anchor="end", bold=True)
    figure.text(102, 231, "I₁ = 1", anchor="end", bold=True, color=GREEN)
    figure.path("M120 73 H280 V86 H300", color=MUTED)
    figure.path("M120 162 H157 V108 H193", color=MUTED)
    upper_start = gate_symbol(figure, 193, 108, "NOT", color=MUTED)
    figure.line(upper_start, 108, 300, 108, color=MUTED)
    figure.text(272, 139, "S′ = 0", size=16, color=MUTED)
    upper = gate_symbol(figure, 300, 97, "AND", color=MUTED)
    figure.path(f"M{upper} 97 H392 V151 H429", color=MUTED)
    figure.text(373, 87, "0", size=17, color=MUTED, bold=True)
    figure.path("M120 162 H157 V203 H300 M120 225 H300", color=GREEN, width=3.5)
    figure.dot(157, 162, color=GREEN)
    lower = gate_symbol(figure, 300, 214, "AND", color=GREEN)
    figure.path(f"M{lower} 214 H392 V173 H429", color=GREEN, width=3.5)
    figure.text(374, 236, "1", size=17, color=GREEN, bold=True)
    right = gate_symbol(figure, 422, 162, "OR", color=GREEN)
    figure.line(right, 162, 516, 162, color=GREEN, width=3.5)
    figure.text(578, 169, "Y = 1", color=GREEN, anchor="end", bold=True)
    figure.text(295, 267, "The lower AND passes I₁ to the OR gate.", color=GREEN, size=18, bold=True)
    figure.save()


def equality():
    figure = Figure("equality", 540, 250, "One-bit equality comparator",
                    "The XNOR produces one when both inputs are one and zero when its inputs differ.")
    figure.heading("An XNOR checks whether two bits match")
    for y, b, result, explanation in (
        (102, 1, 1, "match"),
        (187, 0, 0, "different"),
    ):
        for offset, label in ((-11, "A = 1"), (11, f"B = {b}")):
            figure.text(141, y + offset + 6, label, anchor="end", size=17, bold=True)
            figure.line(156, y + offset, 213, y + offset)
        right = gate_symbol(figure, 220, y, "XNOR")
        figure.line(right, y, 324, y)
        figure.text(348, y + 6, f"{result} · {explanation}", anchor="start", size=20,
                    color=GREEN if result else MUTED, bold=True)
    figure.save()


def digital_trace(figure, y, name, samples, *, color=GREEN):
    figure.text(85, y + 7, name, anchor="end", size=19, bold=True)
    start_x, initial = samples[0]
    commands = f"M{start_x} {y - 23 * initial}"
    for x, value in samples[1:]:
        commands += f" H{x} V{y - 23 * value}"
    figure.path(commands, color=color, width=3)


def sample_and_hold():
    figure = Figure("sample-and-hold", 540, 307, "Sample and hold in a flip-flop",
                    "At the first rising edge D is one, and at the next rising edge D is zero. "
                    "Q holds between edges even though D changes twice.")
    figure.heading("Read D at each rising clock edge")
    for x, label in ((170, "Sample 1"), (368, "Sample 0")):
        figure.line(x, 72, x, 242, color=GRID, dashed=True)
        figure.text(x, 65, label, color=MUTED, size=17, bold=True)
    digital_trace(figure, 109, "Clock", [(100, 0), (170, 1), (224, 0), (368, 1), (428, 0), (510, 0)])
    digital_trace(figure, 171, "D", [(100, 0), (130, 1), (210, 0), (260, 1), (325, 0), (510, 0)])
    digital_trace(figure, 231, "Q", [(100, 0), (175, 1), (373, 0), (510, 0)])
    figure.arrow(175, 254, 370, 254, color=GREEN)
    figure.text(272, 283, "Q holds 1 between the edges", color=GREEN, size=19, bold=True)
    figure.save()


def sequence_trace():
    figure = Figure("sequence-trace", 568, 358, "Trace an overlapping 101 sequence detector",
                    "Starting at S0, inputs 10101 reach S1, S2, S1, S2, S1. "
                    "Outputs are 0,0,1,0,1. The third input is reused.")
    figure.heading("Trace input 10101, one bit at a time")
    columns = [194, 274, 354, 434, 514]
    rows = [
        (110, "Input bit", "10101"),
        (166, "Before", ("S₀", "S₁", "S₂", "S₁", "S₂")),
        (222, "Detection", "00101"),
        (278, "After", ("S₁", "S₂", "S₁", "S₂", "S₁")),
    ]
    for step, x in enumerate(columns, 1):
        figure.text(x, 67, f"step {step}", size=16, color=MUTED)
    for y, label, values in rows:
        figure.text(140, y, label, size=20, anchor="end", bold=True)
        for index, (x, value) in enumerate(zip(columns, values)):
            highlight = (label == "Detection" and value == "1") or (label == "Input bit" and index == 2)
            figure.rect(x - 31, y - 31, 62, 43, GREEN_PALE if highlight else PALE, stroke=GRID)
            figure.text(x, y, value, color=GREEN if highlight else INK, bold=True)
    figure.text(284, 335, "Step 3 ends the first match and starts the next.", color=GREEN, size=19, bold=True)
    figure.save()


def timing_budget():
    figure = Figure("timing-budget", 580, 350, "Compare two register timing budgets",
                    "Data arrives at 7 ns in both cases. At period 10 ns, required time is 9 ns, giving +2 ns slack. "
                    "At period 7 ns, required time is 6 ns, giving -1 ns slack.")
    figure.heading("Same data delay, two clock periods")
    x_origin = 39
    scale = 49
    x_pos = lambda time: x_origin + scale * time

    for y, period, color, background in (
        (106, 10, GREEN, GREEN_PALE),
        (238, 7, RED, RED_PALE),
    ):
        required = period - 1
        arrival = 7
        slack = required - arrival
        figure.text(28, y - 26, f"{period} ns clock · slack {slack:+} ns", size=20,
                    color=color, anchor="start", bold=True)
        figure.rect(x_pos(required), y, scale, 38, background)
        figure.line(x_pos(0), y + 21, x_pos(period), y + 21, color=GRID)
        ticks = {0: "Launch", required: "Required", period: "Capture"}
        for time, label in ticks.items():
            x = x_pos(time)
            figure.line(x, y, x, y + 39, color=color if time else INK)
            figure.text(x, y + 59, str(time), color=MUTED, size=17)
            if time == required and period == 7:
                figure.text(x - 8, y + 81, label, anchor="end", size=16)
            elif time == period and period == 7:
                figure.text(x + 8, y + 81, label, anchor="start", size=16)
            elif time == required:
                figure.text(x - 6, y + 81, label, anchor="end", size=16)
            elif time == period:
                figure.text(x + 27, y + 81, label, anchor="end", size=16)
            else:
                figure.text(x, y + 81, label, size=15, anchor="start")
        clock_to_q_x = x_pos(1)
        figure.dot(clock_to_q_x, y + 21, color=INK, radius=4)
        figure.text(clock_to_q_x, y + 8, "Q updates", size=15)
        figure.text(clock_to_q_x, y + 59, "1", color=MUTED, size=17)
        arrival_x = x_pos(arrival)
        figure.dot(arrival_x, y + 21, color=color, radius=5)
        if period == 10:
            figure.text(arrival_x, y + 59, "7", color=MUTED, size=17)
            figure.text(arrival_x, y + 8, "Data arrives", size=16)
        else:
            figure.text(arrival_x + 15, y + 10, "Data arrives at 7", size=16, anchor="start")
    figure.save()


def counter_checks():
    figure = Figure("counter-checks", 588, 329, "Counter reset, increment and hold",
                    "Reset clears the count at edge 1. Enable increments to 1 at edge 2. "
                    "A low enable holds 1 at edge 3. Enable increments to 2 at edge 4.")
    figure.heading("Check four rising edges in the counter")
    edges = [139, 258, 377, 496]
    for index, x in enumerate(edges, 1):
        figure.line(x, 76, x, 246, color=GRID, dashed=True)
        figure.text(x, 66, f"edge {index}", size=17, color=MUTED)
    digital_trace(figure, 113, "Clock",
                  [(101, 0), (139, 1), (179, 0), (258, 1), (298, 0), (377, 1),
                   (417, 0), (496, 1), (536, 0), (569, 0)])
    digital_trace(figure, 163, "Reset", [(101, 1), (198, 0), (569, 0)])
    digital_trace(figure, 211, "Enable", [(101, 1), (340, 0), (457, 1), (569, 1)])
    figure.text(85, 249, "Count", size=19, anchor="end", bold=True)
    for x, count, label in zip(edges, "0112", ("Reset", "Increment", "Hold", "Increment")):
        figure.rect(x + 6, 228, 59, 36, GREEN_PALE)
        figure.text(x + 35, 253, count, color=GREEN, bold=True)
        figure.text(x + 29, 289, label, color=MUTED, size=16)
    figure.text(294, 316, "Observe count just after each edge.", size=17, bold=True)
    figure.save()




def four_bit_mux():
    figure = Figure("four-bit-mux", 540, 516, "Four one-bit MUX slices share select",
                    "Input 0 is 0011 and input 1 is 0100. S=1 selects input 1 on each of four slices, so Y=0100.")
    figure.heading("One select line controls all four bits")
    figure.text(26, 68, "I₀ = 0011   I₁ = 0100", anchor="start", size=19, bold=True)
    figure.text(490, 75, "S = 1", color=GREEN, size=20, bold=True)
    figure.line(490, 88, 490, 446, color=GREEN, width=3)
    for bit, (i0, i1) in enumerate(zip("0011", "0100")):
        y = 127 + bit * 93
        figure.text(32, y + 6, f"Bit {3-bit}", anchor="start", size=19, bold=True)
        figure.text(170, y - 8, f"I₀ = {i0}", anchor="end", size=18, color=MUTED)
        figure.text(170, y + 20, f"I₁ = {i1}", anchor="end", size=18, color=GREEN, bold=True)
        figure.line(188, y - 14, 254, y - 14, color=MUTED)
        figure.line(188, y + 14, 254, y + 14, color=GREEN, width=3)
        figure.path(f"M254 {y-32} L330 {y-21} V{y+21} L254 {y+32} Z", fill=PALE)
        figure.text(292, y + 6, "MUX", size=17, bold=True)
        figure.line(330, y, 377, y, color=GREEN, width=3)
        figure.text(434, y + 7, f"Y = {i1}", color=GREEN, size=22, anchor="end", bold=True)
        figure.path(f"M290 {y+27} V{y+40} H490", color=GREEN, width=3)
        figure.dot(490, y + 40, color=GREEN)
    figure.rect(23, 469, 494, 34, GREEN_PALE)
    figure.text(270, 492, "Collect Y from bit 3 to bit 0: 0100", color=GREEN, size=20, bold=True)
    figure.save()


def hold_budget():
    figure = Figure("hold-budget", 555, 323, "Compare two hold checks",
                    "The flip-flop captures at 0 ns and needs D to stay stable through 1 ns. "
                    "An input change at 0.5 ns fails; an input change at 1.5 ns passes.")
    figure.heading("Hold: how long must D stay stable?")
    figure.rect(167, 78, 144, 171, GREEN_PALE, radius=0)
    figure.text(239, 69, "Hold window", color=GREEN, size=17, bold=True)
    figure.line(167, 78, 167, 251, color=INK)
    figure.line(311, 78, 311, 251, color=GREEN, dashed=True)
    digital_trace(figure, 123, "Clock", [(99, 0), (167, 1), (522, 1)], color=INK)
    digital_trace(figure, 181, "D (fail)", [(99, 0), (239, 1), (522, 1)], color=RED)
    digital_trace(figure, 239, "D (pass)", [(99, 0), (383, 1), (522, 1)], color=GREEN)
    figure.dot(239, 169, color=RED, radius=4, filled=False)
    figure.dot(383, 227, color=GREEN, radius=4, filled=False)
    figure.text(257, 200, "0.5 ns", color=RED, size=17, anchor="end", bold=True)
    figure.text(388, 258, "1.5 ns", color=GREEN, size=17, bold=True)
    figure.text(167, 282, "Capture 0 ns", size=17, bold=True)
    figure.text(311, 282, "Deadline 1 ns", size=17, bold=True)
    figure.text(273, 310, "A transition before the deadline violates hold.", size=18, bold=True)
    figure.save()


def main():
    binary_carry()
    hex_groups()
    kmap_group()
    gate_read()
    mux_trace()
    four_bit_mux()
    equality()
    sample_and_hold()
    sequence_trace()
    timing_budget()
    hold_budget()
    counter_checks()


if __name__ == "__main__":
    main()
