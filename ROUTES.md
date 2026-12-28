# Routes: where finished material goes

This repo is the intake point. After an item is archived, it is handed to one or more **collection repos**. [`routing.json`](routing.json) is the machine-readable table; this file explains it. Every intake's `manifest.json` names its routes in `destinations`, and records each handoff in `routed`.

Posts waiting in [`ingestion-queue/`](ingestion-queue/) are not routed yet. Emptying the queue processes every queued item through intake first, then applies the routing rules in this file. Pass-through to `rmesa19/articles` is required for already-article items. For a synthesized article, emptying the queue is the standing request to route it. See [`ingestion-queue/README.md`](ingestion-queue/README.md) and [`AGENTS.md`](AGENTS.md).

## Pass-through: already an article

If the incoming item is **already an article**, send it straight to `rmesa19/articles` for processing. Do not write a synthesized `article.md` in this repo first.

An item is already an article when it is a finished written piece: a Markdown article, blog post, newsletter, paper, or pasted article with a title and body. Video, images, audio, transcripts, notes and other unprocessed material still go through synthesis here, then routing.

Pass-through steps:

1. Archive the original article in this repo (see [`AGENTS.md`](AGENTS.md)).
2. In `rmesa19/articles`, process the original article with that repo's [`AGENTS.md`](https://github.com/rmesa19/articles/blob/main/AGENTS.md): subjects, frontmatter, filing, images, index.
3. Record the handoff here with `scripts/route_article.py record`. Do not run `prepare` on a pass-through item: that command expects a synthesized `article.md`.

This pass-through is required for already-article items. Emptying the ingestion queue is also a standing request to route the items it processes. Other routing still happens only when the person asks.

## Current routes

| Route id | Target repo | What belongs there | Target path | Handoff |
|---|---|---|---|---|
| `articles` (default) | `rmesa19/articles` | Every synthesized article, whatever the media type, **and** every incoming item that is already an article (pass-through, processed in that repo) | `subjects/<subject>/<slug>.md`, images in `images/<slug>-<name>.png` | Commit to `main`, following that repo's `AGENTS.md` |

### `articles` → `rmesa19/articles`

That repo files each article by its primary subject and keeps its own index. Its [`AGENTS.md`](https://github.com/rmesa19/articles/blob/main/AGENTS.md) is the authority on how an article is filed there; read it before every handoff. What this repo does to fit it:

- `article.md` already carries the frontmatter articles needs (`title`, `subject`, `subjects`, `tags`, `summary`, `idea_type`, `source`, `added`). The extra intake fields (`ingested`, `published`, `author`, `media_type`, `intake_id`, `routes`) are ignored by articles' index script and stay as a trace back to this repo.
- `subject` and every entry in `subjects` must exist in articles' `subjects.json`. If one doesn't, add it there first, following articles' rules on picking a subject. `python3 scripts/build_index.py --check --articles-repo ../articles` checks this against a local copy.
- Links: relative links to `raw/` and `analysis.md` would break in the other repo, so the handoff turns them into full GitHub URLs in this repo. Images embedded from `raw/` are copied into articles' `images/` folder and re-embedded as `../../images/<slug>-<name>.png`, because articles' check requires local images. Articles also asks for a written explanation under each image, so write one in `article.md`.

**Downstream:** `rmesa19/skills-registry` catalogs skills, agents and tools. Skills named in articles may end up there, but as of 2026-12-27 neither `rmesa19/articles` nor `rmesa19/skills-registry` has a written rule for that handoff. This repo never writes to skills-registry. When articles gains such a rule, it applies on that side.

### Already an article → process in `rmesa19/articles`

Pass-through items skip synthesis in this repo. Processing (subject, frontmatter, filing) happens in articles, using the original article archived in `raw/`. After that article is filed, record the handoff here. The synthesized-article `prepare` path below does not apply until this intake has a finished `article.md`.

## How to route an item

For a **synthesized** article (`article.md` written in this repo):

1. Check the item passes: `python3 scripts/build_index.py --check`, and its status is `article-created`.
2. Clone the target repo next to this one and read its rules file (`rules_file` in `routing.json`).
3. Prepare the routed copy:
   ```bash
   python3 scripts/route_article.py prepare intake/<YYYY>/<MM>/<id>-<slug> --route articles --dest ../articles
   ```
   It writes the article at the route's `target_path`, copies embedded images, rewrites relative links, and lists any subject the target doesn't define yet. It commits nothing.
4. In the target repo, run the commands in the route's `handoff.before_commit` (for articles: `python3 scripts/build_index.py` then `python3 scripts/build_index.py --check`), and commit (or open a pull request if the route's `handoff.method` is `pull-request`).
5. Record it here:
   ```bash
   python3 scripts/route_article.py record intake/<YYYY>/<MM>/<id>-<slug> --route articles \
       --target-path subjects/<subject>/<slug>.md --commit-url https://github.com/rmesa19/articles/commit/<sha>
   ```
   (use `--pr-url` for a pull request). This adds the entry to the item's `manifest.json`, sets its status to `routed`, and rebuilds `INDEX.md` and `index.json`. Commit those here.

Routing writes to another repo. Only do it when the person asks for that item to be routed, **except** when the incoming item is already an article (that pass-through to `rmesa19/articles` is the standing rule) and **except** when emptying the ingestion queue (that is the standing request to process and route every item currently in [`ingestion-queue/`](ingestion-queue/)).

## A routed entry

Each handoff is recorded in the item's `manifest.json` under `routed` (and copied into `index.json`):

```json
{
  "route": "articles",
  "target_repo": "rmesa19/articles",
  "target_path": "subjects/ai-agents/three-pass-code-review-prompts.md",
  "target_url": "https://github.com/rmesa19/articles/blob/main/subjects/ai-agents/three-pass-code-review-prompts.md",
  "commit_url": "https://github.com/rmesa19/articles/commit/<sha>",
  "pr_url": null,
  "routed_at": "2026-12-28"
}
```

`route`, `target_repo`, `target_path`, `routed_at`, and a `commit_url` or `pr_url` are required.

## Adding a collection point

To add, for example, a prompts library or a dataset store:

1. Add an entry under `routes` in [`routing.json`](routing.json) with a new id. Fill in at least `repo`, `branch`, `status`, `description`, `artifact` (what is handed over), `source_file` (which file in the intake folder), `media_types`, `target_path` (placeholders: `{subject}`, `{slug}`), `rules_file`, and `handoff` (`method`: `direct-commit` or `pull-request`, `before_commit` commands, `commit_message`). Add `image_path`, `image_embed_prefix` and `subjects_file` if the target uses them.
2. Add a row for it to the table at the top of this file, and a short section saying what belongs there.
3. If the new route hands over something other than `article.md`, put that file in the intake folder and teach `scripts/route_article.py` and `scripts/build_index.py` about it in the same change.
4. List the route id in the `destinations` of each item that should go there.
5. Run `python3 scripts/build_index.py` and `--check`, and commit.

Keep `default_route` pointing at the route every new item should get when nothing else is said.
