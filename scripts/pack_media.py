#!/usr/bin/env python3
"""Pack large media in an intake folder into Git-safe parts, losslessly.

Usage:
    python3 scripts/pack_media.py intake/2026/12/20261227-001-some-slug
    python3 scripts/pack_media.py <intake-dir> --file raw/video/talk.mp4
    python3 scripts/pack_media.py <intake-dir> --threshold 10 --part-size 20

Every file under <intake-dir>/raw/ larger than --threshold MB (default 25) is
compressed, optionally base64-encoded, and split into numbered parts under
raw/encoded/<filename>.part001, .part002, ... Each part is strictly under 25 MB.
raw/encoded/media-manifest.json records the original name, MIME type, size,
method, part order and SHA-256 of the original and of every part.

Before anything is written in place, the parts are rebuilt in a temporary
folder and checked byte for byte against the original. Only then are they
moved into raw/encoded/ and the original deleted (keep it with
--keep-original, but never commit a file over the threshold).

Sizes are decimal MB (1 MB = 1,000,000 bytes). Standard library only;
--compression zstd needs Python 3.14+ or the 'zstandard' package.
"""
import argparse
import datetime as dt
import mimetypes
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_common import (  # noqa: E402
    ENCODED_DIRNAME, MB, MEDIA_MANIFEST, PACK_THRESHOLD_BYTES, PART_SIZE_BYTES,
    PART_SIZE_LIMIT_BYTES, load_media_manifest, raw_files, write_json,
)
from media_codec import COMPRESSIONS, ENCODINGS, pack_stream, verify_roundtrip, zstd_backend  # noqa: E402

TOOL = "scripts/pack_media.py v1"


def mb(value):
    return int(float(value) * MB)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("intake_dir", help="the intake folder (contains manifest.json and raw/)")
    ap.add_argument("--file", action="append", default=[],
                    help="pack this file (path relative to the intake folder, e.g. raw/video/a.mp4) "
                         "whatever its size; may be repeated")
    ap.add_argument("--threshold", type=float, default=PACK_THRESHOLD_BYTES / MB,
                    help="pack files larger than this many MB (default 25)")
    ap.add_argument("--part-size", type=float, default=PART_SIZE_BYTES / MB,
                    help="size of each part in MB, must be under 25 (default 24)")
    ap.add_argument("--compression", choices=COMPRESSIONS, default="gzip",
                    help="gzip (default, always available), zstd (Python 3.14+ or zstandard), or none")
    ap.add_argument("--level", type=int, default=None, help="compression level (gzip 1-9, zstd 1-22)")
    ap.add_argument("--encoding", choices=ENCODINGS, default="binary",
                    help="binary parts (default, no overhead) or base64 text parts (~33%% larger)")
    ap.add_argument("--keep-original", action="store_true", help="do not delete the original after packing")
    ap.add_argument("--force", action="store_true", help="re-pack a file that is already in the media manifest")
    ap.add_argument("--dry-run", action="store_true", help="only list what would be packed")
    args = ap.parse_args()

    intake = Path(args.intake_dir).resolve()
    raw = intake / "raw"
    if not raw.is_dir():
        sys.exit(f"No raw/ folder in {intake}")
    part_size = mb(args.part_size)
    if part_size >= PART_SIZE_LIMIT_BYTES:
        sys.exit(f"--part-size must be under {PART_SIZE_LIMIT_BYTES / MB:g} MB")
    if args.compression == "zstd" and zstd_backend() is None:
        sys.exit("zstd is not available here (needs Python 3.14+ or the 'zstandard' package). Use --compression gzip.")

    if args.level is None:
        args.level = {"gzip": 9, "zstd": 19}.get(args.compression)
    if args.file:
        targets = []
        for rel in args.file:
            p = (intake / rel).resolve()
            if raw not in p.parents or not p.is_file():
                sys.exit(f"{rel}: not a file under {raw}")
            targets.append(p)
    else:
        threshold = mb(args.threshold)
        targets = [p for p in raw_files(intake) if p.stat().st_size > threshold]

    if not targets:
        print("Nothing to pack.")
        return

    encoded = raw / ENCODED_DIRNAME
    manifest = load_media_manifest(intake)
    by_path = {e["original_path"]: e for e in manifest["files"]}
    names = {e["original_filename"]: e["original_path"] for e in manifest["files"]}

    for src in targets:
        rel = src.relative_to(raw).as_posix()
        size = src.stat().st_size
        if args.dry_run:
            print(f"would pack raw/{rel} ({size:,} bytes)")
            continue
        if rel in by_path and not args.force:
            sys.exit(f"raw/{rel} is already packed. Use --force to re-pack it.")
        if names.get(src.name, rel) != rel:
            sys.exit(f"Another packed file is already named {src.name} ({names[src.name]}). Rename one of them first.")

        encoded.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=encoded, prefix=".tmp-pack-") as tmp:
            sha, orig_size, packed_size, parts = pack_stream(
                src, tmp, src.name, args.compression, args.encoding, part_size, args.level)
            mime = mimetypes.guess_type(src.name)[0] or "application/octet-stream"
            entry = {
                "original_filename": src.name,
                "original_path": rel,
                "mime_type": mime,
                "size_bytes": orig_size,
                "sha256": sha,
                "compression": args.compression,
                "compression_level": args.level,
                "encoding": args.encoding,
                "packed_size_bytes": packed_size,
                "part_size_bytes": part_size,
                "part_count": len(parts),
                "parts": parts,
                "packed_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
                "tool": TOOL,
            }
            verify_roundtrip(tmp, entry)  # raises if anything does not match byte for byte
            old = by_path.get(rel)
            if old:
                for part in old["parts"]:
                    (encoded / part["file"]).unlink(missing_ok=True)
            for part in parts:
                shutil.move(str(Path(tmp) / part["file"]), str(encoded / part["file"]))

        manifest["files"] = [e for e in manifest["files"] if e["original_path"] != rel] + [entry]
        manifest["files"].sort(key=lambda e: e["original_path"])
        manifest["version"] = 1
        write_json(encoded / MEDIA_MANIFEST, manifest)
        by_path[rel] = entry
        names[src.name] = rel
        ratio = packed_size / orig_size if orig_size else 1
        print(f"packed raw/{rel}: {orig_size:,} -> {packed_size:,} bytes ({ratio:.1%}) "
              f"in {len(parts)} part(s), {args.compression}+{args.encoding}, round trip verified")
        if args.keep_original:
            print(f"  kept raw/{rel}; do not commit it if it is over the threshold")
        else:
            src.unlink()
            print(f"  removed the original; rebuild it with: python3 scripts/unpack_media.py {args.intake_dir}")


if __name__ == "__main__":
    main()
