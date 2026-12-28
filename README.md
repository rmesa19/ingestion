# Ingestion

The single intake point for raw material (video, images, text, audio) and the context and analysis that comes with it. Every item that arrives here is:

1. **Archived** in its own folder, originals untouched, so nothing is lost.
2. **Turned into an article** when the item is raw material: a well-titled Markdown article with full Context and Sources.
3. **Routed** to the right collection repo, starting with [`rmesa19/articles`](https://github.com/rmesa19/articles). The routing table is built to take more collection points later.

**Already an article?** If the incoming item is already a finished written article (Markdown, blog post, newsletter, paper, or pasted article), skip step 2. Archive the original here, then send it straight to [`rmesa19/articles`](https://github.com/rmesa19/articles) for processing under that repo's rules. Do not synthesize a new article in this repo. See the intake decision in [`AGENTS.md`](AGENTS.md) and the pass-through rule in [`ROUTES.md`](ROUTES.md).

**Ingestion queue.** [`ingestion-queue/`](ingestion-queue/) holds preprocessed posts so models that cannot read X can still process them. Grok, or any model that can read the source, places a complete capture of each post in the queue: all of the post text, every link, attached media (or transcripts and analyses), quoted or linked content such as a full X Article, and relationship labels such as `[article quoted in post]`, `[link within post]`, `[video attached to post]`, and `[image attached to post]`. The format is in [`ingestion-queue/README.md`](ingestion-queue/README.md). **Emptying the ingestion queue** means processing everything currently in that folder through the full intake pipeline (including the pass-through rule and downstream routing) and then removing each finished item from the queue. The folder stays in git even when it is empty.

**Start with [`INDEX.md`](INDEX.md)**: every item, its status, its archived files and where it was routed. [`index.json`](index.json) holds the same data for scripts and agents. Agents and people adding material follow [`AGENTS.md`](AGENTS.md).

## Layout

```
ingestion-queue/       preprocessed posts waiting to be processed; README.md stays when the queue is empty
    <queue-id>-<slug>/
        queue.json     source identity and inventory of every captured piece
        post.md        full model-readable capture with relationship labels
        raw/           media, transcripts, analyses, quoted articles, JSON captures
intake/<YYYY>/<MM>/<intake-id>-<slug>/
    manifest.json      intake ID, timestamp, media type, source URL/author/date, content hash, status, destinations
    analysis.md        the submitted context and analysis, transcripts, keyframe notes, commentary
    raw/               the original files; small ones stay readable here
    raw/encoded/       large media packed into numbered parts under 25 MB, with media-manifest.json
    article.md         the synthesized article, ready for rmesa19/articles (omit when the item was already an article)
INDEX.md, index.json   generated index (never edit by hand)
ROUTES.md, routing.json  collection points and handoff rules
templates/example-intake/  one complete example item
scripts/               the tools below
```

## Scripts (standard-library Python 3.9+)

| Script | What it does |
|---|---|
| `scripts/new_intake.py` | Creates the next intake folder with its manifest and an analysis skeleton, and copies in original files. Use `--already-article` when the incoming item is already an article |
| `scripts/pack_media.py` | Losslessly packs files over 25 MB into parts under 25 MB, with SHA-256 for the original and every part, and verifies the round trip before deleting the original |
| `scripts/unpack_media.py` | Rebuilds the exact original files and checks their SHA-256 |
| `scripts/build_index.py` | Validates every intake folder and rebuilds `INDEX.md` and `index.json`; `--check` for CI, `--deep` to rebuild packed media too |
| `scripts/route_article.py` | Prepares a synthesized `article.md` for a collection repo (paths, images, links) and records the handoff. Pass-through articles are processed in `rmesa19/articles`; use `record` after that handoff |

## Why large media is packed

GitHub warns about files over 50 MB and rejects files over 100 MB. Base64 alone makes files about a third larger, so the default is compression (gzip) plus binary parts, each under 25 MB. zstd is available with Python 3.14+ or the `zstandard` package; base64 text parts are an option when a text-only channel needs them. Rebuilt files go to `raw/_restored/`, which git ignores.

## Checks

`.github/workflows/check.yml` runs `python3 scripts/build_index.py --check` on every pull request. On a private repo, GitHub Actions minutes count against the account's plan. Run the same command locally before every commit.
