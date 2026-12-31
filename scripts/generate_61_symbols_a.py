"""Draw electrical, electronic, logic, control and software symbols (sheets 61A and 61B)."""

from __future__ import annotations

from figkit import Fill
from symbolkit import ac, ar, chart, ci, dt, ln, pg, pt, rc, tx


def leads(a: float, b: float | None =None): b = a if b is None else b; ln(-24, 0, -a, 0); ln(b, 0, 24, 0)
def humps(n: int =4, r: float =4, x: float =0, y: float =0): [ac(x + (2 * i - n + 1) * r, y, r, 180, 0) for i in range(n)]
def vhumps(x: float, side: float, n: int =3, r: float =4): [ac(x, (2 * i - n + 1) * r, r, 90 if side > 0 else 270, -90 if side > 0 else 90) for i in range(n)]
def tri(x: float =0, s: float =6, fill: Fill =None): pg(x - s, -s, x - s, s, x + s, 0, fill=fill)
def light(x: float, y: float, out: bool =True):
    for k in (0, 6): ar(*((x + k, y, x + k + 6, y - 7) if out else (x + k + 6, y - 7, x + k, y)), s=3, w=.7)
def earth(y: float =0): ln(0, y - 9, 0, y); ln(-9, y, 9, y); ln(-6, y + 3.5, 6, y + 3.5); ln(-3, y + 7, 3, y + 7)
def circ(s: str, r: float =10, sz: float =9): ci(0, 0, r, "w"); tx(0, 3.2, s, sz); leads(r)


