from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

from scrapling import Fetcher


def clean_text(value: str) -> str:
    return re.sub(r"\s+", " ", (value or "")).strip()


@dataclass
class ExtractedItem:
    text: str
    value: str
    href: str | None = None


def fetch_page(url: str, timeout: int = 20):
    return Fetcher.get(url, timeout=timeout)


def extract_items(url: str, selector: str, attr: str | None = None, limit: int | None = None, timeout: int = 20) -> list[ExtractedItem]:
    page = fetch_page(url, timeout=timeout)
    nodes = page.css(selector)
    items: list[ExtractedItem] = []
    for node in nodes:
        text = clean_text(getattr(node, "text", ""))
        href = node.attrib.get("href") if hasattr(node, "attrib") else None
        value = node.attrib.get(attr, "") if attr else text
        value = clean_text(value)
        if not text and not value:
            continue
        items.append(ExtractedItem(text=text, value=value, href=href))
        if limit and len(items) >= limit:
            break
    return items


def save_snapshot(url: str, out_prefix: str, timeout: int = 20) -> tuple[Path, Path]:
    page = fetch_page(url, timeout=timeout)
    out_base = Path(out_prefix)
    out_base.parent.mkdir(parents=True, exist_ok=True)
    html_path = out_base.with_suffix(".html")
    text_path = out_base.with_suffix(".txt")
    html_path.write_text(page.html_content, encoding="utf-8")
    text_path.write_text(page.get_all_text(strip=True), encoding="utf-8")
    return html_path, text_path


def items_to_json(items: Iterable[ExtractedItem]) -> str:
    return json.dumps([asdict(item) for item in items], ensure_ascii=False, indent=2)
