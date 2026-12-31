"""Draw mechanical-drawing (61C), fluid-power (61D) and process/safety (61E) symbols."""

from __future__ import annotations

from collections.abc import Callable, Iterable

import symbolkit as S
from figkit import Fill
from symbolkit import ac, ar, chart, ci, dt, ln, pg, pt, rc, tx


def raw(s: str):
    return S.figure.raw(s)
def phantom(*p: float):
    return raw(f'<path d="M{p[0]} {p[1]}L{p[2]} {p[3]}" stroke="black" stroke-width=".7" fill="none" stroke-dasharray="9 2 1.2 2 1.2 2"/>')


def cone(x: float, flip: bool =False): pg(x - 9, -4, x + 9, -8, x + 9, 8, x - 9, 4); ln(x - 12, 0, x + 12, 0, w=.5, d=3)
def rings(x: float): ci(x, 0, 8); ci(x, 0, 4); ln(x - 11, 0, x + 11, 0, w=.5, d=3); ln(x, -11, x, 11, w=.5, d=3)


C1 = [
    ("visible edge", lambda: ln(-26, 0, 26, 0, w=1.9)), ("dimension, extension\nand hatch line", lambda: ln(-26, 0, 26, 0, w=.6)), ("hidden edge", lambda: ln(-26, 0, 26, 0, w=.8, d=1)), ("center line,\npitch circle", lambda: ln(-26, 0, 26, 0, w=.7, d=3)),
    ("other position,\nneighboring part", lambda: phantom(-26, 0, 26, 0)), ("break line", lambda: ln(-26, 0, -4, 0, -2, -7, 2, 7, 4, 0, 26, 0, w=.7)), ("cut surface", lambda: rc(-18, -10, 36, 20, "h1", 1.4)), ("symmetry", lambda: (ln(-26, 0, 26, 0, w=.7, d=3), ln(-20, -5, -20, 5), ln(-17, -5, -17, 5), ln(17, -5, 17, 5), ln(20, -5, 20, 5))),
    ("first-angle\nprojection", lambda: (cone(-14), rings(15))), ("third-angle\nprojection", lambda: (rings(-15), cone(14))), ("cutting plane\nA–A", lambda: (ln(-22, 4, 22, 4, w=.7, d=3), ln(-24, 4, -16, 4, w=2), ln(16, 4, 24, 4, w=2), ar(-20, 4, -20, -8), ar(20, 4, 20, -8), tx(-27, -4, "A", 8), tx(27, -4, "A", 8))), ("detail Z,\nenlarged 5:1", lambda: (ci(-4, 0, 10, None, .7), ln(3, -7, 12, -14, w=.7), tx(17, -12, "Z", 9), ln(-14, 3, -4, 3, -4, -3, 6, -3, w=1.6))),
    ("outside thread", lambda: (rc(-20, -8, 34, 16, None, 1.5), ln(-20, -5, 14, -5, w=.6), ln(-20, 5, 14, 5, w=.6), ln(-24, 0, 20, 0, w=.5, d=3))), ("inside thread", lambda: (rc(-20, -12, 40, 24, "h1", 1.3), rc(-20, -5, 40, 10, "w", 1.3), ln(-20, -8, 20, -8, w=.6), ln(-20, 8, 20, 8, w=.6), ln(-24, 0, 24, 0, w=.5, d=3))), ("rolling bearing\n(simplified)", lambda: (rc(-9, -11, 18, 22, None, 1.3), ln(-4, 0, 4, 0, w=1.2), ln(0, -4, 0, 4, w=1.2))), ("gear\n(simplified)", lambda: (rc(-7, -13, 14, 26, None, 1.3), ln(-11, -10, 11, -10, w=.6, d=3), ln(-11, 10, 11, 10, w=.6, d=3), ln(-13, 0, 13, 0, w=.5, d=3))),
]
def val(s: str, z: float = 11):
    return tx(0, 4, s, z)
def dia(x: float, y: float = 0, r: float = 4):
    return (ci(x, y, r), ln(x - 5, y + 6, x + 5, y - 6))
C2 = [
    ("diameter", lambda: (dia(-9), tx(6, 4, "20", 11))), ("radius", lambda: val("R 5")), ("sphere diameter", lambda: (tx(-16, 4, "S", 11), dia(-7), tx(8, 4, "20", 11))), ("square", lambda: (rc(-14, -4, 8, 8), tx(5, 4, "12", 11))), ("thickness", lambda: val("*t* = 2")), ("chamfer", lambda: val("2 × 45°")), ("counterbore", lambda: (ln(-16, -4, -16, 4, -6, 4, -6, -4), dia(1), tx(14, 4, "11", 11))), ("countersink", lambda: (ln(-17, -4, -11, 4, -5, -4), dia(2), tx(14, 4, "9", 11))), ("depth", lambda: (ln(-14, -4, -4, -4), ar(-9, -4, -9, 6, s=4), tx(6, 4, "15", 11))), ("number of\nequal features", lambda: (tx(-10, 4, "4 ×", 11), dia(6), tx(17, 4, "6", 11))),
    ("arc length", lambda: (ac(-10, 4, 7, 20, 160), tx(6, 4, "30", 11))), ("slope", lambda: (pg(-20, 4, -4, 4, -4, -4), tx(9, 4, "1:20", 11))), ("taper", lambda: (pg(-20, 0, -5, -5, -5, 5), tx(10, 4, "1:5", 11))), ("theoretically\nexact", lambda: (rc(-12, -8, 24, 16), val("30"))), ("for information", lambda: val("(48)")), ("not to scale", lambda: (val("60"), ln(-7, 7, 7, 7))), ("fine thread", lambda: val("M8 × 1")), ("hole and\nshaft fit", lambda: val("20 H7/g6", 10)), ("limits", lambda: (tx(-8, 4, "25", 11), tx(9, -1, "+0.2", 7.5), tx(9, 8, "−0.1", 7.5))), ("general tolerance", lambda: val("± 0.1")),
]
def circ(c: str):
    return (ci(0, 0, 8, None, .8), tx(0, 3.4, c, 10))