A1 = [
    ("connection", lambda: (ln(-22, 0, 22, 0), ln(0, -12, 0, 12), dt(0, 0))),
    ("crossing,\nnot connected", lambda: (ln(-22, 0, 22, 0), ln(0, -12, 0, 12))),
    ("shielded line", lambda: (ln(-24, 0, 24, 0), rc(-14, -5, 28, 10, None, .8, 1, 5))),
    ("twisted pair", lambda: (pt("M-24,-4 C-12,-4 -12,4 0,4 S12,-4 24,-4"), pt("M-24,4 C-12,4 -12,-4 0,-4 S12,4 24,4"))),
    ("earth, ground", lambda: earth(-1)),
    ("protective\nearth", lambda: (ci(0, 0, 12), ln(0, -9, 0, 0), ln(-7, 0, 7, 0), ln(-4.6, 3, 4.6, 3), ln(-2.2, 6, 2.2, 6))),
    ("chassis, frame", lambda: (ln(0, -10, 0, 0), ln(-9, 0, 9, 0), ln(-9, 0, -13, 7), ln(0, 0, -4, 7), ln(9, 0, 5, 7))),
    ("signal ground", lambda: (ln(0, -10, 0, 0), pg(-8, 0, 8, 0, 0, 8))),
    ("terminal", lambda: (ln(-22, 0, -3, 0), ci(0, 0, 3, "w"))),
    ("plug and socket", lambda: (ln(-24, 0, -4, 0), ln(-6, 0, 0, 0, w=2.6), ac(5, 0, 6, 90, 270), ln(11, 0, 24, 0))),
    ("antenna", lambda: (ln(0, 12, 0, -2), pg(-8, -11, 8, -11, 0, -2))),
    ("battery cell", lambda: (leads(2), ln(-2, -10, -2, 10), ln(2, -5, 2, 5, w=2.2), tx(-9, -5, "+"))),
    ("voltage source\n(IEC)", lambda: (ci(0, 0, 9), ln(-24, 0, 24, 0))),
    ("voltage source\n(US)", lambda: (ci(0, 0, 10), leads(10), tx(-5, 3, "+", 9), tx(5, 3, "−", 9))),
    ("current source\n(IEC)", lambda: (ci(0, 0, 9), leads(9), ln(0, -9, 0, 9))),
    ("current source\n(US)", lambda: (ci(0, 0, 10), leads(10), ar(-6, 0, 6, 0))),
    ("controlled\nsource", lambda: (pg(-11, 0, 0, -9, 11, 0, 0, 9), leads(11), tx(-4, 3, "+", 8), tx(5, 3, "−", 8))),
    ("AC source", lambda: (ci(0, 0, 10), leads(10), pt("M-6,0 C-4,-7 -2,-7 0,0 S4,7 6,0"))),
    ("fuse", lambda: (ln(-24, 0, 24, 0), rc(-11, -4, 22, 8))),
    ("circuit breaker", lambda: (ln(-24, 0, -8, 0), ln(-8, 0, 8, -9), ln(8, 0, 24, 0), ln(5, -3, 11, 3), ln(5, 3, 11, -3))),
]
R = lambda: (leads(11), rc(-11, -4, 22, 8))
sw = lambda: (ln(-24, 0, -8, 0), ln(8, 0, 24, 0))
A2 = [
    ("resistor (IEC)", R), ("resistor (US)", lambda: (leads(12), ln(-12, 0, -10, -5, -6, 5, -2, -5, 2, 5, 6, -5, 10, 5, 12, 0))),
    ("potentiometer", lambda: (R(), ar(0, -14, 0, -4))), ("adjustable\nresistor", lambda: (R(), ar(-10, 10, 10, -11))),
    ("thermistor\n(NTC)", lambda: (R(), ln(-14, 10, -9, 10, 9, -10), tx(16, -7, "−*t*°"))), ("varistor\n(MOV)", lambda: (R(), ln(-14, 10, -9, 10, 9, -10), tx(14, -7, "*U*"))),
    ("light-dependent\nresistor", lambda: (R(), light(-7, -6, False))), ("strain gauge", lambda: (leads(12), ln(-12, 0, -12, -8, -7, -8, -7, 8, -2, 8, -2, -8, 3, -8, 3, 8, 8, 8, 8, -8, 12, -8, 12, 0))),
    ("capacitor", lambda: (leads(2.2), ln(-2.2, -9, -2.2, 9, w=1.4), ln(2.2, -9, 2.2, 9, w=1.4))),
    ("electrolytic\ncapacitor", lambda: (leads(2.2, 4.4), rc(-4.4, -9, 3, 18, "w"), rc(1.4, -9, 3, 18, "k"), tx(-10, -5, "+", 8), ln(-24, 0, -4.4, 0))),
    ("variable\ncapacitor", lambda: (leads(2.2), ln(-2.2, -9, -2.2, 9, w=1.4), ln(2.2, -9, 2.2, 9, w=1.4), ar(-10, 10, 10, -11))),
    ("inductor", lambda: (leads(16), humps())), ("inductor with\nmagnetic core", lambda: (leads(16), humps(), ln(-16, -7, 16, -7))), ("ferrite bead", lambda: (ln(-24, 0, 24, 0), pg(-9, 5, 3, -8, 9, -5, -3, 8, fill="g"))),
    ("transformer", lambda: (vhumps(-7, 1), vhumps(7, -1), ln(-1.5, -12, -1.5, 12), ln(1.5, -12, 1.5, 12), ln(-20, -12, -7, -12), ln(-20, 12, -7, 12), ln(20, -12, 7, -12), ln(20, 12, 7, 12))),
    ("common-mode\nchoke", lambda: (humps(4, 4, 0, -7), [ac((2 * i - 3) * 4, 7, 4, 0, -180) for i in range(4)], ln(-24, -7, -16, -7), ln(16, -7, 24, -7), ln(-24, 7, -16, 7), ln(16, 7, 24, 7), ln(-14, 0, 14, 0), dt(-20, -11, 1.3), dt(-20, 3, 1.3))),
    ("quartz crystal", lambda: (leads(6), ln(-6, -8, -6, 8, w=1.3), ln(6, -8, 6, 8, w=1.3), rc(-3, -9, 6, 18))),
    ("contact, normally\nopen (make)", lambda: (sw(), ln(-8, 0, 9, -9))), ("contact, normally\nclosed (break)", lambda: (sw(), ln(8, 0, 8, -7), ln(-8, 0, 11, -8))),
    ("changeover\ncontact", lambda: (ln(-24, 0, -8, 0), ln(24, -7, 8, -7, 8, -2), ln(24, 7, 8, 7), ln(-8, 0, 11, -5))),
    ("push button", lambda: (sw(), ln(-8, 0, 9, -9), ln(0, -4.5, 0, -13, d=1), ln(-4, -11, -4, -14, 4, -14, 4, -11))),
    ("relay coil", lambda: (rc(-11, -6, 22, 12), ln(0, -14, 0, -6), ln(0, 6, 0, 14))),
    ("reed switch,\nmagnet operated", lambda: (sw(), ln(-8, 0, 9, -7), rc(-14, -11, 28, 16, None, .8, 0, 8))), ("lamp", lambda: (ci(0, 0, 9), leads(9), ln(-6.4, -6.4, 6.4, 6.4), ln(-6.4, 6.4, 6.4, -6.4))),
]
D = lambda: (ln(-24, 0, 24, 0), tri(0, 6, "w"), ln(-6, 0, 6, 0), ln(6, -7, 6, 7))
def bjt(npn: bool):
    ln(-20, 0, -5, 0); ln(-5, -9, -5, 9, w=1.8); ln(-5, -4, 9, -11, 9, -15); ln(9, 15, 9, 11)
    ar(*((-5, 4, 9, 11) if npn else (9, 11, -4, 4.5)))
