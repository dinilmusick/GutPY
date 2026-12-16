from __future__ import annotations
import json, math
from typing import Any

def is_json_value(value: Any) -> bool:
    if value is None or isinstance(value, (bool, int, str)):
        return True
    if isinstance(value, float):
        return math.isfinite(value)
    if isinstance(value, list):
        return all(is_json_value(v) for v in value)
    if isinstance(value, dict):
        return all(isinstance(k, str) and is_json_value(v) for k, v in value.items())
    return False

def parse_json(raw: str) -> Any:
    return json.loads(raw)

def try_parse_json(raw: str, fallback: Any = None) -> Any:
    try:
        return json.loads(raw)
    except Exception:
        return fallback

def stringify_json(value: Any, pretty: bool = False) -> str:
    return json.dumps(value, indent=2 if pretty else None)