C3 = [
    ("straightness", lambda: ln(-10, 0, 10, 0, w=1.4)), ("flatness", lambda: pg(-12, 5, -5, -5, 12, -5, 5, 5)), ("roundness", lambda: ci(0, 0, 7)), ("cylindricity", lambda: (ci(0, 0, 5), ln(-9, 6, -3, -8), ln(3, 8, 9, -6))), ("profile of a line", lambda: ac(0, 4, 9, 0, 180)), ("profile of a\nsurface", lambda: (ac(0, 4, 9, 0, 180), ln(-9, 4, 9, 4))), ("parallelism", lambda: (ln(-6, 7, 0, -7), ln(0, 7, 6, -7))), ("perpendicularity", lambda: (ln(-9, 6, 9, 6), ln(0, 6, 0, -8))), ("angularity", lambda: ln(10, 6, -9, 6, 8, -7)),
    ("position", lambda: (ci(0, 0, 6), ln(-10, 0, 10, 0), ln(0, -10, 0, 10))), ("concentricity,\ncoaxiality", lambda: (ci(0, 0, 7.5), ci(0, 0, 3.8))), ("symmetry", lambda: (ln(-7, -4, 7, -4), ln(-11, 0, 11, 0), ln(-7, 4, 7, 4))), ("circular run-out", lambda: ar(-6, 7, 7, -7, s=6)), ("total run-out", lambda: (ln(-11, 7, 3, 7), ar(-11, 7, 0, -7, s=5), ar(1, 7, 12, -7, s=5))), ("tolerance frame", lambda: (rc(-27, -7, 14, 14), ci(-20, 0, 4), ln(-26, 0, -14, 0), ln(-20, -6, -20, 6), rc(-13, -7, 26, 14), tx(0, 3, "⌀0.1", 8), rc(13, -7, 13, 14), tx(19.5, 3, "A", 8))), ("datum feature A", lambda: (rc(-7, -13, 14, 13), tx(0, -3, "A", 9), ln(0, 0, 0, 6), pg(-5, 12, 5, 12, 0, 5, fill="k"), ln(-16, 12, 16, 12))),
    ("maximum material\nrequirement", lambda: circ("M")), ("least material\nrequirement", lambda: circ("L")), ("envelope\nrequirement", lambda: circ("E")), ("projected zone", lambda: circ("P")), ("free state", lambda: circ("F")), ("datum target", lambda: (ci(0, 0, 11), ln(-11, 0, 11, 0), tx(0, 8, "A1", 7.5), tx(0, -3, "⌀5", 6.5))), ("common zone", lambda: (rc(-20, -7, 40, 14), tx(0, 3, "0.2 CZ", 9))), ("all around", lambda: (ln(-16, 9, -2, -3, 18, -3), ci(-2, -3, 4))),
]
tick = lambda: ln(-12, -2, -6, 8, 6, -12)
def weld(fn: Callable[[], object], tail: bool =False):
    def go():
        ln(-24, 0, 18, 0, w=1.1); ln(-24, 3, 18, 3, w=.6, d=1); ar(-24, 0, -29, 13, s=4); fn()
        if tail: ln(22, -5, 18, 0, 22, 5)
    return go
C4 = [
    ("surface, any\nprocess", tick), ("material must\nbe removed", lambda: (tick(), ln(-12, -2, -.2, -2))), ("no removal\nallowed", lambda: (tick(), ci(-5.8, .4, 4))), ("roughness limit\nin µm", lambda: (tick(), ln(-12, -2, -.2, -2), ln(6, -12, 26, -12), tx(16, -4, "*Ra* 1.6", 7.5))), ("lay parallel,\nperpendicular", lambda: (tx(-9, 5, "=", 14), ln(6, 5, 16, 5), ln(11, 5, 11, -6))), ("lay crossed, in\nmany directions", lambda: (tx(-9, 5, "X", 12), tx(10, 5, "M", 12))), ("lay circular,\nradial", lambda: (tx(-9, 5, "C", 12), tx(10, 5, "R", 12))), ("fillet weld,\nthroat 5 mm", weld(lambda: (pg(-4, 0, -4, -9, 6, 0), tx(-12, -3, "*a*5", 8)))), ("fillet weld on\nboth sides", weld(lambda: (pg(-4, 0, -4, -9, 6, 0), pg(-4, 0, -4, 9, 6, 0)))),
    ("square butt weld", weld(lambda: (ln(-4, 0, -4, -9), ln(1, 0, 1, -9)))), ("V butt weld", weld(lambda: ln(-8, -9, -2, 0, 4, -9))), ("single bevel\nbutt weld", weld(lambda: (ln(-3, 0, -3, -9), ln(-3, 0, 5, -9)))), ("U butt weld", weld(lambda: (ln(-2, 0, -2, -3), pt("M-8,-9 Q-7,-3 -2,-3 Q3,-3 4,-9")))), ("double V\n(X) weld", weld(lambda: (ln(-8, -9, -2, 0, 4, -9), ln(-8, 9, -2, 0, 4, 9)))), ("spot weld", weld(lambda: ci(-2, 0, 5, "w"))), ("plug weld", weld(lambda: ln(-8, 0, -8, -8, 4, -8, 4, 0))), ("weld all around", weld(lambda: (pg(-4, 0, -4, -9, 6, 0), ci(-24, 0, 4)))), ("weld on site,\nprocess in tail", weld(lambda: (pg(-4, 0, -4, -9, 6, 0), ln(-24, 0, -24, -14), pg(-24, -14, -24, -8, -16, -11, fill="k"), tx(20, 14, "111", 6.5)), True)),
]
print("61C", chart("61C-01", 8, 62, C1) + chart("61C-02", 10, 55, C2) + chart("61C-03", 8, 57, C3) + chart("61C-04", 9, 62, C4))

