#!/usr/bin/env python3
"""Copy the final entry image to /output/entry.png and verify its hash.

Deterministic: the copy is a byte-for-byte copy of entry.png, so every
run produces an identical file.
"""

import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")

# sha256 of the final entry.png (1024x1024, 788752 bytes).
EXPECTED_SHA256 = "d4b765be2634c6db7cba73914e3516accaa34345489c20d4db063ffe6de16263"


def sha256_of(path: Path) -> str:
    """Return the hex sha256 digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not SRC.is_file():
        raise SystemExit(f"missing source image: {SRC}")
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    actual = sha256_of(DST)
    if actual != EXPECTED_SHA256:
        raise SystemExit(
            f"sha256 mismatch: got {actual}, expected {EXPECTED_SHA256}"
        )
    print("OK sha256 match")


if __name__ == "__main__":
    main()
