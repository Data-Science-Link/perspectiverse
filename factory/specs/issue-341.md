<!-- factory-spec v1 -->
---
spec_version: 1
issue: 341
title: "Speed up slow 100k-row pytest in tests/test_free_ingest.py"
status: approved
complexity: standard
complexity_reason: "Test refactor touching corpus target plumbing in tests/test_free_ingest.py without weakening any guard assertions or changing production defaults."
risk: normal
work_type: code
model: deepseek-ai/DeepSeek-V4-Flash-0731
model_reason: "Standard-complexity, normal-risk code work uses the default builder model (models.yaml rule 3)."
predicted_tokens_in: 1000000
predicted_tokens_cached: 800000
predicted_tokens_out: 50000
predicted_cost_usd: 0.033
budget_cap_usd: 1.00
price_table_version: "2026-11-02"
approved_by: Data-Science-Link
approved_at: "2026-12-28T18:45:00Z"
drafted_by: grok-bot
---

## Outcome

Cut `pytest` runtime on `Data-Science-Link/perspectiverse` PRs from ~12–13 minutes down to seconds/under 2 minutes by replacing the 8,500- and 100,000-row SQLite seeding in `test_default_schedule_path_makes_zero_per_post_jev_calls` (`tests/test_free_ingest.py`) with small parameterized corpus caps while preserving every behavioral guard assertion and all production `100_000` defaults.

## Context

`test_default_schedule_path_makes_zero_per_post_jev_calls` in `tests/test_free_ingest.py` (lines 675–735) currently seeds 8,500 and 100,000 real SQLite rows into `tmp_path / "live.db"` and runs `run_live(...)` on every PR. That single test dominates the 12–13 minute GitHub Actions `Tests` workflow and takes 20+ minutes on smaller agent VMs. It only needs to verify below-target (`count < target`) and at-target (`count == target`) schedule guard behavior.

## Scope

- Update `test_default_schedule_path_makes_zero_per_post_jev_calls` in `tests/test_free_ingest.py` to inject/configure a small corpus target (for example `50`) and parameterize below-target (`10`, `scored=True`, `expect_fetch=True`) and at-target (`50`, `scored=False`, `expect_fetch=False`) cases.
- Preserve every existing assertion (`handed == []`, `topups == []`, `planet_calls == [1]`, `(fetched["n"] > 0) is expect_fetch`, `old_uri not in rows`, `"at://seed/0" in rows`, `rows["at://seed/0"] is None`, `len(rows)`).
- Inspect `tests/test_free_ingest.py` (and other tests in `tests/`) for any other unnecessarily large multi-thousand-row SQLite seed running on every PR and shrink them similarly if safe, without weakening assertions.
- Add or verify a fast unit assertion confirming production defaults in `pipeline/corpus.py` (`CLAIM_TARGET == 100_000` and `TARGET_POSTS == 100_000`) remain unchanged.

## Out of scope

- No changes to production pipeline logic or production defaults (`CLAIM_TARGET = 100_000`, `TARGET_POSTS = 100_000`).
- No changes under `.github/workflows/`.
- No new third-party dependencies.

## Design / approach

Read `tests/test_free_ingest.py` (especially `_run_schedule_like` and `test_default_schedule_path_makes_zero_per_post_jev_calls`) along with `pipeline/live.py`, `pipeline/corpus.py`, and `pipeline/free_ingest.py` to see how the corpus target (`sample_size` / `TARGET_POSTS` / `CLAIM_TARGET`) is passed or read during `run_live`. Pass or monkeypatch a small target cap (such as `50`) in the test config/env so the below-target (`10`) and at-target (`50`) cases exercise the exact same code paths in under a second. Keep a fast unit test asserting `CLAIM_TARGET == 100_000` and `TARGET_POSTS == 100_000` in `pipeline/corpus.py`.

## Risks, rollback and revert trigger

- Risk: weakening a regression guard for the free-ingest schedule path. Mitigation: keep every single assertion intact and test both below-target and at-target branches explicitly.
- Rollback / revert trigger: `git revert` the merge commit if any CI check fails or if the schedule guard behavior diverges from production expectations.

## What changes in production on merge