def mos(n: bool):
    ln(-20, 8, -8, 8, -8, -8); [ln(-4, y, -4, y + 5, w=1.6) for y in (-9.5, -2.5, 4.5)]; ln(-4, -7, 9, -7, 9, -15); ln(-4, 7, 9, 7, 9, 15); ln(9, 7, 9, 0); ar(*((9, 0, -4, 0) if n else (-4, 0, 7, 0))); ln(-4, 0, 9, 0)
def igbt(): ln(-20, 8, -9, 8, -9, -8); ln(-5, -9, -5, 9, w=1.8); ln(-5, -4, 9, -11, 9, -15); ar(-5, 4, 9, 11); ln(9, 11, 9, 15)
A3 = [
    ("diode", D), ("Schottky diode", lambda: (ln(-24, 0, 24, 0), tri(0, 6, "w"), ln(-6, 0, 6, 0), ln(3, -4, 3, -7, 6, -7, 6, 7, 9, 7, 9, 4))), ("Zener diode", lambda: (D(), ln(6, -7, 2.5, -7))),
    ("TVS diode,\nbidirectional", lambda: (ln(-24, 0, 24, 0), pg(-13, -6, -13, 6, 0, 0, fill="w"), pg(13, -6, 13, 6, 0, 0, fill="w"), ln(-3, -9, 0, -7, 0, 7, 3, 9))),
    ("light-emitting\ndiode (LED)", lambda: (D(), light(-3, -7))), ("photodiode", lambda: (D(), light(-6, -7, False))), ("variable-capac.\ndiode (varactor)", lambda: (ln(-24, 0, 24, 0), tri(0, 6, "w"), ln(-6, 0, 6, 0), ln(6, -7, 6, 7), ln(9, -7, 9, 7))),
    ("thyristor (SCR)", lambda: (D(), ln(6, 3, 13, 10, 20, 10))), ("triac", lambda: (ln(-24, 0, -7, 0), ln(7, 0, 24, 0), ln(-7, -12, -7, 12), ln(7, -12, 7, 12), pg(-7, -11, -7, -1, 7, -6, fill="w"), pg(7, 1, 7, 11, -7, 6, fill="w"), ln(7, 9, 14, 13, 21, 13))),
    ("NPN transistor", lambda: bjt(True)), ("PNP transistor", lambda: bjt(False)), ("N-channel\nMOSFET", lambda: mos(True)), ("P-channel\nMOSFET", lambda: mos(False)), ("IGBT", igbt),
    ("N-channel JFET", lambda: (ln(-5, -9, -5, 9, w=1.8), ar(-20, 5, -5, 5), ln(-5, -6, 9, -6, 9, -15), ln(-5, 6, 9, 6, 9, 15))),
    ("optocoupler", lambda: (rc(-20, -13, 40, 26), ln(-24, -9, -12, -9, -12, 9, -24, 9), pg(-16, -4, -8, -4, -12, 3, fill="w"), ln(-16, 3, -8, 3), ar(-6, -3, 1, -3, s=3, w=.7), ar(-6, 1, 1, 1, s=3, w=.7), ln(5, -7, 5, 7, w=1.6), ln(5, -3, 13, -9, 24, -9), ar(5, 3, 13, 9), ln(13, 9, 24, 9))),
    ("operational\namplifier", lambda: (pg(-10, -13, -10, 13, 14, 0), ln(-22, -6, -10, -6), ln(-22, 6, -10, 6), ln(14, 0, 24, 0), tx(-5, -3, "−", 8), tx(-5, 9, "+", 8))),
    ("integrated circuit", lambda: (rc(-12, -13, 24, 26), [ln(-19, y, -12, y) for y in (-8, 0, 8)], [ln(12, y, 19, y) for y in (-8, 0, 8)], tx(0, 3, "IC"))),
]
A4 = [
    ("voltmeter", lambda: circ("V")), ("ammeter", lambda: circ("A")), ("wattmeter", lambda: circ("W")), ("DC motor", lambda: (circ("M", 11), ln(-4, 6.5, 4, 6.5, w=.7))), ("three-phase\nmotor", lambda: (ci(0, 2, 11, "w"), tx(0, 2, "M", 8), tx(0, 10, "3~", 7), [ln(x, -14, x, -8.6 + abs(x) * .16) for x in (-5, 0, 5)])),
    ("generator", lambda: circ("G", 11)), ("loudspeaker", lambda: (rc(-6, -5, 6, 10), pg(0, -5, 8, -12, 8, 12, 0, 5), ln(-18, -3, -6, -3), ln(-18, 3, -6, 3))), ("microphone", lambda: (ci(0, 0, 8), ln(8, -9, 8, 9, w=1.6), ln(-20, -3, -7.4, -3), ln(-20, 3, -7.4, 3))),
    ("buzzer", lambda: (pt("M-9,0 A9,9 0 0 1 9,0 Z"), ln(-4, 0, -4, 9), ln(4, 0, 4, 9))), ("heating element", lambda: (leads(12), rc(-12, -4, 24, 8), [ln(x, -4, x, 4) for x in (-7, -2.3, 2.3, 7)])),
    ("rectifier", lambda: (rc(-11, -11, 22, 22), ln(-11, 11, 11, -11), tx(-5, -2, "~", 10), tx(5, 9, "=", 8), leads(11))), ("inverter", lambda: (rc(-11, -11, 22, 22), ln(-11, 11, 11, -11), tx(-5, -2, "=", 8), tx(5, 9, "~", 10), leads(11))), ("DC/DC converter", lambda: (rc(-11, -11, 22, 22), ln(-11, 11, 11, -11), tx(-5, -2, "=", 8), tx(5, 9, "=", 8), leads(11))),
    ("Hall sensor", lambda: (rc(-8, -8, 16, 16), ln(-8, -8, 8, 8), ln(-8, 8, 8, -8), leads(8), ln(0, -14, 0, -8), ln(0, 8, 0, 14))), ("thermocouple", lambda: (ln(-16, -8, 8, 0, w=1.8), ln(-16, 8, 8, 0), tx(-20, -5, "+"), tx(-20, 11, "−"), dt(8, 0))), ("solar cell", lambda: (leads(2), ln(-2, -10, -2, 10), ln(2, -5, 2, 5, w=2.2), ci(0, 0, 12), [ar(-18 + k, -15, -11 + k, -8, s=3, w=.7) for k in (0, 6)])),
    ("motor driving\na load", lambda: (circ("M", 8, 7), ln(8, 0, 24, 0, w=.01), ln(8, -1.2, 22, -1.2), ln(8, 1.2, 22, 1.2), rc(18, -6, 5, 12, "g"))), ("bus line, n wires", lambda: (ln(-24, 0, 24, 0, w=2), ln(-4, 6, 4, -6), tx(8, -5, "8"))),
]
print("61A", chart("61A-01", 10, 62, A1) + chart("61A-02", 8, 60, A2) + chart("61A-03", 9, 64, A3) + chart("61A-04", 9, 62, A4))

