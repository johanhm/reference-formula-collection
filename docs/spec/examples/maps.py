# /// script
# requires-python = ">=3.12"
# dependencies = ["shapely==2.1.2", "pyproj==3.7.2"]
# ///
# GIS packages are isolated from the book environment by the script metadata.
# pyright: basic, reportMissingImports=false, reportMissingModuleSource=false
"""Regenerate the proof's vector maps from the local data listed in maps.md."""

import json
from html import escape
from pathlib import Path

from pyproj import Transformer
from shapely import (
    MultiPolygon,
    Polygon,
    box,
    from_geojson,
    get_parts,
    transform,
    union_all,
)
from shapely.affinity import affine_transform

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parents[2] / "build/spec-review/geo"
# Capital and aerodrome coordinates in longitude, latitude. See maps.md.
PLACES = {
    "DNK": ((12.56154, 55.68051), (12.656, 55.6179)),
    "FRO": ((-6.77164, 62.00973), (-7.275782, 62.063256)),
    "FIN": ((24.932457, 60.163804), (24.963341, 60.318363)),
    "ISL": ((-21.936546, 64.143459), (-22.6056, 63.985001)),
    "NOR": ((10.748033, 59.918636), (11.1004, 60.193901)),
    "SWE": ((18.0663, 59.324127), (17.928829, 59.64849)),
}


def layers():
    land, seas, waters, zones, joint = {}, {}, {}, {}, {}
    for filename, target in (
        ("countries", land),
        ("sea", seas),
        ("internal", waters),
        ("eez", zones),
    ):
        for f in json.loads((DATA / (filename + ".json")).read_text())["features"]:
            p = f["properties"]
            key = p.get("ADM0_A3", p.get("iso_ter1"))
            if filename == "countries" and key not in (
                *PLACES,
                "ALD",
                "RUS",
                "DEU",
                "EST",
                "LVA",
                "LTU",
                "POL",
                "BEL",
                "NLD",
                "GBR",
                "IRL",
                "BLR",
                "GRL",
                "FRA",
            ):
                continue
            # At country scale the tiny islands represented by holes in the
            # water layers come from the separate cartographic land layer.
            raw = f["geometry"]
            if filename != "countries" and raw["type"] == "MultiPolygon":
                raw["coordinates"] = [[poly[0]] for poly in raw["coordinates"]]
            geom = from_geojson(json.dumps(raw)).simplify(
                0.003, preserve_topology=False
            )
            if filename == "countries":
                if key == "NOR":
                    land["SJM"] = geom.difference(box(3, 57, 34, 72))
                    geom = geom.intersection(box(3, 57, 34, 72))
                geom = geom.intersection(box(-62, 45, 68, 85))
            if p.get("pol_type") == "Joint regime":
                joint[p["mrgid"]] = geom
            else:
                target[key] = geom
    # Islets and narrow channels disappear in the smaller-scale overview.
    fine = json.loads((DATA / "countries-10m.json").read_text())["features"]
    faroe = next(g for g in fine if g["properties"]["ADM0_A3"] == "FRO")
    land["FRO"] = from_geojson(json.dumps(faroe["geometry"]))
    land["FIN"] = land["FIN"].union(land.pop("ALD"))
    assert set(PLACES) == set(seas) == set(waters) == set(zones)

    def clean(g):
        return union_all(
            [
                Polygon(part.exterior)
                for part in get_parts(g.buffer(0))
                if part.area > 0.00001
            ]
        )

    near = {k: clean(seas[k].union(waters[k])) for k in PLACES}
    return land, near, zones, joint


def path_data(geom):
    if geom.is_empty:
        return ""
    if geom.geom_type == "Polygon":
        return path_data(geom.exterior) + "".join(path_data(i) for i in geom.interiors)
    if geom.geom_type in ("LineString", "LinearRing"):
        return (
            "M"
            + " ".join(f"{x:.2f},{y:.2f}" for x, y in geom.coords)
            + ("Z" if geom.is_ring else "")
        )
    return "".join(path_data(g) for g in getattr(geom, "geoms", ()))


