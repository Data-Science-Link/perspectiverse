<!-- factory-spec v1 -->
---
spec_version: 1
issue: 360
title: 'Non-JSON HTTP 200 response escapes read_json as JSONDecodeError'
status: approved
complexity: standard
complexity_reason: Changes involve wrapping exceptions in two functions and adding tests
risk: normal
work_type: code
model: deepseek-ai/DeepSeek-V4-Flash-0731
model_override_reason: 
model_reason: 'Default for all other factory worker runs → V4 Flash'
predicted_tokens_in: 1000000
predicted_tokens_cached: 800000
predicted_tokens_out: 50000
predicted_cost_usd: 0.0330
budget_cap_usd: 1.00
price_table_version: '2026-11-02'
approved_by: grok-bot
approved_at: '2026-12-29T19:11:59Z'
drafted_by: oc-spec-run
---

## Outcome
When a host responds with HTTP 200 and a body that is not valid JSON or not valid UTF-8, `read_json` and `read_json_value` raise `RuntimeError` instead of letting `json.JSONDecodeError` or `UnicodeDecodeError` escape.

## Context
Currently, `pipeline/http_json.py` documents that `read_json` / `read_json_value` raise `RuntimeError` on transport or HTTP errors. However, when a host answers with HTTP 200 and a body that is not JSON (for example an HTML error or proxy page), `json.loads(body)` raises `json.JSONDecodeError`. When the body is not valid UTF-8, `response.read().decode("utf-8")` raises `UnicodeDecodeError`. Neither is a `RuntimeError`. Every caller only catches `RuntimeError` around these helpers, so one non-JSON response escapes the caller's error handling. In the Bluesky search fetch (`_fetch_search_page` in `pipeline/data_sources/extract_bluesky.py`), an HTTP 503 is retried and the next public host is tried, but an HTML 200 body aborts the whole extract on the first call with no retry and no fallback host.

## Scope
Modify `pipeline/http_json.py` to catch `json.JSONDecodeError` and `UnicodeDecodeError` and re-raise them as `RuntimeError` instances with the original exception chained. Add regression tests to `tests/test_http_json.py`.

## Out of scope
No workflow changes, no real network calls, no changes to callers, no change to the `HTTP <code>` error message or the error `payload` attribute, no `data.json` change.

## Files
- Modify: `pipeline/http_json.py`
- Modify: `tests/test_http_json.py`

## Acceptance criteria
- A 200 response whose body is not valid JSON or not valid UTF-8 raises `RuntimeError` from `read_json` and `read_json_value`, like transport and HTTP errors.
- The Bluesky search fetch then treats it like any other failed request: it retries and falls back to the next public host, and only raises its usual `RuntimeError("Bluesky public search failed: ...")` if every host fails.
- Valid JSON responses, HTTP errors, and the `HTTP <code>` message text behave exactly as before.
- `read_json` still raises `RuntimeError("Expected a JSON object")` for valid JSON that is not an object.

## Bad inputs and edge cases
- Non-UTF-8 response body: Should raise `RuntimeError` with `UnicodeDecodeError` chained
- Invalid JSON response body: Should raise `RuntimeError` with `json.JSONDecodeError` chained
- Valid non-object JSON response: Should raise `RuntimeError("Expected a JSON object")` as before
- HTTP errors: Should continue raising `RuntimeError` with appropriate message as before
- Transport errors: Should continue raising `RuntimeError` with appropriate message as before