# ---- 61B
AND, OR = "M-11,-9 H0 A9,9 0 0 1 0,9 H-11 Z", "M-13,-9 Q-6,0 -13,9 Q3,9 11,0 Q3,-9 -13,-9 Z"


def gate(sym: str, shape: str, inv: bool =False, n: int =2, xor: bool =False):
    def go():
        rc(-31, -10, 18, 20); tx(-22, 3, sym, 8); o = 4 if inv else 0
        for y in ((-5, 5) if n == 2 else (0,)): ln(-36, y, -31, y); ln(1, y, 7 + (3 if shape == OR else 0) if shape != "T" else 9, y)
        if inv: ci(-11, 0, 2, "w")
        ln(-13 + o, 0, -7, 0)
        from symbolkit import figure
        figure.raw('<g transform="translate(20 0)">')
        if shape == "T": pg(-11, -9, -11, 9, 8, 0, fill="w"); e = 8
        else: pt(shape, fill="w"); e = 9 if shape == AND else 11
        if xor: pt("M-16.5,-9 Q-9.5,0 -16.5,9")
        if inv: ci(e + 2, 0, 2, "w")
        ln(e + o, 0, e + o + 4, 0); figure.raw("</g>")
    return go


def ff(a: str, b: str, t: str = ""):
    return (rc(-13, -14, 26, 28), ln(-22, -7, -13, -7), ln(-22, 6, -13, 6), ln(13, -7, 22, -7), ln(13, 6, 22, 6), tx(-8, -4, a), tx(8, -4, "Q"), tx(8, 9, "Q̅"), pg(-13, 3, -13, 9, -8, 6), tx(-3, 9, b, 6.5))
