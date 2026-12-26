# AGENTS.md

Standing rules for any AI agent working in **perspectiverse** (OpenCode `/oc` workers, Cursor, Codex, local agents). Keep this file short: details live in `.factory/`, so read the linked file when your task needs it. Owner-only file: agents never edit it (#97).

## Toolchain registry

Replace the product rows from `.factory/DOCS.md` (create that doc map after init).

| Intent | Command | Notes |
|---|---|---|
| Test | `bash scripts/test-<name>.sh` | Match `<name>` to what you changed |
| Spec check | `python3 scripts/factory-spec-check.py <path>` | When the pinned tag provides it |
| PR check | `bash scripts/pr-check.sh <body.md> [files.txt]` | When the pinned tag provides it |
| Build | `_(set in .factory/DOCS.md)_` | Product build command |
| Test (product) | `_(set in .factory/DOCS.md)_` | Product test command |
| Lint | `_(set in .factory/DOCS.md)_` | — |
| Typecheck | `_(set in .factory/DOCS.md)_` | — |

## What this repo is

A **product** repo using the Software Factory template. Work enters only as a GitHub issue; humans keep the gates. Start with `.factory/FACTORY.md` on the pinned template tag and your local `.factory/DOCS.md`.

- `.factory/`: mode, models, decisions, and repo-specific doc map.
- `docs/specs/`: optional product spec drafts (factory specs live under `factory/specs/` when enabled).
- `.github/workflows/`: thin caller stubs only — owner paste; pin a template release tag.

## How to work

1. The issue and its approved spec are the scope. Change only what they ask for.
2. Follow the factory loop on the pinned template: branch, build, self-review, PR with `Closes #N` or `Refs #N`.
3. Verify with the toolchain registry and the issue spec.
4. Report honestly: claim a check only when command output proves it.

## Worker contract

- Ship on a feature branch through a PR; humans merge after required checks are green.
- Workers do not merge. Treat owner-only paths per the pinned template (`AGENTS.md`, `.factory/models.yaml`, `.github/workflows/`, and listed guardrail scripts).
- Never read, print or commit secrets, keys or env vars.
