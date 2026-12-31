"""Draw the rulers of magnitude 59A-05 (length, time, mass, energy, temperature) and 59B-11 (pressure, power, energy per mass, speed, current)."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from math import log10
from random import Random

from figkit import Fig, Point

W = 539
C, H, E, KB, NA = 299792458.0, 6.62607015e-34, 1.602176634e-19, 1.380649e-23, 6.02214076e23


def width(s: str, size: float):
    """Printed width estimate of a label."""
    s = s.replace("*", "").replace("^{", "").replace("_{", "").replace("}", "")
    return sum(.27 if c in " .,;:'il|jft()" else .72 if c in "mwMWGNOQ" else .62 if c.isupper() else .47 for c in s) * size


def ruler(f: Fig, y: float, title: str, unit: str, lo: int, hi: int, names: Mapping[float, str], items: Sequence[tuple[float, str]], step: int =3, size: float =7.4, levels: int =2):
    """Logarithmic ruler from 10^lo to 10^hi with its band at height y; labels are placed in free space above and below."""
    x0, x1, hb, dy = 5, W - 5, 10, 10
    def X(v: float):
        return x0 + (log10(v) - lo) / (hi - lo) * (x1 - x0)
    for k in range(lo - lo % step, hi, step):
        a, b = max(x0, X(10.0 ** k)), min(x1, X(10.0 ** (k + step)))
        f.rect(a, y, b - a, hb, "#e4e4e4" if (k // step) % 2 else "w", .6)
        if k >= lo:
            f.text(a + 2, y + 7.5, names.get(k, f"10^{{{k}}}".replace("-", "−")), 7, "s")
    row = {q: (y - 7 - dy * (q - 1) if q > 0 else y + hb + 12.5 + dy * (-q - 1)) for i in range(1, levels + 1) for q in (i, -i)}
    title_w = x0 + width(f"{title} [{unit}]", 8.6) + 12; f.text(x0 - 3, row[levels] - .5, f"{title} [{unit}]", 8.6, "s", bold=True)

    def arrange(order: Iterable[tuple[float, str]]) -> dict[str, tuple[int, float]] | None:
        """Greedy placement in the given order; returns {label: (row, left edge)} or None."""
        used: dict[int, list[Point]] = {q: [] for q in row}
        leads: dict[int, list[float]] = {q: [] for q in row}
        out: dict[str, tuple[int, float]] = {}
        used[levels].append((0, title_w))
        for v, s in order:
            x, w = X(v), width(s, size)
            for q, shift in ((q, d) for q in sorted(row, key=lambda q: (abs(q), -q)) for d in (0, .2, -.2, .35, -.35, .47, -.47)):
                a = max(1, min(W - 1 - w, x + shift * w - w / 2)); b = a + w; near = [i for i in row if i * q > 0 and abs(i) < abs(q)]
                if a <= x <= b and not (any(a < d + 5 and b > c - 5 for c, d in used[q]) or any(a - 3 < t < b + 3 for t in leads[q]) or any(c - 3 < x < d + 3 for i in near for c, d in used[i])):
                    used[q].append((a, b)); out[s] = (q, a + w / 2)
                    for i in near:
                        leads[i].append(x)
                    break
            else:
                return None
        return out
    rnd = Random(1)
    best: tuple[int, dict[str, tuple[int, float]]] | None = None
    for _ in range(600):
        got = arrange(rnd.sample(items, len(items)))
        if not got:
            continue
        cost = sum(abs(q) ** 2 for q, _ in got.values())
        if best is None or cost < best[0]:
            best = (cost, got)
    assert best, title
    for v, s in items:
        (q, cx), x = best[1][s], X(v); edge = y if q > 0 else y + hb
        f.text(cx, row[q], s, size); f.line(x, edge, x, row[q] + 2 if q > 0 else row[q] - 6, .7); f.dot(x, edge, 1.6)


YR = 365.25 * 86400
f = Fig((W, 358))
ruler(f, 31, "Length", "m", -15, 27, {-15: "1 fm", -12: "1 pm", -9: "1 nm", -6: "1 µm", -3: "1 mm", 0: "1 m", 3: "1 km"}, [
    (1.7e-15, "proton 1.7 fm"), (1e-10, "atom 0.1 nm"), (4.5e-8, "transistor 50 nm"), (2e-9, "DNA 2 nm"), (5.5e-7, "green light 550 nm"), (7e-6, "blood cell 7 µm"), (7e-5, "hair 70 µm"), (1.7, "human"), (8849, "Mt. Everest 8.8 km"),
    (1.2742e7, "Earth 12 700 km"), (3.844e8, "distance to the Moon"), (1.496e11, "distance to the Sun"), (9.46e15, "light-year"), (4.0e16, "nearest star"), (9.5e20, "Milky Way"), (8.8e26, "observable universe")])
ruler(f, 105, "Time", "s", -18, 18, {-15: "1 fs", -12: "1 ps", -9: "1 ns", -6: "1 µs", -3: "1 ms", 0: "1 s"}, [
    (5.5e-7 / C, "one cycle of green light 1.8 fs"), (1 / 3e9, "clock of a 3 GHz processor"), (1 / C, "light travels 1 m: 3.3 ns"), (2.197e-6, "muon lifetime 2.2 µs"), (.02, "50 Hz cycle"), (.9, "heartbeat"), (86400, "day"), (YR, "year"),
    (80 * YR, "human life"), (5000 * YR, "written history"), (6.6e7 * YR, "last dinosaurs"), (4.54e9 * YR, "age of the Earth")])
ruler(f, 179, "Mass", "kg", -33, 45, {-9: "1 µg", -3: "1 g", 0: "1 kg", 3: "1 t"}, [
    (9.109e-31, "electron"), (1.673e-27, "proton"), (3.27e-25, "gold atom"), (1e-15, "bacterium 1 pg"), (2.5e-6, "mosquito 2.5 mg"), (7.5e-3, "1 euro coin 7.5 g"), (75, "human"), (1.5e3, "car 1.5 t"), (4e4, "loaded truck 40 t"), (3.3e8, "large ship"), (7.35e22, "Moon"), (5.972e24, "Earth"), (1.988e30, "Sun"), (2.5e42, "Milky Way")])
ruler(f, 253, "Energy", "J", -24, 45, {0: "1 J", 3: "1 kJ", 6: "1 MJ", 9: "1 GJ", 12: "1 TJ"}, [
    (KB * 293.15, "*k*_{B}*T* at 20 °C"), (H * C / 5.5e-7, "green photon 2.3 eV"), (200e6 * E, "fission of one uranium nucleus"), (1.0, "lift an apple 1 m"), (15 * 3600, "phone battery 15 Wh"), (.5 * 1500 * (100 / 3.6) ** 2, "car at 100 km/h: 0.6 MJ"), (3.2e7, "1 L gasoline 32 MJ"), (4.184e12, "1 kt of TNT"), (6e20, "world energy use in one year"), (3.83e26, "Sun, one second"), (1e44, "supernova")])
ruler(f, 327, "Temperature", "K", 0, 4, {0: "1 K", 1: "10 K", 2: "100 K", 3: "1000 K"}, [
    (2.725, "background of space 2.7 K"), (4.222, "helium boils 4.2 K"), (77.36, "nitrogen boils 77 K"), (273.15, "ice melts 273 K"), (373.12, "water boils 373 K"), (505.08, "tin melts 505 K"), (933.47, "aluminum melts 933 K"), (1811, "iron melts 1811 K"), (3695, "tungsten melts 3695 K"), (5772, "surface of the Sun 5772 K")], step=1)
f.save("59A-05")
assert round(H * C / 5.5e-7 / E, 1) == 2.3 and round(.5 * 1500 * (100 / 3.6) ** 2 / 1e6, 1) == .6 and round(5.5e-7 / C * 1e15, 1) == 1.8 and round(1e9 / C, 1) == 3.3

f = Fig((W, 324))
ruler(f, 31, "Pressure", "Pa", -9, 12, {-9: "1 nPa", -6: "1 µPa", -3: "1 mPa", 0: "1 Pa", 3: "1 kPa", 6: "1 MPa", 9: "1 GPa"}, [
    (1e-7, "ultrahigh vacuum"), (2e-5, "quietest sound 20 µPa"), (.02, "speech, 60 dB"), (20, "painful sound, 120 dB"), (1e3, "ventilation fan"), (1.01325e5, "atmosphere"), (3.5e5, "car tire, absolute 3.5 bar"), (2.5e7, "hydraulics 250 bar"), (2.35e8, "structural steel yields"), (2.1e11, "elastic modulus of steel")])
ruler(f, 97, "Power", "W", -18, 27, {-15: "1 fW", -12: "1 pW", -9: "1 nW", -6: "1 µW", -3: "1 mW", 0: "1 W", 3: "1 kW", 6: "1 MW", 9: "1 GW", 12: "1 TW"}, [
    (1.3e-16, "GPS signal at the antenna"), (1e-6, "quartz watch 1 µW"), (1e-3, "laser pointer 1 mW"), (100, "human at rest 100 W"), (2e3, "kettle 2 kW"), (1e5, "car 100 kW"), (5e6, "wind turbine 5 MW"), (1e9, "power station 1 GW"), (3.5e12, "world electricity"), (1.74e17, "sunlight on Earth"), (3.83e26, "Sun")])
ruler(f, 163, "Energy per mass", "J/kg", 2, 14, {3: "1 kJ/kg", 6: "1 MJ/kg", 9: "1 GJ/kg", 12: "1 TJ/kg"}, [
    (981, "raised by 100 m"), (2e4, "supercapacitor 6 Wh/kg"), (1.26e5, "lead battery 35 Wh/kg"), (3.34e5, "ice melts"), (9e5, "lithium-ion cell 250 Wh/kg"), (4.2e6, "TNT"), (1.6e7, "dry wood"), (4.3e7, "gasoline 43 MJ/kg"), (1.2e8, "hydrogen 120 MJ/kg"), (8.2e13, "uranium-235 fission 82 TJ/kg")])
ruler(f, 229, "Speed", "m/s", -9, 9, {-9: "1 nm/s", -6: "1 µm/s", -3: "1 mm/s", 0: "1 m/s", 3: "1 km/s"}, [
    (1.1e-9, "continents, fingernails"), (1e-4, "electron drift in a copper wire"), (1.4, "walking"), (33.3, "car at 120 km/h"), (343, "sound in air"), (7.7e3, "space station 7.7 km/s"), (2.98e4, "Earth around the Sun"), (2e8, "signal in a cable"), (C, "light")])
ruler(f, 295, "Current", "A", -12, 6, {-12: "1 pA", -9: "1 nA", -6: "1 µA", -3: "1 mA", 0: "1 A", 3: "1 kA"}, [
    (1.5e-12, "input of a CMOS amplifier"), (1e-6, "quartz watch 1 µA"), (5e-4, "just felt by the hand 0.5 mA"), (.03, "protective switch trips at 30 mA"), (16, "wall socket 16 A"), (500, "fast charging 500 A"), (3e4, "lightning 30 kA"), (4e5, "aluminum smelter")])
f.save("59B-11")
assert abs(200e6 * E * NA / .235 - 8.2e13) < 3e11 and round(9.80665 * 100) == 981