B1 = [("buffer: *Y* = *A*", gate("1", "T", n=1)), ("NOT: *Y* = not *A*", gate("1", "T", True, 1)), ("AND: both 1", gate("&", AND)), ("NAND: not both 1", gate("&", AND, True)), ("OR: at least one 1", gate("≥1", OR)), ("NOR: no input 1", gate("≥1", OR, True)), ("XOR: exactly one 1", gate("=1", OR, xor=True)),
      ("XNOR: inputs equal", gate("=1", OR, True, xor=True)), ("Schmitt trigger", lambda: (pg(-13, -12, -13, 12, 13, 0, fill="w"), ln(-22, 0, -13, 0), ln(13, 0, 22, 0), ln(-10, 3, -5, 3, -5, -3, -1, -3), ln(-7, 3, -7, -3, -5, -3))), ("tri-state buffer", lambda: (pg(-13, -10, -13, 10, 11, 0, fill="w"), ln(-22, 0, -13, 0), ln(11, 0, 22, 0), ln(0, -14, 0, -4.6))), ("D flip-flop", lambda: ff("D", "")), ("multiplexer", lambda: (pg(-9, -14, -9, 14, 9, 8, 9, -8), [ln(-20, y, -9, y) for y in (-9, -3, 3, 9)], ln(9, 0, 20, 0), ln(0, 11, 0, 16))),
      ("A/D converter", lambda: (pg(-16, 0, -9, -10, 14, -10, 14, 10, -9, 10), tx(1, 3, "A/D"), ln(-24, 0, -16, 0), ln(14, 0, 24, 0, w=2))), ("D/A converter", lambda: (pg(16, 0, 9, -10, -14, -10, -14, 10, 9, 10), tx(-1, 3, "D/A"), ln(-24, 0, -14, 0, w=2), ln(16, 0, 24, 0)))]