# ---- 61D fluid power
def pump(var: bool =False, motor: bool =False, air: bool =False, two: bool =False):
    fl = None if air else "k"; ci(0, 0, 10, "w"); ln(0, -17, 0, -10); ln(0, 10, 0, 17); ln(10, -1.2, 20, -1.2); ln(10, 1.2, 20, 1.2)
    (pg(-4, -9, 4, -9, 0, -3, fill=fl) if motor else pg(-4, -3.6, 4, -3.6, 0, -10, fill=fl))
    if two: pg(-4, 9, 4, 9, 0, 3, fill=fl) if motor else pg(-4, 3.6, 4, 3.6, 0, 10, fill=fl)
    if var: ar(-13, 11, 13, -12)
tank = lambda x=0, y=0: ln(x - 8, y - 5, x - 8, y + 3, x + 8, y + 3, x + 8, y - 5)
D1 = [
    ("working line", lambda: ln(-24, 0, 24, 0, w=1.3)), ("pilot, drain line", lambda: ln(-24, 0, 24, 0, d=1)), ("assembly border", lambda: rc(-22, -11, 44, 22, None, .7, 3)), ("flexible hose", lambda: (pt("M-20,-5 Q0,14 20,-5"), dt(-20, -5), dt(20, -5))), ("quick coupling", lambda: (ln(-24, 0, -2, 0), ln(2, 0, 24, 0), ln(-7, -5, -2, 0, -7, 5), ln(7, -5, 2, 0, 7, 5))), ("hydraulic source", lambda: (ln(0, -14, 0, -4), pg(-6, 6, 6, 6, 0, -4, fill="k"))), ("compressed air\nsource", lambda: (ln(0, -14, 0, -4), pg(-6, 6, 6, 6, 0, -4))), ("tank (reservoir)", lambda: (tank(0, 3), ln(0, -14, 0, 2))), ("exhaust to air", lambda: (ln(0, -14, 0, -2), pg(-6, -2, 6, -2, 0, 7))), ("silencer", lambda: (ln(0, -16, 0, -8), rc(-6, -8, 12, 14), ln(-6, -3, 6, -3), ln(-6, 1, 6, 1), pg(-4, 6, 4, 6, 0, 12))),
    ("hydraulic pump,\nfixed", pump), ("hydraulic pump,\nvariable", lambda: pump(True)), ("hydraulic motor,\nfixed", lambda: pump(motor=True)), ("motor, both\ndirections", lambda: pump(motor=True, two=True)), ("air compressor", lambda: pump(air=True)), ("air motor", lambda: pump(motor=True, air=True)), ("vacuum pump", lambda: (ci(0, 0, 10, "w"), ln(0, -17, 0, -10), ln(0, 10, 0, 17), pg(-4, 3.6, 4, 3.6, 0, 10), ln(10, -1.2, 20, -1.2), ln(10, 1.2, 20, 1.2))), ("electric motor", lambda: (ci(0, 0, 10, "w"), tx(0, 3.4, "M", 9), ln(10, -1.2, 20, -1.2), ln(10, 1.2, 20, 1.2))), ("gas-loaded\naccumulator", lambda: (rc(-6, -14, 12, 25, "w", r=6), ln(-6, -2, 6, -2), pg(-3, -10, 3, -10, 0, -5), ln(0, 11, 0, 17))), ("air tank", lambda: (rc(-15, -7, 30, 14, "w", r=7), ln(-24, 0, -15, 0), ln(15, 0, 24, 0))),
]
def cyl(rod: float =1, spring: float =0, cush: bool =False, ports: int =2):
    rc(-20, -7, 34, 14, "w"); rc(-6, -7, 4, 14, "gg"); ln(-2, -1.3, 25, -1.3); ln(-2, 1.3, 25, 1.3); ln(25, -1.3, 25, 1.3)
    if rod == 2: ln(-6, -1.3, -28, -1.3); ln(-6, 1.3, -28, 1.3)
    ln(-17, 7, -17, 14)
    if ports == 2: ln(11, 7, 11, 14)
    if spring: ln(-2, 0, 0, -6, 3, 6, 6, -6, 9, 6, 12, -6, 14, 0, w=.8)
    if cush:
        rc(-9, -3, 3, 6, "w"); rc(-2, -3, 3, 6, "w"); ar(-12, 5, 6, -13, s=4, w=.7)
