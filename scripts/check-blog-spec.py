#!/usr/bin/env python3
"""Preflight check for a blog spec: verify old-post IDs / hugozhu.site links exist.

Usage:
    python3 scripts/check-blog-spec.py <spec.md> [--repo-root .]

Exits 0 when all references resolve, 1 otherwise (prints missing items).
"""
from __future__ import annotations

import argparse
import os
import re
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--repo-root", default=".")
    args = ap.parse_args()
    root = os.path.abspath(args.repo_root)
    text = open(args.spec, encoding="utf-8").read()
    errors: list[str] = []

    for m in re.finditer(r"https?://hugozhu\.site/post/(\d{4})/([A-Za-z0-9-]+)/?", text):
        year, slug = m.group(1), m.group(2)
        if not os.path.exists(os.path.join(root, "content", "post", year, slug + ".md")):
            errors.append(f"link not found: /post/{year}/{slug}/")

    # references like #470 (ignore hex colors/numbers > 1000)
    ids = sorted({int(x) for x in re.findall(r"#(\d{3})(?!\d)", text)})
    if ids:
        year_dir = os.path.join(root, "content", "post", "2026")
        existing = set()
        if os.path.isdir(year_dir):
            for f in os.listdir(year_dir):
                m = re.match(r"^(\d+)-", f)
                if m:
                    existing.add(int(m.group(1)))
        for i in ids:
            if i not in existing:
                errors.append(f"old-post reference not found: #{i}")

    if errors:
        print(f"FAIL ({len(errors)})")
        for e in errors:
            print(" -", e)
        return 1
    print(f"PASS: {len(ids)} old-post refs + hugozhu.site links verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
