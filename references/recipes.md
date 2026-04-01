# Selector Recipes

## TopHub ranked pages

- Page URL pattern: `https://tophub.today/n/<node>`
- Best entry point:

```bash
./scripts/run.sh tophub https://tophub.today/n/x9oz2O1oXb --limit 10 --json
```

- Generic fallback selector:
  - `table tr td a`

## News.ycombinator.com

- Story links:
  - `tr.athing .titleline a`

Example:

```bash
./scripts/run.sh links https://news.ycombinator.com --selector "tr.athing .titleline a" --limit 10 --json
```

## Generic list pages

Start with:

- `main a`
- `article a`
- `.list a`
- `.card a`

Then narrow once you see the page shape.

## Snapshot workflow

When a target is unstable:

```bash
./scripts/run.sh snapshot <url> --out output/page-name
```

Save the artifacts first, then inspect or summarize them.