def box(x: float): rc(x, -8, 16, 16, "w")
def up(x: float, a: bool =False): ar(x, 8, x, -8) if not a else ar(x, -8, x, 8)
def T(x: float, y: float):
    return ln(x - 2.6, y, x + 2.6, y)
def stop(x: float, top: bool =True): (ln(x, -8, x, -4), T(x, -4)) if top else (ln(x, 8, x, 4), T(x, 4))
def spring(x: float, s: float =1): ln(x, 0, x + 2 * s, -4, x + 4 * s, 4, x + 6 * s, -4, x + 8 * s, 4, w=.8)
def coil(x: float, s: float =1): rc(min(x, x + 9 * s), -4, 9, 8, "w"); ln(x + (2 if s > 0 else -2), 4, x + (6 if s > 0 else -6), -4, w=.7)
def v22(): box(-16); box(0); up(-8); stop(8, True); stop(8, False); ln(8, 8, 8, 13); ln(8, -8, 8, -13); coil(-16, -1); spring(16)
def v32(): box(-16); box(0); ar(-12, 8, -12, -8); stop(-4, False); ar(4, -8, 12, 8); stop(4, False); ln(4, -8, 4, -13); [ln(x, 8, x, 13) for x in (4, 12)]; coil(-16, -1); spring(16)
def cross(x: float): ar(x + 4, 8, x + 12, -8); ar(x + 4, -8, x + 12, 8)
def para(x: float): ar(x + 4, 8, x + 4, -8); ar(x + 12, -8, x + 12, 8)
def v42(): box(-16); box(0); para(-16); cross(0); [(ln(x, 8, x, 13), ln(x, -8, x, -13)) for x in (4, 12)]; coil(-16, -1); spring(16)
def v43(): box(-24); box(-8); box(8); para(-24); cross(8); [(stop(x, True), stop(x, False), ln(x, 8, x, 13), ln(x, -8, x, -13)) for x in (-4, 4)]
def v52(): rc(-22, -8, 22, 16, "w"); rc(0, -8, 22, 16, "w"); ar(-11, 8, -15, -8); ar(-7, -8, -3, 8); stop(-19, False); ar(11, 8, 15, -8); ar(7, -8, 3, 8); stop(19, False); [ln(x, 8, x, 13) for x in (3, 11, 19)]; [ln(x, -8, x, -13) for x in (7, 15)]
def act(fn: Callable[[], object]):
    return (lambda: (rc(-2, -8, 16, 16, "w"), fn()))
D2 = [
    ("cylinder, single\nacting, spring", lambda: cyl(spring=1, ports=1)), ("cylinder,\ndouble acting", cyl), ("cylinder, double\nrod", lambda: cyl(rod=2)), ("cylinder, cushion\nadjustable", lambda: cyl(cush=True)), ("rotary actuator", lambda: (pt("M-10,8 V0 A10,10 0 0 1 10,0 V8 Z", fill="w"), ln(-5, 8, -5, 15), ln(5, 8, 5, 15), ln(10, -1.2, 20, -1.2), ln(10, 1.2, 20, 1.2))), ("2/2 valve, closed\nat rest", v22), ("3/2 valve, closed\nat rest", v32), ("4/2 valve", v42),
    ("4/3 valve, closed\ncenter", v43), ("5/2 valve", v52), ("push button", act(lambda: (ln(-2, -1.2, -12, -1.2), ln(-2, 1.2, -12, 1.2), ac(-12, 0, 5, 90, 270), ln(-12, -5, -12, 5)))), ("lever", act(lambda: (ln(-2, 0, -10, 0), ln(-10, 0, -14, -10), ci(-15, -12, 2, "w"), dt(-10, 0, 1.2)))), ("roller", act(lambda: (ln(-2, -1.2, -10, -1.2), ln(-2, 1.2, -10, 1.2), ci(-13, 0, 3.4, "w")))), ("solenoid", act(lambda: coil(-2, -1))), ("proportional\nsolenoid", act(lambda: (coil(-2, -1), ar(-13, 9, 0, -8, s=3, w=.7)))), ("pilot pressure\n(oil)", act(lambda: (ln(-22, 0, -10, 0, d=1), pg(-10, -4, -10, 4, -2, 0, fill="k")))),
]
thr = lambda: (ln(-24, 0, 24, 0), pt("M-8,-9 Q0,-2 8,-9"), pt("M-8,9 Q0,2 8,9"))
def ball(x: float =0): ci(x, 0, 4, "w"); ln(x + 1, -7, x + 6.5, 0, x + 1, 7)
def pres(closed: bool =True, relief: bool =True):
    rc(-8, -9, 16, 18, "w"); x = -4 if closed else 0; ar(x, 9, x, -9); ln(0, 9, 0, 17); ln(0, -9, 0, -17); ln(8, 0, 10, -4, 12, 4, 14, -4, 16, 4, 18, 0, w=.8); ar(9, 8, 19, -9, s=3, w=.7)
    (ln(0, 13, -14, 13, -14, 0, -8, 0, d=1) if relief else ln(0, -13, -14, -13, -14, 0, -8, 0, d=1))
