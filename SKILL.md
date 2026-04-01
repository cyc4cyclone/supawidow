---
name: supawidow
description: Scrapling-backed web extraction skill for ranked pages, link harvesting, snapshots, and selector-based scraping. Use when a task needs more resilient page parsing than curl+regex, especially for TopHub-style hot lists, repeated links, or saving page artifacts for downstream automation. Supports slash-style commands like /widow-tophub, /widow-links, /widow-extract, /widow-fetch, and /widow-snapshot.
---

# Supawidow

Use Supawidow when the task needs stable, repeatable web extraction without jumping straight to a full browser automation stack.

Best fits:

- TopHub and similar ranked list pages
- repeated-link extraction from article hubs or category pages
- selector-based extraction where regex would be brittle
- local snapshots for later summarization or audit
- cron or automation pipelines that should save artifacts before sending

## Command map

Interpret these slash-style commands as shortcuts:

- `/widow-fetch <url>`
  - Fetch a page and print a concise preview.
- `/widow-links <url> [--selector CSS] [--limit N]`
  - Extract visible links.
- `/widow-extract <url> --selector CSS [--attr ATTR] [--limit N]`
  - Extract repeated text or attributes.
- `/widow-tophub <url-or-node> [--limit N]`
  - Parse a TopHub-style ranked table.
- `/widow-snapshot <url> [--out path-prefix]`
  - Save HTML and text artifacts locally.
- `/widow-audit`
  - Check runtime and dependency health.

## First step

Run the project-local wrapper:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/run.sh --help
```

If the environment is missing, bootstrap it:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/bootstrap.sh
```

## Common workflows

### 1. Ranked hot-list extraction

For TopHub-like pages, prefer:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/run.sh tophub https://tophub.today/n/x9oz2O1oXb --limit 10 --json
```

Use this before writing custom parsing logic.

### 2. Link harvesting

When you only need links and titles:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/run.sh links <url> --selector "table tr td a" --limit 20 --json
```

### 3. Repeated text extraction

When a page has repeated blocks:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/run.sh extract <url> --selector ".card-title a" --limit 20 --json
```

### 4. Save local artifacts

For debugging or downstream automation:

```bash
/Users/rrvalhalla/Github/supawidow/scripts/run.sh snapshot <url> --out /tmp/page-snapshot
```

This writes both HTML and extracted text.

## Output handling

- Prefer `--json` when the result will feed another script.
- Prefer plain text when the result will be pasted into a report or message.
- For cron or automation work, save output to a file before sending it onward.

## Recipes

Before inventing selectors, check:

- [recipes.md](/Users/rrvalhalla/Github/supawidow/references/recipes.md)

## Guardrails

- Start with static fetch modes before introducing heavier browser logic.
- For ranked pages, use the built-in `tophub` parser first.
- Save snapshots when a target page is flaky or frequently changes structure.
- Keep extraction deterministic: fetch, parse, save, then summarize.
