"""Cutest Dog Picture Showdown entry.

Copies the entry picture (dog.jpg, a 1024x1024 JPEG of a fluffy white
Samoyed puppy in the snow wearing a red knitted scarf) to
entry.png in the output directory, byte for byte.

The output directory is $MAKEFUN_OUTPUT_DIR when the harness sets it
(the documented contract), otherwise /output when that directory exists
(the path the bounty rules name), otherwise the current directory.
The copy is deterministic: the same input file always produces the
same output bytes, and the program never touches the network.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.jpg")


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "."


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("missing entry picture: dog.jpg", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    if sha256(SOURCE) != sha256(target):
        print("copy mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