dia_ = lambda: (pg(-11, 0, 0, -11, 11, 0, 0, 11, fill="w"), ln(-24, 0, -11, 0), ln(11, 0, 24, 0))
D3 = [
    ("check valve", lambda: (ln(-24, 0, -4, 0), ln(6.5, 0, 24, 0), ball())), ("check valve,\nspring loaded", lambda: (ln(-24, 0, -13, 0, -11, -4, -8, 4, -6, -4, -4, 0), ln(6.5, 0, 24, 0), ball())), ("check valve,\npilot opened", lambda: (ln(-24, 0, -4, 0), ln(6.5, 0, 24, 0), ball(), rc(-14, -10, 28, 20, None, .7, 3), ln(4, 16, 4, 10, d=1), ln(4, 10, 4, 5, d=1))), ("shuttle valve (OR)", lambda: (rc(-14, -6, 28, 12, "w"), ln(-24, 0, -14, 0), ln(14, 0, 24, 0), ln(0, -14, 0, -6), ci(-7, 0, 4, "w"), ln(-14, -4, -11, 0, -14, 4), ln(14, -4, 11, 0, 14, 4))), ("throttle, fixed", thr), ("throttle,\nadjustable", lambda: (thr(), ar(-10, 11, 10, -12))), ("one-way flow\ncontrol", lambda: (rc(-20, -13, 40, 27, None, .7, 3), ln(-24, -4, 24, -4), pt("M-6,-11 Q0,-6 6,-11"), pt("M-6,3 Q0,-2 6,3"), ar(-7, 4, 8, -12, s=3, w=.8), ln(-14, -4, -14, 9, -3.5, 9), ci(0, 9, 3.2, "w"), ln(1, 4, 5, 9, 1, 14), ln(5, 9, 14, 9, 14, -4))), ("pressure relief\nvalve", pres), ("pressure reducing\nvalve", lambda: pres(False, False)),
    ("filter", lambda: (dia_(), ln(0, -11, 0, 11, d=1))), ("water separator", lambda: (dia_(), ln(-6, 5, 6, 5), ln(0, 11, 0, 16))), ("air dryer", lambda: (dia_(), pt("M-5,-1 a2.6,2.6 0 0 1 5,0 a2.6,2.6 0 0 1 5,0"), pt("M-5,4 a2.6,2.6 0 0 1 5,0 a2.6,2.6 0 0 1 5,0"))), ("lubricator", lambda: (dia_(), ln(0, -11, 0, -5))), ("cooler", lambda: (dia_(), ar(0, -2, 0, -10, s=3), ar(0, 2, 0, 10, s=3))), ("heater", lambda: (dia_(), ar(0, -10, 0, -2, s=3), ar(0, 10, 0, 2, s=3))), ("pressure gauge", lambda: (ci(0, -2, 9, "w"), ar(-5, 3, 5, -8, s=4), ln(0, 7, 0, 16))), ("flow meter", lambda: (ln(-24, 0, 24, 0), ci(0, 0, 9, "w"), pt("M-6,-5 Q0,0 6,-5"), pt("M-6,5 Q0,0 6,5"))), ("thermometer", lambda: (ci(0, -2, 9, "w"), ln(0, -8, 0, 2, w=1.6), dt(0, 2, 2), ln(0, 7, 0, 16))),
]
print("61D", chart("61D-01", 10, 66, D1) + chart("61D-02", 8, 68, D2) + chart("61D-03", 9, 70, D3))

# ---- 61E process plants and safety
def bow(fill: Fill = None):
    return (ln(-24, 0, -11, 0), ln(11, 0, 24, 0), pg(-11, -7, -11, 7, 11, -7, 11, 7, fill=fill))
def top(s: str):
    return (ln(0, 0, 0, -8), rc(-6, -18, 12, 10, "w"), tx(0, -10, s, 8))
