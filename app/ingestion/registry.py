"""Source registry for Discover ingestion.

Owner: Person A (Amaan).

The registry is the single record of where listings may come from and
under what terms. Ingestion code must refuse to fetch from a source
whose status is not ``pilot`` or ``approved``; ``link_only`` sources may
be shown as title/company/deadline with a link to the original, never
with copied descriptions; ``avoid`` and ``needs_permission`` sources
must not be fetched at all.

Terms findings live in ``sources.json`` next to this module and in
``SOURCE-TERMS-RESEARCH.md``. Every entry records when its terms were
last checked so stale permissions are visible.
"""

import json
from dataclasses import dataclass
from pathlib import Path

REGISTRY_PATH = Path(__file__).with_name("sources.json")

ALLOWED_STATUSES = {"pilot", "approved", "link_only", "needs_permission", "avoid"}
FETCHABLE_STATUSES = {"pilot", "approved"}
ALLOWED_METHODS = {"official_api", "rss", "manual", "link_out", "none"}

REQUIRED_FIELDS = {
    "id",
    "name",
    "homepage",
    "terms_url",
    "terms_checked_on",
    "status",
    "method",
    "notes",
}


@dataclass(frozen=True)
class Source:
    id: str
    name: str
    homepage: str
    terms_url: str | None  # None means terms could not be found/read; notes must say so
    terms_checked_on: str
    status: str
    method: str
    notes: str

    @property
    def fetchable(self) -> bool:
        return self.status in FETCHABLE_STATUSES

    @property
    def linkable(self) -> bool:
        return self.status in FETCHABLE_STATUSES | {"link_only"}


def load_sources(path: Path = REGISTRY_PATH) -> list[Source]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    sources = []
    seen_ids = set()
    for entry in raw:
        missing = REQUIRED_FIELDS - entry.keys()
        if missing:
            raise ValueError(f"source {entry.get('id')!r} missing fields: {sorted(missing)}")
        if entry["id"] in seen_ids:
            raise ValueError(f"duplicate source id: {entry['id']}")
        if entry["status"] not in ALLOWED_STATUSES:
            raise ValueError(f"source {entry['id']}: bad status {entry['status']!r}")
        if entry["method"] not in ALLOWED_METHODS:
            raise ValueError(f"source {entry['id']}: bad method {entry['method']!r}")
        seen_ids.add(entry["id"])
        sources.append(Source(**{field: entry[field] for field in REQUIRED_FIELDS}))
    return sources


def pilot_sources(path: Path = REGISTRY_PATH) -> list[Source]:
    return [source for source in load_sources(path) if source.status == "pilot"]
