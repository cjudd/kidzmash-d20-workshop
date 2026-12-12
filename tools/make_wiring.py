#!/usr/bin/env python3
"""Generate the wiring diagrams (SVG) for each project.

    python3 tools/make_wiring.py        -> docs/img/wiring-p2.svg ... wiring-p5.svg

Each diagram is cumulative: Project 3 keeps Project 2's parts, and so on.
The board is drawn top view, antenna up, USB down, matching the pin labels
printed on a NodeMCU-32S (38-pin). Only the kit's parts appear.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "img"
BIG = False      # --slides: bigger part labels for projected slides

LEFT = ["3V3", "EN", "VP", "VN", "34", "35", "32", "33", "25", "26",
        "27", "14", "12", "GND", "13", "SD2", "SD3", "CMD", "5V"]
RIGHT = ["GND", "23", "22", "TX", "RX", "21", "GND", "19", "18", "5",
         "17", "16", "4", "0", "2", "15", "SD1", "SD0", "CLK"]

BX0, BX1 = 380, 520          # board edges
PY0, PITCH = 96, 22          # first pin y, pin spacing
RAIL_Y = 548                 # GND rail
W, H = 920, 630

COL = {"3v3": "#d62828", "gnd": "#222222", "sda": "#e9b500", "scl": "#2a9d4b",
       "roll": "#f77f00", "die": "#7b2cbf", "white": "#8d99ae", "blue": "#1d6fd8"}


def pin_y(side, name):
    pins = LEFT if side == "L" else RIGHT
    return PY0 + pins.index(name) * PITCH


def pin_x(side):
    return BX0 + 14 if side == "L" else BX1 - 14


class Svg:
    def __init__(self, title):
        self.parts = []
        self.title = title

    def add(self, s):
        self.parts.append(s)

    def wire(self, pts, color, width=5):
        d = " ".join(f"{x},{y}" for x, y in pts)
        self.add(f'<polyline points="{d}" fill="none" stroke="{color}" '
                 f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')

    def dot(self, x, y, color="#222"):
        self.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')

    def text(self, x, y, s, size=16, anchor="start", weight="normal", color="#111"):
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
                 f'font-weight="{weight}" fill="{color}">{s}</text>')

    def render(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                f'width="{W}" height="{H}" font-family="Arial, Helvetica, sans-serif">'
                f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
        return head + "".join(self.parts) + "</svg>\n"


def board(svg, used):
    svg.add(f'<rect x="{BX0}" y="40" width="{BX1-BX0}" height="490" rx="10" '
            f'fill="#1f2a44"/>')
    svg.add(f'<rect x="{BX0+30}" y="48" width="{BX1-BX0-60}" height="30" rx="3" '
            f'fill="#c9b458"/>')
    svg.text((BX0 + BX1) / 2, 68, "ESP32", 13, "middle", "bold", "#1f2a44")
    svg.add(f'<rect x="{(BX0+BX1)/2-22}" y="512" width="44" height="26" rx="3" fill="#b0b0b0"/>')
    svg.text((BX0 + BX1) / 2, 529, "USB", 11, "middle", "bold", "#1f2a44")
    for side, pins in (("L", LEFT), ("R", RIGHT)):
        for name in pins:
            y = pin_y(side, name)
            x = pin_x(side)
            hot = (side, name) in used
            svg.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{"#ffd166" if hot else "#7d8597"}"/>')
            tx = x + 10 if side == "L" else x - 10
            svg.text(tx, y + 5, name, 13, "start" if side == "L" else "end",
                     "bold" if hot else "normal", "#ffd166" if hot else "#cfd6e6")


def rail(svg, x_from, x_to):
    svg.add(f'<rect x="{x_from}" y="{RAIL_Y-6}" width="{x_to-x_from}" height="12" rx="6" fill="#2b59c3" opacity="0.18"/>')
    svg.wire([(x_from, RAIL_Y), (x_to, RAIL_Y)], "#2b59c3", 4)
    svg.text(x_from, RAIL_Y + 28, "GND rail (the blue - line on your breadboard)", 14, "start", "bold", "#2b59c3")
    # board GND (left header) down to the rail
    y = pin_y("L", "GND")
    svg.wire([(pin_x("L"), y), (BX0 - 40, y), (BX0 - 40, RAIL_Y)], COL["gnd"])
    svg.dot(BX0 - 40, RAIL_Y, COL["gnd"])


def led(svg, cx, cy, side_pin, color_name, fill, label):
    """LED to the left of the board: long leg (+) to the GPIO, short leg (-) to the rail."""
    py = pin_y("L", side_pin)
    lead = 90 if BIG else 60
    svg.wire([(pin_x("L"), py), (cx + lead, py), (cx + lead, cy), (cx + 22, cy)], COL[color_name])
    svg.wire([(cx - 22, cy), (cx - lead, cy), (cx - lead, RAIL_Y)], COL["gnd"])
    svg.dot(cx - lead, RAIL_Y, COL["gnd"])
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="20" fill="{fill}" stroke="#333" stroke-width="2"/>')
    svg.text(cx + 30, cy - 10, "+ long", 12, "start", "bold")
    svg.text(cx - 30, cy - 10, "- short", 12, "end", "bold")
    if BIG:
        svg.text(cx, cy + 56, label, 30, "middle", "bold")
        svg.text(cx, cy + 90, f"GPIO {side_pin}", 30, "middle", "bold", "#b5420a")
    else:
        svg.text(cx, cy + 42, label, 15, "middle", "bold")
        svg.text(cx, cy + 60, f"GPIO {side_pin}", 13, "middle")


def button(svg, cx, cy, gpio, color_name, label, gnd_x=None):
    """Button to the right of the board: one leg to the GPIO, the other to the rail."""
    py = pin_y("R", gpio)
    svg.wire([(pin_x("R"), py), (cx - 60, py), (cx - 60, cy), (cx - 26, cy)], COL[color_name])
    gx = gnd_x or cx + 60
    svg.wire([(cx + 26, cy), (gx, cy), (gx, RAIL_Y)], COL["gnd"])
    svg.dot(gx, RAIL_Y, COL["gnd"])
    svg.add(f'<rect x="{cx-26}" y="{cy-26}" width="52" height="52" rx="6" fill="#e9ecef" stroke="#333" stroke-width="2"/>')
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{COL[color_name]}"/>')
    if BIG:
        svg.text(cx, cy + 60, label, 30, "middle", "bold")
        svg.text(cx, cy + 94, f"GPIO {gpio}", 30, "middle", "bold", "#b5420a")
    else:
        svg.text(cx, cy + 46, label, 15, "middle", "bold")
        svg.text(cx, cy + 64, f"GPIO {gpio}", 13, "middle")


def oled(svg):
    x0, y0 = 640, 56
    svg.add(f'<rect x="{x0}" y="{y0}" width="230" height="70" rx="6" fill="#0b132b" stroke="#333" stroke-width="2"/>')
    svg.add(f'<rect x="{x0+60}" y="{y0+14}" width="150" height="42" fill="#13315c"/>')
    svg.text(x0 + 135, y0 + 41, "OLED 0x3C", 13, "middle", "bold", "#8ecae6")
    pins = [("GND", "gnd"), ("VCC", "3v3"), ("SCL", "scl"), ("SDA", "sda")]
    for i, (name, col) in enumerate(pins):
        y = y0 + 12 + i * 15
        svg.add(f'<circle cx="{x0+12}" cy="{y}" r="4" fill="#ffd166"/>')
        svg.text(x0 + 22, y + 4, name, 11, "start", "bold", "#ffffff")
    # SCL -> 22, SDA -> 21
    for i, (gpio, col) in ((2, ("22", "scl")), (3, ("21", "sda"))):
        y = y0 + 12 + i * 15
        lane = 560 + (i - 2) * 22
        py = pin_y("R", gpio)
        svg.wire([(pin_x("R"), py), (lane, py), (lane, y), (x0 + 12, y)], COL[col])
    # VCC -> 3V3 (left header), routed over the top of the board
    y = y0 + 12 + 15
    svg.wire([(pin_x("L"), pin_y("L", "3V3")), (BX0 - 20, pin_y("L", "3V3")), (BX0 - 20, 24),
              (600, 24), (600, y), (x0 + 12, y)], COL["3v3"])
    # GND -> rail, down the far right
    y = y0 + 12
    svg.wire([(x0 + 12, y), (x0 - 8, y), (x0 - 8, 40), (895, 40), (895, RAIL_Y)], COL["gnd"])
    svg.dot(895, RAIL_Y, COL["gnd"])
    if BIG:
        svg.text(x0 + 115, y0 + 104, "SDA 21 · SCL 22", 30, "middle", "bold", "#b5420a")
    else:
        svg.text(x0 + 115, y0 + 92, "OLED: GND, VCC->3V3, SCL->22, SDA->21", 13, "middle", "bold")


def diagram(project):
    used = set()
    svg = Svg(project)
    parts = []
    if project >= 2:
        used |= {("R", "4"), ("L", "25"), ("L", "GND")}
        parts += [lambda: button(svg, 760, 400, "4", "roll", "ROLL"),
                  lambda: led(svg, 200, 200, "25", "white", "#f8f9fa", "White LED")]
    if project >= 3:
        used |= {("L", "3V3"), ("R", "21"), ("R", "22")}
        parts += [lambda: oled(svg)]
    if project >= 4:
        used |= {("L", "26")}
        parts += [lambda: led(svg, 230, 420, "26", "blue", "#4ea8de", "Blue LED")]
    if project >= 5:
        used |= {("R", "18")}
        parts += [lambda: button(svg, 680, 236, "18", "die", "DIE-TYPE", gnd_x=860)]

    if project == 1:
        used |= {("R", "2")}
        board(svg, used)
        y = pin_y("R", "2")
        svg.wire([(pin_x("R") + 8, y), (640, y)], "#e8590c", 3)
        svg.add(f'<circle cx="680" cy="{y}" r="22" fill="#4ea8de" stroke="#333" stroke-width="2"/>')
        if BIG:
            svg.text(715, y - 40, "Blue light", 30, "start", "bold")
            svg.text(715, y + 50, "GPIO 2", 30, "start", "bold", "#b5420a")
            out = svg.render()
            return out.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"',
                               'viewBox="360 30 560 520" width="560" height="520"')
        svg.text(715, y - 4, "Blue light on the board", 16, "start", "bold")
        svg.text(715, y + 16, "already wired to GPIO 2: no wires needed", 14, "start")
        svg.text(20, 618, "Project 1: Blink   ·   no wiring", 15, "start", "bold", "#555")
        return svg.render()
    rail(svg, 40, 900)
    for draw in parts:
        draw()
    board(svg, used)
    if BIG:  # Highlight box around the parts this project adds (style 4.12)
        new = {2: [(96, 168, 210, 140), (696, 364, 128, 140)], 3: [(628, 48, 250, 120)],
               4: [(126, 392, 210, 130)], 5: [(596, 204, 172, 134)]}[project]
        for x, y, w, h in new:
            svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" '
                    f'stroke="#e8590c" stroke-width="4"/>')
    names = {1: "Project 1: Blink", 2: "Project 2: Button light", 3: "Project 3: Hello KidzMash",
             4: "Project 4: Roll a D20", 5: "Project 5: Dice bag (finished)"}
    svg.text(20, 618, names[project] + "   ·   unplug USB before changing wires", 15, "start", "bold", "#555")
    return svg.render()


if __name__ == "__main__":
    import sys
    if "--slides" in sys.argv:
        BIG = True
        OUT = Path(sys.argv[sys.argv.index("--slides") + 1])
    OUT.mkdir(parents=True, exist_ok=True)
    for p in (1, 2, 3, 4, 5):
        (OUT / f"wiring-p{p}.svg").write_text(diagram(p))
        print("wrote", OUT / f"wiring-p{p}.svg")