E1 = [
    ("shut-off valve,\ngate valve", bow), ("globe valve", lambda: (bow(), dt(0, 0, 3.4))), ("ball valve", lambda: (bow(), ci(0, 0, 4, "w"))), ("butterfly valve", lambda: (ln(-24, 0, -9, 0), ln(9, 0, 24, 0), ln(-9, -7, -9, 7), ln(9, -7, 9, 7), ln(-9, 7, 9, -7), dt(0, 0, 2.2))), ("non-return valve", lambda: (ln(-24, 0, -10, 0), ln(10, 0, 24, 0), ln(-10, -7, -10, 7), ln(10, -7, 10, 7), ln(-10, -7, 10, 7), ci(-10, -7, 1.8, "k"))), ("needle valve", lambda: (bow(), pg(-2.4, -7, 2.4, -7, 0, 3, fill="k"))), ("three-way valve", lambda: (bow(), pg(-7, 12, 7, 12, 0, 0, fill="w"), ln(0, 12, 0, 17))), ("safety valve", lambda: (pg(-7, 11, 7, 11, 0, 0, fill="w"), pg(11, -7, 11, 7, 0, 0, fill="w"), ln(11, 0, 24, 0), ln(0, 11, 0, 17), ln(0, 0, 0, -4, -4, -6, 4, -9, -4, -12, 0, -14))), ("manual valve", lambda: (bow(), ln(0, 0, 0, -10), ln(-6, -10, 6, -10))),
    ("control valve,\npneumatic", lambda: (bow(), ln(0, 0, 0, -9), pt("M-8,-9 A8,7 0 0 1 8,-9 Z", fill="w"))), ("motor valve", lambda: (bow(), ln(0, 0, 0, -8), ci(0, -13, 5.5, "w"), tx(0, -10.4, "M", 7))), ("solenoid valve", lambda: (bow(), top("S"))), ("flanged joint", lambda: (ln(-24, 0, -1.6, 0), ln(1.6, 0, 24, 0), ln(-1.6, -7, -1.6, 7), ln(1.6, -7, 1.6, 7))), ("blind end", lambda: (ln(-24, 0, 4, 0), ln(4, -7, 4, 7, w=2.4))), ("reducer", lambda: (ln(-24, 0, -9, 0), pg(-9, -8, -9, 8, 9, 4, 9, -4), ln(9, 0, 24, 0))), ("strainer", lambda: (ln(-24, 0, -10, 0), ln(10, 0, 24, 0), rc(-10, -7, 20, 14, "w"), ln(-10, 7, 10, -7, d=1))), ("insulated pipe", lambda: (ln(-24, 0, 24, 0), rc(-14, -4, 28, 8, "h1", .7), ln(-24, 0, 24, 0))), ("flow direction,\nslope", lambda: (ln(-24, 0, 24, 0), pg(-2, -4, -2, 4, 6, 0, fill="k"))),
]
ves = lambda x=-9, y=-13, w=18, h=26: rc(x, y, w, h, "w", r=6)
E2 = [
    ("centrifugal pump", lambda: (ci(0, 0, 10, "w"), pt("M0,-10 L10,0 L0,10"), ln(-22, 0, -10, 0), ln(10, 0, 22, 0))), ("compressor, fan", lambda: (ci(0, 0, 10, "w"), ln(-7, -7, 9, -4), ln(-7, 7, 9, 4), ln(-22, 0, -10, 0), ln(10, 0, 22, 0))), ("turbine", lambda: (pg(-10, -4, 10, -11, 10, 11, -10, 4, fill="w"), ln(-10, -14, -10, -4), ln(10, 11, 10, 16), ln(10, 0, 20, 0))), ("pressure vessel", ves), ("column with trays", lambda: (ves(-7, -16, 14, 32), [ln(-7, y, 7, y, d=1) for y in (-7, 0, 7)])), ("open tank", lambda: (ln(-14, -10, -14, 10, 14, 10, 14, -10), ln(-14, -4, 14, -4, w=.6))), ("stirred reactor", lambda: (ves(), ci(0, -17, 3, "w"), ln(0, -14, 0, 6), ln(-5, 6, 5, 6, w=1.8))), ("heat exchanger", lambda: (ci(0, 0, 10, "w"), ln(-22, 0, -7, 0, -3, -6, 3, 6, 7, 0, 22, 0))), ("shell-and-tube\nheat exchanger", lambda: (rc(-18, -7, 36, 14, "w"), ln(-12, -7, -12, 7), ln(12, -7, 12, 7), [ln(-12, y, 12, y, w=.6) for y in (-3.5, 0, 3.5)], ln(-7, -13, -7, -7), ln(7, 7, 7, 13))),
    ("fired heater", lambda: (pg(-11, 10, -11, -4, -4, -10, -4, -15, 4, -15, 4, -10, 11, -4, 11, 10, fill="w"), pt("M0,8 Q-6,2 0,-5 Q6,2 0,8 Z"))), ("cooling tower", lambda: (pt("M-12,12 Q-5,-2 -9,-13 H9 Q5,-2 12,12 Z", fill="w"), [ln(x, -4, x, 2, d=2) for x in (-3, 0, 3)])), ("filter", lambda: (rc(-10, -10, 20, 20, "w"), ln(-10, 0, 10, 0, d=1))), ("cyclone", lambda: (pg(-9, -12, 9, -12, 9, -3, 1.5, 12, -1.5, 12, -9, -3, fill="w"), ln(-20, -9, -9, -9), ln(0, -18, 0, -6))), ("conveyor", lambda: (ci(-14, 3, 4, "w"), ci(14, 3, 4, "w"), ln(-14, -1, 14, -1), ln(-14, 7, 14, 7))), ("mixer, static", lambda: (rc(-14, -6, 28, 12, "w"), ln(-14, 6, -7, -6, 0, 6, 7, -6, 14, 6, w=.7), ln(-24, 0, -14, 0), ln(14, 0, 24, 0))), ("electrolysis,\nfuel cell", lambda: (rc(-12, -10, 24, 20, "w"), ln(-5, -10, -5, 5, w=1.8), ln(5, -10, 5, 5, w=1.8), tx(-5, -12, "+", 7), tx(5, -12, "−", 7))), ("spray nozzle", lambda: (ln(0, -14, 0, -6), pg(-3, -6, 3, -6, 5, -1, -5, -1, fill="w"), [ln(x * .5, 1, x * 1.6, 11, w=.6, d=2) for x in (-6, 0, 6)])), ("stack, chimney", lambda: pg(-5, 13, -3, -14, 3, -14, 5, 13, fill="w")),
]
def bub(a: str, b: str = "101"):
    return (ci(0, 0, 11, "w"), tx(0, -1.5, a, 7.5, bold=True), tx(0, 7.5, b, 7))
