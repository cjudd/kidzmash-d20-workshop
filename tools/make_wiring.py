#!/usr/bin/env python3
"""Draw the breadboard wiring for each project (SVG), laid out like the real kit.

    python3 tools/make_wiring.py                    -> docs/img/wiring-p1.svg ... p5.svg
    python3 tools/make_wiring.py --slides <dir>     -> same drawings, bigger labels, new parts boxed

The kit, seen from above with the breadboard standing tall (rows 1-30 top to
bottom, columns a-e | f-j, power rails on both sides):
  - ESP8266 NodeMCU, antenna up, USB down, in rows 16-30. Its left pins sit in
    column b and its right pins in column i, so columns a and j stay free.
  - Every pin the projects use is on the right header, so wires plug into column j.
  - The right-hand rails carry 3V3 (+, from the board's 3V3 pin, row 30) and
    GND (-, from the board's GND pin, row 29).
  - Parts sit in rows 1-14: OLED pins in column c (rows 2-5), LEDs in column h,
    small 4-leg buttons on the f-j side, legs in two rows like the LEDs.
Each project keeps the parts from the one before.
"""
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "img"
BIG = False

P = 30                                   # hole pitch (px)
ROWS = 30
COLX = {}                                # x of each column letter
x = 560
for c in "abcde":
    COLX[c] = x; x += P
x += 2 * P                               # centre channel (e to f = 3 pitches)
for c in "fghij":
    COLX[c] = x; x += P
RAIL = {"L+": COLX["a"] - 2.4 * P, "L-": COLX["a"] - 1.4 * P,
        "R+": COLX["j"] + 1.4 * P, "R-": COLX["j"] + 2.4 * P}
Y0 = 120                                 # y of row 1
W = RAIL["R-"] + 300   # widened for --slides in main()
H = Y0 + (ROWS + 3) * P + 40
RAIL_GAPS = {r for r in range(2, ROWS) if (r - 2) % 6 == 5}

LEFT_PINS = ["A0", "RSV", "RSV", "SD3", "SD2", "SD1", "CMD", "SD0", "CLK", "GND", "3V3", "EN", "RST", "GND", "Vin"]
RIGHT_PINS = ["D0", "D1", "D2", "D3", "D4", "3V3", "GND", "D5", "D6", "D7", "D8", "RX", "TX", "GND", "3V3"]
BOARD_ROW = 16

COL = {"gnd": "#222222", "3v3": "#d62828", "sda": "#e9b500", "scl": "#2a9d4b",
       "roll": "#f77f00", "die": "#7b2cbf", "white": "#8d99ae", "blue": "#1d6fd8"}
HL, PIN_TXT = "#e8590c", "#b5420a"


def ry(r):
    return Y0 + (r - 1) * P


def pin_row(name, nth=0):
    return BOARD_ROW + [i for i, n in enumerate(RIGHT_PINS) if n == name][nth]


class Svg:
    def __init__(self):
        self.p = []

    def add(self, s):
        self.p.append(s)

    def text(self, x, y, s, size=14, anchor="middle", weight="normal", color="#111", font=None):
        ff = f' font-family="{font}"' if font else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
                 f'font-weight="{weight}" fill="{color}"{ff}>{s}</text>')

    def render(self, vb):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" '
                f'width="{vb[2]:.0f}" height="{vb[3]:.0f}" font-family="Arial, Helvetica, sans-serif">'
                f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#ffffff"/>'
                + "".join(self.p) + "</svg>\n")


