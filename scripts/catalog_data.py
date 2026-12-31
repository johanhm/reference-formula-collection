"""Types for the chapter catalog and its generated terminology index."""

import json
from pathlib import Path
from typing import TypedDict, cast


class TermOptions(TypedDict, total=False):
    see_also: list[str]
    symbol: str


class Term(TermOptions):
    term: str
    definition: str
    ref: str


class LocatedTerm(Term):
    chapter: int
    page: int


class Guide(TypedDict):
    page: int
    question: str
    through: int
    title: str


class Study(TypedDict):
    evidence: str | None
    exercise: str
    group: int
    last_practiced: str | None
    level: int | None
    locations: dict[str, int]
    prerequisites: list[int]
    priority: int
    target: int
    terms: list[str]


class ChapterOptions(TypedDict, total=False):
    guide: Guide
    study: Study
    terms: list[Term]


class Chapter(ChapterOptions):
    number: int
    page_count: int
    page_start: int | None
    pages: list[str]
    sources: list[str]
    status: str
    title: str


class Part(TypedDict):
    chapters: list[Chapter]
    number: int
    title: str


class Catalog(TypedDict):
    parts: list[Part]
    schema_version: int


class IndexEntry(TypedDict):
    term: str
    symbol: str
    definition: str
    refs: list[str]
    locations: list[int]
    chapters: list[int]
    page_start: int


class IndexPage(TypedDict):
    left: list[IndexEntry]
    right: list[IndexEntry]


class Index(TypedDict):
    schema_version: int
    term_count: int
    pages: list[IndexPage]


def load_catalog(path: Path) -> Catalog:
    return cast(Catalog, json.loads(path.read_text(encoding="utf-8")))


def load_index(path: Path) -> Index:
    return cast(Index, json.loads(path.read_text(encoding="utf-8")))
