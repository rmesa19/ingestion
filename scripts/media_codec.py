"""Lossless, streaming pack and unpack of large media files into Git-safe parts.

Pipeline when packing:  original bytes -> compress (gzip | zstd | none)
                        -> encode (binary | base64) -> split into numbered parts.
Unpacking runs the same steps backwards and checks every SHA-256 on the way.

Standard library only. zstd works only where Python has it: the standard
library from Python 3.14 (compression.zstd), or the third-party `zstandard`
package. gzip and none always work, which is why gzip is the default.
"""
import base64
import hashlib
import zlib
from pathlib import Path

from ingest_common import PART_SIZE_LIMIT_BYTES

COMPRESSIONS = ("gzip", "zstd", "none")
ENCODINGS = ("binary", "base64")
READ_BLOCK = 4 * 1024 * 1024


# ---------------------------------------------------------------- codecs

def zstd_backend():
    """Return ('stdlib', module) or ('zstandard', module), or None if zstd is unavailable."""
    try:
        from compression import zstd  # Python 3.14+
        return ("stdlib", zstd)
    except ImportError:
        pass
    try:
        import zstandard  # optional third-party package
        return ("zstandard", zstandard)
    except ImportError:
        return None


def _require_zstd():
    backend = zstd_backend()
    if backend is None:
        raise RuntimeError(
            "zstd is not available in this Python. Use Python 3.14+ (compression.zstd) "
            "or install the 'zstandard' package, or pack with --compression gzip."
        )
    return backend


class _Identity:
    def compress(self, data):
        return data

    def decompress(self, data):
        return data

    def flush(self):
        return b""


def make_compressor(method, level):
    if method == "gzip":
        return zlib.compressobj(level if level is not None else 9, zlib.DEFLATED, 31)
    if method == "zstd":
        kind, mod = _require_zstd()
        lvl = level if level is not None else 19
        if kind == "stdlib":
            comp = mod.ZstdCompressor(level=lvl)

            class _C:
                def compress(self, data):
                    return comp.compress(data)

                def flush(self):
                    return comp.flush()
            return _C()
        cobj = mod.ZstdCompressor(level=lvl).compressobj()

        class _Z:
            def compress(self, data):
                return cobj.compress(data)

            def flush(self):
                return cobj.flush()
        return _Z()
    if method == "none":
        return _Identity()
    raise ValueError(f"unknown compression {method!r}")


def make_decompressor(method):
    if method == "gzip":
        d = zlib.decompressobj(31)

        class _G:
            def decompress(self, data):
                return d.decompress(data)

            def flush(self):
                out = d.flush()
                if not d.eof:
                    raise ValueError("gzip stream is truncated")
                return out
        return _G()
    if method == "zstd":
        kind, mod = _require_zstd()
        if kind == "stdlib":
            d = mod.ZstdDecompressor()

            class _S:
                def decompress(self, data):
                    return d.decompress(data)

                def flush(self):
                    if not d.eof:
                        raise ValueError("zstd stream is truncated")
                    return b""
            return _S()
        dobj = mod.ZstdDecompressor().decompressobj()

        class _Z:
            def decompress(self, data):
                return dobj.decompress(data)

            def flush(self):
                return b""
        return _Z()
    if method == "none":
        return _Identity()
    raise ValueError(f"unknown compression {method!r}")


class _B64Encoder:
    def __init__(self):
        self.carry = b""

    def feed(self, data):
        data = self.carry + data
        cut = len(data) - len(data) % 3
        self.carry = data[cut:]
        return base64.b64encode(data[:cut])

    def flush(self):
        out = base64.b64encode(self.carry)
        self.carry = b""
        return out


class _B64Decoder:
    def __init__(self):
        self.carry = b""

    def feed(self, data):
        data = self.carry + data
        cut = len(data) - len(data) % 4
        self.carry = data[cut:]
        return base64.b64decode(data[:cut], validate=True)

    def flush(self):
        if self.carry:
            raise ValueError("base64 payload length is not a multiple of 4")
        return b""


class _PassThrough:
    def feed(self, data):
        return data

    def flush(self):
        return b""


# ---------------------------------------------------------------- parts

class PartWriter:
    """Splits a byte stream into files name.part001, name.part002, ... in out_dir."""

    def __init__(self, out_dir, base_name, part_size, digits):
        if part_size >= PART_SIZE_LIMIT_BYTES:
            raise ValueError(f"part size must be below {PART_SIZE_LIMIT_BYTES} bytes")
        if part_size <= 0:
            raise ValueError("part size must be positive")
        self.out_dir = Path(out_dir)
        self.base_name = base_name
        self.part_size = part_size
        self.digits = digits
        self.parts = []
        self._f = None
        self._h = None
        self._n = 0
        self.total = 0

    def _open_next(self):
        self._close()
        index = len(self.parts) + 1
        name = f"{self.base_name}.part{index:0{self.digits}d}"
        self._f = open(self.out_dir / name, "wb")
        self._h = hashlib.sha256()
        self._n = 0
        self.parts.append({"index": index, "file": name})

    def _close(self):
        if self._f is not None:
            self._f.close()
            self.parts[-1]["size_bytes"] = self._n
            self.parts[-1]["sha256"] = self._h.hexdigest()
            self._f = None

    def write(self, data):
        view = memoryview(data)
        while view:
            if self._f is None or self._n >= self.part_size:
                self._open_next()
            room = self.part_size - self._n
            chunk = view[:room]
            self._f.write(chunk)
            self._h.update(chunk)
            self._n += len(chunk)
            self.total += len(chunk)
            view = view[room:]

    def close(self):
        if self._f is None and not self.parts:
            self._open_next()  # an empty payload still gets one (empty) part
        self._close()
        return self.parts


