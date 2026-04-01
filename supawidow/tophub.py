from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass

from .core import clean_text, fetch_page


TOPHUB_PREFIX = "https://tophub.today/n/"


@dataclass
class TophubRow:
    rank: int
    title: str
    url: str
    hot: str


def normalize_tophub_input(value: str) -> str:
    if value.startswith("http://") or value.startswith("https://"):
        return value
    return f"{TOPHUB_PREFIX}{value}"


def parse_tophub(value: str, limit: int = 10, timeout: int = 20) -> list[TophubRow]:
    url = normalize_tophub_input(value)
    page = fetch_page(url, timeout=timeout)
    rows = []
    for tr in page.css("table tr"):
        tds = tr.css("td")
        if len(tds) < 2:
            continue
        rank_text = clean_text(tds[0].text)
        title_link = None
        for link in tds[1].css("a"):
            if clean_text(link.text):
                title_link = link
                break
        if not rank_text or not title_link:
            continue
        m = re.match(r"(\d+)", rank_text)
        if not m:
            continue
        hot = clean_text(tds[2].text) if len(tds) >= 3 else ""
        rows.append(
            TophubRow(
                rank=int(m.group(1)),
                title=clean_text(title_link.text),
                url=title_link.attrib.get("href", ""),
                hot=hot,
            )
        )
        if len(rows) >= limit:
            break
    return rows


def to_json(rows: list[TophubRow]) -> str:
    return json.dumps([asdict(row) for row in rows], ensure_ascii=False, indent=2)