def render(raw, code=None):
    land, near, zones, joint = raw
    local = code is not None
    ids = [code] if local else list(PLACES)
    w, h = (360, 365) if local else (1200, 934)
    center = land[code].centroid.coords[0] if local else (3, 64)
    proj = Transformer.from_crs(
        "EPSG:4326",
        f"+proj=laea +lat_0={center[1]} +lon_0={center[0]} +ellps=WGS84 +units=km",
        always_xy=True,
    )

    def project(geom):
        return transform(geom, proj.transform, interleaved=False)

    if local:
        extent = union_all([project(item[code]).envelope for item in (near, land)])
    else:
        extent = union_all(
            [project(zones[k]).envelope for k in ids]
            + [project(x).envelope for x in joint.values()]
        )
    x, y, x1, y1 = extent.bounds
    scale = min((w - 32) / (x1 - x), (h - 40) / (y1 - y))
    dx, dy = (w - (x + x1) * scale) / 2, (h + (y + y1) * scale) / 2
    bounds = box(0, 0, w, h)

    def fit(geom):
        g = affine_transform(project(geom), [scale, 0, 0, -scale, dx, dy])
        if isinstance(g, (Polygon, MultiPolygon)):
            g = g.buffer(0)
        return g.intersection(bounds).simplify(
            0.68 if local else 0.42, preserve_topology=False
        )

    def point(a):
        u, v = proj.transform(*a)
        return dx + scale * u, dy - scale * v

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        "<desc>Generalized map. Natural Earth and Flanders Marine Institute (2023), EEZ v12 and territorial seas and internal waters v4, CC BY 4.0. See maps.md.</desc>",
        f'<rect width="{w}" height="{h}" fill="white"/>',
    ]

    def draw(geom, fill, stroke="none", width: float = 0, dash=""):
        p = path_data(geom)
        if p:
            pattern = f' stroke-dasharray="{dash}"' if dash else ""
            out.append(
                f'<path fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-linejoin="round" stroke-width="{width}"{pattern} d="{p}"/>'
            )

    def label(x, y, t, size=14, anchor="middle", color="black", style="normal"):
        out.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="Libertinus Serif" font-size="{size}" text-anchor="{anchor}" font-style="{style}" fill="{color}">{escape(t)}</text>'
        )

    # Clip only after extracting a perimeter. A map edge must never look like a boundary.
    areas = {k: fit(g) for k, g in land.items()}
    for k in ids:
        draw(fit(zones[k]), "#ededed")
    if not local:
        out.append(
            '<defs><pattern id="joint" width="7" height="7" patternUnits="userSpaceOnUse">'
            '<rect width="7" height="7" fill="#ededed"/>'
            '<path d="M0 7L7 0" stroke="#555" stroke-width="1.5"/></pattern></defs>'
        )
        for g in joint.values():
            draw(fit(g), "url(#joint)", "#777", 0.8)
    for k in ids:
        draw(fit(near[k]), "#c2c2c2")
    for k in ids:
        draw(fit(near[k].boundary), "none", "#555", 1.3 if local else 0.95)
        draw(fit(zones[k].boundary), "none", "#222", 1.9 if local else 1.5, "6 4")
    for k, g in areas.items():
        if k not in ids:
            draw(g, "#f8f8f8", "#afafaf", 0.9)
    for k in ids:
        draw(areas[k], "white", "#111", 1.65 if local else 1.22)
    for k in ids:
        for n in land:
            if k != n and areas[n].intersects(areas[k].buffer(1)):
                draw(
                    fit(land[k].boundary.intersection(land[n].boundary)),
                    "none",
                    "#111",
                    3.9 if local else 2.8,
                )
    if local:
        # Distinguish even airports within a few kilometres of the capital.
        (cx, cy), (ax, ay) = map(point, PLACES[code])
        ux, uy = {
            "DNK": (1, 0.9),
            "FIN": (1, -0.38),
            "SWE": (-1, -0.85),
            "NOR": (1, -0.55),
            "ISL": (-0.35, 1),
            "FRO": (-1, -0.15),
        }[code]
        tx, ty = ax + ux * 39, ay + uy * 39
        for color, lw in [("white", 5), ("black", 1.9)]:
            out.append(
                f'<path d="M{ax:.2f},{ay:.2f}L{tx:.2f},{ty:.2f}" stroke="{color}" stroke-width="{lw}"/>'
            )
        out.extend(
            [
                f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="6" fill="black" stroke="white" stroke-width="1.8"/>',
                f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="2.3" stroke="white" fill="black" stroke-width=".8"/>',
                f'<g transform="translate({tx:.2f} {ty:.2f}) rotate(38) scale(1.05)"><path d="M0 -13Q2 -13 2 -5L12 2V5L2 2L1.5 9L5 11V13L0 12L-5 13V11L-1.5 9L-2 2L-12 5V2L-2 -5Q-2 -13 0 -13Z" stroke="white" stroke-width="3" paint-order="stroke"/><path d="M0 -13Q2 -13 2 -5L12 2V5L2 2L1.5 9L5 11V13L0 12L-5 13V11L-1.5 9L-2 2L-12 5V2L-2 -5Q-2 -13 0 -13Z"/></g>',
            ]
        )
    else:
        for lon, lat, t in [
            (-18.1, 64.8, "Iceland"),
            (-7.2, 63.01, "Faroe Islands"),
            (9.5, 56.35, "DK"),
            (15, 61.3, "Sweden"),
            (26, 63.9, "Finland"),
            (9.3, 61.4, "Norway"),
            (-4.35, 56.86, "Scotland"),
            (32.4, 65.1, "Russia"),
            (25.5, 58.4, "Estonia"),
        ]:
            label(*point((lon, lat)), t, 15)
        for lon, lat, t in [
            (-19.1, 58.4, "North Atlantic"),
            (6.7, 67, "Norwegian Sea"),
            (0.2, 56.9, "North Sea"),
            (31, 72.7, "Barents Sea"),
        ]:
            label(*point((lon, lat)), t, 15, "middle", "#444", "italic")
    km = max(q for q in (5, 10, 20, 25, 50, 100, 200, 250, 500) if q * scale < w * 0.26)
    length = km * scale
    x0 = w - length - 14 if code in ("NOR", "FIN") else 10
    out.append(
        f'<path d="M{x0} {h - 18}v8h{length:.2f}v-8" stroke="black" stroke-width="2.2" fill="none"/>'
    )
    label(x0 + length / 2, h - 22, str(km) + " km", 18 if local else 16)
    out.append("</svg>")
    (ROOT / "maps" / ((code or "Nordic") + ".svg")).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    (ROOT / "maps").mkdir(exist_ok=True)
    data = layers()
    for area in [*PLACES, None]:
        render(data, area)