bx = lambda s="", sz=8: (rc(-14, -11, 28, 22, "w"), ln(-26, 0, -14, 0), ar(14, 0, 27, 0), tx(0, 3, s, sz))
ax0 = lambda: (ln(-11, 0, 11, 0, w=.4), ln(0, -9, 0, 9, w=.4))
B2 = [("transfer block", lambda: bx("*G*(s)")), ("summing junction", lambda: (ci(0, 0, 6, "w"), ln(-4.2, -4.2, 4.2, 4.2, w=.5), ln(-4.2, 4.2, 4.2, -4.2, w=.5), ar(-22, 0, -6, 0), ar(0, 16, 0, 6), ar(6, 0, 22, 0), tx(-10, -4, "+"), tx(7, 13, "−"))), ("branch point", lambda: (ar(-22, 0, 22, 0), dt(0, 0), ar(0, 0, 0, 14))), ("gain", lambda: (pg(-10, -11, -10, 11, 12, 0), tx(-4, 3, "*K*", 8), ln(-24, 0, -10, 0), ar(12, 0, 25, 0))), ("integrator", lambda: bx("1/s")), ("derivative", lambda: bx("s")), ("dead time", lambda: bx("e^{−sT}")),
      ("saturation", lambda: (bx(), ax0(), ln(-11, 7, -5, 7, 5, -7, 11, -7, w=1.3))), ("dead zone", lambda: (bx(), ax0(), ln(-11, 8, -4, 0, 4, 0, 11, -8, w=1.3))), ("hysteresis", lambda: (bx(), ax0(), ln(-11, 7, 4, 7, 4, -7, 11, -7, w=1.2), ln(-4, 7, -4, -7, 4, -7, w=1.2))), ("sign, relay", lambda: (bx(), ax0(), ln(-11, 7, 0, 7, 0, -7, 11, -7, w=1.3))), ("sampler", lambda: (ln(-24, 0, -8, 0), ln(-8, 0, 7, -9), ln(8, 0, 24, 0), ac(-6, 0, 12, 70, 5, .7, arrow=True), tx(14, -9, "*T*"))), ("zero-order hold", lambda: (bx(), ln(-10, 7, -10, 2, -4, 2, -4, -3, 2, -3, 2, -7, 9, -7, w=1.2))), ("PID controller", lambda: bx("PID"))]
def sh(*p: float):
    return pg(*p, fill="w")
B3 = [("start, end", lambda: rc(-22, -9, 44, 18, "w", r=9)), ("process, step", lambda: rc(-22, -10, 44, 20, "w")), ("decision", lambda: sh(-24, 0, 0, -13, 24, 0, 0, 13)), ("input, output\n(data)", lambda: sh(-16, -10, 24, -10, 16, 10, -24, 10)), ("predefined\nprocess", lambda: (rc(-22, -10, 44, 20, "w"), ln(-17, -10, -17, 10), ln(17, -10, 17, 10))), ("preparation", lambda: sh(-24, 0, -16, -10, 16, -10, 24, 0, 16, 10, -16, 10)), ("manual input", lambda: sh(-22, -4, 22, -11, 22, 10, -22, 10)), ("manual\noperation", lambda: sh(-24, -10, 24, -10, 16, 10, -16, 10)), ("document", lambda: pt("M-20,-11 H20 V8 C10,2 4,8 0,9 S-14,14 -20,9 Z", fill="w")),
      ("database,\ndirect access", lambda: (pt("M-16,-9 V9 A16,4 0 0 0 16,9 V-9", fill="w"), pt("M-16,-9 A16,4 0 0 1 16,-9 A16,4 0 0 1 -16,-9 Z", fill="w"))), ("stored data", lambda: pt("M-16,-10 H22 Q14,0 22,10 H-16 Q-24,0 -16,-10 Z", fill="w")), ("display", lambda: pt("M-24,0 L-14,-10 H12 Q22,-8 22,0 T12,10 H-14 Z", fill="w")), ("delay", lambda: pt("M-20,-10 H8 A10,10 0 0 1 8,10 H-20 Z", fill="w")), ("connector", lambda: (ci(0, 0, 8, "w"), tx(0, 3, "A"))), ("parallel mode", lambda: (ln(-22, -3, 22, -3), ln(-22, 3, 22, 3))), ("loop limits", lambda: (pg(-18, -3, -18, -9, -13, -14, 13, -14, 18, -9, 18, -3, fill="w"), pg(-18, 3, 18, 3, 18, 9, 13, 14, -13, 14, -18, 9, fill="w"))), ("comment", lambda: (ln(-22, 0, -8, 0, d=1), ln(2, -10, -8, -10, -8, 10, 2, 10), tx(-3, 3, "text", 7, "s"))), ("flow line", lambda: ar(-22, 0, 22, 0))]
