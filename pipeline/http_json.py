"""Small JSON HTTP helper with a host allow-list.

Bandit flags urlopen (B310). Hosts are limited to Bluesky's public AppView,
OpenAI, DeepInfra, TypeSafe (Jev), and the configured Ollama host.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request

_ALLOWED_HOSTS = frozenset(
    {
        "public.api.bsky.app",
        "api.bsky.app",
        "bsky.social",
        "api.openai.com",
        "api.deepinfra.com",
        "api.typesafe.ai",
    }
)


def _usage_payload(exc: urllib.error.HTTPError) -> dict | None:
    """Model and token usage from an error body, if the provider sent them."""
    try:
        raw = exc.read()
    except OSError:
        return None
    if not raw:
        return None
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError, AttributeError):
        return None
    if not isinstance(parsed, dict):
        return None
    usage = parsed.get("usage")
    trimmed: dict = {}
    if parsed.get("model"):
        trimmed["model"] = parsed.get("model")
    if isinstance(usage, dict):
        trimmed["usage"] = usage
    return trimmed or None


def _allowed(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in {"https", "http"}:
        return False
    host = parsed.hostname or ""
    if host in _ALLOWED_HOSTS:
        return True
    ollama = urllib.parse.urlparse(os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434"))
    return bool(host) and host == (ollama.hostname or "")


def read_json_value(url: str, *, timeout: float, data: bytes | None = None, headers: dict[str, str] | None = None):
    """GET or POST JSON. Raises RuntimeError on transport or HTTP errors."""
    if not _allowed(url):
        raise RuntimeError(f"Refusing to call a host outside the pipeline allow-list: {url}")
    request = urllib.request.Request(url, data=data, headers=headers or {}, method="POST" if data else "GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # nosec B310
            body = response.read().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RuntimeError(
            f"Response body from {urllib.parse.urlparse(url).hostname} is not valid UTF-8"
        ) from exc
    except urllib.error.HTTPError as exc:
        # Keep model and usage when a provider returns them on an error.
        # The message stays the same so callers can keep matching "HTTP 429".
        error = RuntimeError(f"HTTP {exc.code} from {urllib.parse.urlparse(url).hostname}")
        usage_payload = _usage_payload(exc)
        if usage_payload is not None:
            error.payload = usage_payload  # type: ignore[attr-defined]
        raise error from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f"Request failed for {urllib.parse.urlparse(url).hostname}: {exc}") from exc
    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"Response body from {urllib.parse.urlparse(url).hostname} is not valid JSON"
        ) from exc


def read_json(url: str, *, timeout: float, data: bytes | None = None, headers: dict[str, str] | None = None) -> dict:
    """GET or POST a JSON object. Raises RuntimeError on transport or HTTP errors."""
    payload = read_json_value(url, timeout=timeout, data=data, headers=headers)
    if not isinstance(payload, dict):
        raise RuntimeError("Expected a JSON object")
    return payload