def hole(svg, x, y):
    svg.add(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" rx="2" fill="#3a3a3a"/>')


def breadboard(svg):
    left, right = RAIL["L+"] - 26, RAIL["R-"] + 26
    top, bot = ry(1) - 46, ry(ROWS) + 34
    svg.add(f'<rect x="{left}" y="{top}" width="{right-left}" height="{bot-top}" rx="10" fill="#f4f4f1" stroke="#cfcfc9" stroke-width="2"/>')
    for name, xx in RAIL.items():
        col = "#d62828" if name.endswith("+") else "#2b59c3"
        lx = xx + (-14 if name in ("L+", "R+") else 14)
        svg.add(f'<line x1="{lx}" y1="{top+28}" x2="{lx}" y2="{bot-14}" stroke="{col}" stroke-width="3"/>')
        svg.text(xx, top + 20, name[1], 20, "middle", "bold", col)
        for r in range(2, ROWS):
            if r not in RAIL_GAPS:
                hole(svg, xx, ry(r))
    svg.add(f'<rect x="{COLX["e"]+0.6*P}" y="{top+8}" width="{0.8*P}" height="{bot-top-16}" rx="4" fill="#e1e1db"/>')
    for c, xx in COLX.items():
        svg.text(xx, ry(1) - 20, c, 14, "middle", "normal", "#888")
        for r in range(1, ROWS + 1):
            hole(svg, xx, ry(r))
    for r in (1, 5, 10, 15, 20, 25, 30):
        svg.text((COLX["e"] + COLX["f"]) / 2, ry(r) + 4, str(r), 11, "middle", "normal", "#999")


def board(svg, used):
    x1, x2 = COLX["a"] + 0.45 * P, COLX["j"] - 0.45 * P
    y1, y2 = ry(BOARD_ROW) - 2.3 * P, ry(ROWS) + 1.9 * P
    svg.add(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" rx="10" fill="#141414"/>')
    for hx in (x1 + 13, x2 - 13):
        for hy in (y1 + 13, y2 - 13):
            svg.add(f'<circle cx="{hx}" cy="{hy}" r="8" fill="#f4f4f1"/>')
    mx1, mx2 = COLX["d"] - 0.4 * P, COLX["f"] + 0.9 * P
    seg = (mx2 - mx1 - 16) / 5
    svg.add(f'<path d="M{mx1+8} {y1+40} v-16 h{seg} v16 h{seg} v-16 h{seg} v16 h{seg} v-16 h{seg} v16" '
            f'stroke="#c9a227" stroke-width="5" fill="none"/>')
    my1, my2 = ry(BOARD_ROW) - 0.4 * P, ry(BOARD_ROW + 7) + 0.4 * P
    svg.add(f'<rect x="{mx1}" y="{my1}" width="{mx2-mx1}" height="{my2-my1}" rx="3" fill="#1d3557"/>')
    svg.add(f'<rect x="{mx1+10}" y="{my1+10}" width="{mx2-mx1-20}" height="{my2-my1-20}" rx="4" fill="#c8ccd2" stroke="#9aa0a8" stroke-width="2"/>')
    cxm, cym = (mx1 + mx2) / 2, (my1 + my2) / 2
    svg.text(cxm, cym - 4, "ESP8266", 18, "middle", "bold", "#3a3f47")
    svg.text(cxm, cym + 20, "ESP-12E", 13, "middle", "normal", "#3a3f47")
    svg.add(f'<rect x="{cxm-24}" y="{ry(BOARD_ROW+10)}" width="48" height="48" rx="3" fill="#2b2b2b" stroke="#555"/>')
    svg.text(cxm, ry(BOARD_ROW + 10) + 28, "CH9102", 10, "middle", "bold", "#bbb")
    for bx, lab in ((COLX["d"] - 4, "RST"), (COLX["g"] + 4, "FLASH")):
        by = y2 - 30
        svg.add(f'<rect x="{bx-13}" y="{by-13}" width="26" height="26" rx="3" fill="#d9d9d9"/>')
        svg.add(f'<circle cx="{bx}" cy="{by}" r="7" fill="#333"/>')
        svg.text(bx, by - 18, lab, 10, "middle", "bold", "#ddd")
    svg.add(f'<rect x="{cxm-24}" y="{y2-22}" width="48" height="40" rx="4" fill="#b8bcc2" stroke="#7d8288" stroke-width="2"/>')
    svg.text(cxm, y2 + 38, "USB", 13, "middle", "bold", "#666")
    for col, names, anchor, dx in (("b", LEFT_PINS, "start", 14), ("i", RIGHT_PINS, "end", -14)):
        for k, n in enumerate(names):
            r = BOARD_ROW + k
            hot = (col, r) in used
            svg.add(f'<rect x="{COLX[col]-8}" y="{ry(r)-8}" width="16" height="16" rx="2" fill="{"#ffd166" if hot else "#c9a227"}"/>')
            svg.add(f'<circle cx="{COLX[col]}" cy="{ry(r)}" r="4" fill="#141414"/>')
            svg.text(COLX[col] + dx, ry(r) + 6, n, (19 if BIG else 15) if hot else 12, anchor, "bold", "#ffd166" if hot else "#cfcfcf")


def builtin_led():
    """The ESP-12E's own blue LED: top-right corner of the module, above the metal can (GPIO2 = D4 inside)."""
    mx2, my1 = COLX["f"] + 0.9 * P, ry(BOARD_ROW) - 0.4 * P
    return mx2 - 16, my1 + 5


def plug(svg, x, y):
    svg.add(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="2" fill="#555"/>')


def jumper(svg, p1, p2, color, bend=0.0):
    """Jumper wire between two holes, drawn as a gentle curve (bend = sideways bulge in px)."""
    (x1, y1), (x2, y2) = p1, p2
    mx, my = (x1 + x2) / 2 + bend, (y1 + y2) / 2
    d = f"M{x1} {y1} Q{mx} {my} {x2} {y2}"
    svg.add(f'<path d="{d}" fill="none" stroke="#000" stroke-opacity="0.22" stroke-width="10" stroke-linecap="round"/>')
    svg.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round"/>')
    plug(svg, x1, y1)
    plug(svg, x2, y2)


def h(c, r):
    return (COLX[c], ry(r))


def rail(name, r):
    assert r not in RAIL_GAPS, r
    return (RAIL[name], ry(r))


def led(svg, r_long, r_short, fill):
    """LED in column h: long leg (+) in r_long, short leg (-) in r_short; body leans left."""
    x, y1, y2 = COLX["h"], ry(r_long), ry(r_short)
    bx, by = x - 46, (y1 + y2) / 2
    svg.add(f'<line x1="{x}" y1="{y1}" x2="{bx+10}" y2="{by-6}" stroke="#9aa0a6" stroke-width="4"/>')
    svg.add(f'<line x1="{x}" y1="{y2}" x2="{bx+10}" y2="{by+6}" stroke="#9aa0a6" stroke-width="4"/>')
    svg.add(f'<path d="M{bx+12} {by-17} h-22 a17 17 0 0 0 0 34 h22 z" fill="{fill}" stroke="#333" stroke-width="2"/>')
    svg.add(f'<rect x="{bx+10}" y="{by-20}" width="7" height="40" rx="2" fill="{fill}" stroke="#333" stroke-width="2"/>')
    for yy in (y1, y2):
        svg.add(f'<rect x="{x-5}" y="{yy-5}" width="10" height="10" rx="2" fill="#888"/>')
    svg.text(x + 10, y1 - 8, "+", 14, "start", "bold", "#b5420a")
    return bx - 20, by


def button(svg, r1, r2, cap):
    """Small 4-leg button (6 mm) on the f-j side, like Chris's build: legs in columns g and i
    of rows r1 and r2 (one empty row between). Inside, the legs are joined across a row, so
    pressing joins row r1 to row r2. If it is turned the wrong way the rows are always joined."""
    xg, xi, y1, y2 = COLX["g"], COLX["i"], ry(r1), ry(r2)
    pad = 0.35 * P
    svg.add(f'<rect x="{xg-pad}" y="{y1-pad}" width="{xi-xg+2*pad}" height="{y2-y1+2*pad}" rx="5" fill="#2f2f2f" stroke="#111" stroke-width="2"/>')
    for xx in (xg, xi):
        for yy in (y1, y2):
            svg.add(f'<rect x="{xx-5}" y="{yy-5}" width="10" height="10" rx="2" fill="#9aa0a6"/>')
    cx, cy = (xg + xi) / 2, (y1 + y2) / 2
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="{(y2-y1)/2.6}" fill="{cap}" stroke="#111" stroke-width="2"/>')
    return cx, cy


OLED_X1 = None


def oled(svg):
    """0.91 inch OLED: pins GND, VCC, SCK, SDA in column c, rows 2-5; the module lies off the left edge."""
    xp = COLX["c"]
    x2, x1 = xp + 16, xp - 15.5 * P
    y1, y2 = ry(2) - 0.7 * P, ry(5) + 0.7 * P
    svg.add(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" rx="4" fill="#1d4ed8" stroke="#163a9e" stroke-width="2"/>')
    svg.add(f'<rect x="{x1+8}" y="{y1+8}" width="{x2-x1-80}" height="{y2-y1-16}" rx="2" fill="#05070d"/>')
    svg.text(x1 + 8 + (x2 - x1 - 80) / 2, (y1 + y2) / 2 + 6, "KidzMash D20", 17, "middle", "bold", "#8ecae6",
             font="Courier New, monospace")
    for k, n in enumerate(("GND", "VCC", "SCK", "SDA")):
        yy = ry(2 + k)
        svg.add(f'<rect x="{xp-6}" y="{yy-6}" width="12" height="12" rx="2" fill="#c9a227"/>')
        svg.text(xp - 14, yy + 4, n, 11, "end", "bold", "#fff")


def callout(svg, x, y, lines, anchor="start"):
    size = 30 if BIG else 15
    for i, (t, col) in enumerate(lines):
        svg.text(x, y + i * (size + 4), t, size, anchor, "bold", col)


def leader(svg, x1, y1, x2, y2):
    svg.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#999" stroke-width="2" stroke-dasharray="4 4"/>')


def diagram(project):
    svg = Svg()
    breadboard(svg)
    used, wires, labels, boxes = set(), [], [], []
    LX = RAIL["R-"] + 40                                  # label column on the right
    OX = COLX["c"] - 15.5 * P                              # left edge of the OLED module

    if project == 1:
        board(svg, used)
        lx, ly = builtin_led()
        svg.add(f'<circle cx="{lx}" cy="{ly}" r="{18 if BIG else 13}" fill="#4ea8de" fill-opacity="0.35"/>')
        svg.add(f'<rect x="{lx-8}" y="{ly-5}" width="16" height="10" rx="2" fill="#5bc0ff" stroke="#fff" stroke-width="2"/>')
        ty = ry(9)
        leader(svg, lx + 8, ly - 6, LX - 8, ty + 4)
        callout(svg, LX, ty, [("The tiny blue light", "#111"), ("on the silver chip", "#111"), ("blinks.", "#111"),
                              ("No wires needed!", PIN_TXT)])
        svg.text(LX, ty + 4 * ((30 if BIG else 15) + 4) + 6, "(the code calls it D4)", 20 if BIG else 12, "start", "normal", "#666")
        return finish(svg, project, boxes, RAIL["L+"] - 40)

    # Project 2: board GND -> rail, ROLL (D5), white LED (D7)
    gnd = pin_row("GND", 1)                               # the GND at row 29
    d5, d7 = pin_row("D5"), pin_row("D7")
    used |= {("i", gnd), ("i", d5), ("i", d7)}
    bx, by = button(svg, 7, 9, COL["roll"])
    lx, ly = led(svg, 2, 3, "#f8f9fa")
    wires += [(h("j", gnd), rail("R-", gnd), COL["gnd"], 0),
              (h("j", 7), h("j", d5), COL["roll"], 70),
              (h("j", 9), rail("R-", 9), COL["gnd"], 0),
              (h("j", 2), h("j", d7), COL["white"], 120),
              (h("j", 3), rail("R-", 3), COL["gnd"], 0)]
    labels += [((LX, ry(7) + 4), [("ROLL button", "#111"), ("→ D5", PIN_TXT)], None),
               ((LX, ry(1) - 4), [("White LED", "#111"), ("long leg (+) → D7", PIN_TXT)], None)]
    if project == 2:
        boxes += [(COLX["e"] - 22, ry(7) - 22, COLX["f"] - COLX["e"] + 44, 2 * P + 44),
                  (COLX["h"] - 92, ry(2) - 24, 112, P + 48)]

    if project >= 3:  # OLED + 3V3 rail
        v33 = pin_row("3V3", 1)                           # row 30 -> but 30 has no rail hole? use 28
        d1, d2 = pin_row("D1"), pin_row("D2")
        used |= {("i", v33), ("i", d1), ("i", d2)}
        oled(svg)
        wires += [(h("j", v33), rail("R+", 29), COL["3v3"], 0),
                  (h("e", 2), rail("R-", 4), COL["gnd"], -40),
                  (h("e", 3), rail("R+", 5), COL["3v3"], -30),
                  (h("e", 4), h("j", d1), COL["scl"], -60),
                  (h("e", 5), h("j", d2), COL["sda"], -80)]
        labels.append(((OX, ry(6) + 22), [("Screen", "#111"), ("SCK → D1", PIN_TXT), ("SDA → D2", PIN_TXT), ("VCC → + rail", PIN_TXT)], None))
        if project == 3:
            boxes.append((OX - 10, ry(2) - 32, COLX["e"] - OX + 40, 3 * P + 64))

    if project >= 4:  # blue LED on D0
        d0 = pin_row("D0")
        used.add(("i", d0))
        lx2, ly2 = led(svg, 5, 6, "#4ea8de")
        wires += [(h("j", 5), h("j", d0), COL["blue"], 50),
                  (h("j", 6), rail("R-", 6), COL["gnd"], 0)]
        labels.append(((LX, ry(4) + 2), [("Blue LED", "#111"), ("long leg (+) → D0", PIN_TXT)], None))
        if project == 4:
            boxes.append((COLX["h"] - 92, ry(5) - 24, 112, P + 48))

    if project >= 5:  # DIE-TYPE on D6
        d6 = pin_row("D6")
        used.add(("i", d6))
        bx3, by3 = button(svg, 11, 13, COL["die"])
        wires += [(h("j", 11), h("j", d6), COL["die"], 40),
                  (h("j", 13), rail("R-", 14), COL["gnd"], 0)]
        labels.append(((LX, ry(11) + 4), [("DIE-TYPE button", "#111"), ("→ D6", PIN_TXT)], None))
        if project == 5:
            boxes.append((COLX["e"] - 22, ry(11) - 22, COLX["f"] - COLX["e"] + 44, 2 * P + 44))

    board(svg, used)
    for a, b, col, bend in wires:
        jumper(svg, a, b, col, bend)
    for (x, y), lines, target in labels:
        callout(svg, x, y, lines)
    return finish(svg, project, boxes, OX - 20 if project >= 3 else RAIL["L+"] - 40)


def finish(svg, project, boxes, left):
    if BIG:
        for x, y, w, hh in boxes:
            svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="8" fill="none" stroke="{HL}" stroke-width="5"/>')
    names = {1: "Project 1: Blink (no wiring)", 2: "Project 2: Button light", 3: "Project 3: Hello KidzMash",
             4: "Project 4: Roll a D20", 5: "Project 5: Dice bag (finished)"}
    tail = "" if project == 1 else " · unplug USB first"
    svg.text(left + 10, H - 14, names[project] + tail, 20 if BIG else 15, "start", "bold", "#555")
    VB[project] = (left, 40, W - left, H - 40)
    return svg.render(VB[project])


VB = {}


def pin_map(project):
    """Where each right-header pin sits in the drawing, for slide arrows."""
    pins = {n: [COLX["i"], ry(pin_row(n))] for n in dict.fromkeys(RIGHT_PINS) if n not in ("GND", "3V3")}
    pins["LED"] = list(builtin_led())
    return {"viewBox": VB[project], "pins": pins}


if __name__ == "__main__":
    if "--slides" in sys.argv:
        BIG = True
        W = RAIL["R-"] + 380
        OUT = Path(sys.argv[sys.argv.index("--slides") + 1])
    OUT.mkdir(parents=True, exist_ok=True)
    for p in (1, 2, 3, 4, 5):
        (OUT / f"wiring-p{p}.svg").write_text(diagram(p))
        print("wrote", OUT / f"wiring-p{p}.svg")
        if BIG:
            import json
            (OUT / f"wiring-p{p}.json").write_text(json.dumps(pin_map(p), indent=1))
