from __future__ import annotations
import posixpath
from urllib.parse import parse_qs, quote, urlencode, urlparse, urlunparse

def normalize_storage_path(raw_path: str) -> str:
    cleaned = raw_path.replace("\\", "/").strip()
    if not cleaned: raise ValueError("storage path cannot be empty")
    norm = posixpath.normpath("/" + cleaned).lstrip("/")
    if norm in ("", ".") or norm.startswith(".."):
        raise ValueError(f"unsafe storage path: {raw_path}")
    return norm

def encode_safe_path_segments(raw_path: str) -> str:
    norm = normalize_storage_path(raw_path)
    return "/".join(quote(seg, safe="") for seg in norm.split("/"))

def resolve_trusted_api_url(base_url: str, path: str, allowed_hosts: set[str] | None = None) -> str:
    parsed = urlparse(base_url)
    if parsed.scheme not in ("https", "http") or not parsed.netloc:
        raise ValueError(f"invalid base_url: {base_url}")
    if allowed_hosts is not None and parsed.hostname not in allowed_hosts:
        raise ValueError(f"untrusted host: {parsed.hostname}")
    return join_url(base_url, path)

def is_url(value: str) -> bool:
    try:
        p = urlparse(value)
        return p.scheme in ("http", "https") and bool(p.netloc)
    except Exception:
        return False

def join_url(base: str, *parts: str) -> str:
    res = base.rstrip("/")
    for part in parts:
        p = part.strip("/")
        if p: res = f"{res}/{p}"
    return res

def get_query_param(url: str, key: str) -> str | None:
    vals = parse_qs(urlparse(url).query).get(key)
    return vals[0] if vals else None

def set_query_param(url: str, key: str, value: str) -> str:
    p = urlparse(url)
    qs = parse_qs(p.query, keep_blank_values=True)
    qs[key] = [value]
    return urlunparse((p.scheme, p.netloc, p.path, p.params, urlencode(qs, doseq=True), p.fragment))