E3 = [
    ("instrument in\nthe field", lambda: bub("PI")), ("in the control\nroom", lambda: (bub("TIC"), ln(-11, .5, 11, .5, w=.8))), ("on a local panel", lambda: (bub("LI"), ln(-11, -.3, 11, -.3, w=.7), ln(-11, 1.3, 11, 1.3, w=.7))), ("computer or\nshared display", lambda: (rc(-11, -11, 22, 22, "w"), bub("FIC"), ln(-11, .5, 11, .5, w=.8))), ("programmable\ncontroller (PLC)", lambda: (rc(-11, -11, 22, 22, "w"), pg(0, -11, 11, 0, 0, 11, -11, 0), tx(0, 3, "YS", 7))), ("electrical signal", lambda: ln(-24, 0, 24, 0, d=1)), ("pneumatic signal", lambda: (ln(-24, 0, 24, 0), [ln(x - 2, 4, x + 2, -4, w=.7) or ln(x + 1, 4, x + 5, -4, w=.7) for x in (-13, 8)])), ("data link", lambda: (ln(-24, 0, 24, 0), [ci(x, 0, 1.8, "w", .7) for x in (-14, 0, 14)])), ("orifice plate", lambda: (ln(-24, 0, 24, 0), ln(-1.5, -8, -1.5, -2), ln(-1.5, 2, -1.5, 8), ln(1.5, -8, 1.5, -2), ln(1.5, 2, 1.5, 8))),
]
warn = lambda: pg(0, -14, 15, 11, -15, 11, w=1.8)
mand = lambda: ci(0, 0, 13, "#444444")
def no(): ci(0, 0, 13, None, 2); ln(-9.2, -9.2, 9.2, 9.2, w=2)
E4 = [
    ("prohibition\n(red)", no), ("warning\n(yellow)", lambda: (warn(), ln(0, -5, 0, 4, w=2.2), dt(0, 8, 1.4))), ("mandatory\n(blue)", lambda: (mand(), raw('<text x="0" y="5" font-family="Libertinus Serif" font-size="15" font-weight="bold" text-anchor="middle" fill="white">!</text>'))), ("safe condition\n(green)", lambda: (rc(-13, -13, 26, 26, "#444444"), raw('<path d="M-3 -9H3V-3H9V3H3V9H-3V3H-9V-3H-3Z" fill="white"/>'))), ("electric shock", lambda: (warn(), pg(2, -8, -4, 3, 0, 2, -2, 9, 4, -1, 0, 0, fill="k", w=.3))), ("radiation", lambda: (warn(), dt(0, 3, 1.4), [raw(f'<path d="M0 3L-3.6 -3.2A7.2 7.2 0 0 1 3.6 -3.2Z" transform="rotate({k} 0 3)" fill="black"/>') for k in (60, 180, 300)], ci(0, 3, 2.2, "w", .8), dt(0, 3, 1.2))), ("laser beam", lambda: (warn(), dt(-3, 4, 1.8), ln(-3, 4, 9, 4), [raw(f'<path d="M-3 4L-3 -1.5" transform="rotate({k} -3 4)" stroke="black" stroke-width=".8"/>') for k in range(0, 360, 45)])), ("hot surface", lambda: (warn(), ln(-7, 8, 7, 8, w=1.3), [pt(f"M{x},5 q-2,-2.4 0,-4.6 q2,-2.4 0,-4.6", 1) for x in (-4, 0, 4)])), ("sensitive to\nstatic charge", lambda: (warn(), pt("M-5,8 L-3,1 L1,-3 M-1,8 L1,2 L5,0", 1.3), ln(-7, -3, 7, 9, w=1.5))),
    ("protection\nclass I (earth)", lambda: (ci(0, 0, 12), ln(0, -9, 0, 0), ln(-7, 0, 7, 0), ln(-4.6, 3, 4.6, 3), ln(-2.2, 6, 2.2, 6))), ("protection class II\n(double insulated)", lambda: (rc(-10, -10, 20, 20), rc(-6, -6, 12, 12))), ("protection\nclass III (SELV)", lambda: (pg(0, -13, 13, 0, 0, 13, -13, 0), tx(0, 4, "III", 10))), ("on", lambda: ln(0, -8, 0, 8, w=2)), ("off", lambda: ci(0, 0, 8, None, 2)), ("standby", lambda: (ac(0, 1, 8, 120, 420, 2), ln(0, -10, 0, 0, w=2))), ("direct current", lambda: (ln(-9, -3, 9, -3, w=1.6), [ln(x, 3, x + 4, 3, w=1.6) for x in (-9, -2, 5)])), ("alternating\ncurrent", lambda: pt("M-9,0 C-6,-9 -3,-9 0,0 S6,9 9,0", 1.6)), ("separate waste\ncollection", lambda: (rc(-6, -7, 12, 14, "w"), ln(-8, -7, 8, -7, w=1.4), ci(-4, 9, 1.8, "w"), ln(-11, -11, 11, 11, w=1.4), ln(-11, 11, 11, -11, w=1.4), ln(-9, 14, 9, 14, w=2.2))),
]
print("61E", chart("61E-01", 9, 60, E1) + chart("61E-02", 9, 62, E2) + chart("61E-03", 9, 56, E3) + chart("61E-05", 9, 60, E4))


# ---- worked reading examples
from figkit import Fig


