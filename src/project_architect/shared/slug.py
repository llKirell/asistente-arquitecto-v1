from __future__ import annotations

import re


def to_slug(value: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", (value or "").strip()).strip("_").lower()
    return cleaned or "nuevo_proyecto"


def to_package_name(value: str) -> str:
    slug = to_slug(value)
    if slug[0].isdigit():
        slug = f"app_{slug}"
    return slug
