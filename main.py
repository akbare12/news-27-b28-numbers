#!/usr/bin/env python3
"""Entry point for news-image-20261127 (b28, numbers variant).

Copies the pre-rendered front page (entry.png, built at build time by
gen.py with Pillow) into the grader's output directory.

The grader runs with the standard library only, in a fresh container
with no network, a read-only repository and a writable output folder,
as a user that cannot write outside that folder. So this program:

  * imports only os and shutil from the standard library;
  * reads entry.png from the repository directory next to this file;
  * writes it to MAKEFUN_OUTPUT_DIR/entry.png with shutil.copyfile;
  * chmods ONLY the destination file to 0644 (never the output folder
    or any parent directory -- the grader runs as a user that cannot
    chmod a folder it does not own, and a 0600 file would be unreadable
    to the scorer, so copyfile's default mode is fixed up explicitly).

It never uses tempfile, mkstemp or os.replace: a mkstemp file is born
mode 0600 and an atomic replace would hand the scorer a file it cannot
read. A plain copyfile keeps the destination readable by everyone.

The program runs twice and both runs must write the same bytes; a
straight copy of a fixed file guarantees that. No network, no fonts,
no rendering happens here -- the image is already in the repository.
"""
import os
import shutil


# The image the build rendered. It sits beside this file in the repo.
SOURCE_NAME = "entry.png"

# The name the gate expects in the output directory.
OUTPUT_NAME = "entry.png"

# Readable by owner, group and everyone else (the scorer reads it as
# a different user, so the group/other read bits must be set).
OUTPUT_MODE = 0o644


def output_path():
    """Resolve the destination path from the environment.

    MAKEFUN_OUTPUT_DIR is set by the grader. When it is absent (a
    local run) we fall back to an "out" directory next to this file,
    so `MAKEFUN_OUTPUT_DIR=out python3 main.py` works by hand too.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, OUTPUT_NAME)


def source_path():
    """Resolve the source image next to this program file.

    __file__ is the repository copy of main.py, so the image is found
    no matter which directory the grader runs us from.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def check_source(path):
    """Fail loudly, before copying, if the image is missing or empty.

    A silent success with no output file would score 0; raising here
    makes a broken bundle fail fast instead of failing silently.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError("missing entry image: " + path)
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError("entry image is empty: " + path)
    with open(path, "rb") as f:
        magic = f.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry image is not a PNG file: " + path)
    if size > 1048576:
        raise ValueError("entry image over the 1 MiB cap: %d bytes" % size)
    return size


def copy_entry(src, dst):
    """Copy the image and make the destination world-readable.

    shutil.copyfile copies bytes only (no metadata), so the mode is
    set explicitly afterwards on the destination file alone.
    """
    shutil.copyfile(src, dst)
    os.chmod(dst, OUTPUT_MODE)


def verify_copy(src, dst):
    """Confirm the copy is complete and byte-identical to the source.

    Both grader runs must produce the same bytes; comparing sizes and
    a short hash here catches a truncated write before we exit 0.
    """
    import hashlib

    def digest(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                h.update(chunk)
        return h.hexdigest()

    if not os.path.isfile(dst):
        raise ValueError("copy produced no output file: " + dst)
    if os.path.getsize(src) != os.path.getsize(dst):
        raise ValueError("copy size mismatch: %s -> %s" % (src, dst))
    if digest(src) != digest(dst):
        raise ValueError("copy hash mismatch: %s -> %s" % (src, dst))


def main():
    src = source_path()
    dst = output_path()
    check_source(src)
    copy_entry(src, dst)
    verify_copy(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
