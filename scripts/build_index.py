#!/usr/bin/env python3
"""Validate every intake folder and rebuild INDEX.md and index.json.

Usage:
    python3 scripts/build_index.py                  # validate, fill empty content hashes, rewrite the index
    python3 scripts/build_index.py --check          # validate only; exit 1 on any problem or a stale index (CI)
    python3 scripts/build_index.py --check --deep   # also rebuild every packed file and compare its SHA-256
    python3 scripts/build_index.py --rehash 20261227-001   # accept changed raw files for one intake
    python3 scripts/build_index.py --check --articles-repo ../articles   # also check subjects exist there

Standard library only. Run from anywhere; paths are relative to the repo root.

What it checks (see AGENTS.md for the reasons):
  * every folder under intake/ is intake/<YYYY>/<MM>/<intake-id>-<slug>/ and the
    ID's date matches YYYY/MM
  * manifest.json has every required field with the right type, its ID and slug
    match the folder, its status is ingested | article-created | routed, every
    destination is a route in routing.json, and every routed entry is complete
  * content_hash matches the raw files (packed files count by their original hash)
  * analysis.md exists and is not empty; raw/ holds at least one file
  * no file in the folder is over the 25 MB pack threshold unless it is a
    packed part, and every part is under 25 MB
  * raw/encoded/media-manifest.json is complete and every part's size and
    SHA-256 match (--deep also rebuilds the original and checks its SHA-256)
  * article.md (required from status article-created on, unless the item is a
    pass-through that was already an article) has the frontmatter
    rmesa19/articles needs plus the intake fields, a '# Title' that matches,
    '## Context', '## Content' and '## Sources' sections in that order, a
    Context of at least 30 words, Sources that name the original URL and link
    to the archived raw/ files, and no relative link that points nowhere
  * INDEX.md and index.json are exactly what this script would write
The example under templates/ is validated with the same rules (except the
folder path) and is not listed in the index.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_common import (  # noqa: E402
    ENCODED_DIRNAME, INDEX_JSON, INDEX_MD, INTAKE_DIR, INTAKE_ID, MEDIA_MANIFEST, MEDIA_TYPES,
    PACK_THRESHOLD_BYTES, PART_SIZE_LIMIT_BYTES, RESTORED_DIRNAME, ROOT, SLUG, STATUSES,
    TEMPLATES_DIR, content_hash, load_media_manifest, load_routing, raw_files, read_json, write_json,
)
from media_codec import COMPRESSIONS, ENCODINGS, verify_parts, verify_roundtrip  # noqa: E402

YEAR_DIR = re.compile(r"^\d{4}$")
MONTH_DIR = re.compile(r"^(0[1-9]|1[0-2])$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
URL = re.compile(r"https?://[^\s)>\]]+")
IDEA_TYPES = {"build", "business", "idea", "technique", "reference"}

MANIFEST_FIELDS = {
    "intake_id": str, "slug": str, "title": str, "ingested_at": str, "media_type": str,
    "source": dict, "content_hash": (str, type(None)), "status": str,
    "destinations": list, "routed": list,
}
OPTIONAL_MANIFEST_FIELDS = {
    "notes": str, "pass_through": bool,
}
SOURCE_FIELDS = ["url", "author", "published"]
ROUTED_FIELDS = ["route", "target_repo", "target_path", "routed_at"]
ARTICLE_FIELDS = ["title", "subject", "subjects", "tags", "summary", "idea_type", "source", "added",
                  "ingested", "published", "author", "media_type", "intake_id", "routes"]
SECTIONS = ["Context", "Content", "Sources"]
MIN_CONTEXT_WORDS = 30


# ---------------------------------------------------------------- parsing

def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def split_frontmatter(text, rel):
    """Parse the YAML subset rmesa19/articles uses: scalars, [one-line, lists] and `key: >` folded text."""
    if not text.startswith("---\n"):
        raise ValueError(f"{rel}: must start with '---' frontmatter")
    end = text.find("\n---\n", 3)
    if end == -1:
        raise ValueError(f"{rel}: frontmatter is not closed with '---'")
    lines = text[4:end].splitlines()
    body = text[end + 5:]
    data, i = {}, 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            raise ValueError(f"{rel}: cannot read frontmatter line: {line!r}")
        key, val = m.group(1), m.group(2).strip()
        if " #" in val and not val.startswith(("\"", "'")):
            val = val.split(" #", 1)[0].strip()
        if val in (">", "|", ">-", "|-"):
            block = []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(b for b in block if b)
            continue
        if val.startswith("["):
            if not val.endswith("]"):
                raise ValueError(f"{rel}: list for '{key}' must be on one line, like [a, b]")
            inner = val[1:-1].strip()
            data[key] = [unquote(x) for x in inner.split(",")] if inner else []
        else:
            data[key] = unquote(val)
        i += 1
    return data, body


def sections(body):
    """Return (h1 titles, [(heading, text)]) for level-1 and level-2 headings, ignoring fenced code."""
    h1, out, cur, buf, fence = [], [], None, [], False
    for line in body.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and line.startswith("# "):
            h1.append(line[2:].strip())
            continue
        if not fence and line.startswith("## "):
            if cur is not None:
                out.append((cur, "\n".join(buf)))
            cur, buf = line[3:].strip(), []
            continue
        if cur is not None:
            buf.append(line)
    if cur is not None:
        out.append((cur, "\n".join(buf)))
    return h1, out


def is_relative(link):
    return not re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I) and not link.startswith(("#", "/"))


# ---------------------------------------------------------------- checks

def check_media(folder, rel, deep):
    errors, packed = [], []
    raw = folder / "raw"
    encoded = raw / ENCODED_DIRNAME
    mm_path = encoded / MEDIA_MANIFEST
    for p in folder.rglob("*"):
        if not p.is_file() or RESTORED_DIRNAME in p.relative_to(folder).parts:
            continue
        size = p.stat().st_size
        in_encoded = encoded in p.parents
        if in_encoded and p.name != MEDIA_MANIFEST:
            if size >= PART_SIZE_LIMIT_BYTES:
                errors.append(f"{rel}/{p.relative_to(folder).as_posix()}: packed part is {size:,} bytes; parts must be under {PART_SIZE_LIMIT_BYTES:,}")
        elif size > PACK_THRESHOLD_BYTES:
            errors.append(f"{rel}/{p.relative_to(folder).as_posix()}: {size:,} bytes is over the {PACK_THRESHOLD_BYTES:,}-byte limit. "
                          f"Pack it: python3 scripts/pack_media.py {rel}")
    if encoded.is_dir():
        if not mm_path.exists():
            errors.append(f"{rel}/raw/encoded/: has no {MEDIA_MANIFEST}")
            return errors, packed
        try:
            mm = read_json(mm_path)
        except json.JSONDecodeError as e:
            return [f"{rel}/raw/encoded/{MEDIA_MANIFEST}: not valid JSON ({e})"], packed
        listed = {MEDIA_MANIFEST}
        for entry in mm.get("files", []):
            name = entry.get("original_path", "?")
            need = ["original_filename", "original_path", "mime_type", "size_bytes", "sha256",
                    "compression", "encoding", "packed_size_bytes", "parts"]
            missing = [k for k in need if k not in entry]
            if missing:
                errors.append(f"{rel}/raw/encoded/{MEDIA_MANIFEST}: {name} is missing {', '.join(missing)}")
                continue
            if entry["compression"] not in COMPRESSIONS or entry["encoding"] not in ENCODINGS:
                errors.append(f"{rel}: {name} has an unknown compression or encoding")
                continue
            if (raw / entry["original_path"]).exists():
                errors.append(f"{rel}/raw/{name}: the original is still here next to its packed parts; delete it (unpack_media.py rebuilds it)")
            listed.update(p["file"] for p in entry["parts"])
            part_errors = verify_parts(encoded, entry)
            errors += [f"{rel}/raw/encoded/: {e}" for e in part_errors]
            if deep and not part_errors:
                try:
                    verify_roundtrip(encoded, entry)
                except Exception as e:  # noqa: BLE001
                    errors.append(f"{rel}/raw/encoded/: {e}")
            packed.append({
                "original_path": f"raw/{entry['original_path']}",
                "mime_type": entry["mime_type"],
                "size_bytes": entry["size_bytes"],
                "sha256": entry["sha256"],
                "method": f"{entry['compression']}+{entry['encoding']}",
                "parts": [f"raw/{ENCODED_DIRNAME}/{p['file']}" for p in entry["parts"]],
            })
        for p in encoded.iterdir():
            if p.is_file() and p.name not in listed:
                errors.append(f"{rel}/raw/encoded/{p.name}: not listed in {MEDIA_MANIFEST}")
    return errors, packed


def check_article(folder, rel, manifest, routing, articles_subjects):
    errors = []
    path = folder / "article.md"
    try:
        fm, body = split_frontmatter(path.read_text(encoding="utf-8"), f"{rel}/article.md")
    except ValueError as e:
        return [str(e)], None
    where = f"{rel}/article.md"
    missing = [k for k in ARTICLE_FIELDS if k not in fm or fm[k] in ("", None, [])]
    if missing:
        errors.append(f"{where}: missing frontmatter: {', '.join(missing)}")
        return errors, fm
    if not SLUG.match(fm["subject"]):
        errors.append(f"{where}: subject must be lowercase kebab-case")
    if not isinstance(fm["subjects"], list) or fm["subjects"][0] != fm["subject"] or len(fm["subjects"]) > 4:
        errors.append(f"{where}: 'subjects' must be a list that starts with the primary subject, with at most 3 more")
    for s in fm["subjects"] if isinstance(fm["subjects"], list) else []:
        if not SLUG.match(s):
            errors.append(f"{where}: subject '{s}' must be lowercase kebab-case")
        elif articles_subjects is not None and s not in articles_subjects:
            errors.append(f"{where}: subject '{s}' is not in rmesa19/articles subjects.json (add it there first, per its AGENTS.md)")
    if fm["idea_type"] not in IDEA_TYPES:
        errors.append(f"{where}: idea_type must be one of {sorted(IDEA_TYPES)}")
    for key in ("added", "ingested"):
        if not DATE.match(fm[key]):
            errors.append(f"{where}: '{key}' must be a YYYY-MM-DD date")
    if fm["published"] != "unknown" and not DATE.match(fm["published"]):
        errors.append(f"{where}: 'published' must be YYYY-MM-DD or 'unknown'")
    if fm["intake_id"] != manifest.get("intake_id"):
        errors.append(f"{where}: intake_id '{fm['intake_id']}' does not match manifest.json")
    if fm["media_type"] != manifest.get("media_type"):
        errors.append(f"{where}: media_type does not match manifest.json")
    if fm["title"] != manifest.get("title"):
        errors.append(f"{where}: title does not match manifest.json")
    routes = fm["routes"] if isinstance(fm["routes"], list) else [fm["routes"]]
    if sorted(routes) != sorted(manifest.get("destinations", [])):
        errors.append(f"{where}: routes {routes} do not match manifest destinations {manifest.get('destinations')}")
    for r in routes:
        if r not in routing["routes"]:
            errors.append(f"{where}: route '{r}' is not defined in routing.json")

    h1, secs = sections(body)
    if len(h1) != 1:
        errors.append(f"{where}: needs exactly one '# Title' heading (found {len(h1)})")
    elif h1[0] != fm["title"]:
        errors.append(f"{where}: '# {h1[0]}' does not match the frontmatter title")
    names = [s[0] for s in secs]
    found = [n for n in names if n in SECTIONS]
    if found != SECTIONS:
        errors.append(f"{where}: needs '## Context', '## Content' and '## Sources' sections, once each and in that order (found {found})")
    text = dict((n, t) for n, t in secs if n in SECTIONS)
    ctx_words = len(re.findall(r"\w+", re.sub(r"<!--.*?-->", "", text.get("Context", ""), flags=re.S)))
    if "Context" in text and ctx_words < MIN_CONTEXT_WORDS:
        errors.append(f"{where}: Context has {ctx_words} words; explain why it matters, where it applies and who it is for (at least {MIN_CONTEXT_WORDS} words)")
    if "Content" in text and not text["Content"].strip():
        errors.append(f"{where}: Content section is empty")
    if "Sources" in text:
        src = text["Sources"]
        url = (manifest.get("source") or {}).get("url")
        if url and url not in src:
            errors.append(f"{where}: Sources must include the original URL from manifest.json ({url})")
        raw_links = [l for l in LINK.findall(src) if is_relative(l) and l.split("#")[0].startswith("raw/")]
        if not raw_links:
            errors.append(f"{where}: Sources must link to the archived files in raw/ (for example [transcript](raw/transcript.txt))")
    for link in LINK.findall(body):
        if is_relative(link):
            target = (folder / link.split("#")[0]).resolve()
            if not target.exists():
                errors.append(f"{where}: relative link points nowhere: {link}")
            elif folder.resolve() not in target.parents and target != folder.resolve():
                errors.append(f"{where}: relative link leaves the intake folder: {link}")
    return errors, fm


def check_intake(folder, rel, routing, deep, rehash, is_template, articles_subjects):
    errors = []
    mpath = folder / "manifest.json"
    if not mpath.exists():
        return [f"{rel}: has no manifest.json"], None
    try:
        m = read_json(mpath)
    except json.JSONDecodeError as e:
        return [f"{rel}/manifest.json: not valid JSON ({e})"], None
    for key, typ in MANIFEST_FIELDS.items():
        if key not in m:
            errors.append(f"{rel}/manifest.json: missing '{key}'")
        elif not isinstance(m[key], typ):
            errors.append(f"{rel}/manifest.json: '{key}' has the wrong type")
    if errors:
        return errors, None
    for key, typ in OPTIONAL_MANIFEST_FIELDS.items():
        if key in m and m[key] is not None and not isinstance(m[key], typ):
            errors.append(f"{rel}/manifest.json: '{key}' has the wrong type")
    pass_through = bool(m.get("pass_through"))
    iid = INTAKE_ID.match(m["intake_id"])
    if not iid:
        errors.append(f"{rel}/manifest.json: intake_id must look like YYYYMMDD-NNN")
    if not SLUG.match(m["slug"]):
        errors.append(f"{rel}/manifest.json: slug must be lowercase kebab-case")
    if not is_template:
        if folder.name != f"{m['intake_id']}-{m['slug']}":
            errors.append(f"{rel}: folder name must be '{m['intake_id']}-{m['slug']}'")
        if iid and (folder.parent.parent.name, folder.parent.name) != (iid.group(1), iid.group(2)):
            errors.append(f"{rel}: intake_id date {m['intake_id'][:6]} does not match folder {folder.parent.parent.name}/{folder.parent.name}")
    try:
        dt.datetime.fromisoformat(m["ingested_at"].replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{rel}/manifest.json: ingested_at must be an ISO 8601 timestamp")
    if m["media_type"] not in MEDIA_TYPES:
        errors.append(f"{rel}/manifest.json: media_type must be one of {sorted(MEDIA_TYPES)}")
    for k in SOURCE_FIELDS:
        if k not in m["source"]:
            errors.append(f"{rel}/manifest.json: source.{k} is missing (use null when it is not known)")
    if not m["source"].get("url") and not m["source"].get("description"):
        errors.append(f"{rel}/manifest.json: source needs a url, or a description of where it came from when there is no URL")
    if m["status"] not in STATUSES:
        errors.append(f"{rel}/manifest.json: status must be one of {STATUSES}")
    if not m["destinations"]:
        errors.append(f"{rel}/manifest.json: destinations is empty (use [\"{routing['default_route']}\"])")
    for d in m["destinations"]:
        if d not in routing["routes"]:
            errors.append(f"{rel}/manifest.json: destination '{d}' is not a route in routing.json")
    for r in m["routed"]:
        miss = [k for k in ROUTED_FIELDS if not r.get(k)]
        if miss:
            errors.append(f"{rel}/manifest.json: a routed entry is missing {', '.join(miss)}")
            continue
        if not (r.get("pr_url") or r.get("commit_url")):
            errors.append(f"{rel}/manifest.json: routed entry for '{r['route']}' needs a pr_url or a commit_url")
        if r["route"] not in m["destinations"]:
            errors.append(f"{rel}/manifest.json: routed to '{r['route']}', which is not in destinations")
        elif routing["routes"][r["route"]]["repo"] != r["target_repo"]:
            errors.append(f"{rel}/manifest.json: routed entry target_repo does not match routing.json for '{r['route']}'")
    if m["status"] == "routed" and not m["routed"]:
        errors.append(f"{rel}/manifest.json: status is routed but 'routed' is empty")
    if m["status"] != "routed" and m["routed"]:
        errors.append(f"{rel}/manifest.json: has routed entries, so status must be 'routed'")

    analysis = folder / "analysis.md"
    if not analysis.exists():
        errors.append(f"{rel}: analysis.md is missing")
    else:
        body = re.sub(r"<!--.*?-->", "", analysis.read_text(encoding="utf-8"), flags=re.S)
        if not [l for l in body.splitlines() if l.strip() and not l.lstrip().startswith("#")]:
            errors.append(f"{rel}: analysis.md has no content yet (only headings or comments)")
    if not (folder / "raw").is_dir():
        errors.append(f"{rel}: has no raw/ folder")
    media_errors, packed = check_media(folder, rel, deep)
    errors += media_errors

    computed, count = content_hash(folder)
    if count == 0:
        errors.append(f"{rel}: raw/ has no archived files")
    if m["content_hash"] != computed:
        if m["content_hash"] in (None, "") or m["intake_id"] in rehash:
            m["_new_hash"] = computed
        else:
            errors.append(f"{rel}/manifest.json: content_hash does not match the files in raw/. If the change is intended, "
                          f"run: python3 scripts/build_index.py --rehash {m['intake_id']}")
    allowed = {"manifest.json", "analysis.md", "article.md", "raw", "README.md"}
    for p in folder.iterdir():
        if p.name not in allowed:
            errors.append(f"{rel}/{p.name}: unexpected item; intake folders hold only manifest.json, analysis.md, article.md and raw/")

    article = None
    art_path = folder / "article.md"
    if pass_through and m["status"] == "article-created":
        errors.append(f"{rel}/manifest.json: pass-through items skip synthesis here; leave status as ingested until routed")
    if pass_through and art_path.exists():
        errors.append(f"{rel}: pass-through items must not include a synthesized article.md; process the original in rmesa19/articles")
    needs_article = (not pass_through) and (m["status"] in ("article-created", "routed") or art_path.exists())
    if needs_article:
        if not art_path.exists():
            errors.append(f"{rel}: status is {m['status']} but article.md is missing")
        else:
            art_errors, article = check_article(folder, rel, m, routing, articles_subjects)
            errors += art_errors
            if m["status"] == "ingested" and not art_errors:
                errors.append(f"{rel}/manifest.json: article.md is ready, so set status to 'article-created'")
    entry = {
        "intake_id": m["intake_id"],
        "title": m["title"],
        "slug": m["slug"],
        "path": rel,
        "media_type": m["media_type"],
        "status": m["status"],
        "ingested_at": m["ingested_at"],
        "source": {k: m["source"].get(k) for k in ("url", "author", "published", "platform")},
        "content_hash": m.get("_new_hash", m["content_hash"]),
        "analysis": f"{rel}/analysis.md",
        "article": f"{rel}/article.md" if art_path.exists() else None,
        "subject": article.get("subject") if article else None,
        "tags": article.get("tags") if article else [],
        "raw_files": [f"{rel}/raw/{p.relative_to(folder / 'raw').as_posix()}" for p in raw_files(folder)],
        "packed_media": [dict(pm, original_path=f"{rel}/{pm['original_path']}", parts=[f"{rel}/{x}" for x in pm["parts"]]) for pm in packed],
        "destinations": m["destinations"],
        "routed": m["routed"],
        "pass_through": pass_through,
    }
    return errors, (m, entry)


def find_intakes():
    errors, found = [], []
    if not INTAKE_DIR.is_dir():
        return errors, found
    for p in sorted(INTAKE_DIR.iterdir()):
        if p.name in (".gitkeep", "README.md"):
            continue
        if not (p.is_dir() and YEAR_DIR.match(p.name)):
            errors.append(f"intake/{p.name}: only YYYY folders belong directly under intake/")
            continue
        for mdir in sorted(p.iterdir()):
            if not (mdir.is_dir() and MONTH_DIR.match(mdir.name)):
                errors.append(f"intake/{p.name}/{mdir.name}: only MM folders belong under intake/YYYY/")
                continue
            for item in sorted(mdir.iterdir()):
                if not item.is_dir():
                    errors.append(f"{item.relative_to(ROOT).as_posix()}: only intake folders belong under intake/YYYY/MM/")
                    continue
                found.append(item)
    return errors, found


# ---------------------------------------------------------------- output

def render(entries, routing):
    entries = sorted(entries, key=lambda e: e["intake_id"])
    counts = {s: sum(1 for e in entries if e["status"] == s) for s in STATUSES}
    updated = max((e["ingested_at"][:10] for e in entries), default="")
    index = {
        "description": "Every ingested item in rmesa19/ingestion. Generated by scripts/build_index.py; do not edit by hand.",
        "updated": updated,
        "counts": counts,
        "routes": {k: v["repo"] for k, v in routing["routes"].items()},
        "items": entries,
    }
    md = [
        "# Ingestion index",
        "",
        "<!-- Generated by scripts/build_index.py from each intake's manifest.json. Do not edit by hand. -->",
        "",
        "Every item that has come into this repo, where its archived material is, and where it was routed. "
        "A machine-readable copy is in [`index.json`](index.json). To add an item, follow [`AGENTS.md`](AGENTS.md).",
        "",
        f"**Items:** {len(entries)} · **Ingested:** {counts['ingested']} · **Article created:** {counts['article-created']} · "
        f"**Routed:** {counts['routed']} · **Last ingested:** {updated or 'n/a'}",
        "",
        "## Items",
        "",
    ]
    if not entries:
        md += ["Nothing has been ingested yet. See [`templates/example-intake/`](templates/example-intake/) for what a complete item looks like.", ""]
    else:
        md += ["| ID | Title | Media | Status | Article | Archived media | Routed to |", "|---|---|---|---|---|---|---|"]
        for e in entries:
            art = f"[article]({e['article']})" if e["article"] else "-"
            media = []
            for f in e["raw_files"]:
                media.append(f"[{Path(f).name}]({f})")
            for pm in e["packed_media"]:
                media.append(f"{Path(pm['original_path']).name} (packed, {len(pm['parts'])} part(s), [manifest]({e['path']}/raw/encoded/{MEDIA_MANIFEST}))")
            routed = []
            for r in e["routed"]:
                link = r.get("pr_url") or r.get("target_url") or r.get("commit_url")
                routed.append(f"[{r['target_repo']}]({link}) {r['routed_at']}")
            pending = [d for d in e["destinations"] if d not in {r["route"] for r in e["routed"]}]
            routed += [f"{routing['routes'][d]['repo']} (pending)" for d in pending if d in routing["routes"]]
            title = e["title"].replace("|", "\\|")
            md.append(f"| `{e['intake_id']}` | [{title}]({e['path']}/) | {e['media_type']} | {e['status']} | {art} | "
                      f"{'<br>'.join(media) or '-'} | {'<br>'.join(routed) or '-'} |")
        md.append("")
    md += ["## Routes", "", "Defined in [`routing.json`](routing.json); rules in [`ROUTES.md`](ROUTES.md).", ""]
    for k, v in routing["routes"].items():
        md.append(f"- **{k}** → `{v['repo']}` ({v.get('status', 'active')}): {v['description']}")
    md.append("")
    return "\n".join(md), json.dumps(index, indent=2, ensure_ascii=False) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="validate only and fail if the index is stale")
    ap.add_argument("--deep", action="store_true", help="also rebuild every packed file and compare its SHA-256")
    ap.add_argument("--rehash", action="append", default=[], metavar="INTAKE_ID",
                    help="accept the current raw/ files as correct for this intake and update its content_hash")
    ap.add_argument("--articles-repo", help="path to a local rmesa19/articles checkout, to check subjects exist there")
    args = ap.parse_args()

    routing = load_routing()
    if routing.get("default_route") not in routing.get("routes", {}):
        sys.exit("routing.json: default_route is not one of the routes")
    pt = routing.get("pass_through") or {}
    if pt.get("action") != "pass-through" or pt.get("send_to") != "rmesa19/articles" or pt.get("route") != "articles":
        sys.exit("routing.json: pass_through must send already-article items straight to rmesa19/articles")
    articles_subjects = None
    if args.articles_repo:
        articles_subjects = set(read_json(Path(args.articles_repo) / "subjects.json"))

    errors, folders = find_intakes()
    results = []
    seen_ids = {}
    for folder in folders:
        rel = folder.relative_to(ROOT).as_posix()
        errs, res = check_intake(folder, rel, routing, args.deep, set(args.rehash), False, articles_subjects)
        errors += errs
        if res:
            m, entry = res
            if m["intake_id"] in seen_ids:
                errors.append(f"{rel}: intake_id {m['intake_id']} is also used by {seen_ids[m['intake_id']]}")
            seen_ids[m["intake_id"]] = rel
            results.append((folder, m, entry))

    templates = sorted(p for p in TEMPLATES_DIR.iterdir() if p.is_dir()) if TEMPLATES_DIR.is_dir() else []
    template_updates = []
    for folder in templates:
        rel = folder.relative_to(ROOT).as_posix()
        errs, res = check_intake(folder, rel, routing, args.deep, set(args.rehash), True, articles_subjects)
        errors += errs
        if res and "_new_hash" in res[0]:
            m = res[0]
            if args.check:
                errors.append(f"{rel}/manifest.json: content_hash is empty or changed; run python3 scripts/build_index.py")
            else:
                template_updates.append((folder, m))

    if args.check:
        unset = [r[2]["path"] for r in results if "_new_hash" in r[1]]
        errors += [f"{p}/manifest.json: content_hash is empty or changed; run python3 scripts/build_index.py" for p in unset]
    if errors:
        print("Problems found:\n  - " + "\n  - ".join(errors))
        sys.exit(1)

    md, js = render([r[2] for r in results], routing)
    if args.check:
        stale = [p.name for p, new in ((INDEX_MD, md), (INDEX_JSON, js)) if not p.exists() or p.read_text(encoding="utf-8") != new]
        if stale:
            print(f"Index is out of date: {', '.join(stale)}. Run: python3 scripts/build_index.py")
            sys.exit(1)
        print(f"OK: {len(results)} intake item(s) and {len(templates)} template(s) valid, index is current.")
        return
    for folder, m, _ in results + [(f, m, None) for f, m in template_updates]:
        if "_new_hash" in m:
            m["content_hash"] = m.pop("_new_hash")
            write_json(folder / "manifest.json", m)
            print(f"set content_hash for {m['intake_id']}")
    INDEX_MD.write_text(md, encoding="utf-8")
    INDEX_JSON.write_text(js, encoding="utf-8")
    print(f"Wrote INDEX.md and index.json for {len(results)} intake item(s).")


if __name__ == "__main__":
    main()
