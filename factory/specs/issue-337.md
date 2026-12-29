<!-- factory-spec v1 -->
---
spec_version: 1
issue: 337
title: 'README: note that the daily pipeline schedule is paused (#321/#322)'
status: approved
complexity: simple
complexity_reason: Only updating README.md with clear instructions
risk: trivial
work_type: docs
model: deepseek-ai/DeepSeek-V4-Flash-0731
model_override_reason: 
model_reason: 'Default for all other factory worker runs → V4 Flash'
predicted_tokens_in: 300000
predicted_tokens_cached: 240000
predicted_tokens_out: 20000
predicted_cost_usd: 0.0108
budget_cap_usd: 1.00
price_table_version: '2026-11-02'
approved_by: grok-bot
approved_at: 2026-12-29T18:19:00Z
drafted_by: oc-spec-run
---

## Outcome

README.md accurately reflects that the Daily Discourse Pipeline schedule is paused and how to re-enable it.

## Context

Issue #337 requests an update to README.md to document that the daily pipeline schedule described in `.github/workflows/pipeline.yml` is currently paused as of 2026-12-04 per PR #322. The schedule block was commented out and the workflow was disabled in GitHub, though `workflow_dispatch` remains available.

## Scope

Edit README.md only to note that:
- The daily pipeline schedule (UTC crons `06:17`, `07:47`, `09:17`, `10:47`, `12:17`) is paused as of 2026-12-04 (#321 / #322)
- Manual `workflow_dispatch` remains available
- Re-enabling requires uncommenting the `schedule:` block in `.github/workflows/pipeline.yml` and running `gh workflow enable 367805615`
- Keep all existing technical details intact (do not delete the cron documentation)

## Out of scope

No changes to `.github/workflows/`, Python pipeline code, frontend code, or `.factory/`. Do not re-enable the schedule.

## Files

- Modify: `README.md`

## Acceptance criteria

- [ ] README.md accurately states the daily pipeline schedule is paused (#321/#322) and how to re-enable it
- [ ] Only README.md is modified
- [ ] All required CI checks pass

## Bad inputs and edge cases

N/A for trivial risk.

## Verification

```bash
grep -n -i "paused" README.md
grep -A3 -B3 "Daily refresh" README.md
grep -A3 -B3 "When the pipeline runs" README.md
```

Expected: Lines showing the daily pipeline schedule is documented as paused with instructions to re-enable.

## Classification

Complexity: simple - Only updating README.md with clear instructions
Risk: trivial - Documentation update with no code changes
Model: N/A

## Cost forecast

Predicted tokens in / cached / out: 300000 / 240000 / 20000.
Predicted build cost (factory-predict-cost.py): $0.0108.
Per-issue cap (models.yaml): $1.00.

## Manual steps for Michael

None.

## Dependencies

None.

## Worker prompt

Read issue #337 and the approved spec first. Update README.md to accurately reflect that the Daily Discourse Pipeline schedule is currently paused (per #321 / PR #322). Document that the schedule block is commented out and the workflow is disabled in GitHub, while `workflow_dispatch` remains available. Update BOTH places that describe the schedule: the `Daily refresh` row (about line 53) and the `Scheduled UTC` row in the `When the pipeline runs` table (about line 158). In each, add that the schedule is paused as of 2026-12-04 (#321 / #322) and that `workflow_dispatch` still works. Add one short note on how to re-enable it: uncomment the `schedule:` block in `.github/workflows/pipeline.yml` and run `gh workflow enable 367805615`. Use the word "paused" so the verification grep finds it. Fill the PR template; tick only what you proved.

## Design / approach

Update README.md to accurately document the current state of the daily pipeline schedule being paused. Add clear notes about the pause date, the fact that manual dispatch still works, and how to re-enable the schedule. Preserve all existing technical documentation about the cron schedule.

## Risks, rollback and revert trigger

Low risk documentation update. Can be rolled back by reverting the README.md changes if needed.

## What changes in production on merge

Only README.md will be updated to reflect the current paused state of the daily pipeline schedule.

## Success metric (baseline, target, how measured)

Baseline: README incorrectly states daily pipeline is running
Target: README correctly states daily pipeline is paused with re-enable instructions
Measured: Manual verification of README content after merge
<!-- end factory-spec -->