def at(x: float, y: float, fn: Callable[[], object], extra: str =""):
    raw(f'<g transform="translate({x} {y}){extra}">'); fn(); raw("</g>")


def steps(x: float, y: float, rows: Iterable[tuple[str, str]], gap: float):
    for i, (a, b) in enumerate(rows):
        S.figure.node(x, y + gap * i, 6.5, str(i + 1), "k", 1); S.figure.raw(f'<text x="{x}" y="{y + gap * i + 2.8}" font-family="Libertinus Serif" font-size="8" font-weight="bold" text-anchor="middle" fill="white">{i + 1}</text>')
        S.figure.text(x + 12, y + gap * i + 3, a, 8, "s", bold=True); S.figure.text(x + 86, y + gap * i + 3, b, 8, "s")


def mark(x: float, y: float, i: int):
    S.figure.circle(x, y, 5.5, "k"); S.figure.raw(f'<text x="{x}" y="{y + 2.5}" font-family="Libertinus Serif" font-size="7" font-weight="bold" text-anchor="middle" fill="white">{i}</text>')


S.figure = Fig((539, 218))
at(150, 22, cyl)
at(147, 86, v43); at(147, 86, lambda: (coil(-24, -1), coil(24, 1), spring(-33, -1), spring(33, 1)))
ln(133, 36, 133, 56, 143, 56, 143, 73, w=1.3); ln(161, 36, 161, 56, 151, 56, 151, 73, w=1.3)
ln(143, 99, 143, 130, 140, 130, w=1.3); at(116, 130, D3[0][1], " scale(-1 1)"); ln(92, 130, 40, 130, 40, 145, w=1.3); ln(90, 130, 90, 153, w=1.3); dt(90, 130); dt(64, 130)
at(64, 114, D3[15][1]); at(40, 162, pres, " scale(1 -1)"); ln(40, 179, 40, 199); at(40, 200, tank)
at(90, 170, pump); ln(90, 187, 90, 199); at(90, 200, tank); ci(120, 170, 10, "w"); tx(120, 173.4, "M", 9)
ln(151, 99, 151, 138, w=1.3); at(151, 160, D3[9][1], " rotate(90)"); ln(151, 184, 151, 199); at(151, 200, tank)
for x, y, i in ((72, 158, 1), (18, 148, 2), (116, 116, 3), (188, 104, 4), (116, 22, 5), (170, 160, 6), (46, 104, 7)): mark(x, y, i)
steps(232, 20, (("pump, motor", "turns electrical into hydraulic power: *P* = *p Q*"), ("relief valve", "opens at the set pressure and protects everything"), ("check valve", "stops oil from flowing back when the pump stops"), ("4/3 valve", "left square: extend; right: retract; center: ports closed, stop"), ("cylinder", "force *F* = *p A*, speed *v* = *Q*/*A*; pulls with less area"), ("return filter", "cleans the oil on its way back to the tank"), ("gauge", "shows the pump pressure for set-up and fault finding")), 27)
S.figure.save("61D-04")

S.figure = Fig((539, 142))
def pipe(*p: float):
    return ln(*p, w=1.5)
S.figure.rect(40, 20, 50, 74, "w", 1.1, r=8); ln(40, 46, 90, 46, w=.6); pipe(4, 32, 40, 32); at(20, 32, lambda: (pg(-9, -6, -9, 6, 9, -6, 9, 6, fill="w"), ln(0, 0, 0, -9), ln(-5, -9, 5, -9)))
pipe(65, 94, 65, 116, 92, 116); ci(102, 116, 10, "w", 1.1); pt("M102,106 L112,116 L102,126"); pipe(112, 116, 146, 116); at(160, 116, lambda: (ln(-1.5, -7, -1.5, 7), ln(1.5, -7, 1.5, 7))); pipe(146, 116, 199, 116); at(210, 116, lambda: (pg(-11, -7, -11, 7, 11, -7, 11, 7, fill="w"), ln(0, 0, 0, -9), pt("M-8,-9 A8,7 0 0 1 8,-9 Z", fill="w"))); pipe(221, 116, 246, 116); ar(236, 116, 250, 116, s=5)
at(122, 58, lambda: bub("LT")); ln(90, 58, 111, 58); at(122, 20, lambda: (bub("LIC"), ln(-11, .5, 11, .5, w=.8))); ar(122, 47, 122, 31, d=1)
at(160, 80, lambda: bub("FT")); ln(160, 91, 160, 109); at(210, 58, lambda: (bub("FIC"), ln(-11, .5, 11, .5, w=.8))); S.figure.flow([(171, 80), (188, 80), (188, 62), (199, 62)], .9, 1); S.figure.flow([(133, 20), (210, 20), (210, 47)], .9, 1); ar(210, 69, 210, 98)
[ln(208, y + 2, 212, y - 2, w=.7) for y in (80, 84)]; tx(172, 16, "set value", 7, ital=True)
for x, y, i in ((138, 47, 1), (106, 8, 2), (144, 68, 3), (229, 48, 4), (229, 98, 5)): mark(x, y, i)
steps(276, 18, (("LT 101", "level transmitter: measures the liquid height"), ("LIC 101", "level controller in the control room, outer loop"), ("FT 101", "flow transmitter at an orifice plate"), ("FIC 101", "flow controller, inner loop, set by LIC 101"), ("control valve", "driven by air; its safe position must be defined")), 25)
S.figure.save("61E-04")
