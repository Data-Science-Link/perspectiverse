# Perspectiverse

Live mapping the universe of human attention and perspectives.

Perspectiverse turns a week of public conversation into a 3D solar system so you do not live in an echo chamber. Tilt the solar system to see **every** perspective, then check where yours stacks up. The largest topic sits at the origin as the sun. The next nine topics orbit by volume. Planet size is share of public attention — whether the general public was talking about that topic. Planets wear solar-system skins. Open one and the sphere dissolves into a **cube of one to six spikes** — one per real perspective. Spike length is that view's share of the conversation. The most common view is the longest spike and the darkest shade of the planet color. Smaller views are lighter. A dashed face has no perspective.

The analytical sidebar reacts to the solar system. Filter by category with the **Solar System** dropdown, select a planet to turn its cube, then select a face to read the representative posts. A first-visit welcome explains the metaphor; the menu can reopen it.

This is not social listening, brand monitoring, or a poll. Those tools start from a query, a named entity, or a survey instrument. Perspectiverse starts from a week of public posts and keeps up to ten of the largest topics, each cut into one to six perspectives. [Similar Products and Differentiation](project_documentation/Similar%20Products%20and%20Differentiation.md) maps the neighboring categories — monitoring, listening, civic deliberation, news-literacy, researcher topic maps — and says what this observatory adds.

On a phone the solar system stays up front: tagline, a short prompt, and a rail of planets. Opening a planet jumps to a tight topic page (summary + its perspectives). Opening a perspective turns that face toward you and shows representative posts, always from the top, with a back arrow and the browser back button wired to the same stack. The hamburger opens Vision, About, the author, connect (GitHub and LinkedIn), methodology (with connection diagrams), FAQ, and donate, plus filters and feedback.

Bodies keep solar-system skins in volume order: the largest topic is the Sun, then Mercury through Pluto.

## What we filter out and why

The edition is up to **100,000 quality posts**. Every class below is removed before that cap, so a removed post does not count toward the 100,000. The same check runs again before clustering. A planet whose posts are still mostly one of these classes is not published, and the next candidate fills the slot. The planet's title is not an input.

One switch covers link-only and non-English posts only. `DROP_LINK_AND_LANGUAGE_AT_INGEST` defaults to on, so those posts do not count toward the 100,000. Set it to `0` and they count in the stored corpus, which is what the pipeline did before this filter, and clustering still skips them. Spam, chit-chat, and personal health updates are not behind that switch.

**Spam.** Promo, bots, and solicitations are not a public conversation. "Buy followers now." "Crypto giveaway, link in bio." "Tune in now" on a station bumper.

**Chit-chat and pleasantries.** These are social gestures, not a topic the public is debating. `thanks`: "Thanks, that was kind." "You're welcome." `compliment`: "So cute." "You look lovely." `greeting`: "Good morning." "Hello." `agreement`: "Of course." "Count me in." `wish`: a birthday, holiday, congratulations, or get-well line, such as "Happy birthday." "Hope you feel better soon." A news anniversary stays. `luck`: "Good luck." "Best of luck." A news story about good-luck charms stays. `weekend`: "Have a fun weekend." "Happy weekend."

**Emoji-only replies (`reaction`).** An emoji or punctuation with no words is not a perspective. A hashtag stays. "👀" "!!!"

**Mundane personal status (`status`).** A ride arriving is a private errand, not a public topic. A strike story stays. "My Uber is here." "Our cab is here."

**Short replies (`reply`).** One or two words with no public topic do not carry a perspective. "Yes." "Same." "Lol."

**Birthday and stream plugs (`stream_announce`).** A go-live is the author talking about their own event. A hearing that is live now stays. "I am live, come hang out." "Time to stream." Birthday wishes are `wish`, above.

**Link-only.** A URL with no sentence has nothing to map. "https://example.com/story" on its own. A headline plus a link stays.

**Non-English.** The edition is an English sample. A post in another language would otherwise take a slot away from an English one. "Het parlement stemt volgende week over de begroting." "El senado vota la ley de vivienda el viernes."

**Personal health updates (`health_update`).** Someone's own illness, surgery, or recovery journal is a private status, not a public-health topic. Directed get-well wishes are already pleasantries. An outbreak, a vaccine, a hospital policy, or an argument about the healthcare system stays. "I have been sick all week." "Just got back from the hospital." "The migraine finally passed and I am still tired."

