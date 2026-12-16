from __future__ import annotations
import re
from typing import Iterable

_EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

def is_blank(value: str | None) -> bool:
    return value is None or value.strip() == ""

def is_non_blank(value: str | None) -> bool:
    return not is_blank(value)

def is_email(value: str | None) -> bool:
    return bool(value and _EMAIL_RE.match(value.strip()))

def starts_with_any(value: str, prefixes: Iterable[str]) -> bool:
    return any(value.startswith(p) for p in prefixes)

def ends_with_any(value: str, suffixes: Iterable[str]) -> bool:
    return any(value.endswith(s) for s in suffixes)

def capitalize(value: str) -> str:
    return value[:1].upper() + value[1:] if value else ""

def _words(value: str) -> list[str]:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value)
    return [w for w in re.split(r"[^a-zA-Z0-9]+", s) if w]

def camel_case(value: str) -> str:
    ws = _words(value)
    return "" if not ws else ws[0].lower() + "".join(w.capitalize() for w in ws[1:])

def kebab_case(value: str) -> str:
    return "-".join(w.lower() for w in _words(value))

def snake_case(value: str) -> str:
    return "_".join(w.lower() for w in _words(value))

def slugify(value: str) -> str:
    return kebab_case(value)

def truncate(value: str, max_len: int, suffix: str = "...") -> str:
    if max_len < 0: raise ValueError("max_len must be >= 0")
    if len(value) <= max_len: return value
    if max_len <= len(suffix): return suffix[:max_len]
    return value[: max_len - len(suffix)] + suffix

def truncate_words(value: str, max_words: int, suffix: str = "...") -> str:
    if max_words < 0: raise ValueError("max_words must be >= 0")
    parts = value.split()
    return value if len(parts) <= max_words else " ".join(parts[:max_words]) + suffix