Nothing in production behavior changes; `CLAIM_TARGET` and `TARGET_POSTS` remain `100_000`. Only PR/local `pytest` execution time drops dramatically.

## Success metric

- Baseline: `Tests` (`pytest`) workflow takes 12–13 minutes on every PR in GitHub Actions (dominated by `test_default_schedule_path_makes_zero_per_post_jev_calls`).
- Target: `test_default_schedule_path_makes_zero_per_post_jev_calls` runs in < 5 seconds and total `Tests` workflow runtime drops under 2 minutes.
- How measured: `python -m pytest tests/test_free_ingest.py::test_default_schedule_path_makes_zero_per_post_jev_calls -v` timing plus GitHub Actions `Tests` job duration on the PR.

## Bad inputs and edge cases

- Below-target corpus (`count < target`, `scored=True`): skips `apply_jev` (`handed == []`), prunes `old_uri`, performs a morning fetch (`expect_fetch=True`), stores fetched row with `is_claim is None`, `len(rows) == count + 1`. Covered by parametrized below-target case.
- At-target corpus (`count == target`, `scored=False`): skips `apply_jev` (`handed == []`), prunes `old_uri`, skips fetching (`expect_fetch=False`), keeps `is_claim is None`, `len(rows) == count`. Covered by parametrized at-target case.
- Exhausted fetch (`fake_extract` returns `[]` after first call): below-target case terminates cleanly without hanging. Covered by existing `fake_extract` helper.
- Production default regression: a fast unit assertion checks `CLAIM_TARGET == 100_000` and `TARGET_POSTS == 100_000` in `pipeline/corpus.py`.

## Files

- Modify: `tests/test_free_ingest.py`
- Read: `pipeline/corpus.py`
- Read: `pipeline/live.py`
- Read: `pipeline/free_ingest.py`

## Acceptance criteria

- `test_default_schedule_path_makes_zero_per_post_jev_calls` tests both below-target (`expect_fetch=True`) and at-target (`expect_fetch=False`) cases with small seeded counts (e.g. `10` and `50`) and completes in under 5 seconds.
- All existing assertions in `test_default_schedule_path_makes_zero_per_post_jev_calls` remain intact.
- Production defaults (`CLAIM_TARGET == 100_000`, `TARGET_POSTS == 100_000`) are untouched and verified by a fast test assertion.
- Full `pytest` suite passes cleanly.

## Verification

```bash
python -m pytest tests/test_free_ingest.py::test_default_schedule_path_makes_zero_per_post_jev_calls -v
python -m pytest tests/test_free_ingest.py -q
python -c "from pipeline.corpus import CLAIM_TARGET, TARGET_POSTS; assert CLAIM_TARGET == 100_000 and TARGET_POSTS == 100_000"
```

Expected: both pytest commands exit 0 in seconds with all tests passing, and the production default assertion exits 0.

## Classification

- Complexity: `standard`
- Risk: `normal`
- Work type: `code`

## Cost forecast

- Builder model: `deepseek-ai/DeepSeek-V4-Flash-0731` (models.yaml rule 3)
- Predicted cost: `$0.033` (target under `$0.15`, cap `$1.00`)

## Manual steps for Michael

None — review and approve the resulting PR merge card once CI checks pass.

## Dependencies

None.

## Worker prompt

Read issue #341 and `.factory/FACTORY.md` first. Inspect `tests/test_free_ingest.py`, `pipeline/corpus.py`, `pipeline/live.py`, and `pipeline/free_ingest.py`. Refactor `test_default_schedule_path_makes_zero_per_post_jev_calls` to use a small corpus target cap (such as `50`) with below-target (`10`) and at-target (`50`) parametrized counts while keeping every single assertion intact. Check if any other test in `tests/test_free_ingest.py` unnecessarily seeds thousands of rows on every PR and shrink it safely if so. Keep production defaults (`CLAIM_TARGET = 100_000`, `TARGET_POSTS = 100_000`) unchanged and verify them with a fast unit assertion. Run the verification commands, commit on an `oc/` branch, and open a PR referencing `Closes #341`. Fill the PR template; tick only what you proved.
<!-- end factory-spec -->
