"""Compare installed contents of FULL8 with a base ZIP plus the update ZIP."""

import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile


def hashes(src):
    result = {}
    with ZipFile(src) as z:
        for item in z.infolist():
            k = item.filename
            if item.is_dir() or not (k.startswith("assets/") or k == "classes5.dex"):
                continue
            if k in result:
                raise ValueError(f"{src.name} has duplicate member {k}")
            with z.open(item) as f:
                result[k] = hashlib.file_digest(f, "sha256").digest()
    if not result:
        raise ValueError(f"No installable files in {src.name}")
    return result


def check(full, delta, bases):
    target, patch = hashes(full), hashes(delta)
    for base in bases:
        actual = hashes(base) | patch
        diff = sorted(
            k for k in actual.keys() | target.keys() if actual.get(k) != target.get(k)
        )
        if diff:
            raise ValueError(
                f"{base.name} has {len(diff)} differences, including {diff[:4]}"
            )
        print(f"{base.name} + {len(patch)} files matches {len(target)} installed files")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("full", type=Path)
    args.add_argument("delta", type=Path)
    args.add_argument("bases", nargs="+", type=Path)
    check(**vars(args.parse_args()))
