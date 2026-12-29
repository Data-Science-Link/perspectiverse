import io
import json
import urllib.request

import pytest

from pipeline import http_json
from pipeline.http_json import _allowed

URL = "https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts"


class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


@pytest.mark.parametrize("fn", [http_json.read_json, http_json.read_json_value])
def test_non_json_body_raises_runtime_error(fn, monkeypatch):
    monkeypatch.setattr(
        urllib.request, "urlopen", lambda req, timeout=None: Resp(b"<html>502 Bad Gateway</html>")
    )
    with pytest.raises(RuntimeError) as excinfo:
        fn(URL, timeout=5)
    assert isinstance(excinfo.value.__cause__, json.JSONDecodeError)


@pytest.mark.parametrize("fn", [http_json.read_json, http_json.read_json_value])
def test_non_utf8_body_raises_runtime_error(fn, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda req, timeout=None: Resp(b"\xff\xfe\x00"))
    with pytest.raises(RuntimeError) as excinfo:
        fn(URL, timeout=5)
    assert isinstance(excinfo.value.__cause__, UnicodeDecodeError)


def test_valid_non_object_json_raises_expected_message(monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda req, timeout=None: Resp(b"[]"))
    with pytest.raises(RuntimeError, match="Expected a JSON object"):
        http_json.read_json(URL, timeout=5)


def test_valid_json_object_returns_payload(monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda req, timeout=None: Resp(b"{}"))
    assert http_json.read_json(URL, timeout=5) == {}


def test_allow_list_accepts_deepinfra_and_openai():
    assert _allowed("https://api.deepinfra.com/v1/openai/chat/completions")
    assert _allowed("https://api.openai.com/v1/chat/completions")
    assert _allowed("https://api.bsky.app/xrpc/app.bsky.feed.searchPosts")
    assert _allowed("https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts")
    assert _allowed("https://api.typesafe.ai/v1/systemone")


def test_allow_list_refuses_unknown_hosts():
    assert not _allowed("https://evil.example/v1/chat/completions")
    assert not _allowed("https://example.com/v1")
    assert not _allowed("ftp://api.openai.com/v1")
