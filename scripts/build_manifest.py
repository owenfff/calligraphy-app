#!/usr/bin/env python3
"""
Build a local character-image manifest for the calligraphy app.

Supported input for zhuojg/chinese-calligraphy-dataset:
  DATASET_ROOT/
    一/
      xxx.jpg
      ...
    和/
      xxx.jpg

Output:
  data/characters.local.json

This script only indexes files already downloaded on your machine. It does not
download or redistribute datasets.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


def relpath(path: Path, base: Path) -> str:
    return path.resolve().relative_to(base.resolve()).as_posix()


def build_zhuojg(root: Path, app_root: Path) -> dict[str, list[dict]]:
    characters: dict[str, list[dict]] = {}
    for char_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        char = char_dir.name
        if len(char) == 0:
            continue
        images = sorted(p for p in char_dir.rglob("*") if p.suffix.lower() in IMAGE_SUFFIXES)
        if not images:
            continue
        characters[char] = [
            {
                "char": char,
                "source": "zhuojg/chinese-calligraphy-dataset",
                "author": "unknown",
                "script": "unknown",
                "image": relpath(image, app_root),
            }
            for image in images
        ]
    return characters


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zhuojg-root", type=Path, help="Path to the unzipped zhuojg character-folder dataset")
    parser.add_argument("--out", type=Path, default=Path("data/characters.local.json"))
    args = parser.parse_args()

    app_root = Path(__file__).resolve().parents[1]
    combined: dict[str, list[dict]] = {}

    if args.zhuojg_root:
        for char, items in build_zhuojg(args.zhuojg_root, app_root).items():
            combined.setdefault(char, []).extend(items)

    payload = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "sources": ["zhuojg/chinese-calligraphy-dataset"] if args.zhuojg_root else [],
        "characters": combined,
    }

    out = args.out if args.out.is_absolute() else app_root / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {out}")
    print(f"Indexed {len(combined)} characters and {sum(len(v) for v in combined.values())} images")


if __name__ == "__main__":
    main()
