from __future__ import annotations
import math
from typing import Any, Iterable, TypeVar

T = TypeVar("T")

def compact(items: Iterable[T | None]) -> list[T]:
    return [x for x in items if x is not None and x != "" and x is not False]

def unique(items: Iterable[T]) -> list[T]:
    seen: list[T] = []
    for x in items:
        if x not in seen:
            seen.append(x)
    return seen

def chunk(items: list[T], size: int) -> list[list[T]]:
    if size <= 0: raise ValueError("chunk size must be > 0")
    return [items[i : i + size] for i in range(0, len(items), size)]

def flatten(items: Iterable[Any]) -> list[Any]:
    out: list[Any] = []
    for item in items:
        if isinstance(item, (list, tuple)): out.extend(item)
        else: out.append(item)
    return out

def last(items: list[T]) -> T | None:
    return items[-1] if items else None

def has_own(obj: dict[str, Any], key: str) -> bool:
    return isinstance(obj, dict) and key in obj

def pick(obj: dict[str, Any], keys: Iterable[str]) -> dict[str, Any]:
    ks = set(keys)
    return {k: v for k, v in obj.items() if k in ks}

def omit(obj: dict[str, Any], keys: Iterable[str]) -> dict[str, Any]:
    ks = set(keys)
    return {k: v for k, v in obj.items() if k not in ks}

def is_plain_object(value: Any) -> bool:
    return isinstance(value, dict)

def is_finite_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def clamp(value: float, min_val: float, max_val: float) -> float:
    if min_val > max_val: raise ValueError("min_val must be <= max_val")
    return max(min_val, min(max_val, value))

def in_range(value: float, min_val: float, max_val: float) -> bool:
    return min_val <= value <= max_val

def round_to(value: float, decimals: int = 0) -> float:
    return round(value, decimals)

def total_sum(values: Iterable[float]) -> float:
    return float(sum(values))
