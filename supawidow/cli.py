from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import extract_items, fetch_page, items_to_json, save_snapshot
from .tophub import parse_tophub, to_json as tophub_to_json


def cmd_fetch(args: argparse.Namespace) -> int:
    page = fetch_page(args.url, timeout=args.timeout)
    if args.selector:
        items = extract_items(args.url, args.selector, attr=args.attr, limit=args.limit, timeout=args.timeout)
        if args.json:
            print(items_to_json(items))
        else:
            for item in items:
                print(item.value or item.text)
        return 0

    preview = page.get_all_text(strip=True)[: args.preview]
    if args.json:
        print(json.dumps({"status": page.status, "url": args.url, "preview": preview}, ensure_ascii=False, indent=2))
    else:
        print(preview)
    return 0


def cmd_links(args: argparse.Namespace) -> int:
    items = extract_items(args.url, args.selector, attr="href", limit=args.limit, timeout=args.timeout)
    items = [item for item in items if item.value]
    if args.json:
        print(items_to_json(items))
    else:
        for item in items:
            label = item.text or item.value
            print(f"{label} | {item.value}")
    return 0


def cmd_extract(args: argparse.Namespace) -> int:
    items = extract_items(args.url, args.selector, attr=args.attr, limit=args.limit, timeout=args.timeout)
    if args.json:
        print(items_to_json(items))
    else:
        for item in items:
            print(item.value or item.text)
    return 0


def cmd_tophub(args: argparse.Namespace) -> int:
    rows = parse_tophub(args.target, limit=args.limit, timeout=args.timeout)
    if args.json:
        print(tophub_to_json(rows))
    else:
        for row in rows:
            hot = f" | {row.hot}" if row.hot else ""
            print(f"{row.rank}. {row.title}{hot}\n   {row.url}")
    return 0


def cmd_snapshot(args: argparse.Namespace) -> int:
    html_path, text_path = save_snapshot(args.url, args.out, timeout=args.timeout)
    print(json.dumps({"html": str(html_path), "text": str(text_path)}, ensure_ascii=False, indent=2))
    return 0


def cmd_audit(_: argparse.Namespace) -> int:
    print("Run `./scripts/audit.sh` for a full dependency audit.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="supawidow")
    sub = parser.add_subparsers(dest="command", required=True)

    fetch = sub.add_parser("fetch", help="Fetch a page and optionally extract one selector.")
    fetch.add_argument("url")
    fetch.add_argument("--selector")
    fetch.add_argument("--attr")
    fetch.add_argument("--limit", type=int)
    fetch.add_argument("--timeout", type=int, default=20)
    fetch.add_argument("--preview", type=int, default=600)
    fetch.add_argument("--json", action="store_true")
    fetch.set_defaults(func=cmd_fetch)

    links = sub.add_parser("links", help="Extract visible links from a page.")
    links.add_argument("url")
    links.add_argument("--selector", default="a")
    links.add_argument("--limit", type=int, default=20)
    links.add_argument("--timeout", type=int, default=20)
    links.add_argument("--json", action="store_true")
    links.set_defaults(func=cmd_links)

    extract = sub.add_parser("extract", help="Extract repeated nodes with a CSS selector.")
    extract.add_argument("url")
    extract.add_argument("--selector", required=True)
    extract.add_argument("--attr")
    extract.add_argument("--limit", type=int, default=20)
    extract.add_argument("--timeout", type=int, default=20)
    extract.add_argument("--json", action="store_true")
    extract.set_defaults(func=cmd_extract)

    tophub = sub.add_parser("tophub", help="Parse a TopHub-style ranked page.")
    tophub.add_argument("target")
    tophub.add_argument("--limit", type=int, default=10)
    tophub.add_argument("--timeout", type=int, default=20)
    tophub.add_argument("--json", action="store_true")
    tophub.set_defaults(func=cmd_tophub)

    snapshot = sub.add_parser("snapshot", help="Save HTML and text snapshots.")
    snapshot.add_argument("url")
    snapshot.add_argument("--out", required=True)
    snapshot.add_argument("--timeout", type=int, default=20)
    snapshot.set_defaults(func=cmd_snapshot)

    audit = sub.add_parser("audit", help="Show audit guidance.")
    audit.set_defaults(func=cmd_audit)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