## Verification
```bash
python -m pytest -q tests/test_http_json.py
python -c "
import io, urllib.request, urllib.error
from datetime import datetime, timezone
from pipeline import http_json
from pipeline.data_sources import extract_bluesky as eb

class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): return False

URL = 'https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts'
body = [b'']
urllib.request.urlopen = lambda req, timeout=None: Resp(body[0])

for bad in [b'<html>502 Bad Gateway</html>', b'\xff\xfe\x00']:
    body[0] = bad
    for fn in (http_json.read_json, http_json.read_json_value):
        try:
            fn(URL, timeout=5)
        except RuntimeError as e:
            assert e.__cause__ is not None, 'original exception must be chained as __cause__'
            print(fn.__name__, repr(bad), '-> RuntimeError, cause', type(e.__cause__).__name__)
        else:
            raise AssertionError('expected RuntimeError')

body[0] = b'[]'
try:
    http_json.read_json(URL, timeout=5)
except RuntimeError as e:
    assert str(e) == 'Expected a JSON object', str(e)
body[0] = b'{}'
assert http_json.read_json(URL, timeout=5) == {}

calls = []
mode = ['html']
def fake(req, timeout=None):
    calls.append(req.full_url)
    if mode[0] == 'html':
        return Resp(b'<html>502 Bad Gateway</html>')
    if mode[0] == '503-then-ok' and len(calls) == 1:
        raise urllib.error.HTTPError(req.full_url, 503, 'unavailable', {}, io.BytesIO(b''))
    return Resp(b'{}')
urllib.request.urlopen = fake
eb.time.sleep = lambda s: None
now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
for m, want in [('503-then-ok', 2), ('html', 4)]:
    mode[0] = m; calls.clear()
    out = eb.extract_posts(sample_size=5, window_hours=24, queries=['the'], now=now, subsample=False)
    print(m, '-> ok', len(out), 'calls', len(calls))
    assert len(calls) == want, (m, len(calls), want)
print('All verification checks passed')
"
```
Expected: `tests/test_http_json.py` passes, including new regression tests for a non-JSON body and a non-UTF-8 body. The script prints `RuntimeError` for each bad body from both `read_json` and `read_json_value`, then `503-then-ok -> ok 0 calls 2`, `html -> ok 0 calls 4` (the HTML 200 is retried once and the second public host is tried, the same as an HTTP error), and `All verification checks passed`, and exits 0. Before the fix, the script fails with an uncaught `JSONDecodeError`.

## Classification
Complexity is standard because it involves modifying exception handling in two functions and adding tests. Risk is normal because the change affects core HTTP functionality that could impact data fetching if not implemented correctly.

## Cost forecast

Predicted tokens in / cached / out: 1000000 / 800000 / 50000.
Predicted build cost (factory-predict-cost.py): $0.0330.
Per-issue cap (models.yaml): $1.00.

## Manual steps for Michael
None.

## Dependencies
None.

## Worker prompt
Read issue #360 and the approved spec first. Modify `pipeline/http_json.py` to catch `json.JSONDecodeError` and `UnicodeDecodeError` in `read_json_value` and re-raise them as `RuntimeError` instances with the original exception chained. Add regression tests to `tests/test_http_json.py`. Fill the PR template; tick only what you proved.

## Design / approach
The approach is to modify the `read_json_value` function in `pipeline/http_json.py` to catch `json.JSONDecodeError` and `UnicodeDecodeError` that occur during response processing and re-raise them as `RuntimeError` instances. This ensures consistent error handling across all failure modes. Tests will be added to verify this behavior.

## Risks, rollback and revert trigger
Risk is normal - changes affect core HTTP functionality. If the changes cause unexpected failures in parsing valid JSON responses or introduce regressions in error handling, they should be rolled back. A revert trigger would be if tests fail or if downstream components report new unexpected RuntimeErrors that weren't occurring before.

## What changes in production on merge
In production, when a host responds with HTTP 200 and a body that is not valid JSON or not valid UTF-8, `read_json` and `read_json_value` will now raise `RuntimeError` instead of letting `json.JSONDecodeError` or `UnicodeDecodeError` escape. This will allow callers like the Bluesky search fetch to properly handle these responses as failed requests and retry with fallback hosts.

## Success metric (baseline, target, how measured)
Baseline: Non-JSON HTTP 200 responses cause unhandled exceptions that terminate extraction processes. Target: These responses are treated as failed requests and trigger retries. Measured by running the verification script which confirms proper exception handling and observing that extraction processes continue to work when faced with non-JSON responses.

## Test plan detail (broken case shown blocked)
We will add tests that simulate:
1. A response with non-UTF-8 content that triggers `UnicodeDecodeError`
2. A response with invalid JSON that triggers `json.JSONDecodeError`  
3. A response with valid non-object JSON that should still raise `RuntimeError("Expected a JSON object")`

These tests will mock `urllib.request.urlopen` to return the problematic responses and verify that `read_json` raises `RuntimeError` in all cases. The verification script in the issue will also confirm the fix works end-to-end.
