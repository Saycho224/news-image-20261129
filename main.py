"""news-image-20261129 entry program.

Copies the bundled artwork (entry.png) into the output directory
given by MAKEFUN_OUTPUT_DIR, then verifies the copy byte-for-byte
against the bundled original. Pure Python 3.13 standard library,
no network, no subprocess, no dynamic imports.
"""

import hashlib
import os
import shutil
import sys


ARTWORK = "entry.png"
HERE = os.path.dirname(os.path.abspath(__file__))


def digest(path):
    """Return the SHA-256 hex digest of the file at path."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def output_dir():
    """Resolve the output directory from the environment."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return target


def run():
    """Copy entry.png to the output directory and verify it."""
    source = os.path.join(HERE, ARTWORK)
    if not os.path.isfile(source):
        raise SystemExit("bundled artwork not found: " + ARTWORK)
    expected = digest(source)
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, ARTWORK)
    shutil.copyfile(source, dest)
    actual = digest(dest)
    if actual != expected:
        raise SystemExit("output digest mismatch: %s != %s" % (actual, expected))
    print("wrote %s (sha256 %s)" % (dest, actual))
    return 0


if __name__ == "__main__":
    sys.exit(run())
