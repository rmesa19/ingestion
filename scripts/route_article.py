#!/usr/bin/env python3
"""Hand an intake's article to a collection repo, and record that it was routed.

Step 1, prepare (writes into a local checkout of the target repo; commits nothing):
    python3 scripts/route_article.py prepare intake/2026/12/20261227-001-slug \\
        --route articles --dest ../articles

  * puts article.md at the route's target_path (articles: subjects/<subject>/<slug>.md)
  * copies images the article embeds from raw/ into the route's image folder and
    points the embeds there (articles: images/<slug>-<name>.png, embedded as ../../images/...)
  * turns every other relative link (raw/ files, analysis.md) into a full GitHub
    URL in this repo, so the links still work from the target repo
  * lists any subject that the target's subjects.json does not define yet

  Then follow the target repo's own rules (for articles: its AGENTS.md, then
  build_index.py and build_index.py --check there, then commit or open a PR).

Step 2, record (after the commit or PR exists):
    python3 scripts/route_article.py record intake/2026/12/20261227-001-slug \\
        --route articles --target-path subjects/ai-agents/slug.md \\
        --commit-url https://github.com/rmesa19/articles/commit/abc123

  Adds the routed entry to manifest.json, sets status to 'routed', and rebuilds
  INDEX.md and index.json. Standard library only.
"""
import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_common import ROOT, load_routing, read_json, write_json  # noqa: E402
from build_index import LINK, is_relative, split_frontmatter  # noqa: E402

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}


def kebab(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def prepare(args, routing):
    intake = Path(args.intake_dir).resolve()
    rel = intake.relative_to(ROOT).as_posix()
    route = routing["routes"][args.route]
    manifest = read_json(intake / "manifest.json")
    if args.route not in manifest["destinations"]:
        sys.exit(f"'{args.route}' is not in this intake's destinations {manifest['destinations']}")
    if manifest.get("pass_through") and not (intake / route["source_file"]).exists():
        sys.exit("this intake is a pass-through article: process the original in "
                 f"{route['repo']} under its own rules, then run 'record'. "
                 "Do not run 'prepare' without a synthesized article.md")
    text = (intake / route["source_file"]).read_text(encoding="utf-8")
    fm, _ = split_frontmatter(text, f"{rel}/{route['source_file']}")
    dest = Path(args.dest).resolve()
    target = dest / route["target_path"].format(subject=fm["subject"], slug=manifest["slug"])
    if target.exists() and not args.overwrite:
        sys.exit(f"{target} already exists (use --overwrite to replace it)")
    base = f"https://github.com/{routing['ingestion_repo']}/blob/{routing['ingestion_branch']}/{rel}/"
    copies = []

    def fix(match):
        whole, link = match.group(0), match.group(1)
        if not is_relative(link):
            return whole
        src = (intake / link.split("#")[0]).resolve()
        if whole.startswith("!") and src.suffix.lower() in IMAGE_EXT and route.get("image_path"):
            img_rel = route["image_path"].format(slug=manifest["slug"], name=kebab(src.stem), ext=src.suffix.lower())
            copies.append((src, dest / img_rel))
            return whole.replace(f"({link}", f"({route.get('image_embed_prefix', '')}{img_rel}", 1)
        return whole.replace(f"({link}", f"({base}{link}", 1)

    out = LINK.sub(fix, text)
    missing = []
    subjects_file = dest / route.get("subjects_file", "")
    if route.get("subjects_file") and subjects_file.is_file():
        known = set(read_json(subjects_file))
        missing = [s for s in fm["subjects"] if s not in known]
    print(f"target: {target.relative_to(dest).as_posix()} in {route['repo']}")
    for src, dst in copies:
        print(f"image:  {src.relative_to(intake).as_posix()} -> {dst.relative_to(dest).as_posix()}")
    if missing:
        print(f"note:   subjects not yet in {route['subjects_file']}: {', '.join(missing)}. "
              f"Add them there first, following {route['rules_file']}.")
    if args.dry_run:
        print("dry run: nothing written")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding="utf-8")
    for src, dst in copies:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    print(f"wrote {target}")
    print("next: in the target repo, follow its rules ("
          + "; ".join(route["handoff"].get("before_commit", [])) + "), commit, then run 'record'.")


def record(args, routing):
    intake = Path(args.intake_dir).resolve()
    route = routing["routes"][args.route]
    if not (args.commit_url or args.pr_url):
        sys.exit("Give --commit-url or --pr-url")
    mpath = intake / "manifest.json"
    m = read_json(mpath)
    if args.route not in m["destinations"]:
        sys.exit(f"'{args.route}' is not in this intake's destinations")
    entry = {
        "route": args.route,
        "target_repo": route["repo"],
        "target_path": args.target_path,
        "target_url": f"https://github.com/{route['repo']}/blob/{route['branch']}/{args.target_path}",
        "commit_url": args.commit_url,
        "pr_url": args.pr_url,
        "routed_at": args.routed_at or dt.date.today().isoformat(),
    }
    m["routed"] = [r for r in m["routed"] if not (r["route"] == args.route and r["target_path"] == args.target_path)] + [entry]
    m["status"] = "routed"
    write_json(mpath, m)
    print(f"recorded {args.route} -> {route['repo']}/{args.target_path}")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_index.py")], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare", help="write the routed copy into a local checkout of the target repo")
    p.add_argument("intake_dir")
    p.add_argument("--route", default=None, help="route id from routing.json (default: the default route)")
    p.add_argument("--dest", required=True, help="path to a local checkout of the target repo")
    p.add_argument("--overwrite", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    r = sub.add_parser("record", help="record a finished handoff in manifest.json and rebuild the index")
    r.add_argument("intake_dir")
    r.add_argument("--route", default=None)
    r.add_argument("--target-path", required=True, help="path of the file in the target repo")
    r.add_argument("--commit-url")
    r.add_argument("--pr-url")
    r.add_argument("--routed-at", help="YYYY-MM-DD (default: today)")
    args = ap.parse_args()
    routing = load_routing()
    args.route = args.route or routing["default_route"]
    if args.route not in routing["routes"]:
        sys.exit(f"'{args.route}' is not a route in routing.json")
    (prepare if args.cmd == "prepare" else record)(args, routing)


if __name__ == "__main__":
    main()
