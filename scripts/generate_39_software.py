"""Draw language (39C), network (39D), software architecture (39E), delivery (39F) and data-center (39G) figures."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from math import cos, exp, log2, pi, sin

from figkit import WIDE, Fig, Fill, Point, span


def table(f: Fig, cols: Sequence[tuple[float, str]], rows: Iterable[Sequence[object]], y: float =9, step: float =13, size: float =7.2, width: float | None =None, bold0: bool =True, italic: Iterable[int] =()):
    for x, h in cols: f.text(x, y, h, size, "s", bold=True)
    w = width or f.w - 2; x0 = cols[0][0] - 4; f.line(x0, y + 3.5, w, y + 3.5, .8)
    for i, r in enumerate(rows):
        Y = y + (i + 1) * step
        for k, ((x, _), t) in enumerate(zip(cols, r)): f.text(x, Y, t, size, "s", bold=bold0 and k == 0, ital=k in italic)
        f.line(x0, Y + step * .3, w, Y + step * .3, .25)

# ---- 39D from signal to application, networks
R = 1e4 * exp(3950 * (1 / 297.65 - 1 / 298.15)); V = 3.3 * R / (R + 1e4); code = int(V / 3.3 * 4096); print("NTC", R, V, code, hex(code))
f = Fig(WIDE); scale = (("sensor", "resistance\nfalls with heat", f"{R / 1000:.2f} kΩ", "w"), ("circuit", "divider, filter,\namplifier", f"{V:.2f} V", "w"), ("converter", "ADC writes\na register", f"{code} = 0x{code:X}", "w"), ("driver", "knows the chip,\nhides registers", "read\\_adc(3)", "l"), ("operating\nsystem", "shares processor\nand memory", "task every 1 s", "l"), ("service", "calculates,\nstores, checks", "24.5 °C", "g"), ("application", "screen, alarm,\ncloud", "“room is warm”", "g"))
for i, (s, t, d, fl) in enumerate(scale):
    x = 4 + 76.5 * i; f.box(x, 22, 66, 24, s, fl, 7.6, r=2, bold=True); f.text(x + 33, 59, t, 7, ital=True); f.box(x + 2, 74, 62, 13, "", "w", lw=.5); f.text(x + 33, 83.4, d, 7.2)
    if i < 6: f.arrow(x + 66, 34, x + 76.5, 34, 1); f.arrow(x + 64, 80.5, x + 78.5, 80.5, .7)
for a_, b_, s in ((0, 2, "hardware: physics to numbers"), (3, 4, "system software"), (5, 6, "application software")): f.line(4 + 76.5 * a_, 14, 70 + 76.5 * b_, 14, 1.2); f.text(37 + 76.5 * (a_ + b_) / 2, 9, s, 7.6, bold=True)
f.text(269, 103, "Every layer uses only the one before it: change the sensor, and only its driver changes.", 7.8, ital=True); f.save("39D-01")

f = Fig(WIDE); table(f, ((6, "layer"), (78, "question it answers"), (212, "examples")), (("7–5 application", "what does the message mean?", "HTTP, MQTT, DNS, TLS"), ("4 transport", "which program? did it arrive?", "TCP, UDP: port numbers"), ("3 network", "which way through the world?", "IP address, router"), ("2 data link", "who is next on this cable?", "MAC address, switch, CAN"), ("1 physical", "what is a 0, what is a 1?", "copper, fiber, radio, connector")), y=12, step=18, size=7.8, width=334)
rows = (("data", [("data", 60, "g")]), ("segment", [("TCP", 22, "w"), ("data", 60, "g")]), ("packet", [("IP", 22, "w"), ("TCP", 22, "l"), ("data", 60, "g")]), ("frame", [("Eth", 24, "w"), ("IP", 22, "l"), ("TCP", 22, "l"), ("data", 60, "g"), ("FCS", 22, "w")]))
for i, (s, seg) in enumerate(rows):
    y = 18.5 + 18 * i; x = 486 - sum(w for n_, w, _ in seg if n_ != "FCS")
    for n_, w, fl in seg: f.box(x, y, w, 13, n_, fl, 7.2, lw=.7); x += w
    f.text(514, y + 9.5, s, 7.2, "s", ital=True)
bits = "1011001110"; x = 358; y = 100; p = [(x, y)]
for b in bits:
    v = y - 9 * int(b); p += [(x, v), (x + 12, v)]; x += 12
f.poly(p + [(x, y)], 1.1); f.text(484, 98, "bits on the wire", 7.2, "s", ital=True); f.text(430, 10, "each layer packs the message once more", 7.6, bold=True); f.save("39D-02")

f = Fig(); x = 6
for s, n_, w, fl in (("start", "8", 24, "w"), ("to", "6", 22, "l"), ("from", "6", 24, "l"), ("type", "2", 22, "l"), ("payload", "46 … 1500 bytes", 96, "g"), ("check", "4", 28, "l"), ("gap", "12", 30, "w")): f.box(x, 5, w, 15, s, fl, 7.2, lw=.8, dash=1 if s == "gap" else 0); f.text(x + w / 2, 29, n_, 7); x += w
def eta(p_: float):
    return p_ / (max(p_ + 40, 46) + 38)
print("eth", eta(1460), eta(1), eta(100))
a = f.axes(34, 40, 148, 34, (0, 1460), (0, 1), "useful bytes per frame", "", [0, 500, 1000, 1460], [0, .5, 1]); a.curve(eta, 1, 1460, 1.5)
f.text(190, 48, "1460 bytes: 95%", 7.4, "s", bold=True); f.text(190, 59, "100 bytes: 56%", 7.4, "s"); f.text(190, 70, "1 byte: 1%", 7.4, "s"); f.save("39D-03")

f = Fig(); f.box(20, 6, 150, 17, "192 . 168 . 10", "g", 10, bold=True); f.box(170, 6, 50, 17, "37", "w", 10, bold=True); f.text(95, 33, "network: 24 bits", 7.4); f.text(195, 33, "device: 8 bits", 7.4); f.text(226, 18, "/24", 10, "s", bold=True)
table(f, ((6, "address"), (62, "like"), (150, "example")), (("MAC", "serial number of the part", "02:1A:4F:00:9C:3E"), ("IP", "postal address, can change", "192.168.10.37"), ("port", "room number in the house", "443"), ("name", "entry in the phone book", "example.com → IP by DNS")), y=45, step=11, size=7.3); f.save("39D-04")

f = Fig()
def lane(x: float, X: float, title: str, msgs: Iterable[tuple[float, int, str, int]]):
    f.text((x + X) / 2, 9, title, 7.8, bold=True); f.line(x, 14, x, 90, .9); f.line(X, 14, X, 90, .9)
    for y, d, s, lost in msgs:
        a_, b_ = (x, X) if d > 0 else (X, x)
        if lost: m = a_ + (b_ - a_) * .76; f.arrow(a_, y, m, y + 2, .9); f.line(m + 2, y - 1, m + 7, y + 5, 1); f.line(m + 2, y + 5, m + 7, y - 1, 1)
        else: f.arrow(a_, y, b_, y + 4, .9)
        f.text((a_ + b_) / 2, y - 1, s, 6.7)
lane(12, 124, "TCP: like a registered letter", ((20, 1, "hello (SYN)", 0), (32.5, -1, "hello, heard you", 0), (45, 1, "OK, data 1", 0), (57.5, 1, "data 2 (lost)", 1), (70, -1, "missing: 2", 0), (82.5, 1, "data 2 again", 0)))
lane(150, 252, "UDP: like a loudspeaker", ((24, 1, "data 1", 0), (38, 1, "data 2 (lost)", 1), (52, 1, "data 3", 0), (66, 1, "data 4", 0))); f.text(201, 86, "no question, no delay", 7.2, ital=True); f.save("39D-05")

f = Fig(); table(f, ((6, "protocol"), (62, "port"), (100, "used for")), (("DNS", "53", "translates names into addresses"), ("HTTPS", "443", "web pages and APIs, encrypted"), ("SSH", "22", "secure remote terminal, file copy"), ("MQTT", "8883", "sensors: publish and subscribe"), ("OPC UA", "4840", "machines and factory data"), ("DoIP", "13400", "vehicle diagnosis over Ethernet"), ("NTP", "123", "same clock time everywhere")), y=9, step=11.6, size=7.4); f.save("39D-06")

# ---- 39E architecture and interfaces
f = Fig(WIDE)
f.rect(4, 34, 30, 26, "w", 1); f.rect(34, 14, 9, 66, "g", 1); f.rect(44, 14, 9, 66, "g", 1); f.rect(53, 34, 30, 26, "w", 1)
for y in (22, 72): f.rect(28, y - 3, 31, 6, "w", .8); f.line(24, y, 63, y, .5, 2)
f.circle(122, 47, 32, "g", 1); f.circle(122, 47, 13, "w", 1); f.circle(122, 47, 23, None, .5, 2)
for k in range(8): f.circle(122 + 23 * cos(pi / 4 * k + pi / 8), 47 + 23 * sin(pi / 4 * k + pi / 8), 3, "w", .8)
f.text(80, 94, "8 × M12 on a 160 mm circle", 7.4); f.text(80, 104, "pump and pipe never saw each other", 7.2, ital=True)
f.rect(168, 14, 130, 66, "l", .9, r=3); f.text(174, 25, "set\\_speed", 8, "s", bold=True)
for i, s in enumerate(("motor: 1 … 4", "speed: 0 … 6000 rpm", "→ done, or error: “motor hot”", "version 2.1")): f.text(182 if i < 2 else 174, 38 + 11.5 * i, s, 7.5, "s")
f.text(233, 94, "a function in an API", 7.4); f.text(233, 104, "caller and program never saw each other", 7.2, ital=True)
table(f, ((316, "in the workshop"), (424, "in software")), (("flange drawing", "interface description"), ("hole pattern, thread", "names and data types"), ("tolerance, pressure limit", "valid range, requests per second"), ("leak", "error message"), ("drawing revision", "version number"), ("inside of the pump", "hidden code: free to change")), y=12, step=14.5, size=7.6, width=536, bold0=False); f.save("39E-01")

f = Fig(); f.box(4, 6, 40, 82, "client:\napp or\nbrowser", "w", 7.2); f.box(218, 6, 40, 82, "server", "g", 7.6, bold=True)
f.arrow(44, 20, 218, 20, 1.2); f.text(131, 15, "GET /motors/3/speed", 7.6, bold=True); f.arrow(218, 40, 44, 40, 1.2); f.text(131, 35, "200 OK   { “rpm”: 1480 }", 7.6, bold=True)
for i, (s, t) in enumerate((("GET read · POST create · PUT replace", 0), ("PATCH change · DELETE remove", 0), ("2xx done · 4xx your mistake · 5xx server’s mistake", 0), ("401 who are you? · 403 not allowed · 404 not there", 0))): f.text(131, 56 + 10.5 * i, s, 6.9)
f.save("39E-02")

f = Fig(); P = [(56 + 34 * cos(pi / 3 * k + .3), 42 + 30 * sin(pi / 3 * k + .3)) for k in range(6)]
for i in range(6):
    for j in range(i): f.line(*P[i], *P[j], .6)
for q in P: f.circle(*q, 5.5, "gg", .9)
f.text(56, 91, "every change touches everything", 7.2, ital=True)
for gx in (168, 226):
    f.rect(gx - 25, 12, 50, 60, "l", .7, 1, r=5); q = [(gx - 11, 26), (gx + 11, 26), (gx, 50)]
    for a_ in range(3): f.line(*q[a_], *q[(a_ + 1) % 3], .7)
    for c in q: f.circle(*c, 5.5, "g", .9)
f.arrow(174, 50, 220, 50, 1.2); f.text(197, 91, "strong inside, one thin link outside", 7.2, ital=True); f.save("39E-03")

f = Fig(); cx, cy = 131, 45
def hexa(r: float):
    return [(cx + r * cos(pi / 3 * k), cy + r * .92 * sin(pi / 3 * k)) for k in range(6)]
f.poly(hexa(46), 1.1, 0, "l", True); f.poly(hexa(27), 1.1, 0, "g", True); f.text(cx, 43, "rules of", 7.4, bold=True); f.text(cx, 52, "the business", 7.4, bold=True); f.text(cx, 14, "ports", 7, ital=True)
for x, y, s, d in ((4, 8, "screen", 1), (4, 37, "REST API", 1), (4, 66, "automatic test", 1), (206, 8, "database", -1), (206, 37, "CAN bus", -1), (206, 66, "e-mail", -1)):
    f.box(x, y, 52, 16, s, "w", 7.2); yy = y + 8; e = 46 - abs(yy - cy) * .55; f.arrow(56, yy, cx - e, yy, .9) if d > 0 else f.arrow(cx + e, yy, 206, yy, .9)
f.text(30, 92, "who calls", 7.2, ital=True); f.text(232, 92, "what is called", 7.2, ital=True); f.text(131, 93, "adapters: exchangeable", 7.2, ital=True); f.save("39E-04")

f = Fig()
for i, s in enumerate(("screen", "logic", "data")): f.box(6, 16 + 21 * i, 112, 18, "", ("w", "l", "g")[i], lw=.9); f.text(12, 28 + 21 * i, s, 7.4, "s")
f.rect(78, 11, 18, 71, None, 1.6, 1); f.text(62, 8, "by technology", 7.6, bold=True); f.text(62, 92, "one new feature cuts all layers", 7.2, ital=True)
for k, s in enumerate(("order", "pay", "deliver")):
    x = 144 + 39 * k
    for i in range(3): f.rect(x, 16 + 21 * i, 34, 21 if i < 2 else 18, ("w", "l", "g")[i], .4)
    f.rect(x, 16, 34, 60, None, 1.6 if k == 1 else 1, 1 if k == 1 else 0); f.text(x + 17, 49, s, 7.6, bold=True)
f.text(200, 8, "by capability (vertical slices)", 7.6, bold=True); f.text(200, 92, "one new feature stays in one slice", 7.2, ital=True); f.save("39E-05")

f = Fig(); table(f, ((6, "style"), (76, "good for"), (178, "price you pay")), (("script", "one task, one person", "hard to grow"), ("layers", "small business program", "features cut all layers"), ("modular monolith", "most new products", "needs discipline"), ("hexagonal", "long life, hardware changes", "more interfaces to write"), ("microservices", "many teams, uneven load", "network errors, operation"), ("event-driven", "sensors, loose coupling", "hard to follow and debug"), ("pipeline", "signals, data processing", "slowest step limits")), y=8, step=11.7, size=7.1); f.save("39E-06")

f = Fig(); table(f, ((6, "pattern"), (72, "use it when"), (180, "example")), (("state machine", "behavior depends on the mode", "charger, gearbox"), ("strategy", "several methods, one task", "choose a filter"), ("observer", "many want to know a change", "new sensor value"), ("adapter", "two interfaces do not fit", "old driver, new code"), ("facade", "a system is too complicated", "one “start” button"), ("factory", "type is known at run time", "sensor A or B"), ("repository", "logic must not know storage", "file or database")), y=8, step=11.7, size=7.1); f.save("39E-07")

# ---- 39C languages and compilers
f = Fig(WIDE); f.line(262, 2, 262, 100, .8, 1); f.text(150, 8, "before the start", 7.8, bold=True); f.text(420, 8, "while the program runs", 7.8, bold=True)
def chain(y: float, name: str, langs: str, boxes: Sequence[tuple[float, float, str, Fill]]):
    f.text(4, y + 7, name, 7.8, "s", bold=True); f.text(4, y + 17, langs, 7, "s", ital=True)
    for i, (x, w, s, fl) in enumerate(boxes):
        f.box(x, y, w, 18, s, fl, 7.3, r=2)
        if i: f.arrow(boxes[i - 1][0] + boxes[i - 1][1], y + 9, x, y + 9, 1)
chain(15, "compiled", "C, C++, Rust, Go", [(96, 44, "source", "w"), (152, 44, "compiler", "g"), (208, 48, "machine code", "l"), (478, 56, "processor", "gg")])
chain(44, "just in time (JIT)", "Java, C#, JavaScript", [(96, 44, "source", "w"), (152, 44, "compiler", "g"), (208, 48, "bytecode", "l"), (272, 56, "interpreter", "g"), (478, 56, "processor", "gg")])
f.poly([(478, 24), (256, 24)], .1); f.box(346, 58, 76, 18, "JIT compiler", "g", 7.3, r=2); f.arrow(328, 60, 346, 66, .9); f.text(322, 74, "hot parts", 6.8, ital=True); f.flow([(422, 67), (452, 67), (452, 58), (478, 58)], .9); f.text(452, 74, "machine code", 6.8, ital=True)
chain(80, "interpreted", "Python, shell, Lua", [(96, 44, "source", "w"), (208, 48, "bytecode", "l"), (272, 56, "interpreter", "g"), (478, 56, "processor", "gg")]); f.text(403, 86, "translates again each time", 6.8, ital=True, bg=True); f.save("39C-01")

f = Fig()
for i, (s, t) in enumerate((("read", "y = a * x + 2;".replace("*", "∗")), ("tokens", "y | = | a | ∗ | x | + | 2 | ;"), ("tree", ""), ("assembly", "mul r0, r1, r2 ;  adds r0, #2"), ("machine code", "FB01 F002 ;  3002"))):
    y = (8, 21, 34, 69.5, 83)[i]; f.text(6, y + 3, s, 7.4, "s", bold=True)
    if t: f.box(68, y - 6, 190, 12.5, "", "w" if i < 2 else "g", lw=.5); f.text(163, y + 3, t, 7.6)
    if i: f.arrow(62, (8, 21, 34, 69.5, 83)[i - 1] + 2, 62, y - 2, .8)
T = {"=": (163, 33), "y": (138, 39), "+": (188, 39), "∗": (166, 48), "2": (212, 48), "a": (150, 57), "x": (184, 57)}
for p, q in (("=", "y"), ("=", "+"), ("+", "∗"), ("+", "2"), ("∗", "a"), ("∗", "x")): f.line(*T[p], *T[q], .6)
for k, (x, y) in T.items(): f.circle(x, y, 4.6, "l", .7); f.text(x, y + 2.4, k, 7)
f.save("39C-02")

f = Fig(); a = f.graph((0, 10), (0, 10), "time after the start", "work done", [], [])
def jit(t: float):
    return .35 * t if t < 2.6 else .91 + 1.05 * (t - 2.6)
a.curve(lambda t: 1.0 * t, 0, 10, 1.5); a.data([(t, jit(t)) for t in span(0, 10, 200)], 1.3, 1); a.curve(lambda t: .09 * t, w=1.3, dash=2)
a.text(4.2, 6.4, "compiled", "e"); a.text(5.9, 3.6, "JIT: slow start, then fast"); a.text(9.8, 1.35, "interpreted loop", "e"); f.save("39C-03")

f = Fig(); a = f.axes(22, 4, 112, 60, (0, 10), (0, 11.6), "time", "", [], [], grid=False); p = list[Point]()
for k in range(3): p += [(3.3 * k, 2 + .4 * k), (3.3 * k + 3.1, 8.6)]
a.data(p + [(10, 3)], 1.4); a.text(5, 10.4, "garbage collector", "m"); a.data([(0, 1.2), (2, 3), (4, 1.6), (7, 3.4), (10, 1.6)], 1.2, 1); f.text(12, 36, "memory", 7.2, rot=-90)
for i, (s, t) in enumerate((("manual", "C: fast, but leaks and crashes"), ("collector", "Java, Python: safe, short pauses"), ("ownership", "Rust: checked while compiling"))): f.text(142, 18 + 24 * i, s, 7.6, "s", bold=True); f.text(142, 28 + 24 * i, t, 7, "s")
f.save("39C-04")

f = Fig(); f.text(83, 9, "types checked before", 7.4, bold=True); f.text(205, 9, "types checked while running", 7.4, bold=True); f.text(12, 32, "strict", 7.2, rot=-90, bold=True); f.text(12, 68, "loose", 7.2, rot=-90, bold=True)
for x, y, s, fl in ((22, 14, "Rust, Java, C#, Go\nTypeScript (mostly)", "g"), (144, 14, "Python, Ruby", "w"), (22, 50, "C, C++", "w"), (144, 50, "JavaScript, PHP", "l")): f.box(x, y, 115, 33, s, fl, 7.6)
f.text(141, 92, "“5” + 3 gives an error in Python and “53” in JavaScript", 7.3, ital=True); f.save("39C-05")

f = Fig(WIDE); table(f, ((6, "language"), (98, "runs as"), (196, "strong at"), (352, "weak at")), (("C", "compiled", "microcontrollers, drivers, small and fast", "memory errors are easy to make"), ("C++", "compiled", "control, engines, games, large fast programs", "large and difficult language"), ("Rust", "compiled", "safe system software", "takes longer to learn"), ("Python", "interpreted, C libraries", "data, AI, tests, scripts, prototypes", "own loops are slow; phones, small chips"), ("Java, C#, Kotlin", "bytecode and JIT", "business systems, apps, servers", "start time, memory use"), ("JavaScript, TypeScript", "JIT in browser or server", "web pages, user interfaces, servers", "many small packages to maintain"), ("MATLAB, Simulink", "JIT; generates C", "control design, simulation, matrices", "paid licenses"), ("SQL", "database plans the steps", "questions to large tables", "not a general language"), ("VHDL, Verilog", "becomes a circuit", "FPGA, chips: all runs in parallel", "long build times, hard to test")), y=8, step=10.8, size=7.4); f.save("39C-06")

# ---- 39F delivery
f = Fig(WIDE); scale = (("commit", "small change\nwith a reason"), ("build", "same result on\nevery machine"), ("unit tests", "minutes, not\nhours"), ("analysis", "style, security,\nlicenses"), ("package", "numbered,\nnever changed"), ("test system", "whole product,\nreal hardware"), ("release", "1%, 10%,\n100% of users"), ("monitor", "errors, speed,\nfeedback"))
for i, (s, t) in enumerate(scale):
    x = 4 + 67.2 * i; f.box(x, 26, 57, 20, s, ("w", "l", "l", "l", "l", "g", "g", "gg")[i], 7.6, r=2, bold=True); f.text(x + 28.5, 57, t, 7, ital=True)
    if i < 7: f.arrow(x + 57, 36, x + 67.2, 36, 1)
f.line(4, 15, 330, 15, 1.2); f.text(167, 10, "CI: continuous integration, after every change", 7.6, bold=True); f.line(340, 15, 531, 15, 1.2); f.text(436, 10, "CD: continuous delivery", 7.6, bold=True)
f.flow([(503, 72), (503, 80), (32, 80), (32, 72)], 1, 1); f.text(269, 77.5, "learn and repeat; if a step fails: stop, tell the author, repair first", 7.6, ital=True, bg=True)
f.text(269, 95, "Good teams: several releases per day, below one day from commit to release, below one hour to repair a failure.", 7.4); f.text(269, 106, "The pipeline is a text file in the same repository: reviewed and versioned like code.", 7.4, ital=True); f.save("39F-01")

f = Fig(WIDE); C = ((6, "license"), (106, "closed product?"), (180, "publish changes?"), (262, "patent rights"), (330, "what to remember"))
table(f, C, (("MIT, BSD", "yes", "no", "not mentioned", "keep the copyright notice in your documentation"), ("Apache 2.0", "yes", "no", "yes", "keep NOTICE file, mark changed files"), ("MPL 2.0", "yes", "changed files only", "yes", "borders are files: simple for companies"), ("LGPL 3.0", "yes, if replaceable", "library only", "yes", "users must be able to exchange the library"), ("GPL 2.0", "no", "yes, all of it", "unclear", "Linux kernel, Git: linking makes one work"), ("GPL 3.0", "no", "yes, all of it", "yes", "users must be able to install their own version"), ("AGPL 3.0", "no", "yes, also on servers", "yes", "use over a network counts as giving it away"), ("proprietary", "as in the contract", "no source", "in the contract", "number of users, updates, end of support")), y=9, step=11.8, size=7.4, width=536); f.save("39F-02")

f = Fig(); f.line(10, 30, 252, 30, 1.6)
for x in (20, 60, 150, 200, 244): f.circle(x, 30, 4, "w", 1.2)
f.path("M60 30 C74 30 70 58 84 58 H122 C136 58 136 30 150 30", 1.2)
for x in (90, 118): f.circle(x, 58, 4, "g", 1.2)
f.text(10, 20, "main: always works", 7.4, "s", bold=True); f.text(104, 72, "branch: one feature", 7.4, bold=True); f.text(150, 20, "review, merge", 7, ital=True); f.arrow(200, 14, 200, 25, .8); f.text(200, 11, "tag v1.4.0", 7.2)
f.text(131, 88, "commit = saved step with reason; push = send; pull = fetch", 7.3, ital=True); f.save("39F-03")

f = Fig(); 
for i, (s, w0, w1, t, fl) in enumerate((("system", 0, 24, "few: slow, close to real use", "gg"), ("integration", 26, 62, "some: do the parts fit?", "g"), ("unit", 64, 104, "many: one function, milliseconds", "l"))): f.poly([(66 - w0 / 2, 8 + 25 * i), (66 + w0 / 2, 8 + 25 * i), (66 + w1 / 2, 31 + 25 * i), (66 - w1 / 2, 31 + 25 * i)], 1, 0, fl, True); f.text(66, 27 + 25 * i if i == 0 else 23 + 25 * i, s if i else "", 7.6, bold=True); f.text(128, 23 + 25 * i, ("system tests, " if i == 0 else "") + t, 7.2, "s")
f.text(131, 92, "found while coding: minutes; found by the customer: weeks", 7.3, ital=True); f.save("39F-04")

f = Fig(); table(f, ((6, "tool"), (78, "job"), (176, "examples")), (("editor, IDE", "write, search, navigate", "VS Code, CLion"), ("version control", "history, teamwork", "Git, GitHub, GitLab"), ("debugger", "stop and look inside", "GDB, J-Link"), ("package manager", "fetch libraries", "pip, npm, Conan"), ("container", "same system everywhere", "Docker, Podman"), ("static analysis", "find errors unrun", "clang-tidy, SonarQube"), ("AI assistant", "draft, explain, test", "review the result!")), y=8, step=11.7, size=7.1); f.save("39F-05")

f = Fig()
for x0, t, num, parts, use in ((66, "SemVer: meaning", ("2", "4", "1"), ("old users\nmust change", "new, old use\nstill works", "error\nrepaired"), "libraries, interfaces, firmware"), (197, "CalVer: date", ("2026", "53", "0"), ("year", "week or\nmonth", "count,\nrepair"), "systems, data, books, tools")):
    f.text(x0, 9, t, 7.8, bold=True)
    for k in range(3):
        x = x0 + 43 * (k - 1); f.text(x, 33, num[k], 15, bold=True); f.line(x, 38, x, 45, .6); f.text(x, 54, parts[k], 7, ital=True)
        if k < 2:
            f.dot(x + (25 if x0 > 100 and k == 0 else 21.5), 32, 1.3)
    f.text(x0, 78, use, 7.3)
f.line(131, 4, 131, 82, .5); f.text(131, 92, "order: 1.9.0 < 1.10.0-beta < 1.10.0", 7.4, bold=True); f.save("39F-06")

# ---- 39G data centers
f = Fig(WIDE); f.box(4, 12, 44, 20, "power grid", "w", 7.2); f.box(4, 44, 44, 20, "diesel\ngenerator", "w", 7); f.box(62, 26, 34, 22, "switch\nover", "l", 7); f.box(110, 26, 42, 22, "UPS:\nbattery", "g", 7.2, bold=True); f.box(166, 26, 40, 22, "power\nstrips A, B", "w", 7)
f.arrow(48, 22, 62, 33, .9); f.arrow(48, 54, 62, 41, .9, 1); f.arrow(96, 37, 110, 37, 1); f.arrow(152, 37, 166, 37, 1); f.arrow(206, 37, 236, 37, 1)
f.rect(218, 8, 214, 76, None, 1.4); f.line(218, 72, 432, 72, .8)
for x in (240, 344): f.rect(x, 24, 26, 48, "gg", 1); f.rect(x + 42, 24, 26, 48, "gg", 1); [f.line(x + d, 30 + 6 * k, x + d + 26, 30 + 6 * k, .5) for d in (0, 42) for k in range(7)]
for x in (274, 378): f.text(x, 18, "cold aisle", 6.6, ital=True); f.arrow(x, 80, x, 62, 1); f.arrow(x, 46, x - 7, 46, .8); f.arrow(x, 46, x + 7, 46, .8)
f.arrow(326, 66, 326, 14, 1, 1); f.text(326, 82, "", 6); f.text(330, 6, "hot aisle: air rises", 6.6, ital=True); f.text(300, 80, "raised floor", 6.4, ital=True)
f.box(452, 14, 40, 26, "cooling\nmachine", "w", 7); f.box(500, 14, 36, 26, "outside\nor heating", "l", 6.8); f.arrow(432, 20, 452, 20, .9, 1); f.arrow(452, 34, 432, 34, .9); f.arrow(492, 27, 500, 27, .9)
f.text(484, 54, "cooling: 1 kW needs about", 7.2); f.text(484, 63, "300 m³/h of air at +10 K", 7.2, bold=True)
air = 1000 / (1.2 * 1005 * 10) * 3600; print("air m3/h", air)
f.text(116, 78, "the battery bridges the seconds to minutes", 7.2, ital=True); f.text(116, 87, "until the generator runs", 7.2, ital=True); f.text(269, 104, "The daily work: automate everything, watch capacity, power and heat, exchange failed parts, practice failures, plan every change.", 7.4); f.save("39G-01")

f = Fig(); table(f, ((6, "availability"), (70, "outage per year")), tuple((f"{p:g}%", t) for p, t in ((99, "3.7 days"), (99.9, "8.8 hours"), (99.99, "53 minutes"), (99.999, "5.3 minutes"))), y=10, step=14, size=7.6, width=138); assert abs(.001 * 8766 - 8.77) < .01 and abs(1e-4 * 525960 - 52.6) < .1
f.text(200, 9, "in series: 0.99 · 0.99 = 0.98", 7.2); f.box(158, 16, 34, 13, "server", "w", 7); f.box(208, 16, 34, 13, "network", "w", 7); f.line(148, 22.5, 158, 22.5, .9); f.line(192, 22.5, 208, 22.5, .9); f.line(242, 22.5, 252, 22.5, .9)
f.text(200, 47, "in parallel: 1 − 0.01² = 0.9999", 7.2, bold=True); f.box(180, 53, 40, 12, "server A", "g", 7); f.box(180, 70, 40, 12, "server B", "g", 7); f.line(148, 67.5, 164, 67.5, .9); f.line(236, 67.5, 252, 67.5, .9)
for x in (164, 236): f.line(x, 59, x, 76, .9); f.line(x, 59, 180 if x == 164 else 220, 59, .9); f.line(x, 76, 180 if x == 164 else 220, 76, .9)
f.save("39G-02")

f = Fig(); f.box(4, 32, 34, 22, "users", "w", 7.4); f.box(52, 32, 40, 22, "load\nbalancer", "g", 7.2, bold=True); f.arrow(38, 43, 52, 43, .9)
for i in range(4): f.box(106, 8 + 19 * i, 36, 14, f"server {i + 1}", "w" if i < 3 else "l", 7, dash=1 if i == 3 else 0); f.arrow(92, 43, 106, 15 + 19 * i, .7, 1 if i == 3 else 0)
f.text(124, 91, "added when busy", 6.9, ital=True); a = f.axes(188, 10, 66, 56, (0, 1), (0, 10), "load", "waiting", [0, .5, 1], []); a.curve(lambda r: 1 / (1 - r) - 1, 0, .909, 1.5); a.vline(.7, 1); a.text(.66, 8, "70%", "e"); f.save("39G-03")

f = Fig(); L = ("application", "data", "runtime", "operating system", "virtualization", "hardware, building"); M = (("own", 6), ("virtual\nmachine", 3 + 1), ("container\nplatform", 2), ("ready\nservice", 0)); own = (6, 4, 2, 0)
for i, s in enumerate(L): f.text(80, 26.8 + 10.8 * i, s, 7.2, "e")
for k, (s, _) in enumerate(M):
    x = 86 + 44 * k; f.text(x + 20, 8 if "\n" in s else 12, s, 7, bold=True)
    for i in range(6): f.rect(x, 19 + 10.8 * i, 40, 10.8, "w" if i < own[k] else "g", .6)
f.text(131, 92, "white: you manage it; gray: the provider does", 7.3, ital=True); f.save("39G-04")

f = Fig(); f.arrow(10, 30, 254, 30, 1); f.line(60, 22, 60, 38, 1.6); f.line(140, 20, 140, 40, 2.2); f.line(214, 22, 214, 38, 1.6); f.text(60, 17, "last backup", 7.2); f.text(140, 15, "failure", 7.6, bold=True); f.text(214, 17, "running again", 7.2)
f.arrow(60, 45, 140, 45, .8, both=True); f.text(100, 54, "RPO: data lost", 7.2); f.arrow(140, 45, 214, 45, .8, both=True); f.text(177, 54, "RTO: time down", 7.2)
for i, (s, t) in enumerate((("3 copies", "original and two more"), ("2 media", "disk and cloud or tape"), ("1 elsewhere", "offline: safe from ransomware"))): f.box(4 + 87 * i, 64, 80, 13, s, "g", 7.6, bold=True); f.text(44 + 87 * i, 86, t, 6.7, ital=True)
f.save("39G-05")

f = Fig(); a = f.axes(34, 8, 110, 58, (0, 30), (0, 43.2), "day of the month", "error budget [min]", [0, 10, 20, 30], [0, 20, 40]); a.data([(0, 43.2), (8, 41), (8.2, 26), (17, 24), (17.2, 9), (30, 6)], 1.5); a.text(8.8, 35, "outage 15 min", "s"); a.text(17.8, 17, "again", "s")
for i, (s, t) in enumerate((("target 99.9%", "43 minutes per month"), ("budget left", "release new things"), ("budget used up", "only repairs"), ("after a failure", "report without blame"))): f.text(154, 15 + 20 * i, s, 7.5, "s", bold=True); f.text(154, 24.5 + 20 * i, t, 7.2, "s")
f.save("39G-06"); assert abs(30 * 1440 * .001 - 43.2) < 1e-9

f = Fig(); f.text(131, 9, "public key: everybody may lock, only the owner opens", 7.4, bold=True)
f.box(6, 16, 46, 18, "“hello”", "w", 7.4); f.box(80, 16, 40, 18, "lock", "g", 7.4); f.box(148, 16, 40, 18, "x9#kQ…", "l", 7.4); f.box(214, 16, 42, 18, "“hello”", "w", 7.4)
for a_, b_ in ((52, 80), (120, 148), (188, 214)): f.arrow(a_, 25, b_, 25, .9)
f.text(100, 43, "public key", 7, ital=True); f.text(201, 43, "private key", 7, ital=True)
table(f, ((6, "password"), (110, "possibilities"), (176, "at 10¹² guesses per s")), (("8 letters", f"2^{{{8 * log2(26):.0f}}}", "0.2 seconds"), ("12 mixed characters", f"2^{{{12 * log2(94):.0f}}}", "about 15 000 years"), ("5 random words", f"2^{{{5 * log2(7776):.0f}}}", "about one year")), y=56, step=11.4, size=7.3)
print("pw", 26 ** 8 / 1e12, 94 ** 12 / 1e12 / 3.156e7, 7776 ** 5 / 1e12 / 3.156e7); f.save("39G-07")