def cls(): rc(-18, -14, 36, 28, "w"); ln(-18, -5, 18, -5); ln(-18, 4, 18, 4); tx(0, -7, "Motor", 6.8, bold=True); tx(-16, 2, "− speed", 6, "s"); tx(-16, 11, "+ start()", 6, "s")
B4 = [("class: name, data,\noperations", cls), ("interface", lambda: (ci(0, -6, 5, "w"), ln(0, -1, 0, 8), rc(-14, 8, 28, 7, "w"))), ("association with\nmultiplicity", lambda: (ln(-24, 0, 24, 0), tx(-19, -4, "1"), tx(17, -4, "0..∗"))), ("directed\nassociation", lambda: (ln(-22, 0, 22, 0), ln(15, -5, 22, 0, 15, 5))), ("aggregation\n(has, shared)", lambda: (pg(-22, 0, -14, -4, -6, 0, -14, 4, fill="w"), ln(-6, 0, 24, 0))), ("composition\n(consists of)", lambda: (pg(-22, 0, -14, -4, -6, 0, -14, 4, fill="k"), ln(-6, 0, 24, 0))), ("inheritance\n(is a)", lambda: (ln(-22, 0, 10, 0), pg(10, -6, 10, 6, 22, 0, fill="w"))), ("realization of\nan interface", lambda: (ln(-22, 0, 10, 0, d=1), pg(10, -6, 10, 6, 22, 0, fill="w"))), ("dependency\n(uses)", lambda: (ln(-22, 0, 22, 0, d=1), ln(15, -5, 22, 0, 15, 5))),
      ("package", lambda: (rc(-20, -13, 16, 6, "w"), rc(-20, -7, 40, 20, "w"))), ("component", lambda: (rc(-18, -11, 36, 23, "w"), rc(8, -8, 7, 8, "w"), rc(5.5, -6.5, 5, 2, "w", .6), rc(5.5, -3.2, 5, 2, "w", .6))), ("node (hardware)", lambda: (rc(-18, -7, 30, 19, "w"), pg(-18, -7, -12, -13, 18, -13, 12, -7, fill="w"), pg(12, -7, 18, -13, 18, 6, 12, 12, fill="w"))), ("actor", lambda: (ci(0, -10, 4, "w"), ln(0, -6, 0, 4), ln(-8, -2, 8, -2), ln(-6, 13, 0, 4, 6, 13))), ("use case", lambda: pt("M-22,0 A22,10 0 1 1 22,0 A22,10 0 1 1 -22,0 Z", fill="w")), ("state", lambda: (rc(-20, -10, 40, 20, "w", r=6), tx(0, 3, "Idle"))), ("start and end\nof activity", lambda: (ci(-11, 0, 5, "k"), ci(11, 0, 6.5, "w"), ci(11, 0, 3.6, "k"))), ("fork, join", lambda: (ln(-18, 0, 18, 0, w=3), ar(0, -14, 0, -1.5), ar(-11, 0, -11, 14), ar(11, 0, 11, 14))), ("sequence: call,\nanswer", lambda: (ln(-18, -14, -18, 14, d=1), ln(18, -14, 18, 14, d=1), rc(15.5, -9, 5, 18, "w"), ar(-18, -6, 15.5, -6, s=5), ar(15.5, 6, -18, 6, d=1)))]
print("61B", chart("61B-01", 7, 64, B1) + chart("61B-02", 7, 62, B2) + chart("61B-03", 9, 64, B3) + chart("61B-04", 9, 67, B4))
