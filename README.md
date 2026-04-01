# Supawidow

Supawidow is a Scrapling-backed Codex skill and command-line toolkit for web extraction work that lives in the uncomfortable middle ground between "one quick curl" and "full crawler project."

It is designed for recurring operational scraping tasks:

- ranked pages such as TopHub and similar hot-list boards
- extraction jobs that need stable CSS-based parsing instead of regex
- repeatable link harvesting from news pages, category pages, and landing pages
- page snapshots you want to save before downstream summarization or transformation
- Codex/OpenClaw automations that need a more resilient fetch layer

Supawidow ships as:

- a Python CLI
- a Codex skill (`SKILL.md`)
- installation and audit scripts
- selector recipes for common patterns

## Why this project exists

Many automation flows do not need a heavy crawler stack, but they do need more than plain `curl`.

Supawidow wraps Scrapling into a small, reusable interface that works well for:

- Codex skills
- local cron-style tasks
- content pipelines that save markdown or JSON artifacts
- ranked-list collection where the HTML structure is simple but noisy

## Features

- `fetch`: fetch a page and optionally extract a selector
- `links`: collect visible links from a page with CSS selectors
- `extract`: pull text or attributes from repeated nodes
- `tophub`: parse a TopHub-style ranked table into clean rows
- `snapshot`: save HTML and a text snapshot for later analysis
- `audit`: run dependency and environment checks

## Installation

Supawidow uses Python 3.11+ and `uv`.

```bash
git clone https://github.com/cyc4cyclone/supawidow.git
cd supawidow
./scripts/bootstrap.sh
```

This creates `.venv`, installs the package, and makes the `supawidow` CLI available inside the environment.

## Quick start

Fetch a page:

```bash
./scripts/run.sh fetch https://example.com
```

Extract visible links:

```bash
./scripts/run.sh links https://tophub.today/n/x9oz2O1oXb --selector "table tr td a" --limit 10
```

Parse a TopHub page into ranked rows:

```bash
./scripts/run.sh tophub https://tophub.today/n/x9oz2O1oXb --limit 10 --json
```

Save a local snapshot:

```bash
./scripts/run.sh snapshot https://tophub.today/n/x9oz2O1oXb --out output/tophub-ai
```

Run a security and dependency audit:

```bash
./scripts/audit.sh
```

## CLI reference

### `fetch`

Fetch a URL and optionally extract one selector.

```bash
./scripts/run.sh fetch <url> [--selector CSS] [--attr ATTR] [--limit N] [--json]
```

Examples:

```bash
./scripts/run.sh fetch https://example.com --selector "title"
./scripts/run.sh fetch https://news.ycombinator.com --selector "tr.athing .titleline a" --attr href --limit 5 --json
```

### `links`

Collect non-empty links from a page.

```bash
./scripts/run.sh links <url> [--selector CSS] [--limit N] [--json]
```

Defaults:

- selector: `a`
- output: text lines unless `--json` is passed

### `extract`

Collect repeated nodes and return either text or an attribute.

```bash
./scripts/run.sh extract <url> --selector CSS [--attr ATTR] [--limit N] [--json]
```

### `tophub`

Parse TopHub-style ranked tables into structured rows with rank, title, link, and hotness.

```bash
./scripts/run.sh tophub <url-or-node> [--limit N] [--json]
```

Inputs:

- full URL: `https://tophub.today/n/x9oz2O1oXb`
- node id: `x9oz2O1oXb`

### `snapshot`

Store raw HTML and extracted text for later inspection.

```bash
./scripts/run.sh snapshot <url> --out output/name
```

Writes:

- `<out>.html`
- `<out>.txt`

### `audit`

Run lightweight runtime checks and dependency auditing.

```bash
./scripts/run.sh audit
```

## Using Supawidow as a Codex skill

The repository root contains `SKILL.md`, so the repo itself can be installed as a global Codex skill.

Typical flow:

1. Install the repo somewhere local
2. Symlink or copy it into `~/.codex/skills/supawidow`
3. Use prompts such as:
   - `/widow-tophub https://tophub.today/n/x9oz2O1oXb`
   - `/widow-links https://example.com --selector ".card a"`
   - `/widow-snapshot https://example.com`

See [SKILL.md](./SKILL.md) for the skill-side workflow and [references/recipes.md](./references/recipes.md) for selector patterns.

## Security posture

Supawidow keeps the default runtime small:

- Python 3.11 virtual environment scoped to the project
- pinned top-level dependencies via `pyproject.toml`
- `pip-audit` included in the dev toolchain

Recommended habit:

```bash
./scripts/audit.sh
```

before shipping updates into long-running automation.

## Project layout

```text
supawidow/
├── SKILL.md
├── README.md
├── LICENSE
├── pyproject.toml
├── agents/
│   └── openai.yaml
├── references/
│   └── recipes.md
├── scripts/
│   ├── audit.sh
│   ├── bootstrap.sh
│   ├── install_global_skill.sh
│   └── run.sh
├── supawidow/
│   ├── __init__.py
│   ├── cli.py
│   ├── core.py
│   └── tophub.py
└── tests/
    └── test_tophub.py
```

## Roadmap

- richer domain extractors beyond TopHub
- browser-backed dynamic mode bootstrap
- reusable output schemas for OpenClaw/Codex automations
- more built-in recipes for social/news targets
