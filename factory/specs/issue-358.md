<!-- factory-spec v1 -->
---
spec_version: 1
issue: 358
title: 'Bluesky extract crashes on a post with an unparsable timestamp or like count'
status: approved
complexity: standard
complexity_reason: Requires changes to error handling in two functions with associated test updates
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
approved_at: '2026-12-29T18:40:40Z'
drafted_by: oc-spec-run
---

## Outcome
Posts with unparsable timestamps are skipped, and posts with non-numeric like counts are KEPT with likes=0. Crashing the whole extract is never acceptable.

## Context
Currently, `pipeline/data_sources/extract_bluesky.py` handles missing fields gracefully by skipping posts, but crashes when encountering posts with unparsable timestamps or non-numeric like counts. This causes the entire extraction process to fail due to a single malformed post. The issue was reported with reproducible examples showing ValueError exceptions for invalid ISO format strings and invalid integer literals.

## Scope
Modify `extract_bluesky.py` to handle parsing errors gracefully by:
1. Adding exception handling for timestamp parsing in `_parse_time` calls
2. Adding exception handling for like count conversion in `normalize_post`
3. Updating tests to verify the new behavior

## Out of scope
No workflow changes, no network calls, no changes to the post dict shape or `data.json`. The fix only affects error handling within the extraction logic.

## Files
- Modify: `pipeline/data_sources/extract_bluesky.py`
- Modify: `tests/test_extract.py`

## Acceptance criteria
- Posts with unparsable timestamps are skipped without crashing the extractor
- Posts with non-numeric like counts are kept with likes=0
- Well-formed posts continue to behave exactly as before
- All existing tests continue to pass
- New tests verify the error handling behavior

## Bad inputs and edge cases
- Post with invalid ISO format timestamp (e.g., "yesterday"): Should be skipped, other posts processed normally
- Post with non-numeric like count (e.g., "invalid"): Should be kept with likes=0
- Post with missing required fields: Should continue to be skipped as before
- Valid posts mixed with malformed posts: Should process valid posts normally

## Verification
```bash
python -c "
from datetime import datetime, timezone
from pipeline.data_sources.extract_bluesky import extract_posts

now = datetime(2026, 12, 29, 12, tzinfo=timezone.utc)
def raw(i, created='2026-12-29T10:00:00Z', likes=2):
    return {'uri': f'at://test/post/{i}',
            'record': {'text': f'Test post {i}', 'createdAt': created},
            'author': {'handle': 'testuser'}, 'likeCount': likes}

# Test unparsable timestamp
page = {'posts': [raw(1), raw(3, created='invalid-date'), raw(2)]}
result = extract_posts(sample_size=10, window_hours=24, queries=['test'], fetch=lambda *a, **k: page, now=now, subsample=False)
assert len(result) == 2
uris = {p['uri'] for p in result}
assert 'at://test/post/1' in uris
assert 'at://test/post/2' in uris

# Test non-numeric like count
page = {'posts': [raw(1), raw(3, likes='invalid'), raw(2)]}
result = extract_posts(sample_size=10, window_hours=24, queries=['test'], fetch=lambda *a, **k: page, now=now, subsample=False)
assert len(result) == 3
likes_map = {p['uri']: p['likes'] for p in result}
assert likes_map['at://test/post/3'] == 0

print('All verification tests passed')
"
python -m pytest -q tests/test_extract.py
```
Expected: Script executes successfully with "All verification tests passed" output

## Classification
Complexity: standard - Requires modifying error handling in two functions and adding tests. Risk: normal - Changes affect data extraction behavior but are localized and well-tested.

## Cost forecast

Predicted tokens in / cached / out: 1000000 / 800000 / 50000.
Predicted build cost (factory-predict-cost.py): $0.0330.
Per-issue cap (models.yaml): $1.00.

## Manual steps for Michael
Workflow: Standard PR process with automated testing. No manual steps required.

## Dependencies
None

## Worker prompt
Read issue #358 and the approved spec first. Implement robust error handling for timestamp parsing and like count conversion in the Bluesky extractor. Add tests to verify the behavior. Fill the PR template; tick only what you proved. Keep the fix minimal: catch ValueError/TypeError only at the timestamp parse and the likeCount int conversion. Do not change behavior for well-formed posts. Add pytest cases in tests/test_extract.py for both bad inputs mixed with good posts.

## Design / approach
Standard approach: Add try/except blocks around the parsing operations to catch ValueError exceptions and handle them gracefully by either skipping posts (for timestamps) or defaulting to 0 (for like counts).

## Alternatives considered
1. Letting the entire extraction fail loudly - Rejected as it doesn't meet user expectations
2. Logging warnings for malformed posts - Could be added but not required by the issue
3. Attempting to fix malformed data - Beyond scope, focus on graceful skipping/defaulting

## Risks, rollback and revert trigger
Risk is normal: Changes are localized to error handling and preserve existing behavior for valid data. Rollback trigger: If extraction stops working entirely or starts producing incorrect data for valid posts.

## What changes in production on merge
Production extraction becomes more resilient to malformed data from Bluesky, preventing single bad posts from stopping entire extraction runs.

## Success metric (baseline, target, how measured)
Baseline: Single malformed post crashes entire extraction. Target: Malformed posts are skipped/normalized while valid posts are processed. Measured: Tests pass and manual verification shows graceful handling of bad data.

## Test plan detail (broken case shown blocked)
Unit tests will verify:
1. Posts with unparsable timestamps are skipped (ValueError in _parse_time)
2. Posts with non-numeric like counts get likes=0 (ValueError in int conversion)
3. Mixed pages with valid and invalid posts process correctly
4. Existing functionality remains unchanged for valid posts

## Milestones / split plan
Single milestone: Implement error handling and tests in one PR.