**Chit-chat planets.** A planet drops when at least 55% of its posts are pleasantries, personal health updates, or bare links. A naming-model "yes" drops it only when at least 30% of the posts agree. "Hope you feel better" repeated across the members. A stack of "I have been sick" journals. A stack of thank-you replies. A healthcare-policy planet stays.

## Current status

The observatory ships a **live** `public/data.json`. The daily job holds a rolling window of up to **100,000 English Bluesky posts that passed cleaning, dedup, spam, and the public-claim check**. Non-claims stay stored and do not count. The public fetch is a neutral 7-day sample, not a sports or AI keyword quota. Each later day drops posts older than seven days and searches only today. Planet names, face titles, and perspective steelmans are generated (LLM when a key is present, heuristic otherwise). The dropdown is a newspaper: World, Politics, Business, Technology, Sports, Culture, Health, Environment, Education, and Other.

| Layer | State |
| --- | --- |
| Live universe (`public/data.json`, `mode: live`) | Published snapshot; the job target is 100,000 filtered claims |
| Retained SQLite (`pipeline/data/live_corpus.db`) | Rolling 7 days; a fetched UTC day is not searched again. Daily job uses private R2 object `live_corpus.db` when the `R2_*` secrets are set. `R2_OBJECT_KEY` can point a preview at a second object |
| Spam filter | Regex, then free `jev_prefilter` and Jev when `TYPESAFE_API_KEY` is set (#92) |
| Live pipeline (`--live`) | Default command. Daily job embeds with MiniLM; pytest stays lexical |
| React + R3F observatory | Newspaper-section filters; All topics stays unsupervised |
| GitHub Pages | Live at `data-science-link.github.io/perspectiverse/` (GitHub Actions deploy) |
| Daily refresh | `.github/workflows/pipeline.yml` — staggered UTC crons (`06:17`, `07:47`, `09:17`, `10:47`, `12:17`; #97) with `pipeline/schedule_guard.py` so only the first successful run per UTC day does work, plus `workflow_dispatch`. **Paused as of 2026-12-04 (#321 / #322):** the `schedule:` block is commented out and the workflow is disabled in GitHub, so the daily job no longer refreshes the live site (it stays frozen on its last published snapshot). Manual `workflow_dispatch` still works. Re-enable by uncommenting the `schedule:` block in `.github/workflows/pipeline.yml` and running `gh workflow enable 367805615`. A push to `main` does not start it. Merges run free checks (Tests, Frontend, Security Audit) and a Pages redeploy, with no live pipeline and no LLM spend. |
| DeepInfra / OpenAI-compatible labels | Wired (`OPENAI_API_KEY` + `OPENAI_BASE_URL`); heuristic until a token is set |
| Conversational LLM on a planet | Roadmap only (Horizon A) |
| Custom solar system from `--query` | Ready for operators; not a public form |
| Historical solar systems / topic tracking | Roadmap only (Horizon C) |

## Quick start

### Prerequisites

- Python 3.10+
- Node.js 20+ and npm
- [uv](https://github.com/astral-sh/uv) for the Python environment
- Optional: [Ollama](https://ollama.com/) for local face labels

### Frontend

```bash
npm install
npm run dev
```

Open the printed local URL. Filter the solar system, click a planet, drag to turn the locked cube, then click a spike or a sidebar bar. The first visit opens a short welcome that explains size, tilt, and the crystal. The opening camera is pulled back so all ten planets fit in view.

```bash
npm run test
```

That lints, runs the Node helpers, builds, then Playwright against **desktop and mobile** viewports. CI does the same in `.github/workflows/frontend.yml`.

```bash
npm run build
npm run preview
```

### Pipeline

```bash
uv venv
uv sync
source .venv/bin/activate
python -m pipeline.run_pipeline --live
python -m pipeline.run_pipeline --demo
```

`--live` is the default. It refreshes `pipeline/data/live_corpus.db` toward 100,000 filtered claims, clusters up to 10 planets, labels planets and faces, synthesizes core arguments, and overwrites `public/data.json`. `--demo` still writes the old synthetic 10-category universe. The file committed on `main` stays the last published snapshot until the daily job writes a new one on `data-snapshot`.

Copy `.env.example` to `.env` for secrets. Do not commit `.env`.

**Bluesky (ingest).** Anonymous public search 403s from GitHub Actions. Create an [app password](https://bsky.app/settings/app-passwords) named `perspectiverse-pipeline`, then set `BLUESKY_HANDLE` and `BLUESKY_APP_PASSWORD` as [Actions secrets](https://github.com/Data-Science-Link/perspectiverse/settings/secrets/actions) and in `.env`. Use the app password, never the account password.

**Labels (DeepInfra).** Heuristic names are term-bags (`Chatgpt Intelligence Artificial`). For planet names, face titles, and steelmans, reuse the OpenAI-compatible client with a [DeepInfra](https://deepinfra.com/dash) token:

```
OPENAI_API_KEY=<deepinfra token>
OPENAI_BASE_URL=https://api.deepinfra.com/v1/openai
OPENAI_MODEL=meta-llama/Llama-3.3-70B-Instruct-Turbo
```

Same three names as GitHub Actions secrets. About 50 short JSON calls per snapshot (~$0.01, cents/month on the daily job).

**Sections, spam, and claims (Jev).** Jev is a decision model, not a writer. When `TYPESAFE_API_KEY` is set, `pipeline/jev_prefilter.py` drops obvious non-candidates for free (#92), then each new post gets a spam score (drop at 0.8), a public-claim score (keep at 0.5), and one newspaper section. Verdicts live in SQLite table `jev_verdicts` for 14 days so the same post URI is not rescored (#92). Non-claims stay in SQLite and do not fill the 100,000 or join a planet. Planet names still come from DeepInfra. With no key, a live Bluesky run stops instead of clustering unlabeled posts. `--fixture` and `--relabel` of an unlabeled file still run. Add the key as an Actions secret. `JEV_MODEL` is optional (`jev-latest` if unset).

Relabel the retained corpus without refetching Bluesky:

```bash
python -m pipeline.run_pipeline --live --relabel --db pipeline/data/live_corpus.db
```

To rehearse the live path without the network:

```bash
python -m pipeline.run_pipeline --live --fixture tests/fixtures/tiny_posts.json --output /tmp/perspectiverse-data.json
```

The example config uses `label_backend: auto` (Ollama, then `OPENAI_API_KEY`, then heuristic names from terms and posts).

To pull a **brand-shaped or claim-shaped sample** instead of the neutral public sample (still the same 10-planet job):

```bash
python -m pipeline.run_pipeline --live --query "acme" --query "acme shoes" --output /tmp/acme.json
```

That is the free operator path toward custom universes. It does not retain history and it is not the public homepage. The civic observatory stays unsupervised; see [ROADMAP.md](ROADMAP.md).

## Who can approve a PR to main

The **Main Branch Protections** ruleset requires one approving review from a code owner, plus the `security-audit` check on the latest commit. `.github/CODEOWNERS` names `@Data-Science-Link` for the whole repo. That account approves merges to `main`. This repository's ruleset is not something a pull request can turn off.

`security-audit` is a required status, not an optional lint. If GitHub shows "Waiting for status to be reported," the workflow never started — the merge box will sit there forever. That is not caused by docs-only diffs: the workflow has no path filter. The usual cause is a missed `pull_request` event (common on bot-opened or draft PRs). The workflow therefore also runs on every branch push, so the check lands on the SHA even when the PR event is dropped. If a run is still missing, push another commit or use Actions → **Security Audit Pipeline** → **Run workflow**. Close/reopen the PR also re-fires `pull_request`. Marking a draft ready does not, unless the workflow lists `ready_for_review`.

## GitHub Pages

The public observatory is live at:

`https://data-science-link.github.io/perspectiverse/`

The workflow builds with `base: /perspectiverse/`. If you fork the repo or Pages stops deploying, open https://github.com/Data-Science-Link/perspectiverse/settings/pages, set **Source** to **GitHub Actions**, and re-run **Deploy GitHub Pages**.

Setting the repository homepage to that URL is optional and done in the same settings screen. The daily job does not push to `main` (the ruleset would block it). It commits `data.json` on the unprotected `data-snapshot` branch. The Pages build uses that file when the branch exists. The SQLite corpus is uploaded to a private R2 bucket when those secrets exist, and stays on `data-snapshot` until they do.

## When the pipeline runs

| Trigger | What happens | LLM spend |
| --- | --- | --- |
| Scheduled UTC (`06:17`, `07:47`, `09:17`, `10:47`, `12:17`; #97) | **Paused as of 2026-12-04 (#321 / #322):** the `schedule:` block is commented out and the workflow is disabled in GitHub, so these crons no longer fire. Manual `workflow_dispatch` remains available. Re-enable by uncommenting the `schedule:` block in `.github/workflows/pipeline.yml` and running `gh workflow enable 367805615`. When running: free ingest, spam guard, keep non-spam posts from the last 7 days, one Jev newspaper category per candidate planet, then embed, cluster, label, and publish. Later slots no-op when today's run already succeeded. Stored posts are not sent through per-post Jev. | Planet-level Jev plus labels, under the $1 UTC-day stop. |
| Push to `main` | Does not start Daily Discourse Pipeline. Free checks run: Tests (`pytest.yml`), Frontend, and Security Audit. Pages redeploys. No live pipeline, no Jev or other paid call, no R2 upload, no `data.json` or `data-snapshot` publish, and no ledger write from this workflow. | None |
| `workflow_dispatch` | Same free-ingest publish as the schedule. `legacy_jev=true` is the old per-post Jev path. `preview_only=true` (the old `free_ingest` input is the same switch) does not upload R2 or publish the edition; spend is still appended to the cost ledger, and the trial edition is the `free-ingest-preview` artifact. `fill_budget_usd` stays on the old path and walks older days until 100K quality posts, the $15 fill budget, or the 45-minute margin. `spend_stop_usd` overrides the $1 stop for that one dispatch. | Normal: planet-level Jev plus labels, then publish. Preview: ledger only. Legacy and fill: Jev per post. |

Same-UTC-day reruns are safe: `pipeline/live.py` records each fetched UTC date in `fetched_days` and skips Bluesky if that day is already present. The scheduled run uses the spam guard and does not re-score stored posts with Jev. On the explicit old path, Jev (`pipeline/jev.py`) only classifies posts that have no `section` yet. R2 and `data-snapshot` writes are guarded by `concurrency: discourse-pipeline` (cancel-in-progress: false), so pipeline runs never overlap each other (#115). Cloud-agent paid labeling tests share the same DeepInfra key; run `python scripts/check_pipeline_overlap.py` before spending (#115).

A run does not replace the live `data.json` when labeling failures degraded the snapshot (`pipeline/publish_guard.py`, #115). A quiet day with fewer planets still publishes.

Weekly DeepInfra, Jev, and Cloudflare R2 spend is appended on the `data-snapshot` branch ([costs/README.md](https://github.com/Data-Science-Link/perspectiverse/blob/data-snapshot/costs/README.md)). Each ledger row records a `trigger` (`schedule`, `push`, `workflow_dispatch`; older rows backfilled from Actions) so production and merge/test spend stack separately in the chart (#101). The trailing 14 UTC days are redrawn there after each successful run. The image below is the live chart from that branch.

[![Trailing 14 UTC days: production spend stacked below merge and test spend (LLM labeling, Jev, and Cloudflare R2).](https://raw.githubusercontent.com/Data-Science-Link/perspectiverse/data-snapshot/costs/daily_spend_14d.svg)](https://github.com/Data-Science-Link/perspectiverse/blob/data-snapshot/costs/README.md)

## Security

Automated scanning still runs on every push and pull request, weekly on Mondays, and on demand (`workflow_dispatch`):

- **Bandit** for Python
- **pip-audit** for Python dependencies

```bash
./scripts/security_check.sh
```

Pytest runs in `.github/workflows/pytest.yml` without downloading the embedding model. The lexical clusterer is what CI executes.

## Stack

| Piece | What runs |
| --- | --- |
| Observatory | Vite, React 18, React Three Fiber, Three.js. Tailwind is loaded; the layout lives in `src/index.css` |
| Daily cluster | Python 3.10+, uv, local MiniLM through fastembed (ONNX, no torch). `catalog_size` 10 is a ceiling |
| Tests | Pytest on TF-IDF + k-means. No model download |
| Labels | Ollama, else an OpenAI-compatible API (DeepInfra), else a sentence from a shown post |
| Decisions | Jev for spam, public-claim, and newspaper section |
| Window | SQLite `live_corpus.db`, private Cloudflare R2 when the `R2_*` secrets are set |
| Site | GitHub Actions writes `data.json` on `data-snapshot`. GitHub Pages overlays that file |

## Project structure

- `src/` — React Three Fiber observatory and sidebar
- `public/data.json` — snapshot the frontend loads
- `pipeline/` — demo writer and live ingestion
- `project_documentation/` — architecture, UI canvases, engagement/archive/history designs, and how this differs from neighboring products
- `ROADMAP.md` — what ships, what would change the architecture, and what it costs to keep (Horizons A–C)
- `.github/workflows/` — security audit, tests, frontend CI, daily pipeline, GitHub Pages

See [FILES.md](FILES.md), [pipeline/README.md](pipeline/README.md), and [ROADMAP.md](ROADMAP.md).
