from __future__ import annotations
import hashlib, secrets
from dataclasses import dataclass, field
from typing import Any, Callable, TypeVar
from .url_concepts import normalize_storage_path

T = TypeVar("T")

@dataclass
class GutError(Exception):
    code: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)
    def __str__(self) -> str: return f"[{self.code}] {self.message}"

@dataclass(frozen=True)
class Semver:
    major: int; minor: int; patch: int
    @classmethod
    def parse(cls, raw: str) -> "Semver":
        parts = raw.lstrip("v").split("-")[0].split(".")
        if len(parts) != 3: raise ValueError(f"invalid semver: {raw}")
        return cls(int(parts[0]), int(parts[1]), int(parts[2]))
    def __str__(self) -> str: return f"{self.major}.{self.minor}.{self.patch}"
    def compare(self, other: "Semver") -> int:
        a, b = (self.major, self.minor, self.patch), (other.major, other.minor, other.patch)
        return (a > b) - (a < b)

@dataclass(frozen=True)
class BackoffPolicy:
    base_ms: int = 100; max_ms: int = 10_000; multiplier: float = 2.0
    def delay_for_attempt(self, attempt: int) -> int:
        if attempt < 0: raise ValueError("attempt must be >= 0")
        return min(self.max_ms, int(self.base_ms * (self.multiplier ** attempt)))

def generate_id(prefix: str = "id", bytes_len: int = 8) -> str:
    return f"{prefix}_{secrets.token_hex(bytes_len)}"

@dataclass
class ApiDefinition:
    id: str; category: str; description: str
    handler: Callable[[dict[str, Any]], Any]

def define_api(id: str, category: str, description: str, handler: Callable[[dict[str, Any]], Any]) -> ApiDefinition:
    return ApiDefinition(id=id, category=category, description=description, handler=handler)

class SemanticInputCache:
    def __init__(self) -> None: self._store: dict[str, Any] = {}
    @staticmethod
    def key_for(namespace: str, payload: str) -> str:
        return f"{namespace}:{hashlib.sha256(payload.encode('utf-8')).hexdigest()[:16]}"
    def resolve(self, namespace: str, payload: str, producer: Callable[[], T]) -> T:
        k = self.key_for(namespace, payload)
        if k not in self._store: self._store[k] = producer()
        return self._store[k]

@dataclass(frozen=True)
class CapabilityContract:
    capability_id: str; version: str; scopes: tuple[str, ...] = ()

@dataclass(frozen=True)
class InvocationContract:
    target_app: str; capability_id: str
    payload: dict[str, Any] = field(default_factory=dict)

class ModelRegistry:
    def __init__(self) -> None: self._models: dict[str, dict[str, Any]] = {}
    def register(self, model_id: str, metadata: dict[str, Any]) -> None: self._models[model_id] = dict(metadata)
    def get(self, model_id: str) -> dict[str, Any] | None: return self._models.get(model_id)
    def list_ids(self) -> list[str]: return sorted(self._models.keys())

class MemoryStorage:
    def __init__(self) -> None: self._objects: dict[str, bytes] = {}
    def put(self, key: str, data: bytes) -> str:
        norm = normalize_storage_path(key); self._objects[norm] = data; return norm
    def get(self, key: str) -> bytes | None: return self._objects.get(normalize_storage_path(key))
    def delete(self, key: str) -> bool: return self._objects.pop(normalize_storage_path(key), None) is not None
