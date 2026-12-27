# Ingestion

The single intake point for raw material (video, images, text, audio) and the context and analysis that comes with it. Every item that arrives here is:

1. **Archived** in its own folder, originals untouched, so nothing is lost.
2. **Turned into an article**: a well-titled Markdown article with full Context and Sources.
3. **Routed** to the right collection repo, starting with [`rmesa19/articles`](https://github.com/rmesa19/articles). The routing table is built to take more collection points later.

**Start with [`INDEX.md`](INDEX.md)**: every item, its status, its archived files and where it was routed. [`index.json`](index.json) holds the same data for scripts and agents. Agents and people adding material follow [`AGENTS.md`](AGENTS.md).

## Layout

```
intake/<YYYY>/<MM>/<intake-id>-<slug>/
    manifest.json      intake ID, timestamp, media type, source URL/author/date, content hash, status, destinations
    analysis.md        the submitted context and analysis, transcripts, keyframe notes, commentary
    raw/               the original files; small ones stay readable here
    raw/encoded/       large media packed into numbered parts under 25 MB, with media-manifest.json
    article.md         the article, ready for rmesa19/articles
INDEX.md, index.json   generated index (never edit by hand)
ROUTES.md, routing.json  collection points and handoff rules
templates/example-intake/  one complete example item
scripts/               the tools below
```

## Scripts (standard-library Python 3.9+)

| Script | What it does |
|---|---|
| `scripts/new_intake.py` | Creates the next intake folder with its manifest and an analysis skeleton, and copies in original files |
| `scripts/pack_media.py` | Losslessly packs files over 25 MB into parts under 25 MB, with SHA-256 for the original and every part, and verifies the round trip before deleting the original |
| `scripts/unpack_media.py` | Rebuilds the exact original files and checks their SHA-256 |
| `scripts/build_index.py` | Validates every intake folder and rebuilds `INDEX.md` and `index.json`; `--check` for CI, `--deep` to rebuild packed media too |
| `scripts/route_article.py` | Prepares an article for a collection repo (paths, images, links) and records the handoff |

## Why large media is packed

GitHub warns about files over 50 MB and rejects files over 100 MB. Base64 alone makes files about a third larger, so the default is compression (gzip) plus binary parts, each under 25 MB. zstd is available with Python 3.14+ or the `zstandard` package; base64 text parts are an option when a text-only channel needs them. Rebuilt files go to `raw/_restored/`, which git ignores.

## Checks

`.github/workflows/check.yml` runs `python3 scripts/build_index.py --check` on every pull request. On a private repo, GitHub Actions minutes count against the account's plan. Run the same command locally before every commit.
