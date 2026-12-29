<!-- factory-spec v1 -->
---
spec_version: 1
issue: 343
title: Update outdated claim count in documentation
status: approved
drafted_by: oc-spec-run
complexity: simple
complexity_reason: One-line fix in two markdown files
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
approved_at: '2026-12-29T08:56:41-06:00'
---

## Outcome
Documentation correctly states the corpus retains 100,000 claims instead of outdated 10,000 figure

## Context
Issue #343 reports that `docs/architecture.md` and `docs/glossary.md` still reference the old target of 10,000 claims when describing the corpus window, while the actual code and other documentation correctly use 100,000 claims. The source of truth is `pipeline/corpus.py` where `CLAIM_TARGET = 100_000`.

## Scope
Change "10,000 claims" to "100,000 claims" in exactly two files:
- `docs/architecture.md`
- `docs/glossary.md`

Leave every other sentence, link, and number unchanged.

## Out of scope
No changes to code, workflows, configurations, or any other documentation files. Specifically, do not modify:
- `README.md` (handled in #337)
- `pipeline/corpus.py` (already correct)
- Any other files

## Files
- `docs/architecture.md`
- `docs/glossary.md`

## Acceptance criteria
- [ ] Search for "10,000 claims" in affected files returns no matches
- [ ] Only the two specified documentation files are modified
- [ ] Required CI checks pass

## Bad inputs and edge cases
Not applicable for trivial risk level.

## Verification
```bash
if grep -n "10,000 claims" docs/architecture.md docs/glossary.md; then echo "stale 10,000 claims still present"; exit 1; fi
grep -n "100,000 claims" docs/architecture.md
grep -n "100,000 claims" docs/glossary.md
```
Expected: every command exits 0; the `if` finds no "10,000 claims", and each `grep` prints the "100,000 claims" line from that file.

## Classification
Complexity: simple because it's a single textual replacement in two files.
Risk: trivial because it's a harmless documentation update with no functional impact.
Work type: docs because it modifies explanatory text without changing behavior.

## Cost forecast
Tokens in/cached/out: 0/0/0 (no generation needed)
Predicted cost: $0.00
Budget cap: $1.00
Split plan: Not needed due to negligible cost.

## Manual steps for Michael
None required.

## Dependencies
None.

## Worker prompt
Read issue #343 and the approved spec first. Update exactly two documentation files to change "10,000 claims" to "100,000 claims". Fill the PR template; tick only what you proved.