def pack_stream(src_path, out_dir, base_name, compression, encoding, part_size, level=None):
    """Pack src_path into parts in out_dir. Returns (original_sha256, original_size, packed_size, parts)."""
    src_path = Path(src_path)
    size = src_path.stat().st_size
    # Estimate the part count to pick the number width (at least 3 digits).
    estimate = max(1, -(-int(size * (1.34 if encoding == "base64" else 1.0) + 1024) // part_size))
    digits = max(3, len(str(estimate)))
    comp = make_compressor(compression, level)
    enc = _B64Encoder() if encoding == "base64" else _PassThrough()
    writer = PartWriter(out_dir, base_name, part_size, digits)
    h = hashlib.sha256()
    with open(src_path, "rb") as f:
        for block in iter(lambda: f.read(READ_BLOCK), b""):
            h.update(block)
            writer.write(enc.feed(comp.compress(block)))
    writer.write(enc.feed(comp.flush()))
    writer.write(enc.flush())
    parts = writer.close()
    return h.hexdigest(), size, writer.total, parts


def iter_unpacked(encoded_dir, entry, check_parts=True):
    """Yield the original bytes of a manifest entry, checking part sizes and hashes."""
    encoded_dir = Path(encoded_dir)
    dec = _B64Decoder() if entry["encoding"] == "base64" else _PassThrough()
    decomp = make_decompressor(entry["compression"])
    for i, part in enumerate(sorted(entry["parts"], key=lambda p: p["index"]), 1):
        if part["index"] != i:
            raise ValueError(f"{entry['original_filename']}: part {i} is missing from the manifest")
        path = encoded_dir / part["file"]
        if not path.exists():
            raise ValueError(f"{entry['original_filename']}: part file not found: {part['file']}")
        h = hashlib.sha256()
        n = 0
        with open(path, "rb") as f:
            for block in iter(lambda: f.read(READ_BLOCK), b""):
                h.update(block)
                n += len(block)
                yield decomp.decompress(dec.feed(block))
        if check_parts:
            if n != part["size_bytes"]:
                raise ValueError(f"{part['file']}: size {n} does not match manifest {part['size_bytes']}")
            if h.hexdigest() != part["sha256"]:
                raise ValueError(f"{part['file']}: SHA-256 does not match the manifest")
    dec.flush()
    yield decomp.flush()


def verify_parts(encoded_dir, entry):
    """Check that every part exists, is below the limit and matches its size and SHA-256 (no decompression)."""
    from ingest_common import sha256_file
    errors = []
    encoded_dir = Path(encoded_dir)
    expected = list(range(1, len(entry.get("parts", [])) + 1))
    if sorted(p.get("index") for p in entry.get("parts", [])) != expected:
        errors.append(f"{entry.get('original_filename')}: part numbers are not 1..{len(expected)}")
    total = 0
    for part in entry.get("parts", []):
        path = encoded_dir / part.get("file", "")
        if not path.is_file():
            errors.append(f"part file not found: {part.get('file')}")
            continue
        size = path.stat().st_size
        total += size
        if size >= PART_SIZE_LIMIT_BYTES:
            errors.append(f"{part['file']}: {size} bytes is not under the {PART_SIZE_LIMIT_BYTES}-byte part limit")
        if size != part.get("size_bytes"):
            errors.append(f"{part['file']}: size {size} does not match manifest {part.get('size_bytes')}")
        if sha256_file(path) != part.get("sha256"):
            errors.append(f"{part['file']}: SHA-256 does not match the manifest")
    if not errors and total != entry.get("packed_size_bytes"):
        errors.append(f"{entry.get('original_filename')}: parts add up to {total} bytes, manifest says {entry.get('packed_size_bytes')}")
    return errors


def verify_roundtrip(encoded_dir, entry):
    """Fully reconstitute in memory-sized blocks and compare size and SHA-256 with the original."""
    h = hashlib.sha256()
    n = 0
    for block in iter_unpacked(encoded_dir, entry):
        h.update(block)
        n += len(block)
    if n != entry["size_bytes"]:
        raise ValueError(f"{entry['original_filename']}: rebuilt {n} bytes, expected {entry['size_bytes']}")
    if h.hexdigest() != entry["sha256"]:
        raise ValueError(f"{entry['original_filename']}: rebuilt file SHA-256 does not match the original")
