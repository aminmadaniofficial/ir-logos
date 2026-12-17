#!/usr/bin/env python3
"""Validate data/logos.json and all SVG assets in the repository."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGOS_JSON = ROOT / "data" / "logos.json"
LOGOS_DIR = ROOT / "logos"

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_VARIANTS = {"default", "icon", "wordmark", "dark", "light"}
ALLOWED_REGIONS = {"iran", "global"}


def validate_svg(svg_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        tree = ET.parse(svg_path)
    except ET.ParseError as exc:
        return [f"{svg_path.relative_to(ROOT)}: invalid XML ({exc})"]

    root = tree.getroot()
    tag = root.tag.split("}")[-1]
    if tag != "svg":
        errors.append(f"{svg_path.relative_to(ROOT)}: root element must be <svg>, got <{tag}>")
    if "viewBox" not in root.attrib:
        errors.append(f"{svg_path.relative_to(ROOT)}: missing viewBox attribute")

    for elem in root.iter():
        if elem.tag.split("}")[-1] == "image":
            errors.append(f"{svg_path.relative_to(ROOT)}: embedded <image> elements are not allowed")
            break
    return errors


def main() -> int:
    if not LOGOS_JSON.exists():
        print("ERROR: data/logos.json not found", file=sys.stderr)
        return 1

    try:
        entries = json.loads(LOGOS_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: data/logos.json is invalid JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(entries, list):
        print("ERROR: data/logos.json must be a JSON array", file=sys.stderr)
        return 1

    errors: list[str] = []
    seen_slugs: set[str] = set()
    registered_paths: set[Path] = set()

    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"Entry #{idx}: must be an object")
            continue

        slug = entry.get("slug", "")
        if not isinstance(slug, str) or not SLUG_RE.match(slug):
            errors.append(f"Entry #{idx}: invalid slug {slug!r}")
        elif slug in seen_slugs:
            errors.append(f"Duplicate slug: {slug!r}")
        seen_slugs.add(slug)

        for field in ("name", "region", "category"):
            if not entry.get(field):
                errors.append(f"{slug or f'Entry #{idx}'}: missing required field '{field}'")

        region = entry.get("region")
        if region and region not in ALLOWED_REGIONS:
            errors.append(f"{slug}: region must be one of {sorted(ALLOWED_REGIONS)}, got {region!r}")

        variants = entry.get("variants")
        if not isinstance(variants, dict) or not variants:
            errors.append(f"{slug}: 'variants' must be a non-empty object")
            continue

        for variant_name, rel_path in variants.items():
            if variant_name not in ALLOWED_VARIANTS:
                errors.append(f"{slug}: unknown variant {variant_name!r}")
                continue
            if not isinstance(rel_path, str) or not rel_path.endswith(".svg"):
                errors.append(f"{slug}.{variant_name}: path must end with .svg ({rel_path!r})")
                continue

            full_path = (ROOT / rel_path).resolve()
            if not full_path.exists():
                errors.append(f"{slug}.{variant_name}: file not found: {rel_path}")
                continue

            registered_paths.add(full_path)
            errors.extend(validate_svg(full_path))

    for svg_file in LOGOS_DIR.rglob("*.svg"):
        if svg_file.resolve() not in registered_paths:
            errors.append(f"Unregistered SVG file (add to data/logos.json): {svg_file.relative_to(ROOT)}")

    if errors:
        print("Validation failed:\n  - " + "\n  - ".join(errors), file=sys.stderr)
        return 1

    print(f"Validation passed ({len(entries)} logos, {len(registered_paths)} SVG files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
