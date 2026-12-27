#!/usr/bin/env python3
"""Rebuild packed media into the exact original files and check their SHA-256.

Usage:
    python3 scripts/unpack_media.py <intake-dir>                   # all packed files
    python3 scripts/unpack_media.py <intake-dir> --file talk.mp4   # one file (name or raw/ path)
    python3 scripts/unpack_media.py <intake-dir> --verify-only     # check, write nothing
    python3 scripts/unpack_media.py <intake-dir> --out /tmp/media  # choose where files go

By default files are written to <intake-dir>/raw/_restored/<original path>,
which git ignores, so a rebuilt large file can't be committed by accident.
--in-place writes them back to raw/<original path> instead (still don't
commit them). A file is written under a temporary name and renamed only after
its size and SHA-256 match the media manifest, so a failed rebuild never
leaves a wrong file behind. Standard library only (zstd parts need Python
3.14+ or the 'zstandard' package).
"""
import argparse
import hashlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_common import ENCODED_DIRNAME, RESTORED_DIRNAME, load_media_manifest  # noqa: E402
from media_codec import iter_unpacked, verify_roundtrip  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("intake_dir")
    ap.add_argument("--file", action="append", default=[], help="original file name or raw/ path; may be repeated")
    ap.add_argument("--out", help="folder to write rebuilt files into (default raw/_restored/)")
    ap.add_argument("--in-place", action="store_true", help="write back to raw/<original path>")
    ap.add_argument("--verify-only", action="store_true", help="rebuild in memory and check hashes; write nothing")
    ap.add_argument("--overwrite", action="store_true", help="replace an existing file at the output path")
    args = ap.parse_args()

    intake = Path(args.intake_dir).resolve()
    raw = intake / "raw"
    encoded = raw / ENCODED_DIRNAME
    entries = load_media_manifest(intake)["files"]
    if not entries:
        print("No packed media in this intake folder.")
        return
    if args.file:
        wanted = {f.removeprefix("raw/") for f in args.file}
        entries = [e for e in entries if e["original_filename"] in wanted or e["original_path"] in wanted]
        missing = wanted - {e["original_filename"] for e in entries} - {e["original_path"] for e in entries}
        if missing:
            sys.exit(f"Not in the media manifest: {', '.join(sorted(missing))}")

    if args.in_place:
        out_root = raw
    elif args.out:
        out_root = Path(args.out).resolve()
    else:
        out_root = raw / RESTORED_DIRNAME

    failed = 0
    for entry in entries:
        name = entry["original_path"]
        try:
            if args.verify_only:
                verify_roundtrip(encoded, entry)
                print(f"OK  {name}: {entry['size_bytes']:,} bytes, SHA-256 matches")
                continue
            dest = out_root / name
            if dest.exists() and not args.overwrite:
                print(f"skip {name}: {dest} already exists (use --overwrite)")
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_name(dest.name + ".unpacking")
            h = hashlib.sha256()
            n = 0
            with open(tmp, "wb") as f:
                for block in iter_unpacked(encoded, entry):
                    f.write(block)
                    h.update(block)
                    n += len(block)
            if n != entry["size_bytes"] or h.hexdigest() != entry["sha256"]:
                tmp.unlink()
                raise ValueError("rebuilt file does not match the original size and SHA-256")
            os.replace(tmp, dest)
            print(f"OK  {name} -> {dest} ({n:,} bytes, SHA-256 matches)")
        except Exception as e:  # report every file, then fail
            failed += 1
            print(f"FAIL {name}: {e}")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
