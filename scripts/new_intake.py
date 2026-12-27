#!/usr/bin/env python3
"""Create a new intake folder with the next free intake ID.

Usage:
    python3 scripts/new_intake.py --title "Three-pass code review prompt" \\
        --media-type video --source-url https://example.com/v/123 \\
        --author "@creator" --published 2026-12-20 --platform YouTube \\
        --add ~/Downloads/talk.mp4 --add ~/Downloads/transcript.txt

It creates intake/<YYYY>/<MM>/<YYYYMMDD-NNN>-<slug>/ with manifest.json
(status 'ingested'), an analysis.md to fill in, and raw/ holding copies of any
--add files. The date is today's date in UTC, the same clock as ingested_at.
Pass --already-article when the incoming item is already an article: the
folder is archived here, synthesis is skipped, and the article is sent to
rmesa19/articles for processing. Otherwise follow the checklist in AGENTS.md.
Standard library only.
"""
import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_common import INTAKE_DIR, MEDIA_TYPES, ROOT, SLUG, load_routing, write_json  # noqa: E402

ANALYSIS = """# Analysis: {title}

<!-- Paste or write the submitted context and content analysis here, as received.
     Keep transcripts, keyframe notes with timestamps, and commentary.
     Say who wrote each part (the submitter, another model, or you). -->

## Submitted analysis

## Transcript or text

## Visual notes (keyframes, timestamps)

## Open questions
"""


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return re.sub(r"-{2,}", "-", s)[:60].strip("-")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--title", required=True, help="clear, descriptive title of the material")
    ap.add_argument("--slug", help="lowercase-kebab-case short name (default: from the title)")
    ap.add_argument("--media-type", required=True, choices=sorted(MEDIA_TYPES))
    ap.add_argument("--source-url", help="the original URL, exactly")
    ap.add_argument("--source-description", help="where it came from when there is no URL (e.g. 'pasted by Rudy')")
    ap.add_argument("--author", help="author or creator, with handle if known")
    ap.add_argument("--published", help="original publication date YYYY-MM-DD, if known")
    ap.add_argument("--platform", help="where it was published (YouTube, X, a blog...)")
    ap.add_argument("--destination", action="append", help="route id from routing.json (default: the default route)")
    ap.add_argument("--already-article", action="store_true",
                    help="the incoming item is already an article: archive it, skip synthesis, pass through to rmesa19/articles")
    ap.add_argument("--add", action="append", default=[], help="copy this file into raw/; may be repeated")
    args = ap.parse_args()

    if not args.source_url and not args.source_description:
        sys.exit("Give --source-url, or --source-description when there is no URL.")
    if args.published and not re.match(r"^\d{4}-\d{2}-\d{2}$", args.published):
        sys.exit("--published must be YYYY-MM-DD")
    slug = args.slug or slugify(args.title)
    if not SLUG.match(slug):
        sys.exit(f"slug '{slug}' must be lowercase kebab-case")
    routing = load_routing()
    dests = args.destination or [routing["default_route"]]
    for d in dests:
        if d not in routing["routes"]:
            sys.exit(f"'{d}' is not a route in routing.json")
    for f in args.add:
        if not Path(f).is_file():
            sys.exit(f"--add: not a file: {f}")

    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    day = now.strftime("%Y%m%d")
    taken = [int(p.name[9:12]) for p in INTAKE_DIR.glob(f"{now:%Y}/{now:%m}/{day}-[0-9][0-9][0-9]-*") if p.is_dir()]
    seq = max(taken, default=0) + 1
    intake_id = f"{day}-{seq:03d}"
    folder = INTAKE_DIR / f"{now:%Y}" / f"{now:%m}" / f"{intake_id}-{slug}"
    (folder / "raw").mkdir(parents=True)

    for f in args.add:
        shutil.copy2(f, folder / "raw" / Path(f).name)
    manifest = {
        "intake_id": intake_id,
        "slug": slug,
        "title": args.title,
        "ingested_at": now.isoformat().replace("+00:00", "Z"),
        "media_type": args.media_type,
        "source": {
            "url": args.source_url,
            "author": args.author,
            "published": args.published,
            "platform": args.platform,
            "description": args.source_description,
            "related_links": [],
        },
        "content_hash": None,
        "status": "ingested",
        "destinations": dests,
        "routed": [],
        "notes": "Already an article; pass through to rmesa19/articles for processing." if args.already_article else "",
        "pass_through": bool(args.already_article),
    }
    write_json(folder / "manifest.json", manifest)
    (folder / "analysis.md").write_text(ANALYSIS.format(title=args.title), encoding="utf-8")
    rel = folder.relative_to(ROOT).as_posix()
    print(f"Created {rel}")
    if args.already_article:
        print("Next: put the original article in raw/, fill in analysis.md, run "
              f"python3 scripts/pack_media.py {rel}, then python3 scripts/build_index.py. "
              "Do not synthesize article.md here; send the article straight to "
              "rmesa19/articles for processing (see AGENTS.md).")
    else:
        print("Next: put the original files in raw/, fill in analysis.md, run "
              f"python3 scripts/pack_media.py {rel}. If this item is already an article, "
              "do not synthesize article.md here; send it straight to rmesa19/articles "
              "for processing (see AGENTS.md). Otherwise write article.md, then "
              "python3 scripts/build_index.py")


if __name__ == "__main__":
    main()
