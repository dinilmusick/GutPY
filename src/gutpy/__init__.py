"""ULTRST-Armada global utilities for Python."""

from __future__ import annotations

import secrets
import time
from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class IdGenerator:
    """Deterministic and random identifier helpers for ULTRST-Armada Python apps."""

    @staticmethod
    def generate(prefix: str = "id") -> str:
        ts = int(time.time() * 1000)
        rand = secrets.token_hex(6)
        return f"{prefix}_{ts}_{rand}"


@dataclass(frozen=True)
class Result(Generic[T]):
    """Lightweight typed result container."""

    ok: bool
    value: Optional[T] = None
    error: Optional[str] = None

    @classmethod
    def success(cls, value: T) -> "Result[T]":
        return cls(ok=True, value=value)

    @classmethod
    def failure(cls, error: str) -> "Result[T]":
        return cls(ok=False, error=error)


__all__ = ["IdGenerator", "Result"]
