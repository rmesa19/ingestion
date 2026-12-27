"""Shared settings and helpers for the ingestion scripts. Standard library only."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTAKE_DIR = ROOT / "intake"
TEMPLATES_DIR = ROOT / "templates"
ROUTING_FILE = ROOT / "routing.json"
INDEX_MD = ROOT / "INDEX.md"
INDEX_JSON = ROOT / "index.json"

# Sizes are decimal megabytes (1 MB = 1,000,000 bytes), so "under 25 MB" is
# under 25,000,000 bytes. GitHub warns at 50 MB and rejects files over 100 MB.
MB = 1_000_000
PACK_THRESHOLD_BYTES = 25 * MB   # files above this in raw/ must be packed
PART_SIZE_BYTES = 24 * MB        # default size of each packed part
PART_SIZE_LIMIT_BYTES = 25 * MB  # every part must be strictly below this

ENCODED_DIRNAME = "encoded"
MEDIA_MANIFEST = "media-manifest.json"
RESTORED_DIRNAME = "_restored"   # unpack output; ignored by git

INTAKE_ID = re.compile(r"^(\d{4})(\d{2})(\d{2})-(\d{3})$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
STATUSES = ["ingested", "article-created", "routed"]
MEDIA_TYPES = {"video", "image", "text", "audio", "mixed"}
HASH_BLOCK = 1024 * 1024


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(HASH_BLOCK), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_routing():
    return read_json(ROUTING_FILE)


def raw_files(intake_dir):
    """Every file under raw/ except packed parts, their manifest and restored copies."""
    raw = Path(intake_dir) / "raw"
    out = []
    if not raw.is_dir():
        return out
    for p in sorted(raw.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(raw).parts
        if rel[0] in (ENCODED_DIRNAME, RESTORED_DIRNAME) or p.name == ".gitkeep":
            continue
        out.append(p)
    return out


def load_media_manifest(intake_dir):
    path = Path(intake_dir) / "raw" / ENCODED_DIRNAME / MEDIA_MANIFEST
    if not path.exists():
        return {"version": 1, "files": []}
    return read_json(path)


def content_hash(intake_dir):
    """SHA-256 over the sorted (path, sha256) pairs of every original raw file.

    Packed files count by their original path and original SHA-256, so the hash
    is the same before and after packing.
    """
    intake_dir = Path(intake_dir)
    raw = intake_dir / "raw"
    pairs = {}
    for p in raw_files(intake_dir):
        pairs[p.relative_to(raw).as_posix()] = sha256_file(p)
    for entry in load_media_manifest(intake_dir).get("files", []):
        pairs[entry["original_path"]] = entry["sha256"]
    h = hashlib.sha256()
    for rel in sorted(pairs):
        h.update(f"{rel}\0{pairs[rel]}\n".encode("utf-8"))
    return "sha256:" + h.hexdigest(), len(pairs)
