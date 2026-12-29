<!-- factory-spec v1 -->
---
spec_version: 1
issue: 194
title: Save in-memory fill posts on cancel
status: approved
complexity: standard
complexity_reason: Requires modifying the fill logic to persist intermediate results and adding a test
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
approved_at: '2026-12-29T09:33:03-06:00'
drafted_by: oc-spec-run
---

## Outcome

When a fill run is cancelled, it will save its in-memory posts to the database so they are included in the staged corpus upload to R2.

## Context

Issue #194 describes how fill run 38975119341 was cancelled but only 8,482 posts were saved to R2 instead of the 38,950 quality posts reported in the logs. The problem is that `_fill_claims_by_day` keeps posts in memory and the `always()` step "Stage corpus after cancelled live" copies the on-disk `live_corpus.db` without writing the in-memory list into it first.

## Scope

1. Modify the `_fill_claims_by_day` function in `pipeline/live.py` to periodically save progress to the database during the fill process
2. Add a test that simulates a cancel partway through a fill and verifies that the stored count is greater than the starting count
3. Ensure the solution handles both normal completion and interruption scenarios

## Out of scope

Changes to the R2 upload mechanism or the "Stage corpus after cancelled live" workflow step are not needed. The focus is on ensuring the database has the latest posts before any cancellation occurs.

## Files

- `pipeline/live.py`
- `tests/test_fill_windows.py`

## Acceptance criteria

- [ ] Fill progress is saved to the database in batches during the fill process
- [ ] When a fill is interrupted, the partially filled posts are preserved in the database
- [ ] A test verifies that cancelling a fill run preserves more posts than were initially present

## Bad inputs and edge cases

- **Early termination with no new posts**: When a fill run is cancelled before any new posts are processed, the system should gracefully handle this case and preserve existing data.
  - Test: `test_fill_stops_before_any_new_posts_when_cancelled_immediately`
- **Database write failure during batch save**: If there's a failure while saving progress to the database, the system should log the error but continue processing to avoid losing all progress.
  - Test: Implementation should include proper exception handling around database writes
- **Very short fill runs**: Very short fill runs that complete before any batch interval might not trigger intermediate saves, but this is acceptable as they would complete normally.
  - Test: Normal completion test should cover this scenario

## Verification

```bash
python3 -m pytest tests/test_fill_windows.py::test_fill_progress_is_saved_periodically -v
python3 -m pytest tests/test_fill_windows.py::test_cancelled_fill_preserves_partial_results -v
python3 -m pytest tests/test_fill_windows.py -v -k "fill"
```

Expected: All tests pass, demonstrating that fill progress is saved periodically and that cancelled fills preserve partial results.

## Classification

Standard complexity because it requires modifying the core fill logic with careful consideration of database transactions. Normal risk because incorrect implementation could lead to data loss during fill operations.

## Cost forecast

Tokens in/cached/out: 0/0/0
Predicted cost: $0.00
Split plan: Not needed (under $0.10)

## Manual steps for Michael

Workflow configuration is already in place. No manual steps required beyond merging the code changes.

## Dependencies

None

## Worker prompt

Read issue #194 and the approved spec first. Implement periodic saving of fill progress to the database in `_fill_claims_by_day`, add appropriate tests, and ensure cancelled fill runs preserve partial results. Fill the PR template; tick only what you proved.

## Design / approach

The solution involves modifying `_fill_claims_by_day` to periodically save its in-memory posts to the database during execution. We'll implement a batching mechanism that saves progress every N posts (e.g., every 5000 posts) or at regular intervals. This ensures that if a fill run is cancelled, the posts collected so far are not lost.

## Risks, rollback and revert trigger

Risk is normal - incorrect implementation could potentially affect the fill process performance or cause data inconsistencies. Revert if fill runs start failing or taking significantly longer. Risk mitigation includes thorough testing and preserving existing behavior for successful runs.

## What changes in production on merge

In production, when a fill run is cancelled, the database will contain the posts collected up to the last save point rather than losing all in-memory posts. Successful fill runs will continue to work as before but with periodic progress saves.

## Success metric (baseline, target, how measured)

Baseline: Cancelled fill runs lose all in-memory posts (0% preservation)
Target: Cancelled fill runs preserve at least 80% of collected posts
Measurement: Test coverage demonstrating partial preservation and monitoring of R2 upload counts after cancelled runs
