"""Inspect the draft background records without building a PDF."""

import argparse
import csv
import json
import sys
from graphlib import TopologicalSorter
from pathlib import Path
from typing import NotRequired, TypedDict


class Background(TypedDict):
    required: dict[str, str]
    recommended: dict[str, str]


class Record(TypedDict):
    name: str
    parent: NotRequired[str]
    background: Background | None


type Catalog = dict[str, Background | None]


def unique(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key {key}")
        result[key] = value
    return result


def validate(nodes: Catalog) -> tuple[str, ...]:
    order = TopologicalSorter[str]()
    for key, links in nodes.items():
        order.add(key)
        if links is None:
            continue
        if set(links) != {"required", "recommended"}:
            raise ValueError(f"Expected both strengths for {key}")
        required, recommended = links["required"], links["recommended"]
        if conflict := required.keys() & recommended.keys():
            raise ValueError(f"{key} assigns two strengths to {conflict}")
        for target, reason in (required | recommended).items():
            if target == key or target not in nodes or not reason.strip():
                raise ValueError(f"Invalid link from {key} to {target}")
        order.add(key, *required)
    return tuple(order.static_order())  # Only required links constrain order.


def trace(nodes: Catalog, key: str) -> tuple[set[str], set[str], set[str]]:
    """Stop at a recommendation or an unassessed record."""
    required: set[str] = set()
    suggested: set[str] = set()
    unknown: set[str] = set()
    pending = [key]
    while pending:
        current = pending.pop()
        links = nodes[current]
        if links is None:
            unknown.add(current)
            continue
        pending.extend(links["required"].keys() - required)
        required.update(links["required"])
        suggested.update(links["recommended"])
    return required, suggested - required - {key}, unknown


def peers(nodes: Catalog, key: str) -> dict[str, set[str]]:
    """Find same-level neighbors sharing at least one direct input."""
    peers: dict[str, set[str]] = {}
    links = nodes[key]
    if links is None:
        return peers
    inputs = links["required"] | links["recommended"]
    for other, background in nodes.items():
        if other == key or not background:
            continue
        if key.split(":")[0] != other.split(":")[0]:
            continue
        if key.startswith("domain:") and len(key) != len(other):
            continue
        shared = (
            inputs.keys() & (background["required"] | background["recommended"]).keys()
        )
        if shared:
            peers[other] = shared
    return peers


def write_statistics(
    records: dict[str, Record], nodes: Catalog, order: tuple[str, ...]
) -> None:
    """Export the appendix counts directly from metadata, without typesetting."""
    items = {k for k in nodes if k.startswith(("course:", "subject:"))}

    def sort_key(key: str) -> tuple[str, str, str]:
        course = key if key.startswith("course:") else records[key].get("parent")
        if not course or not course.startswith("course:"):
            raise ValueError(f"Missing course for {key}")
        field = records[course].get("parent")
        if not field or not field.startswith("domain:"):
            raise ValueError(f"Missing field for {course}")
        return field, course, key

    depths: dict[str, int] = {}
    inputs: dict[str, tuple[set[str], ...]] = {}
    for key in order:
        if key not in items:
            continue
        links = nodes[key]
        if (
            links is None
            or (links["required"].keys() | links["recommended"].keys()) - items
        ):
            raise ValueError(f"Incomplete course or subject data for {key}")
        direct = set(links["required"])
        required, suggested, _ = trace(nodes, key)
        optional = links["recommended"].keys() & suggested
        depths[key] = max((depths[k] + 1 for k in direct), default=0)
        inputs[key] = (direct, required, optional, suggested)

    # Every use of an input is a reverse link for that input.
    reverse = {key: [0] * 4 for key in items}
    for groups in inputs.values():
        for i, group in enumerate(groups):
            for target in group:
                reverse[target][i] += 1

    writer = csv.writer(sys.stdout)
    writer.writerow(
        [
            "ISCED-F",
            "Field",
            "Course",
            "Type",
            "Name",
            "Requires direct",
            "Requires total",
            "Needed by direct",
            "Needed by total",
            "Recommends direct",
            "Recommends total",
            "Optional for direct",
            "Optional for total",
            "Depth",
        ]
    )
    for field, course, key in sorted(map(sort_key, items)):
        incoming = list(map(len, inputs[key]))
        outgoing = reverse[key]
        writer.writerow(
            [
                field.split(":")[1],
                records[field]["name"],
                course.split(":")[1],
                key.split(":")[0],
                records[key]["name"],
                *incoming[:2],
                *outgoing[:2],
                *incoming[2:],
                *outgoing[2:],
                depths[key],
            ]
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "key", nargs="?", help="e.g. domain:0533, course:POL02 or subject:velocity"
    )
    mode.add_argument(
        "--csv", action="store_true", help="export the dependency statistics"
    )
    args = parser.parse_args()
    key: str | None = args.key
    path = Path(__file__).with_name("prerequisites.json")
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    records: dict[str, Record] = data["nodes"]
    nodes = {k: v["background"] for k, v in records.items()}
    for ref, record in records.items():
        if "parent" in record and record["parent"] not in nodes:
            raise ValueError(f"Unknown parent for {ref}")
    order = validate(nodes)
    if args.csv:
        write_statistics(records, nodes, order)
        return
    if key is None:
        print(f"Checked {len(nodes)} illustrative records")
        return
    if key not in nodes:
        parser.error(f"unknown key {key}")

    def title(ref: str) -> str:
        return f"{records[ref]['name']} ({ref})"

    def names(refs: set[str]) -> str:
        return ", ".join(title(ref) for ref in order if ref in refs) or "—"

    def parent(ref: str) -> str | None:
        if ref.startswith("domain:"):
            return ref[:-1] if len(ref) > len("domain:05") else "domain"
        return records[ref].get("parent")

    required, suggested, unknown = trace(nodes, key)
    print(title(key), "·", data["status"])
    print("Required in one possible study order  ", names(required))
    print("Recommended background  ", names(suggested))
    if unknown:
        print("Unassessed, trace incomplete  ", names(unknown))
    siblings = {ref for ref in records if ref != key and parent(ref) == parent(key)}
    print("Catalog siblings  ", names(siblings))
    for other, shared in peers(nodes, key).items():
        print(f"Shares {names(shared)} with {title(other)}")
    for ref, links in nodes.items():
        if links is None:
            continue
        if key in links["required"]:
            print("Required by  ", title(ref), "·", links["required"][key])
        if key in links["recommended"]:
            print("Recommended for  ", title(ref), "·", links["recommended"][key])


if __name__ == "__main__":
    main()
