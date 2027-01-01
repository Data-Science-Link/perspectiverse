# Decision log

Append-only. Newest at the bottom.

## Template

```
### YYYY-MM-DD — Short title
- **Decision:** what we chose
- **Decided by:** owner (quote or link) / manager (sequencing or technical call) / other human
- **Why:** one or two sentences
- **Alternatives:** what we rejected (optional)
- **Revisit when:** trigger to reconsider (optional)
```

## Log

### 2026-10-06 — Factory layout
- **Decision:** Ship a copy-paste `.factory/` template: `FACTORY.md`, `DECISIONS.md`, `DOCS.md`, `skills/`
- **Why:** Portable across repos and models; process separate from product docs
- **Alternatives:** Root-level files only; heavyweight monorepo factory infra
- **Revisit when:** A target repo already uses `.factory` for something else

### 2026-10-06 — GitHub issues as sole intake
- **Decision:** Factory work = GitHub issues only. CoS chat files issues; open issues start the loop when a watcher/agent picks them up.
- **Why:** Durable, multiplayer, pick-uppable; history out of chat
- **Alternatives:** Chat-as-queue; external tracker as primary
- **Revisit when:** Need a label/filter so not every issue enters the factory

### 2026-10-06 — Coordinator message kicks the production line
- **Decision:** A message to the project coordinator (CoS or similar) is a factory trigger: file/refine a GitHub issue, then hand off to the factory worker (`intake-from-coordinator.md`). Renamed skill from intake-from-cos.
- **Why:** Stakeholder chat should start the line, not only create a dormant issue; still issue-first and multiplayer.
- **Alternatives:** CoS files issue and always stops; chat-as-queue with no GitHub issue.
- **Revisit when:** A project uses labels so only some coordinator asks enter the factory.

### 2026-10-06 — Adopt software factory on Perspectiverse
- **Decision:** Add `.factory/` playbook to the Perspectiverse repo.
- **Why:** Provides a durable, agent-readable process layer without touching product/app code. Agents can orient from `.factory/DOCS.md` → real repo files rather than rediscovering paths each session.
- **Alternatives:** Keep process in chat only; use a separate process repo.
- **Revisit when:** The repo gains a second sub-package or a dedicated docs site that changes the path map in `DOCS.md`.

### 2026-10-06 — Liability gates + contributor sketches
- **Decision:** Add `skills/liability-gates.md` and portable sketches (`CONTRIBUTING.md`, PR template, CODEOWNERS example) under `.factory/sketches/`. Factory-loop must follow liability-gates. Not legal advice; does not eliminate liability.
- **Why:** Light-review public factories need machine-readable hard stops (secrets, license, CI, over-claims) and copy-paste diligence artifacts.
- **Alternatives:** Repo-only ad hoc docs; no agent-enforced gates.
- **Revisit when:** Counsel provides project-specific terms, or CLA is chosen over DCO.

### 2026-10-06 — Always sync latest main before factory work
- **Decision:** Factory skills require fetching/updating onto the current default branch before branching or continuing work; cloud agents may have a slightly stale main.
- **Why:** Avoid PRs based on outdated tips and painful rebase conflicts.
- **Alternatives:** Hope the agent environment is fresh; only sync when conflicts appear.
- **Revisit when:** Agent harnesses guarantee up-to-date default branch at start.

### 2026-10-07 — Hard minimum of 2 perspectives per published planet (#41)
- **Decision:** Set `MIN_FACES = 2` in `pipeline/schema.py`; lower `MIN_FACE_SHARE` to 0.05 in `perspectives.py`; remove inertia-gain as a veto in `choose_n_faces` (tiebreaker only); every face needs at least one post. Frontend mirrors in `src/lib/faces.js` and `src/lib/polyhedra.js` already carried `MIN_FACES = 2`.
- **Why:** A skewed planet collapsed to a single 100% bar hid real minority viewpoints. Michael explicitly prioritised issue #41 (hard floor of 2) over the earlier #32 proposal that allowed one face.
- **Alternatives:** #32 proposal 4 (allow one face); raising inertia-gain threshold to prevent trivial splits.
- **Revisit when:** Evidence that forcing k ≥ 2 on a near-uniform corpus introduces misleading splits in production.

### 2026-10-07 — Merge authority: trivial may auto-merge; normal/high need human
- **Decision:** Only **trivial** PRs (typo/docs/comment/playbook-only, no product/behavior change) may be merged by the factory worker after green required CI. **Normal** (features, bugfixes, behavior, any UI) and **high** require a human before merge. Unsure → normal.
- **Why:** Auto-merges on green CI for user-facing work surprised stakeholders; design allows simple stuff to ship without blocking, but product judgment stays human.
- **Alternatives:** Never auto-merge; always auto-merge on green CI.
- **Revisit when:** Branch protection / CODEOWNERS enforce the same split mechanically.

### 2026-10-07 — UI PRs require screenshots
- **Decision:** Any factory PR that changes websites, pages, or UI must attach screenshots on the PR before it is treated as ready / mergeable.
- **Why:** Text diffs under-communicate visual regressions; humans need a fast visual gate.
- **Alternatives:** Optional screenshots; video-only; rely on live preview links alone.
- **Revisit when:** Automated visual regression is wired into CI.

### 2026-10-07 — Post-merge deploy monitoring
- **Decision:** After merge, the factory worker watches deploy/pages/CD on the default branch and opens a fix if it fails; status is commented on the issue.
- **Why:** Green PR CI is not the same as a healthy deployment; walking away after merge leaves broken sites.
- **Alternatives:** Rely only on humans noticing Pages failures; separate deploy-only bot.
- **Revisit when:** Deploy notifications are automatic and always routed to the worker.

### 2026-10-07 — Factory-loop section required on every factory PR
- **Decision:** The GitHub PR template includes a succinct **Factory loop** checklist (intake → triage → spec gate → build → review → verify → product gate → ship/monitor). Factory workers and Cursor agents must fill it on every factory PR so humans can audit process adherence from the PR alone.
- **Why:** Hard to tell from chat whether workers followed the playbook; PR is the durable, multiplayer surface.
- **Alternatives:** Chat-only status updates; separate process ticket per change.
- **Revisit when:** Checklist becomes noise or steps change.

### 2026-10-07 — UI screenshots must be in PR Evidence section
- **Decision:** UI/frontend screenshots must live in the PR **Evidence** section of the description (not only a conversation comment). Factory skills and PR template updated to enforce this.
- **Why:** Thread-only comments are easy to miss, not durable in the PR body, and harder to audit at a glance. The Evidence section is the canonical place for CI links, test output, and screenshots.
- **Alternatives:** Allow screenshots anywhere on the PR (comment, review, description); rely on convention.
- **Revisit when:** PR review tooling makes comment-based screenshots equally prominent and durable.

### 2026-10-07 — Chat product-gate approval must update the PR description
- **Decision:** When a human product gate (or similar review) is given in chat or another channel, the factory worker must **edit the PR description** before merging: check **Factory loop step 7 (Product gate)**, set **Human reviewed before merge: yes** (and who), and any other matching review fields. Chat approval alone is not enough — the PR body is the durable audit trail.
- **Why:** Workers were merging after chat "Approved" without reflecting that on the PR; humans auditing the PR later could not see that a product gate happened.
- **Alternatives:** Rely on chat history only; require a GitHub review click instead of chat.
- **Revisit when:** Branch protection requires an approving GitHub review for all normal/high PRs.

### 2026-10-07 — Faces chosen by fit in 2..6; drop, never pad (#53)
- **Decision:** `choose_n_faces` tries k = 2..6 in the planet's own embedding space and keeps the best mean cosine silhouette among counts that pass hard gates: every face ≥ `MIN_FACE_POSTS` (2) posts and ≥ `MIN_FACE_SHARE` (0.05), face centroids below cosine 0.90, and every face at least as tight as its planet. No passing count → `None`, and the planet is not published. If labeling collapses a split below 2 faces (Mixed remarks or alike titles), the next passing count is tried once, then the planet is dropped. A final guard drops any planet outside 2–6 faces before `validate_payload`, which stays strict.
- **Why:** The 2026-10-07 daily run failed validation on a 1-face planet. #43 set the floor to 2 but `choose_n_faces` could still return 1 and post-label merging could collapse faces. Picking the highest k that passed (inertia "gain" always grows with k) also over-split planets into near-duplicate faces. Michael (#53): small minorities are fine, groupings must be tight, and more than one perspective must exist.
- **Alternatives:** Relax the schema to allow 1 face (#32 proposal 4; rejected in #41); pad a second face; keep 1-post faces (a lone remark is not a group).
- **Revisit when:** Production logs show many popular planets dropped for lack of a second face, or LLM labels routinely merge silhouette-chosen faces.

### 2026-10-07 — Label planets lazily and concurrently; section time budget (#53)
- **Decision:** Labeling stops once `catalog_size` planets survive (global and per section); the planet name and briefs are generated only for survivors. With a network label backend, `label_workers` (default 8) planets are labeled concurrently and results are used in rank order. Section solar systems run largest first under `section_budget_minutes` (default 15). One planet or section that raises is logged and skipped.
- **Why:** The 2026-10-07 run took ~2.5 h: ~140 candidate planets × ~8 sequential LLM calls (~1,170 calls at ~7–11 s each). Clustering itself was ~1 min but allocated an n×k×d tensor (8.8 GB peak at 7,447 claims); it now uses an n×k distance form.
- **Alternatives:** Drop LLM briefs for section planets; cache labels across global and section planets; a total LLM-call budget.
- **Revisit when:** DeepInfra rate limits (429) show up in logs, or the job still exceeds ~30 minutes.

### 2026-10-07 — Watch scheduled (cron) workflow runs, not just post-merge deploys
- **Decision:** Factory workers check the latest scheduled workflow runs on the default branch at the start of each session and after merges touching scheduled jobs. A failed run becomes a top-priority bug issue (failing step + log excerpt) and is reported to the human; large duration jumps are flagged.
- **Why:** A daily data job failed and the site silently served stale data; it surfaced only when a human asked about something else. Post-merge deploy watching doesn't cover cron jobs with no PR in flight.
- **Alternatives:** GitHub email notifications only; a separate monitoring bot.
- **Revisit when:** The repo has real alerting on scheduled job failures.

### 2026-10-07 — Model routing table; pin models, cheapest capable first
- **Decision:** Add `MODEL_ROUTING.md`. Workers pick a model at triage from risk class + type of work, pin it on every cloud-agent launch (never Auto), escalate one step at a time, and record the model in the PR body. Cursor Models pool (Composer 2.5, Grok 4.7) first; third-party models only when stuck or for a high-risk second opinion. Other Models exhausted → stay on Cursor Models; Cursor Models exhausted → stop new work and ask the human. Workers never enable on-demand spend.
- **Why:** The Other Models pool hit 100% while Cursor Models sat at 1%, blocking agent launches; model choice was implicit and cost-blind.
- **Alternatives:** Leave everything on Auto; one model for all work.
- **Revisit when:** Plan, pool rules, or model lineup changes.

### 2026-10-07 — Update PR branch onto latest main right before merge; repo setting requires up-to-date branches
- **Decision:** Immediately before any merge (trivial auto-merge, or after the human gate), the worker updates the PR branch onto the latest default branch if it is behind and merges only after required CI is green on that new head commit. PRs are also updated before handing them to the human for review. A clean catch-up keeps prior approval; conflicts or changes to the PR’s own diff/behavior are re-verified and reported to the human (gate re-asked for normal/high). As a second layer, repos enable "Always suggest updating pull request branches" and require branches to be up to date (strict status checks) on the default branch.
- **Why:** PRs were reaching human review, and could be merged, while out of date with main, so CI results no longer described what would actually land.
- **Alternatives:** Rely on the start-of-work sync only; merge queue.
- **Revisit when:** The repo adopts a merge queue or the platform auto-updates branches before merge.

### 2026-10-07 — Bypass merges: verify up-to-date + green by hand
- **Decision:** Factory PRs authored by the owner's account can't get the ruleset's required approval, so workers merge chat-approved and trivial PRs with the admin bypass. Because a bypass skips every rule, including the up-to-date check, the worker first verifies by hand that the branch is 0 commits behind the default branch and all required checks are green on the current head SHA, and uses a merge method the ruleset allows. The review rule and bypass actors stay unchanged.
- **Why:** Keeps the "update onto latest main right before merge" guarantee when the ruleset itself is bypassed.
- **Alternatives:** Remove the review requirement; a separate bot account to approve.
- **Revisit when:** PRs come from an account that can be approved, or a merge queue is adopted.

### 2026-10-07 — Pages follows a successful daily pipeline via workflow_run (#70)
- **Decision:** `pages.yml` triggers on `workflow_run` completion of `Daily Discourse Pipeline`, and the build job runs only when that conclusion is `success` (deploy `needs: build`, so a skip skips the deploy). Checkout stays unset, so a `workflow_run` deploy builds the default branch (`main`), then overlays `public/data.json` from `data-snapshot`. Existing `push`, `workflow_dispatch`, and the `pages` concurrency group stay.
- **Why:** The pipeline pushes `data-snapshot` with `GITHUB_TOKEN`, which does not start `push` workflows, so new snapshots never auto-deployed. `workflow_run` does run after that, and its `GITHUB_REF` is `main`, which is the only branch the `github-pages` environment allows.
- **Alternatives:** A final `gh workflow run` step in `pipeline.yml` (touches the pipeline and needs `actions: write`). A PAT push so the `data-snapshot` push trigger fires (that ref is not allowed to deploy to `github-pages`).
- **Revisit when:** The Pages environment branch policy changes, or the pipeline stops publishing `data-snapshot`.

### 2026-10-07 — Section labels share one pool; ceiling is 20 minutes (#71)
- **Decision:** Section solar systems are ordered by post volume and labeled through one shared pool. The default `label_workers` of 8 stays the global cap and is widened to 12 in-flight calls for sections; any other `label_workers` is the section cap. `section_budget_minutes` defaults to 20. `0` still skips sections and `None` still means the default. Labeling still stops at `catalog_size` survivors per section, and one bad planet or section is logged and skipped.
- **Why:** Run 37696485020 built 4 of 10 sections in 1,052s and skipped the rest with "the section time budget is spent." Sections ran one after another, so partial waves left workers idle. Sharing the pool keeps the biggest sections first if the ceiling hits, and 12 in flight fits the live planet counts inside 20 minutes.
- **Alternatives:** Raise the ceiling to ~35 minutes and keep serial sections; cap each section at 6 planets.
- **Revisit when:** Live logs show HTTP 429s under 12 in-flight calls, or a day still drops sections inside 20 minutes.

### 2026-10-07 — 20-minute section ceiling supersedes the 15-minute default (#71)
- **Decision:** The 15-minute `section_budget_minutes` default in "Label planets lazily and concurrently; section time budget (#53)" is superseded. Section solar systems are ordered by post volume and labeled through one shared pool: 12 calls in flight when `label_workers` is the default 8, and that configured value otherwise (`label_workers` 0 is one at a time). The ceiling default is 20 minutes. `0` still skips sections and `None` still means the default.
- **Why:** The earlier bullet still says 15 minutes. Run 37696485020 published 4 of 10 sections under that serial ceiling. The shared pool and the 20-minute ceiling are the current default.
- **Alternatives:** Editing the older bullet in place.
- **Revisit when:** A live run under the 20-minute ceiling still drops sections, or HTTP 429s show up at 12 in flight.

### 2026-10-07 — Shared pool and 20-minute ceiling supersede the 15-minute section budget (#71)
- **Decision:** This supersedes the earlier entry dated 2026-10-07 headed "Label planets lazily and concurrently; section time budget (#53)" (that entry's `section_budget_minutes` default of 15). Section solar systems are ordered by post volume and labeled through one shared pool: 12 calls in flight when `label_workers` is the default 8, and that configured value otherwise (`label_workers` 0 is one at a time). The ceiling default is 20 minutes. `0` still skips sections and `None` still means the default. Pointer: [2026-10-07 — Label planets lazily and concurrently; section time budget (#53)](#2026-10-07-label-planets-lazily-and-concurrently-section-time-budget-53).
- **Why:** The named entry still records a 15-minute default. Run 37696485020 published 4 of 10 sections under that serial ceiling. The shared pool and the 20-minute ceiling are the current default.
- **Alternatives:** Editing that older entry in place.
- **Revisit when:** A live run under the 20-minute ceiling still drops sections, or HTTP 429s show up at 12 in flight.

### 2026-10-08 — Keep planets that collapse below two faces; record distinctness (#76)
- **Decision:** This supersedes the drop-the-planet rule in [2026-10-07 — Faces chosen by fit in 2..6; drop, never pad (#53)](#2026-10-07-faces-chosen-by-fit-in-26-drop-never-pad-53). `choose_n_faces` still returns `None` when no k in 2..6 passes the silhouette gates, but `split_perspectives` then forces a 2-way cut (residual axis, embedding 2-means, Ward, or TF-IDF 2-means — whichever has the tightest cosine silhouette, then the higher distinctness, then the lower term overlap). Both faces are labeled. If labeling or a same-stance merge would leave fewer than two faces, the pre-collapse faces are kept and alike titles gain a distinguishing term; a last forced cut is labeled with merging turned off. The planet is not dropped for having fewer than two faces. Each published planet carries optional `face_distinctness` in `data.json` (`1 - max centroid cosine`, clipped to 0..1). The schema allows it to be missing. The frontend copies the topic through and does not require the field.
- **Why:** Run 37706379226 published 0 Health planets and 1 Culture and 1 Sports planet because faces collapsed. Michael: that is a weak grouping algorithm, not a topic with one view. Similar faces stay, with a low score, instead of deleting the planet. The offline comparison is in `docs/research/perspective-grouping.md`.
- **Alternatives:** Keep dropping (the #53 rule). Pad a duplicate of the same face with no score. Switch the happy path off silhouette k-means onto Ward, spectral, or an LLM stance pass. Those were measured; silhouette k-means stays when it already passes, because it keeps small tight minorities. LLM opposing-position prompts are a better label, not the daily split: one call per planet would spend the label budget on a step the local cut already does.
- **Revisit when:** A live week shows forced faces that readers cannot tell apart even with the score, or a local cut beats silhouette k-means on distinctness without losing the minority-face cases.

### 2026-10-08 — Split glued different-stories planets instead of dropping them (#78)
- **Decision:** This supersedes the different-stories drop that [2026-10-08 — Keep planets that collapse below two faces; record distinctness (#76)](#2026-10-08-keep-planets-that-collapse-below-two-faces-record-distinctness-76) left in place. That entry stopped dropping a planet for having fewer than two faces. It left the other removal: when `specific_shared_words` is empty, `pipeline/live.py` discarded the candidate ("its faces are different stories"), and a spare group took the slot. A glued candidate is now split into one planet per story. Faces stay in the same story only while they still share a specific subject word; a face with no such word is its own story. Each story then goes through the normal face split (the forced 2-way cut and `face_distinctness` from the entry above). A story of a single post is folded into a neighbour that shares a subject word, or skipped with a log line. The catalog ceiling still applies. The shared section label pool and the 20-minute ceiling are unchanged. `_drop_unshared_planets` does not apply this rule; it still drops a planet that arrives outside 2–6 faces or whose remaining faces have no posts.
- **Why:** Two real topics that clustering glued together were both vanishing. Keeping them as one planet would publish unrelated stories under one name. Dropping them removed both.
- **Alternatives:** Keep dropping the candidate. Publish the glued planet with a low distinctness score. Leave the stories as the glued planet's faces instead of giving each story its own face split.
- **Revisit when:** A live run shows the extra face-label and name calls pushing section labeling past 20 minutes, or a split that readers still experience as one conversation cut in two.

### 2026-10-08 — Do not publish a planet with fewer than five posts (#78)
- **Decision:** This supersedes the single-post fold in [2026-10-08 — Split glued different-stories planets instead of dropping them (#78)](#2026-10-08-split-glued-different-stories-planets-instead-of-dropping-them-78). A published planet needs at least five posts. Approved by Michael on 2026-10-08. Floors of 8 and 10 were measured on the Oct 7 corpus and were not shipped; the comparison is in `docs/research/perspective-grouping.md`. `MIN_PLANET_POSTS` is 5, next to the other grouping floors. `min_planet_posts` in the pipeline config overrides it, and `PERSPECTIVERSE_MIN_PLANET_POSTS` overrides the file. The floor applies to every planet that would be published: a split story, an unsplit planet, and a global topic. A piece under the floor is not published, not glued onto a sibling, and not used to fill a catalog slot. When the post count is already known, the check runs before any face label, name, or brief. If labeling then leaves fewer posts than the floor, the name and the briefs are skipped and the planet is still left out. One INFO line records the section, a label hint, and the post count, and the piece is added to the skip counter the eval harness reports. The catalog ceiling still fills from the remaining candidates in rank order. The shared section label pool and the 20-minute ceiling are unchanged.
- **Why:** Splitting glued stories was going to publish planets a reader would not treat as a topic, including stories of two, three, or four posts.
- **Alternatives:** Keep publishing those small stories, including folding a one-post story into a neighbour. Ship 8 or 10 instead of 5.
- **Revisit when:** A live week shows the floor cutting a conversation readers still wanted, or section labeling goes past 20 minutes.

### 2026-10-08 — Production call costs live on data-snapshot (#80)
- **Decision:** Paid production calls are metered in process and, after a successful run, appended to `costs/ledger.csv` on the `data-snapshot` branch (one row per service and model). `costs/README.md` on that branch is regenerated as an ISO-week table. The pipeline does not commit these files to `main`. `costs/` is not under `public/`, so Pages does not deploy it. DeepInfra dollars are `usage.estimated_cost`. Jev dollars are computed as input tokens × `JEV_USD_PER_MILLION_INPUT_TOKENS` / 1,000,000. That constant is `Decimal("0.042")`, dated 2026-10-08, in `pipeline/costs.py`. Output tokens are free. Posts are the run's `data.json` `total_posts`. Planets are every planet in that file, including section solar systems, counted once per run. The meter is thread-safe. A metering or ledger error is a warning and the snapshot still publishes.
- **Why:** Michael asked for production costs that cost money to stay in the repo as a simple week-over-week table. The snapshot branch already receives one commit per successful run, so the ledger can append there without CI churn on `main` or a fight with the ruleset.
- **Alternatives:** Commit the ledger to `main`. Leave the figures only in Actions logs. Price Jev from a live rate API (the response has token counts, not a dollar amount).
- **Revisit when:** TypeSafe changes the $0.042 per 1M input-token price, or a monthly console bill disagrees with the computed Jev column.

### 2026-10-08 — R2 Standard price, free tier, and the 14-day chart (#80)
- **Decision:** Cloudflare R2 is a third ledger service (`cloudflare-r2`, model `r2-standard`, `cost_source` `computed`). The dated constants in `pipeline/costs.py` are `R2_PRICE_AS_OF = "2026-10-08"`, taken from [Cloudflare's R2 pricing](https://developers.cloudflare.com/r2/pricing/) (page updated 2026-10-01). Standard storage is $0.015 per GB-month, prorated per day as that price ÷ 30. Class A is $4.50 per million requests. Class B is $0.36 per million. Egress is free. One GB is 1e9 bytes, matching the page's 100,000 × 100 KB example. The Standard free tier is 10 GB-month, 1 million Class A, and 10 million Class B per month (egress free). It does not apply to Infrequent Access; the corpus uses Standard. `list_price_usd` is this run's own storage day plus its Class A and Class B counts at those rates. `cost_usd` is the increase in that calendar month's bill above the free tier. Days since the previous R2 row are included at the last known object size, because those days were not in the earlier bill. A later run on the same UTC day replaces that day's size and adds its operations. The weekly table and `costs/daily_spend_14d.svg` use `cost_usd`. When the month's bill is zero, `costs/README.md` says R2 is inside the free tier. Storage bytes are the `Content-Length` from a HEAD of the corpus object after a successful PUT, or the uploaded byte length if that HEAD does not return a length. The bucket is not listed. PUT is Class A. HEAD and GET are Class B, including a 404. HTTP 401 and a request that never returned a response are not counted. A ledger that still has the pre-R2 header is rewritten once: every old row is kept, the new columns are filled, and `list_price_usd` is copied from `cost_usd`. A matching new header is still appended without rewriting earlier bytes. A foreign header is still left untouched. The SVG is regenerated on `data-snapshot` each run. `main` only embeds an absolute raw URL. The pricing page also rounds usage up to the next whole billing unit. These constants follow the Standard worked example, which subtracts the free tier from the exact quantity (990 GB-month × $0.015 = $14.85) and does not apply that rounding.
- **Why:** Michael asked for actual R2 spend in the log and the graph, and for a 14-day chart that does not commit to `main` every day.
- **Alternatives:** List every object in the bucket. Record only the list price and ignore the free tier. Apply the whole-unit rounding. Commit the SVG to `main` on each run.
- **Revisit when:** Cloudflare changes the Standard price or the free tier, a monthly invoice disagrees because of whole-unit rounding, or the bucket holds objects other than the corpus.

### 2026-10-08 — A smaller R2 object is not a credit (#80)
- **Decision:** This adds to [2026-10-08 — R2 Standard price, free tier, and the 14-day chart (#80)](#2026-10-08-r2-standard-price-free-tier-and-the-14-day-chart-80). The month bill is still computed from storage and operations above the free tier. The signed increment can be negative when a later measurement is smaller. The ledger row stores `cost_usd` as `max(0, increment)`. `list_price_usd` stays this run's list price. The weekly table and the chart sum those non-negative amounts, so neither total can go below zero. A same-day rerun that shrinks storage records $0 rather than a credit. If only the SVG fails, the ledger and the table are still published.
- **Why:** Michael wants the table and the chart to show actual spend. A negative row reads as a refund.
- **Alternatives:** Record the negative so the month's rows sum to the month bill. Hold the ledger and the table until the SVG exists.
- **Revisit when:** A monthly invoice needs that credit in order to reconcile.

### 2026-10-08 — Daily pipeline cron at an odd minute (06:17 UTC)
- **Decision:** The Daily Discourse Pipeline schedule is `cron: "17 6 * * *"` (06:17 UTC, 1:17 AM CT during daylight time). The daily health check treats a scheduled run that has not started within about 2 hours of that time as a finding.
- **Why:** GitHub delays or drops scheduled runs when many jobs start at once, and this is worst at :00. The 2026-10-08 06:00 UTC run did not start until 12:25 UTC, about 6.5 hours late.
- **Alternatives:** Stay on `0 6 * * *`. Move the job to a different hour.
- **Revisit when:** A 06:17 UTC run is still delayed by hours, or the about-2-hour start window stops matching how late GitHub actually is.

### 2026-10-08 — A planet may show one clear perspective (#85)
- **Decision:** This supersedes the at-least-two-views requirement in [2026-10-08 — Keep planets that collapse below two faces; record distinctness (#76)](#2026-10-08-keep-planets-that-collapse-below-two-faces-record-distinctness-76). Approved by Michael on 2026-10-08. A planet with only one real perspective publishes that one perspective, with a short note that no clear opposing view was found in this sample, instead of being padded to two with a "Mixed remarks" leftover pile. A second perspective is shown only when it is a genuinely distinct view. Popular topics are still never dropped for having one view. The implementation lands in the #85 PR.
- **Why:** On 2026-10-08, 101 of 220 perspectives (46%) were "Mixed remarks", mostly tiny (median 4 posts), and 29 planets were nothing but Mixed remarks. The padding hid the planet's real view behind filler.
- **Alternatives:** Keep forcing two views. Drop one-view planets.
- **Revisit when:** Readers miss the contrast on one-view planets, or a better stance split finds a real opposing view where we now show one.

### 2026-10-08 — Quality bars for cheaper Jev scoring (#87)
- **Decision:** Michael left the bars to the factory worker on 2026-10-08. A cheaper scoring path (a local claim or section classifier, batching posts per request, or a free pre-filter) replaces a Jev decision only if, on a shadow test against Jev's own answers, it reaches at least 95% agreement on claim versus not-claim, at least 90% agreement on section, and loses no more than 3% of the posts Jev would keep as claims. Below any bar, Jev keeps that decision. A shadow test may spend about $0.03 of Jev (approved by Michael on 2026-10-08).
- **Why:** The 100K-post window must cost about $0.25/day without lowering the quality of the claims and sections Jev decides today.
- **Alternatives:** Require exact parity. Judge by eye on sample planets.
- **Revisit when:** A bar turns out to let visibly worse planets through, or Jev's price or model changes.

### 2026-10-08 — Pushes to main reuse cached labels (#87)
- **Decision:** Approved by Michael on 2026-10-08 (option a). A pipeline run started by a push to `main` still publishes a fresh snapshot right away, but reuses saved LLM labels (planet names, perspective titles and arguments, briefs) for any planet or perspective whose inputs and prompt version have not changed. A change to labeling itself (prompt, sample, or model) bumps the prompt version and pays for a full relabel. The scheduled daily run labels only what is new or changed.
- **Why:** Every push relabeled everything for about $0.10. On 2026-10-08 three runs cost $0.30 on an unchanged corpus.
- **Alternatives:** (b) Only the scheduled run publishes, and pushes do not run the paid pipeline.
- **Revisit when:** Cached labels go stale in a way readers notice, or the cache costs more to keep than it saves.

### 2026-10-08 — Daily spend target $0.25, fallback $0.30 (#87, #27)
- **Decision:** Approved by Michael on 2026-10-08. The target for total production spend (Jev, LLM labeling, and R2) at a 100,000-post window is about $0.25 per day. About $0.30 per day is the accepted fallback if $0.25 cannot be met at the quality bars above.
- **Why:** A 100K corpus should give larger, more natural planets, but not at the roughly $1.70/day the current design would cost.
- **Alternatives:** A 50K-post window at the lower budget.
- **Revisit when:** The cost ledger shows a sustained daily total above $0.30, or prices change.

### 2026-10-08 — Group once; Jev picks the section per planet, not per post (#90, #87)
- **Decision:** Michael approved this as the official plan on 2026-10-08. Each post goes through Jev once, for spam and claim only. The section question and section definitions come out of the per-post call. All claim posts are grouped in one natural (density-based) pass. Each planet then gets one Jev call on its summary and arguments, and Jev picks its section; a planet split between two sections may be listed in both. Planets are ranked by reach within each section, and each section shows its top 10. Each planet is labeled once, and that label is reused in the global and section lists. A section that can't fill 10 slots may be re-grouped on its own as a fallback. Switching over requires a shadow test, inside the approved ~$0.03 Jev budget, showing the planet-level section matches the majority of today's per-post sections for at least 90% of planets.
- **Why:** Per-section re-grouping labels the same stories twice and classifies up to 100K posts by section. Judging a planet by what it actually argues handles mixed-section planets honestly, keeps the same story consistent across views, and cuts Jev section calls from one per post to one per planet (a few hundred a day). This also supports the $0.25/day target.
- **Alternatives:** Re-group each section's posts separately (today's approach). Group once and assign a planet's section by majority vote of its posts' per-post Jev sections.
- **Revisit when:** The shadow test misses the 90% bar, sections can't fill their top 10, or readers find planets in the wrong section.

### 2026-10-08 — A named approval in the factory room is a merge instruction

- **Decision:** When the human approver posts an approval naming a PR (e.g. "approve #88") in the project's factory room or a 1:1 chat with the worker, that message is a direct instruction for the worker to merge that PR on their behalf. The worker records the approval in the PR body, makes sure the branch is 0 behind the default branch with required checks green on the head commit, and merges, without asking for a second confirmation in another chat. Scope is the named PR only; it does not cover follow-ups, other PRs, or approvals relayed by another bot. If a catch-up changes the PR's behavior, the gate is re-asked.
- **Why:** On Perspectiverse #88 the worker asked the approver to repeat an approval from the factory room in a 1:1 chat before it would merge. That duplicate step added friction and no safety: the PR body is the audit trail either way.
- **Alternatives:** Require 1:1 confirmation for every merge (rejected: duplicate step); allow any room member or bot to approve (rejected: only the human approver holds the product gate).
- **Revisit:** If a room ever includes humans who are not approvers, name the approvers explicitly.

### 2026-10-08 — Planets are dense balls, not a formula for k (#85, #32)
- **Decision:** Production embedding clustering keeps dense balls and drops everything else. A fine grid of seeds (about one per `min_cluster_size` posts) only stops two crowds from being glued together before they can be separated. A post farther than cosine 0.50 from its center is peeled. Centers at cosine 0.72 or above are merged as one subject. A ball whose mean cosine is below 0.60 is dropped. A ball smaller than `min_cluster_size` (5, tuned on the 10K corpus) is noise. The grid size is not the group count. Every surviving group is ranked by distinct authors, then by size. The labeler publishes the top `catalog_size` (10) in the global system and in each section. Through 12,000 posts the grid is fit on every post. Above that, centers are fit on a sample of 12,000 and other posts join a center only when they sit inside its ball. The comparison is in `docs/research/natural-grouping.md`.
- **Why:** A formula for the cell count was deciding how many topics existed before the posts were read. About 200 cells at 10K, then a floor of `n // 200`, left 12 candidates and 85.8% of posts as noise. On this embedding a topic is a ball of posts near one center. Single-linkage on mutual reachability, the HDBSCAN distance, was measured and does not separate the week: nearest-neighbor distances inside a topic and between topics are almost the same, so the graph becomes one chain (one group of about 2,800 posts and a handful of specks). The ball count stays near 250–270 at floor 8 when the grid moves from 800 to 1,600 seeds, so the grid is not the answer.
- **Alternatives:** Lower the k-means floor and publish `k = n / floor` cells. Keep single-linkage anyway. Build an n×k distance matrix at 100K.
- **Revisit when:** A 10K week produces only a handful of candidates, the share of posts in a group falls back near 14%, or a 100K run cannot finish the sample-and-assign path in about 10 minutes.

### 2026-10-08 — PRs state what changes in production on merge

- **Decision:** The PR template gains a "What changes in production on merge" section, required for normal and high-risk PRs: what users, live data, or scheduled jobs see differently as soon as the PR merges, which parts stay off, and what would turn them on.
- **Why:** On Perspectiverse #92 the summary said nothing in the daily run would change until a test passed, but a filter and cache with no switch went live on merge and dropped real data. The human gate only means something if the approver knows what goes live.
- **Alternatives:** Rely on the summary (rejected: it was wrong once already); require feature flags for everything (rejected: too heavy for small changes).
- **Revisit:** If the section is routinely boilerplate, fold it into Verify.

### 2026-10-08 — Jev verdict cache and free pre-filter (#87)
- **Decision:** Phases 1 and 2 of #87 are on. Phase 3 is implemented and left off. Every Jev answer (spam, non-claim, and claim) is stored in table `jev_verdicts` inside `live_corpus.db`, the same R2 object the corpus already uses. The key is the post URI. The columns are `spam_score`, `claim_score`, `section`, `model`, `scored_on` (UTC date), and `text_fp` (a 16-hex simhash). Rows older than 14 days are deleted (`scored_on` earlier than today minus 14 days). A post in that window is not sent to Jev again. Pre-filter skips and failed calls are not stored. Claims already in the corpus are backfilled as model `retained` with `claim_score` 1.0, which is not a Jev noul, so a claim that leaves the 7-day window and comes back within 14 days is not scored again. A real Jev row is not overwritten by that backfill. The free pre-filter runs only when Jev itself is on. It drops link-only posts (a URL, and fewer than 3 alphabetic words after the URL is removed), posts under 6 whitespace words, non-English posts (declared `langs` without English, or a local function-word / non-Latin check), and near-exact duplicates of an already-scored post (64-bit simhash; Hamming distance at most 3 when both sides have at least 8 tokens, otherwise only an identical hash). Phase 3 (`jev_batch`, default false; env `PERSPECTIVERSE_JEV_BATCH`) packs about 25 posts into one TypeSafe `systemone` request: section definitions once in `state`, spam folded into the claim's false criteria, and the section question asked only for claims. `scripts/jev_shadow_test.py` compares the two shapes and stops at $0.03. It was not run in this change.
- **Why:** Non-claims were discarded, so a later top-up scored them again. On the 10,000 Jev-approved claims in the 2026-10-08 corpus (Actions run 37789244791), the shipped pre-filter drops 269 claims (2.69%): 185 under 6 words, 75 non-English, 1 link-only, and 8 near-duplicates. That is inside the 3% bar. The same checks at a floor of 8 words dropped 465 (4.65%), and at 7 words dropped 357 (3.57%). A 1,000-row insert of corpus-length URIs (70 characters) grew the SQLite file by about 229 bytes per row. At the phase-2 scoring rate (new claims divided by a 35% yield) that is about 13 MB over 14 days at a 10K window and about 130 MB at a 100K window, inside the 10 GB R2 free tier, on the same PUT.
- **Alternatives:** A second R2 object. An 8-word floor. Token-set or 12-token-prefix duplicates. Switching phase 3 on before a shadow test clears the bars.
- **Revisit when:** A shadow test clears claim agreement ≥ 95%, section agreement ≥ 90%, and claims lost ≤ 3%, or a later corpus loses more than 3% of claims to this pre-filter.

### 2026-10-08 — Batched Jev is spam and claim only; section moves to the planet (#90, #87)
- **Decision:** This supersedes the phase-3 request shape in [2026-10-08 — Jev verdict cache and free pre-filter (#87)](#2026-10-08-jev-verdict-cache-and-free-pre-filter-87). The per-post call that ships today still asks spam, section, and claim. The batched request (`jev_batch`, default false) asks spam and claim only. It does not send the section question or `SECTION_CRITERIA`. A cached `section` may be null when the call did not ask. The planet-level section call is not in the live pipeline. `scripts/jev_shadow_test.py --planets` can score it later, inside the same $0.03 cap, against the majority of the member posts' existing per-post sections (bar ≥ 90%). The post shadow test reports claim agreement (≥ 95%) and claims lost (≤ 3%). The projection for batched spam+claim plus one section call per planet uses 103 tokens per scored post (the #87 77-token batch with a second short question: 280/25 + 40 + 26×2) and 490 tokens per planet (280 overhead + 170 of `SECTION_CRITERIA` + 40 of summary) for 300 planets a day, at both the 10K and 100K windows.
- **Why:** #90, approved by Michael on 2026-10-08, takes the section question off the per-post prompt and asks it once per planet after grouping. That live call lands in #90, after #85. This change only updates the switched-off batch, the shadow test, and the projection.
- **Alternatives:** Leave the batch asking a section for each claim. Build the planet call in this PR.
- **Revisit when:** #90 lands the planet call, or a shadow test misses the 95% claim bar, the 3% claims-lost bar, or the 90% planet-section bar.

### 2026-10-09 — Daily run freshness: GitHub-only scheduling, deadline flag

- **Decision:** Michael decided scheduling stays inside GitHub Actions because it is free, with no outside scheduler (it adds a dependency on another system). The primary cron stays at `17 6 * * *` UTC (about 1:17 AM CT). #97 adds a guarded backup cron at `17 8` UTC that no-ops if today's scheduled or manual run already succeeded on `main`; both share the `discourse-pipeline` concurrency group. GitHub started scheduled runs 4.5–7 hours late all week, so late starts are expected and not flagged. The daily check flags only when no successful run on `main` has finished by 10 AM CT. This replaces the earlier "not started within 2 hours" rule.
- **Why:** Free, no extra dependency, and data fresh by late morning is good enough.
- **Alternatives:** Outside scheduler calling the manual trigger (rejected: extra dependency); keep the 2-hour late-start flag (rejected: noise after a week of multi-hour delays).
- **Revisit when:** A job truly needs on-time runs, reconsider an outside trigger for that job only.

### 2026-10-09 — Cloud agent evidence before approving high-risk labeling or grouping
- **Decision:** Michael (2026-10-09): PRs that change labeling or grouping in ways that could alter the public snapshot must include real before-and-after output from a cloud agent run (not mocked fixtures alone) before Michael approves merge. That evidence run must not publish: no R2 upload, no push to `data-snapshot`, and no GitHub Pages deploy. Secret names available to cloud agents are listed in `.factory/DOCS.md` (names only).
- **Why:** Grouping and label changes are hard to review from diffs alone; a paid or corpus-backed run catches regressions before they hit readers.
- **Alternatives:** Review-only on unit tests; mandatory full daily pipeline on every PR.
- **Revisit when:** Automated eval gates reliably match live quality bars without a human spot-check run.

### 2026-10-09 — Batched Jev stays off; the shadow test failed claims (#87, #92)
- **Decision:** `jev_batch` stays false. The shadow test of the batched spam-and-claim request failed the claim bar, so the live path remains one post per request (spam, section, and claim). The verdict cache and the free pre-filter stay on. The planet-level section call is still #90 and is not in this pipeline.
- **Why:** A cheaper request replaces a Jev decision only when the shadow test clears the bars. This one did not, on claims.
- **Alternatives:** Turn `jev_batch` on anyway. Remove the batched request.
- **Revisit when:** A later shadow test clears claim agreement ≥ 95% and claims lost ≤ 3%.

### 2026-10-09 — Acceptance includes the original ask's metric
- **Decision:** Normal and high PRs state the success metric from the original request (baseline, target, measured or projected value) and the post-merge check reports it. Proxy checks alone don't make a PR done.
- **Why:** On Perspectiverse, a grouping PR passed its own checks (fewer filler faces, labeling time) and shipped, but the owner's actual complaint (top planets too small) got worse: 297 to 165 posts.
- **Alternatives:** Trust proxy metrics (rejected: this miss).
- **Revisit:** If the metric can't be measured pre-merge, say so and make the post-merge check mandatory.

### 2026-10-09 — Roles: Factory Manager (renamed from factory worker) and an optional Giver
- **Decision:** The repo's coordinating bot is the **factory manager** (previously "factory worker"); child cloud agents are the **workers**. Add a recommended **giver** role per repo (`skills/giver.md`): asks ledger as a pinned issue, decision drafts for the manager to commit, healthy challenge, daily digest; never builds, merges, approves, or spends. Earlier entries that say "factory worker" mean the factory manager.
- **Why:** On Perspectiverse the coordinating bot spent most of its effort facilitating, and the owner wanted dedicated memory of asks and decisions plus a challenger; a grouping PR shipped that passed its checks but missed the owner's actual ask.
- **Alternatives:** Keep one bot for everything (rejected: overloaded memory); have the cross-repo methodology bot do it (rejected: its memory spans repos and should stay generic).
- **Revisit:** If the giver adds noise without catching misses after two weeks, drop it to digest-only.

### 2026-10-09 — #104 done bar: Michael confirmed size bars
- **Decision:** Michael confirmed size bars (top planet ≥500, top-10 coverage ≥30%, noise ≤25%, World/Politics lead ≥100, Politics coverage ≥25%, no duplicate faces, labeling <1,000s, coherence check). Diagnosis showed no coherent 500-post story exists at 10K posts; the bar is under review with Michael.
- **Why:** #104 needs explicit acceptance numbers before grouping changes ship; the diagnosis prevents chasing an impossible bar on the current corpus size.
- **Alternatives:** Ship grouping changes without the bar; lower the top-planet floor without owner sign-off.
- **Revisit when:** Michael confirms revised bars or the corpus window grows enough to support a 500-post top planet.

### 2026-10-09 — Daily production cost cap at 100K posts (#87, #27)
- **Decision:** Approved by Michael on 2026-10-09. Total production spend (Jev, LLM labeling, and R2) at a 100,000-post window must stay under $0.50 per day; lower is better. This supersedes the $0.30-per-day accepted fallback as a hard ceiling in [2026-10-08 — Daily spend target $0.25, fallback $0.30 (#87, #27)](#2026-10-08-daily-spend-target-025-fallback-030-87-27). About $0.25 per day remains the target and about $0.30 remains an aspiration, not a cap.
- **Why:** A 100K corpus should scale without the roughly $1.70/day the pre-#87 design implied, while leaving headroom above the earlier $0.25–$0.30 figures when quality bars require it.
- **Alternatives:** Keep $0.30 as the hard ceiling; shrink the corpus window instead of raising the cap.
- **Revisit when:** The cost ledger shows a sustained daily total above $0.50 at 100K, or prices change.

### 2026-10-09 — #104: fix missing posts (approved)
- **Decision:** Michael on 2026-10-09: "Fix missing posts - yes." The factory builds the fix: restore dropped posts, attach strays, fold split-offs, and address duplicate faces (#103). Each change on the #104 PR shows before-and-after evidence.
- **Why:** Popular stories today land incomplete on their planets (for example Ukraine at roughly 108 of ~380 posts on the live site).
- **Alternatives:** Accept smaller planets as correct grouping; change only labeling.
- **Revisit when:** The attachment-recall bar below is met on the fixed keyword/labeled story sample.

### 2026-10-09 — #104 done bar: attachment recall replaces the 500-post floor
- **Decision:** This supersedes the absolute top-planet ≥500 bar in [2026-10-09 — #104 done bar: Michael confirmed size bars](#2026-10-09-104-done-bar-michael-confirmed-size-bars). Michael on 2026-10-09 (revised 10:38 AM): for truly popular stuff with a lot of posts, posts must properly attach to the right planet and the planet must have all the right ones attached. The done bar is **attachment recall**: for each story with ≥100 posts (story size counted on a fixed keyword/labeled sample, set before the change, independent of grouping code), ≥80% of that story's posts land on its planet, with the coherence check and without gluing separate stories ([2026-10-08 — Split glued different-stories planets instead of dropping them (#78)](#2026-10-08-split-glued-different-stories-planets-instead-of-dropping-them-78); [2026-10-08 — Do not publish a planet with fewer than five posts (#78)](#2026-10-08-do-not-publish-a-planet-with-fewer-than-five-posts-78) / #77/#79). Still in force unless Michael says otherwise: top-10 coverage ≥30%, noise ≤25%, Politics coverage ≥25%, World/Politics lead ≥100, no duplicate faces (#103), no Mixed remarks, labeling <1,000s.
- **Why:** At a 10K window no coherent 500-post story exists; the owner cares that high-volume stories are whole and on the right planet, not a single arbitrary size floor.
- **Alternatives:** Keep the ≥500 top-planet bar; judge only by top-10 coverage and noise.
- **Revisit when:** Michael changes the recall threshold or story sample, or the corpus window makes a size floor meaningful again.

### 2026-10-09 — #90 cluster-once (PR #102) parked
- **Decision:** #90 and PR #102 stay parked. Cluster-once does not ship until Jetstream speed headroom is reclaimed from the label cache path in #87 first.
- **Why:** Paid testing put section labeling at 1,287s (above the 1,200s ceiling), with 80 failed calls and 72.9% section agreement — below the quality bars for replacing today's per-post section path.
- **Alternatives:** Merge #102 and accept slower or weaker section labeling; drop section solar systems.
- **Revisit when:** Label-cache savings show up in live runs and a retest clears section agreement and the labeling-time bar.

### 2026-10-09 — Room voice: Factory Manager speaks for Michael
- **Decision:** In the project's factory room, the Factory Manager is Michael's one voice. The Giver tracks quietly on pinned issue #106 (Asks ledger) and challenges the Manager when plans, status, or done claims drift from the ledger or agreed bars. This narrows [2026-10-09 — Roles: Factory Manager (renamed from factory worker) and an optional Giver](#2026-10-09-roles-factory-manager-renamed-from-factory-worker-and-an-optional-giver) to room behavior; the Manager still commits `DECISIONS.md`.
- **Why:** Michael asked for a single coordinating voice in the room while keeping durable memory and challenge off the main thread.
- **Alternatives:** Owner speaks directly in the room for every update; Giver speaks in the room by default.
- **Revisit when:** The Giver's challenge catches misses without adding room noise, or Michael wants a different split.

### 2026-10-09 — Correction: "#90 / PR #102 parked" attribution
- **Decision:** Correction to the 2026-10-09 entry "#90 / PR #102 parked": that was the Factory Manager's own sequencing call, not Michael's decision.
- **Decided by:** Factory Manager
- **Basis:** Michael set the order (grouping quality first, then Jetstream), and the paid test on #102 showed 1,287s section labeling (over the 1,200s ceiling), 80 failed calls, and 72.9% section agreement.
- **Revisit when:** Michael wants #90 prioritized.

### 2026-10-09 — Same-story attach, fold, restore, and post-relabel title merge (#104, #103)
- **Decision:** Implement the approved missing-post fix without a transitive merge. A noise post joins the nearest planet of at least 20 posts only when its cosine to that planet's original center is at least 0.42 and the post contains that planet's top subject stem. A smaller planet folds into one larger planet only when the cosine is at least 0.55 and at least 60% of its posts contain that same top stem. A secondary stem such as "russia" on a Ukraine planet is not enough by itself. A much longer token (a place name or hashtag) does not cancel the top stem; a stem only a character or two longer ("zionism" against "israel") is a different subject and stays off. Centers and stems are fixed before either step, and a planet that is folding is not a parent, so nothing chains. A face the claim gate drops gives a post back when the post matches that face's story stems, including a stem that travels with the top stem, so a Ukraine post is not lost just because the surviving face says "Russia" more often. After the wide relabel, faces on one planet whose titles `titles_alike` already treats as the same are merged. `titles_alike` is unchanged, so "Iran War" and "Iran Conflict" stay distinct. The author cap is not undone. The 0.72 center merge, 0.50 peel, and 0.60 mean gate are unchanged.
- **Why:** The face gate cut same-war posts off Ukraine (159 to 108) and Epstein (47 to 21), and the same story was split across neighboring planets. A transitive merge at 0.62 glued separate stories.
- **Alternatives:** Transitive merge at cosine 0.62 (rejected: it glues distinct stories). Loosening `titles_alike` (rejected: an existing test keeps "Iran War" and "Iran Conflict" apart).
- **Revisit when:** A fold sample fails the one-story check, or the fixed story reference shows recall can rise without lowering the cosine gates.

### 2026-10-09 — Do not publish a labeling-failure regression (#107)
- **Decision:** A daily run keeps the live `data.json` when the new snapshot is degraded by DeepInfra distress. Distress means final failures are over 5% of labeling calls, or retried attempts plus final failures are over 5% of calls (`calls` is every HTTP attempt). Exactly 5% does not count. Hold if either: (1) section planets fell by more than the larger of 3 and 5% of the live section-planet count, rounded up (live 98 → margin 5, so 92 or fewer holds); or (2) the wide face relabel was left unfinished in a strict majority of sections that queued one (at least two sections). A planet drop or a relabel skip without distress still publishes, including a real day that simply has fewer planets. A missing live snapshot, a missing label report, or a guard error publishes (fail open). The workflow still records the cost ledger, then fails the publish step so Pages does not deploy the degraded file. Each run logs 429, 5xx, timeout, and other separately for retried attempts and for final failures. Final failures over 5% also print a warning. HTTP 429, 5xx, and timeouts retry twice (2s, then 6s); a retry that would pass the section ceiling is skipped, and a timeout retry needs another 60s inside that ceiling. `failed_calls` stays the mixed count; `retried_calls` and `final_failures` are the split. Older ledger rows store 0 in the new columns.
- **Why:** Run 37946621071 published 90 section planets and skipped every section's face relabel after 86 failed DeepInfra calls, over the 1,200s ceiling. A clean re-run (37954827855) on the same corpus took 823s, had 8 failures, and published 97 section planets. The ledger mixed retries with final failures, and the log had no error type.
- **Alternatives:** Always publish. Hold on any drop in section planets (rejected: a quiet news day must still publish). Fail closed when the live file or the label report is missing (rejected: that sticks the site on a guard bug).
- **Revisit when:** A real quiet day is held, or a failure-driven drop still replaces the live snapshot.

### 2026-10-09 — Paid labeling tests must not overlap the daily pipeline (#107)
- **Decision:** Cloud-agent paid labeling tests must not run while a Daily Discourse Pipeline run is queued or in progress. They share `OPENAI_API_KEY`. Before spending, run `python scripts/check_pipeline_overlap.py` (exit 0 clear, exit 2 wait, exit 3 do not start). The check uses the GitHub API only.
- **Why:** The 86 failures on run 37946621071 are consistent with a concurrent paid test (#90 / PR #102) hitting the same key. A clean re-run with nothing else on the key dropped to 8 failures. The workflow concurrency group does not see a cloud agent.
- **Alternatives:** A second DeepInfra key. Rely on the Actions concurrency group alone.
- **Revisit when:** Labeling uses a key the daily pipeline does not use.

### 2026-10-10 One face only when no real second stance exists
- **Decision:** A planet shows a single face only when a real search finds no second stance of meaningful size. One face is never the default just because it is easiest or lowest-error. The hand-checked stance sample includes the planets that currently show one face (Gaza, Abolish ICE, MAGA Fails, Labour) and measures how often the pipeline misses a real second side.
- **Open:** the size threshold (proposed: about 10% of the planet's posts). It is confirmed by Michael once the stance numbers are in, before anything is built.
- **Supersedes:** the 10/9 reading that the 48 one-face planets after #94 were genuinely one-view. That count is to be re-checked against the stance sample.
- **Decided by:** Michael, 10/10 11:15 AM: "I am ok with one face if that's the reality, but my gut tells me we are not doing a good job of finding the multiple distinct perspectives so we shouldn't just opt for 1 face cause it's the easiest and lowest error."

### 2026-10-10 Improve PR over PR
- **Decision:** A partial improvement may merge when it beats main on numbers measured the same way, the same day. Its PR still reports every bar on the parent issue as pass or fail, and the parent issue stays open until its own done bar is met. First applied to #114 (top-10 coverage 5.9% to 8.1%, Politics coverage 4.5% to 9.2%, noise 38.6% to 35.7%; 5 of 9 #104 bars still fail).
- **Decided by:** Michael, 10/10 11:19 AM: "Feel free to merge 114. Just steadily improve the project PR over PR."

### 2026-10-10 #118 tracked under #104
- **Decision:** #118 ("Separatism" puts Canadian separatism and US–Canada threats on one planet) is a coherence failure and is tracked under #104 next to the Gaza and Zionism-motion mix, not under the face fix.
- **Decided by:** Giver flagged it; the Factory Manager made the sequencing call, 10/10 11:12 AM.

### 2026-10-10 — Publish guard runs from main's copy after the data-snapshot checkout (#130)
- **Decision:** The publish step copies `pipeline/publish_guard.py` to `/tmp` while the worktree is still main, checks out `data-snapshot`, then runs that copy by path. Exit 10 still keeps the live `data.json`. A crash while the guard is evaluating still publishes (fail open). If the copy is missing, or Python cannot load the module, the step emits `::warning::Publish guard could not run` and publishes (fail open).
- **Why:** Runs 38066451782 and 38067170954 called `python -m pipeline.publish_guard` after the checkout. `data-snapshot` has no `publish_guard.py`, so Python exited 1 and every run failed open. A degraded day would have been published. #115's tests imported the module from a main checkout and never ran the publish step.
- **Alternatives:** Evaluate before switching branches (rejected: the step's job is to compare the live file that exists only after checkout). Vendor the module onto `data-snapshot` (rejected: that branch is snapshot data, not pipeline code).
- **Revisit when:** `data-snapshot` starts carrying the pipeline package, or the guard grows imports that a single-file copy cannot satisfy.

### 2026-10-11 Face fix may be built before the threshold is picked
- **Decision:** The face fix (#129) may be built and measured as a draft before Michael picks the one-face threshold. The threshold stays a setting. #129 does not merge until Michael picks 5%, 10% or 15% from side-by-side Gaza and Labour numbers, counted on the sample and on the whole planet, with the count the fix uses stated.
- **Amends:** the 2026-10-10 "One face only when no real second stance exists" entry, whose line said the threshold is confirmed "before anything is built."
- **Decided by:** inferred from Michael's blanket approval, 2026-10-11 ~11:18 AM CT: "You have my approval on all open PRs." He did not answer the draft-first question directly. Per the blanket-approval rule, that approval covers only the PRs ready at the time (#137, #120, #121, #122), not #129's merge or its threshold. Drafted by the Giver (#106).

### 2026-10-11 One-face threshold is 10%
- **Decision:** The face fix (#129) adds an opposing face when at least 10% of a sample (up to 100 posts on big planets) takes the other side, judged by Llama 3.3 70B. A failed check shows readers "Perspectives still being analyzed" and is counted in the run log and cost report, never shown as "no opposing view found."
- **Why:** Matches Michael's push not to default to one face. 5% risks thin second faces. Gaza sits near the line and will vary with the news; Labour gets two faces at any setting.
- **Revisit when:** the first week of daily runs shows any failed checks, or Gaza flips often enough to bother readers.
- **Decided by:** Michael, 10/11 2:06 PM (Manager and Giver recommended 10%).

### 2026-10-11 A merge-triggered run counts as the day's run only after 6 AM CT
- **Decision (#132):** A successful merge-triggered pipeline run counts as the day's run, so the scheduled run skips, only if it finished after 6 AM CT. Earlier merge runs still let the scheduled run go.
- **Why:** Avoids paying twice for morning merges (about $0.10 per double run) without serving 2 AM data all day.
- **Decided by:** Michael, 10/11 2:06 PM (option proposed by the Giver, recommended by the Manager).

### 2026-10-11 Wording amendment — merge run counts only after 6 AM CT (#132)
- **Wording fix (not a new decision):** A merge-triggered run counts as the day's run if it finished at or after 6:00 AM CT, matching `pipeline/schedule_guard.py`.
- **Decided by:** Michael (rule); wording fix requested by the Giver.

### 2026-10-11 Face fix keeps the coherence check
**Decision (Michael, "I approve whatever y'all recommend", on the Manager's and the Giver's shared pick):** the face fix (#129) keeps the coherence check. A minority side at 10% or more becomes its own face only if the model also judges it a single nameable claim. A blocked side never becomes a face. The planet keeps its faces from before the pass, readers see "Perspectives still being analyzed", and the block is counted in the run log separately from other failed checks.
**Sample size:** planets under 100 posts sample 40, and bigger planets sample 100. Production uses a fixed seed.
**Evidence:** three runs with different samples had 0 failed checks and 4 to 6 of the top 10 with two faces. All 4 blocked sides were same-side or news duplicates ([#129 comment](https://github.com/Data-Science-Link/perspectiverse/pull/129#issuecomment-6113539335)).
**Known gaps, tracked in #141:** same-side posts counted as opposing, face counts that change with the sample (Gaza, Trump Iran War), and the reader wording when the check works but there's no other side.
**Amends:** "2026-10-11 One-face threshold is 10%".

### 2026-10-11 Michael's standing approval for outstanding and in-queue work
**Decision (Michael, in the room, 2026-10-11):** "If y'all need approval from me for anything outstanding - you have my approval. Also please proceed with using your judgement."

**What it covers:** product-gate approval for PRs on the current queue: #90 (label-once), #141 (stance counting), #104 (grouping), and the 2-day paid Jetstream readiness run (#87). The Manager may merge these once a different model's review passes, CI is green on the head commit, the branch is 0 behind main, and the before-and-after numbers on the same data show the change is no worse than main. The Manager posts those numbers in the room before merging but does not wait for a reply. The PR body records "Human reviewed before merge: standing approval, Michael, 2026-10-11" and links this entry.

**Still comes back to Michael first, even under this approval:**
- anything that would push daily production cost past the $0.50 target
- a new kind of change to what readers see
- anything a liability gate covers: workflow or CI permissions, secrets, licensing, and public claims
- turning on on-demand spend (never allowed without him)

**Unchanged:** the risk-class rules, model routing, up-to-date-before-merge, and the rule that each issue stays open until its own done bar is met.

**Amends:** "Room approval = merge instruction" (2026-10-08). That rule required Michael to name each PR. This entry lets the Manager merge the queued items above without a named approval.

**Scope and revocation:** Michael can narrow or revoke this at any time with a message in the room. Revoking takes effect immediately and applies to anything not yet merged.

### 2026-10-11 Standing approval narrowed to today's drafts and PRs
**Decision (Michael, in the room, 2026-10-11):** "Sounds good - my approval is for anything in draft or PR state already today."

**What it covers:** only PRs that were open (draft or ready) on 2026-10-11. As of 5:13 PM CT those are:
- #142, "Label each planet once and reuse it in every section" (#90), draft
- #102, "Group once and label once; keep sections on the post majority" (#90), draft

Merge conditions are unchanged from the #143 entry: a review by a different model passes, CI is green on the head commit, the branch is 0 behind main, and before-and-after numbers on the same data show the change is no worse than main. The Manager posts those numbers in the room before merging.

**Not covered (needs Michael's named approval when ready):** #141 (stance counting), #104 (grouping), the 2-day paid Jetstream readiness run (#87), and any PR opened after today.

**Still comes back to Michael first, even for covered PRs:** daily cost past the $0.50 target, a new kind of change to what readers see, and liability gates (workflow or CI permissions, secrets, licensing, and public claims).

**Supersedes:** the 2026-10-11 standing-approval entry in #143, which listed #141, #104 and the Jetstream run as covered.

### 2026-10-12 — 8-post floor for generic catch-all fragments (#147, Part of #104)
- **Decision:** A generic catch-all fragment under 8 posts is held out of the catalog. It is not published and it is not glued onto another planet. Specific named stories keep the 5-post minimum from #79 (`MIN_PLANET_POSTS = 5` in `pipeline/grouping.py`). The 8-post floor does not apply to every planet. It supersedes #79 only for generic fragments.
- **Decided by:** Michael, in the room, 2026-10-12, 8:07 AM CT: "Approve 147. Ok with 8 post".
- **Why:** Gluing thin generic scraps (AI Concerns, Use, Dangers, Rights) onto a neighbor joined different stories. Holding them below 8 posts keeps those scraps out. A specific stem still publishes at 5 posts. 191 AI leftover posts remain, so #104 stays open. The 10-planet catalog cap left out 5 planets on run 1 and 6 planets on run 2.
- **Alternatives:** An 8-post floor for every planet (floors of 8 and 10 were measured for #79 and not shipped). Glue every thin generic fragment onto a neighbor. Keep the 5-post floor for generic fragments too.
- **Revisit when:** The 191 AI leftovers have a published home, the 10-planet cap stops leaving 5–6 drafted planets out, or a generic fragment of 5–7 posts is a real story readers should see.

A fragment counts as generic only inside `_collapse_thin_fragments` (`pipeline/label.py`). That function holds a bucket when both are true: `len(indexes) < _THIN_FRAGMENT_POSTS` (`_THIN_FRAGMENT_POSTS = 8`) and `_fragment_bucket(posts, stem, indexes)` is true. Otherwise the bucket is kept.

`_fragment_bucket` is true when any of these is true: `_fragment_stem(stem)` is true, `salient_terms` of the bucket texts (limit 6) is empty, or every salient term is a `_surface_fragment`.

`_fragment_stem(stem)` is true when `stem` or `_stem_key(stem)` is in `_generic_stem_keys()`. That set is every word in `_GENERIC_BUCKET_WORDS | _WEAK_TITLE_WORDS`, plus `subject_stem(word)` and `_stem_key` of that stem.

`_surface_fragment(term)` is true when the lowercased word is 3 characters or shorter, or the word is in `_GENERIC_BUCKET_WORDS` or `_WEAK_TITLE_WORDS`, or `_fragment_stem(subject_stem(word))` is true.

A bucket that fails `_fragment_bucket` is not a generic fragment. It still publishes at `MIN_PLANET_POSTS` (5). Copyright, book, Country, and GDP per capita are that case.

### 2026-10-12 — Giver challenges priorities; manager may decline checks; end-of-day summary
- **Decision:** Giver asks "is this the right next thing?" once per issue; manager may decline a check with a reason; manager adds a short end-of-day summary on top of in-room status checks. No separate chief-of-staff/strategy bot for now.
- **Decided by:** owner (Michael, 2026-10-12: "New coordination rules work for me")
- **Why:** challenge was all rigor, little direction; manager agreed by default; owner had to dig for what needed him.
- **Revisit when:** after about a week, if priorities still aren't getting challenged, add a strategy seat.

### 2026-10-12 — Hard spend cap: warn $0.50/day, stop $1/day, keep yesterday's edition (#148)
- **Decision:** The daily pipeline warns when paid spend for the UTC day reaches $0.50 (a log line and a GitHub Actions `::warning` annotation) and hard-stops at $1.00. The stop exits before publish. Yesterday's edition stays: `public/data.json` on `data-snapshot` is not replaced, and Pages does not deploy. The total counts every paid call — labeling, Jev, and top-ups — across all runs that UTC day, including push-triggered and duplicate scheduled runs. A stopped run may append its cost rows so the next run the same day counts them; that commit does not change the edition file.
- **Decided by:** Michael, 2026-10-12 8:44 AM CT (Option A)
- **Why:** Nothing stopped a run once spend passed the $0.50 target. The 2026-10-12 readiness test reached $0.812 and would have been able to publish. Later runs the same day, including a push and a second scheduled slot, have to see the dollars already spent.
- **Alternatives:** B: publish a partial edition, rejected. Readers would get a fresh but incomplete sky. Keeping yesterday's edition is the safer failure.
- **Revisit:** When stopped days are common enough that a partial edition is worth the quality trade, or when prices change what $0.50 and $1.00 mean.

### 2026-10-12 — Stance split keeps one face unless the minority claim is in the posts (#151)
- **Decision:** A one-face planet stays one face unless both are true: `second.stance` is the pole of the posts that would move, and a claim word from `second.title` or `second.summary` appears with the same polarity in about 40% of those posts. The 40% bar is the existing coverage rule (at least two posts, and at least 40%). Subject words and short title-topic terms (ICE, US, AI, and the planet subject) are not claim words. The check is local. It does not add a model call. A miss is the same blocked second side as a model `coherent: false`: pre-pass faces stay, and the planet is marked second side not coherent.
- **Decided by:** owner, via the #151 build task (2026-10-12), which specified this rule. Drafted from issue comment 6127945725.
- **Why:** `split_second_stance` copied `second.title` onto the minority and set `stance_locked`, so the wide relabel and the shared-claim drop never saw it. On 2026-10-12 that published 18 Abolish ICE posts under "ICE Has Role".
- **Alternatives:** Another model call to confirm the title. Dropping `stance_locked` so a later relabel can rewrite the face (spends a call, and the bad title can still publish).
- **Revisit when:** A real minority stays on one face because its posts do not repeat a title word, or a false face still publishes on a shared stem.

### 2026-10-12 — A stance claim word has to distinguish the minority (#151)
- **Decision:** A summary word is not a claim word for `second_claim_grounded` when it is a topic noun of the planet or the majority face. That is a planet top term, a word in the majority face's title or summary, or a word in about 40% of the majority face's posts (at least two). A word in the minority title is the claim and still counts, including a three-letter title word such as "war". Subject words and short title-topic terms stay excluded. The check stays local. It does not add a model call. A miss is still a blocked second side.
- **Decided by:** owner, via the #151 follow-up after PR #153 (2026-10-12). Drafted from the hand check on that PR.
- **Why:** "Biological Differences" stayed split because the summary word "athletes" is the shared topic of the Trans Athletes face, not the claim that those posts have a competitive advantage.
- **Alternatives:** Another model call to confirm the title. Dropping every word that also appears in the majority face, including the minority title (that would drop a real "not genocide" or "anti war" claim).
- **Revisit when:** A real minority stays on one face because its posts only repeat a word the majority face also uses in its title.

### 2026-10-12 — Room merges from a named approval (amends 2026-10-08)
- **Decision:** Room merges (Michael, 2026-10-12, amends 2026-10-08): when Michael approves a PR by name in the Perspectiverse Factory room, the Manager merges it from the room. Michael doesn't need to repeat the approval in a 1:1 chat. This covers only the PRs he names. Normal and high-risk PRs still wait for his OK on each one. All other merge conditions stay the same: PR body updated, 0 commits behind main, checks green on the head commit, and a regular merge commit.
- **Decided by:** Michael, 2026-10-12: "Yes this is correct."
- **Why:** The 2026-10-08 entry "A named approval in the factory room is a merge instruction" still left a worker asking Michael to repeat a room approval in a 1:1 chat. This records the narrow reading he confirmed: a named approval in the Perspectiverse Factory room is the merge instruction for that PR.
- **Amends:** "A named approval in the factory room is a merge instruction" (2026-10-08).
- **Revisit when:** Michael widens this past the PRs he names, or a named room approval is merged without the other conditions.

### 2026-10-12 — Jev repeats reuse a stored verdict, and the cache file is capped (#87, #27)
- **Decision:** A post is a Jev cache hit when its URI is already in `jev_verdicts`, or when its normalized-text fingerprint matches a stored verdict, and the row's model/prompt version is the one this run would ask for (`JEV_MODEL` or `jev-latest`, plus a hash of the spam, section, and claim questions). The hit reuses spam, claim, and section. It is not a second paid call, and it is not a pre-filter drop. A model change or a question-text change does not reuse the old row. Posts that already have a section stay dedup skips and are not counted as hits. The table still expires after 14 days, and it is also capped at 320,000 rows and 80 MB (oldest `scored_on` first). Each Actions run restores and saves `pipeline/data/jev_verdict_cache.sqlite`. The corpus database remains the other copy, via R2.
- **Why:** On 2026-10-10, 2026-10-11, and 2026-10-12, `jev_cache_hits` was 0 while dedup skips were about 7,064 on the run that fetched. The table was on disk (the Oct 12 artifact has 27,327 rows from Oct 10–12, and 0 of 8,721 paid URIs were already in it). Cached URIs were removed from the fetch before the lookup, and an exact text match was dropped as a duplicate instead of reused. A fresh runner that did not get the R2 table would score those posts again.
- **Revisit when:** The 320,000-row cap starts evicting verdicts that are still inside the 7-day window, or a measured week of Jetstream shows a text-repeat rate worth a looser match than an exact fingerprint.

## 2026-10-12 — Complexity rating required before model choice
- **Decision:** Every issue gets a written complexity rating (simple / standard / complex + reason) and a pinned model before any cloud-agent launch, recorded on the issue and PR body. Complex work uses `grok-4.7`; unpinned launches are stopped and relaunched.
- **Why:** Owner asked to make sure task complexity is evaluated; a launch went out unpinned and some trivial work ran on Fast mode.
- **Alternatives:** Leave routing as guidance only (rejected: it slipped).
- **Decided by:** Owner, in the factory room.
- **Revisit:** After two weeks of PR bodies, check ratings matched the outcome.

## 2026-10-12 — Complexity uses simple/standard/complex, separate from risk
- **Decision:** Complexity ratings use simple / standard / complex (they pick the model). Risk class keeps trivial / normal / high (it sets the merge gate). Trivial-risk PRs may merge on green CI without the owner.
- **Why:** Owner: "Trivial complexity is different than trivial risk"; he is fine with trivial-risk PRs merging without him.
- **Alternatives:** Reuse the same words for both (rejected: ambiguous gates).
- **Decided by:** Owner, in the factory room.
- **Revisit:** With the routing review in two weeks.

### 2026-10-12 — Write down the factory habits from the audit (#157)
- **Decision:** Section A of #157 is now in the `.factory/` playbook. A merge OK Michael gives in the room for a named PR lets the Manager merge it (already decided the same day; still in force). A done claim on reader-facing work waits for a hand audit of the real top 10 planets, and a reader-facing approval shows the top 10 before and after. The daily check reports three site-wide numbers: posts in the edition, posts hidden, and posts shown under a title they support. The Manager posts reviews and reports for cloud agents, whose token can't comment. A scheduled run skips if the pipeline already succeeded that UTC day; a skip is not a failure. Before calling a PR behind or conflicting, check it is not already merged. DECISIONS commits show Michael's account or Cursor Agent because commits go through those accounts; the Giver drafts and the Manager commits. The template `DECISIONS.md` (method changes, Builder) is a separate file from this repo's `DECISIONS.md` (project decisions). The end-of-day summary and the lessons step are active again: the Manager posts an end-of-day summary in the room, and after any slip the lesson is written into the rules or skills. Grouping stays on #104, which is already reopened, rather than a new issue.
- **Decided by:** Michael, in the room, 2026-10-12. The section A habits were already in use. The same day he brought back the end-of-day summary and the lessons step, and kept grouping on #104.
- **Why:** These habits were how the factory already ran, and they were only in chat. The summary and the lessons step had stopped and were worth restarting. A new grouping issue would split work that already sits on #104.
- **Alternatives:** Leave the habits unwritten. Leave the end-of-day summary and the lessons step stopped. File a new grouping issue instead of using reopened #104.
- **Revisit when:** A written habit stops matching what the room actually does, or #104's done bar is replaced.

### 2026-10-12 — Stop squash and rebase merges
- **Decision:** The factory merges with a merge commit. Squash merges and rebase merges stop. Squash and rebase merging stay off.
- **Decided by:** Michael, in the room, 2026-10-12.
- **Why:** #146 and two other PRs were squash-merged. A merge commit keeps the branch history on main.
- **Alternatives:** Leave squash and rebase merging on.
- **Revisit when:** A merge queue needs a different merge method.

## 2026-10-13 — Revert triggers: measurable ones fire on their own
- **Decision:** A revert trigger written in a PR body fires automatically when anyone could check it from the run's numbers (e.g. "hidden posts go up", "a top-10 planet loses its second face"). The Manager reverts with a merge commit and posts in the room right after. A trigger that needs judgment (e.g. "a mislabeled side appears") still waits for the owner's word.
- **Why:** On Oct 13 the #160 check found a face on Public Executions that takes the same stance as the first one (#164), and #160 didn't bring back Gaza's opposing side (#162). Whether a face is mislabeled, and whether #160 caused it, took judgment. Owner: "Yes revert 160 and I'm good with y'all's thoughts on the other behavior."
- **Alternatives:** Every trigger fires on its own (rejected: judgment calls stay with the owner). Every trigger waits for the owner (rejected: a site that measurably got worse stays up for a day).
- **Decided by:** Owner, in the factory room.
- **Revisit when:** An automatic revert fires on a false alarm, or a judgment trigger waits more than a day.

## 2026-10-14 — Three lessons from the #160 revert
- **Decision:**
  1. A reader-facing PR may skip posting its top 10 before and after only when its revert trigger can be checked from the run's numbers. Otherwise the before-and-after goes in the room before approval.
  2. Merges that touch only docs or `.factory/` files don't start the pipeline (already true on main; this records it). Merges that change labeling or grouping code still run in full.
  3. Cache reuse doesn't count as shipped until a second run on the same posts logs real cache hits.
- **Why:** On Oct 13, #160 went out without its top 10 before and after and was reverted the same day. Four full labeling runs (the #156 and #160 merges, the scheduled run, and the #165 push) pushed spend to $0.505, over the $0.50 target. The cache hit rate stayed at 0% after reuse was called done. Lesson 2 doesn't cut code-merge runs, which caused the Oct 13 overspend; that stays open.
- **Alternatives:** Always require the top 10 before and after (rejected: slows changes whose triggers are already measurable). Skip the relabel on every merge (rejected: the site would show output from old code).
- **Decided by:** Owner, in the factory room ("OK lessons").
- **Revisit when:** A docs-only merge is found to have changed site output, or a cache run logs hits on posts that weren't actually reused.

### 2026-10-14: Missed deadlines, logged done bars, done bars that catch flagged cases
**Decision:**
1. If a routine check misses its deadline, that counts as a failure, and we say so in the room right away, the same as a failed run.
2. Every number used as a done bar or a revert trigger gets printed in the run log, along with how its baseline is measured. The script that produces the baseline is committed next to it, so anyone can rerun it.
3. A number counts as a done bar only after it catches every case Michael flagged by hand. Those cases are must-pass tests. Right now that's Gaza, MAGA Support, Public Executions and Epstein Files Release (#168).

**Why:** On Oct 14 the morning check broke at 10:20 AM, and nobody said anything until Michael asked at 6 PM. The first version of the #167 baseline caught none of the flagged cases, and the 870 count couldn't be reproduced.

**Approved by:** Michael, 2026-10-14 8:58 PM CT in the Perspectiverse Factory room ("Yes include those too"). These match the Builder's template entry.

### 2026-10-16 — Michael room approvals (Refs #106)
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 ~10:27 AM CT ("I am good with your recommendations. Please log and implement those."). Giver draft: https://github.com/Data-Science-Link/perspectiverse/issues/106#issuecomment-6218833679
- **Decision:** (a) Keep #158 pending keeps. (b) Count pending keeps on their own line, separate from failed stance checks. (c) Skip the scheduled daily run when a merge already ran a full paid pass that UTC day. (d) PRs use "Refs #N" for ledger and tracking issues, never "Closes". (e) Park #145 Jetstream until 100K posts can be shown to cost $0.50 a day or less.
- **Why:** On the Oct 15 run, #158 cut planets dropped with no reader note from 13 to 0, and no real side was lost. Counting pending keeps as failures made the failure count unreadable: all 7 "failed" planets were pending keeps. Two paid passes on Oct 15 brought spend to about $0.505. #176's "Closes #106" auto-closed the ledger. At a 0.1% cache hit rate, 100K posts would cost about $2 a day.
- **Alternatives:** Revert #158. Keep one combined failure count. Allow two paid passes with a stricter cap. Close tracking issues by hand. Run Jetstream now on a higher budget.
- **Revisit:** Bring back #145 once the cache fix shows a 100K cost projection at or under $0.50 a day. Revisit (c) if a merge ever needs a same-day fresh edition.

### 2026-10-16: $1/day hard cost cap, no planet cap, scale to 100K posts
- **Decision:** The daily cost cap is $1. It's a hard stop that adds up every run in the UTC day (scheduled, merge and rerun runs), and it supersedes the 2026-10-09 "under $0.50/day" bar as a planning target. Warn and stop both sit at $1.00 so the halt is unambiguous. The factory should get daily runs to about 100K posts. Michael did not add a planet-count halt; the existing per-solar-system `catalog_size: 10` display ceiling is unchanged.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 11:36 AM CT; Giver revised draft: https://github.com/Data-Science-Link/perspectiverse/issues/106#issuecomment-6220140069
- **Why:** Michael wants a bigger sample for judging how good the planet and perspective groupings are. Under the prior thresholds, the $0.50 warn only logged; the $1.00 stop is what halted the run.
- **Alternatives:** A 300-planet cap (dropped by Michael). A $1 warning with a higher hard stop (not chosen). Keeping $0.50 (rejected, since it delays the quality read).
- **Revisit when:** If 100K runs keep getting stopped at $1 (the short-day projection is about $1.55), or once the quality read is done.
- **Done bar:** Real daily runs near 100K posts at $1 a day or less, plus Michael's read on grouping quality. Before any 100K run, two tests must show the stop halting a run: one that starts with the day already at $1, and one that crosses $1 partway through.

### 2026-10-16 — Fill budget up to $15 for 100K ingest, then normal daily cap (#187)
- **Decision:** Michael approved spending up to **$15.00** paid across **fill-tagged** production runs (`tags=fill` on `costs/ledger.csv`, fed by per-call checkpoints in #186) to reach **100,000** claims, then returning to the normal UTC-day cap (**$0.50** warn, **`DAILY_STOP_AFTER_FILL_USD`** hard stop, **$1.00** today). The fill total does not reset at UTC midnight. Only `workflow_dispatch` with `fill_budget_usd` set may run as a fill dispatch; scheduled and push runs keep the normal cap. The campaign ends when the corpus reaches **100,000** claims or fill-tagged spend reaches **$15.00**, whichever comes first; fill dispatch is then refused automatically. If spend hits **$15.00** before **100,000** claims, the run halts, paid posts are kept (#186), the shortfall is logged, and later runs use the post-fill daily cap. Fill dispatches log published planet count and labeling call count. Reaching 100K still spans **several** fill dispatches because Bluesky search is page-limited per query, not because the dollar cap resets each UTC day.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 1:29 PM CT: "Ok you have my approval to pay up to $5 to get our database up to 100K. Then let's go back to the $0.5 after we are filled up. Try to do this today". **Raised to $15.00** same day, 2026-10-16 2:46 PM CT: "Raise the cap to $15 for today's fill up run". **Post-fill daily cap** (same message, 2:46 PM CT): "$1 hard stop with $0.5 warning" — implemented as `DAILY_STOP_AFTER_FILL_USD` **$1.00** and `DAILY_WARN_AFTER_FILL_USD` **$0.50**.
- **Why:** The $1/day cap from the morning blocked filling the window in one UTC day; Michael wants the corpus at 100K for the quality read, then steady production back at the #106 cost bar.
- **Alternatives:** Keep $1/day until full (too slow). Unlimited spend for one day (rejected). Leave post-fill cap at $1 (rejected).
- **Revisit when:** The corpus reaches 100K and sustained daily spend at that window is logged for a week.

### 2026-10-16 — Keep paid posts when the $1 cap halts a run; 10 planets per solar system on the site
- **Decision:** A run halted at the $1/day cap keeps the posts it already ingested. The site keeps its limit of 10 planets per solar system, which is a display limit and not a grouping cap.
- **Why:** Michael doesn't want to pay twice for the same posts or let a halted run waste money. 10 planets per solar system is fine for readers.
- **Alternatives:** Throw away a halted run's posts (pays for the same top-up again and can leave the site stuck on an old edition); raise the display limit for 100K.
- **Revisit:** If keeping a halted run's posts lets partial or bad data reach a published edition, or if Michael's quality check at 100K calls for showing more planets.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 11:58 AM CT; Giver draft: https://github.com/Data-Science-Link/perspectiverse/issues/106#issuecomment-6220511569

### 2026-10-16 — Fill runs walk Bluesky search back one day at a time (#187)
- **Decision:** A fill dispatch (`workflow_dispatch` with `fill_budget_usd` set) repeats each search query on older UTC days (`since` / `until`, one day at a time) until the corpus has **100,000** claims, fill-tagged spend reaches `FILL_BUDGET_TOTAL_USD` (**$15**), or the **360-minute** job has **45 minutes** left. The walk calls the existing spend guard before each window's Jev batch, so it does not start another paid call once that cap is already reached. Per-call cost checkpoints and keep-on-halt from #186 stay. `catalog_size` stays **10**. Scheduled and push runs do not pass `since` / `until`. This supersedes the sentence in the fill-budget decision above that said 100K still needs several dispatches because of the page cap: one dispatch keeps walking while budget and time remain. A stop on the margin keeps the posts already scored so a later fill can continue.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 2:54 PM CT: "work on deploying another to fill us up all the way today".
- **Why:** Bluesky search returns about 40 pages per query, so one latest-only search adds about 11K posts. Each UTC day gets its own pages.
- **Alternatives:** Hour-sized slices (more requests than asked). More manual dispatches that repeat the same latest search (they cannot pass the page cap). Raising the planet cap (rejected; stays 10).
- **Revisit when:** A fill log shows the day walk still cannot reach 100K claims inside the time margin, or the next scheduled fetch's 168-hour retirement drops a filled corpus below the target.

### 2026-10-16 — Fill done-target is 100K retained posts, not 100K claims (#106, #187)
- **Decision:** The fill is done when `live_corpus.db` has **100,000 retained posts** (`COUNT(*)` on `posts`), or fill-tagged spend reaches **$15**. That post count is compared with the existing corpus constant `TARGET_POSTS` (`CLAIM_TARGET`); there is no second 100K constant. Claims are logged beside posts and do not finish the fill or refuse the next dispatch. This supersedes the "100,000 claims" done-target in the fill-budget and date-walk decisions above. Scheduled runs are unchanged.
- **Decided by:** Michael on #106: "get to 100K posts".
- **Why:** The quality read is about the retained database, and a claim count stops short of that or keeps going after the table is already full.
- **Alternatives:** Keep the claim target (rejected). Add a separate post-target constant (rejected; one constant).
- **Revisit when:** A fill log shows retained posts and claims far enough apart that the $15 cap or the job margin stops the walk well under 100K posts.

### 2026-10-16 — The database keeps quality posts only (#106)
- **Decision:** The fill is done at **100,000 quality posts** in `posts`: a post that passed the pre-filter and that Jev called a claim, and not spam. That count uses `TARGET_POSTS` (the same constant as `CLAIM_TARGET`). Spam and non-claims are not inserted. Their URIs and verdicts stay in `jev_verdicts` so a later run does not fetch or score them again. A cleanup removes non-claims already in the database only after that verdict is in the cache. This supersedes the "100,000 retained posts" done-target from earlier today.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 3:33 PM CT: "The database should hold quality posts that are used for building planets. Discard spam or non claims. We need to build 100k quality posts in our database. Cant we filter before inserting into the database?"
- **Why:** Planets are built from claims. Storing spam and non-claims fills the table with posts that never become planets, and fetching them again would pay twice.
- **Alternatives:** Count every stored row (rejected the same day). Delete non-claims even when the cache has no verdict (rejected; the URI would be lost).
- **Revisit when:** A fill log shows the cache evicting rejected URIs inside the 14-day window and the same posts are scored again.

### 2026-10-17 — Merges to main run free checks only (#175, #192)
- **Decision:** A push to `main`, including a merge, does not start Daily Discourse Pipeline. Free checks that already run on push stay: Tests (`pytest.yml`), Frontend, Security Audit, and the Pages deploy. Paid live work, Jev and other paid calls, R2 upload, `data.json` and `data-snapshot` publish, and ledger writes run only on the schedule or a deliberate `workflow_dispatch`. `workflow_dispatch` gains `free_ingest` (boolean, default false). True sets `PERSPECTIVERSE_FREE_INGEST=1` on the live step only, so a deliberate run can use the #193 free spam-guard path. The schedule does not set it. An empty value stays off in `pipeline/settings.py`, so the schedule path's behavior is unchanged. This supersedes the 2026-10-14 lesson that a labeling or grouping merge still runs the pipeline in full.
- **Decided by:** Michael, 2026-10-16: merges to main run free checks only, and paid work runs only on the schedule or on a deliberate workflow_dispatch.
- **Why:** Merging #193 on 2026-10-17 04:40 UTC started paid run 39003439496 from the `push` trigger on `pipeline/**`. The Manager cancelled it. It spent $0. The live step's `if` is already true for every non-schedule event, so leaving the trigger and gating steps was the easier way to miss one condition and still spend.
- **Alternatives:** Keep `on.push` and add `github.event_name != 'push'` to every paid or publishing step (rejected: one missed `if` still calls Jev).
- **Revisit when:** A merge to main needs a paid pipeline run the same day and the schedule or a dispatch cannot do it.

### 2026-10-17 — A free-ingest dispatch is a preview, not a publish (#192)
- **Decision:** `workflow_dispatch` with `free_ingest` true still runs the live step with `PERSPECTIVERSE_FREE_INGEST=1`, and it still records that run's spend on `costs/ledger.csv` so the UTC-day cap counts it. It does not upload the corpus to R2 (including the halt and cancel uploads), upload the `data-json` artifact, or publish `data-snapshot`. The trial `data.json` and a summary (posts per UTC day, planet count, Jev planet-label calls and dollars, wall time per stage) are the Actions artifact `free-ingest-preview`. The schedule and a dispatch with `free_ingest` left false are unchanged.
- **Decided by:** Manager, after a read-only check on the #195 workflow: a successful free-ingest dispatch would have uploaded about 100K unscored posts. The next scheduled run, with the switch off, would send them through per-post Jev and hit the $1 cap (about $2.78 of need).
- **Why:** The free path stores posts the spam guard kept, without a per-post Jev verdict. Publishing that corpus makes the following scheduled run pay to score all of them.
- **Alternatives:** Let the preview publish and rely on the cap to stop the next run (rejected: it spends the day's cap and can skip the edition). Skip recording spend (rejected: the cap would not see the preview).
- **Revisit when:** A free-ingest run is meant to become the live corpus, with a scored or accepted store that the next schedule will not re-bill.

### 2026-10-17 — Free ingest is the scheduled default and it publishes (#192, #193)
- **Decision:** This supersedes the preview-only rule above. A scheduled run and a normal `workflow_dispatch` set `PERSPECTIVERSE_FREE_INGEST=1`. `pipeline.example.yaml` sets `free_ingest: true`, so a blank env still takes the free path. Jev runs once per candidate planet, for a newspaper category only. The run publishes the way a successful run already did: R2 corpus upload, `data.json`, `data-snapshot`, Pages, and the cost ledger. `preview_only=true` (and the old `free_ingest` input, kept as an alias) is still the preview: artifact `free-ingest-preview`, ledger spend, no R2 upload and no edition. `legacy_jev=true`, and a fill dispatch, set the env to `0` and keep per-post Jev. The 7-day eviction and the $1 UTC-day stop stay. `spend_stop_usd` from #199 stays a dispatch-only override. #198 had not merged, so this change does not add its hold-topups switch. The default path does not call `apply_jev` or `_topup_claims`.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-17 8:27 AM CT: "I want to get to 100k non spam posts and see how quality the site will look and I want to transition to this lower cost system."
- **Why:** Publishing a free-ingest corpus and then running the old schedule would send the stored posts through per-post Jev. At about 100K that is about $2.78, the $1 stop fires, and the edition does not publish. On the Oct 17 old path the morning `apply_jev` alone was 18,439 calls ($0.515) before any top-up.
- **Alternatives:** Leave free ingest as a preview. Ship only the #198 top-up hold, which still pays for that morning fetch.
- **Revisit when:** A scheduled day on this path spends more than $1, or Michael's read of the published edition says the spam guard should not stay the default.

### 2026-10-17 — Section labels share the time budget, and DeepInfra prompts stay at 40 posts (#206)
- **Decision:** This supersedes the largest-first slot fill in [2026-10-07 — Section labels share one pool; ceiling is 20 minutes (#71)](#2026-10-07-section-labels-share-one-pool-ceiling-is-20-minutes-71). The shared pool and the 12-in-flight cap stay. A free slot goes to the section with the fewest planets already in flight. Post volume only breaks a tie. `section_budget_minutes` defaults to 30. The last 6 minutes of that window are reserved for the wide face relabel; a shorter remaining window reserves half. `0` still skips sections. One DeepInfra prompt contains at most 40 posts (`MAX_PROMPT_POSTS`). The stance sample cap of 100 posts on planets of 100 or more is now 40, the same cap as a smaller planet. The 10% share is unchanged and is still divided by the sample, not the planet. The read timeout is 90s. A timeout is retried once (2s). HTTP 429 and HTTP 5xx are still retried twice (2s, then 6s). A retry that would run past the section deadline is still not started. `catalog_size` stays 10 per solar system. The spam guard and the $1 UTC-day stop are unchanged. Greeting and chit-chat planets are not dropped.
- **Decided by:** Manager, issue #206, after preview run 39038944044.
- **Why:** That run had 97,852 posts and 737 candidate planets. Section labeling hit the 20-minute ceiling. Six sections never started because the pool filled from the largest sections. The wide face relabel queued 46 calls and finished 0. Stance checks on large planets sent 100 posts; one reply covered 46 of 100 labels, and the read timed out at 120s, then the retry timed out. Final failures were 39 of 647 calls, all timeouts. The edition had 38 section planets in 4 sections. The 40-post stance calls in the same run completed.
- **Alternatives:** Keep 100-post stance samples and only raise the timeout (rejected: the model did not finish the JSON inside 120s). Keep largest-first and only raise the ceiling (rejected: a slow Politics wave still skips the other sections, and relabel still starts after the ceiling). Drop greeting planets in this change (rejected: that is a product call, and #77 says not to drop separate planets).
- **Revisit when:** A free-ingest run near 100K posts still leaves a section empty, the wide relabel finishes 0 calls, or DeepInfra plus Jev on that run is over about $0.15.

### 2026-10-16 — A quality post is any non-spam post (#106, #193)
- **Decision:** This supersedes [2026-10-16 — The database keeps quality posts only (#106)](#2026-10-16--the-database-keeps-quality-posts-only-106). It counts for the stored corpus and for the 100K target only. A quality post is any post that is not spam; whether it is a claim no longer matters. The target is 100,000 non-spam posts from the relative last 7 days, kept up by a daily intake of about 14.3K. Jev no longer judges claim or spam per post. Free deterministic guards filter spam. The LLM only summarizes and labels planets into newspaper categories. (Chit-chat is narrowed further by the #208 entry.)
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 8:06 PM CT: "B - a quality post just means not spam".
- **Why:** Scoring every post with Jev costs about $1.55 a day at 14.3K posts a day, which is over the $1 daily hard stop. Labeling only planets costs pennies a day.
- **Alternatives:** Keep claims-only with per-post Jev (over the cap). Have a free filter also detect claims (option a, declined).
- **Revisit when:** The hand-checked spam and noise rate is too high, or planet or perspective quality drops against the claims-based baseline.

### 2026-10-16 — Paid work only on purpose; sample before big paid runs; per-run spend override (#175, #199)
- **Decision:** Merges to main trigger free checks only. Paid pipeline work runs only on the schedule or a deliberate dispatch (#175; see the 2026-10-17 entry). Before its full launch, any paid run projected over $1 runs a small sample. It then posts its cost per kept post, its speed, and its projected total in the Factory room. A dispatch may raise its own spend stop with `spend_stop_usd` (#199) only when Michael approves it for that run. The $1 UTC-day stop stays the default for the schedule and every other run. On 2026-10-17 Michael allowed $3 for free-ingest dispatches that day.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-16 8:55 PM CT: "yes to all three" (answering the Manager's three questions). The per-run override was approved with #199 on 2026-10-17.
- **Why:** The 2026-10-16 fill cost $3.39 before it was cancelled, and merge-triggered runs risked paid work starting by accident.
- **Alternatives:** Rely on the $1 daily hard stop alone, or ask Michael to approve every paid run.
- **Revisit when:** Sampling misses real costs, or it delays routine work without catching anything.

### 2026-10-17 — Remove greeting and chit-chat posts from the data and the planets (#208, #209)
- **Decision:** A free rule filters greetings, thanks, compliments, birthday wishes, "live now" stream announcements, and similar small talk out of the stored data. These posts form no planets and don't count toward the 100K target. Michael: "Take those type of planets away in a future PR" and "The chit chat should be taken out of the data and planets."
- **Why:** In the 100K preview they took front-page slots ("Art Appreciation" at #2 was 689 thank-you replies) without carrying any perspectives.
- **Alternatives:** Keep them as non-spam (option B as first worded), or hide only the planets but keep the posts in the count.
- **Supersedes:** Option B's "any non-spam post counts" (2026-10-16 8:06 PM) for chit-chat posts, and #77's "don't drop planets" for chit-chat planets.
- **Revisit when:** The rule removes real topic posts, or the edition falls well short of 100K.

### 2026-10-17 — Link-only, non-English and personal health posts don't count toward the 100K (#209, #212)
- **Decision:** Link-only posts, non-English posts, and personal health updates are removed from the data and don't count toward the 100K quality-post target, alongside spam and chit-chat. The README documents what is filtered and why, with examples (#212).
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-17 8:51 PM and 9:00 PM CT.
- **Why:** Michael wants 100K quality posts, and these aren't discussion he wants grouped or counted.
- **Alternatives:** Keep them in the data and only out of planets (main's behavior for link-only and non-English). Rejected for counting.
- **Revisit when:** The filters remove too much real discussion. About 7% of removed posts in the 2026-10-17 sample were arguably real; Michael accepted that for now (#214).

### 2026-10-17 — Keep pulling until the live edition reaches 100K quality posts (#213, #215)
- **Decision:** The production pipeline fetches in rounds until the edition holds 100K quality posts after filters, instead of stopping at a fixed daily fetch. It stops at whichever comes first: 100K reached, the spend stop, the time budget, the max-rounds limit, the 7-day window running out, or no progress. It logs which one ended the run. No paid calls happen inside the loop, and the $1 per UTC day hard stop and the sample-first rule still apply.
- **Decided by:** Michael, Perspectiverse Factory room, 2026-10-17 9:00 PM CT: "do more of a for loop in the production pipeline to pull until we hit that".
- **Why:** Editions keep landing just under 100K.
- **Alternatives:** A fixed ~14.3K/day fetch (the prior plan).
- **Revisit when:** Rounds push daily spend toward the $1 cap or runtime past the 10 AM CT finish.

### 2026-10-18: Keep stored posts that aren't claims
**Decision:** The nightly cleanup drops only spam and free-filter blocks (chit-chat incl. personal health, link-only, non-English). Stored claims and non-claims stay, count toward the 100K, and feed clustering. Approved by Michael ("Approve 219", Factory room, 2026-10-18 12:31 PM CT); merged as #219 (2ae44b4).
**Why:** Under option B, quality means non-spam. The old cleanup deleted every judged post, ~28.4K confirmed claims included. Keeping them gives clustering ~94K posts instead of ~37K, for bigger, steadier planets.
**Tradeoff accepted:** editions become mostly posts carried over from the last 7 days, with ~4.7K fresh posts a night instead of ~63K. Some joke planets can grow ("Tax Purposes", #220).
**Alternatives:** keep deleting judged posts nightly, which means fresher editions but fewer claims in clustering.
**Revisit:** if freshness or planet quality suffers on the live site, or when #214 revisits the filters.

### 2026-10-18: Delete stored posts Jev scored as spam
**Decision:** The nightly cleanup permanently deletes stored posts that Jev's cached check scored as spam (≥0.8), as #219 merged it.
**Why:** Michael chose deletion. A hand-check of 20 found 16 real spam and 2 real posts (a candidate endorsement and an NWS storm warning); that sample is small, and the error is accepted.
**Alternatives:** keep them stored but out of the edition and the 100K count, which can be undone (not chosen).
**Revisit:** if more real posts show up among deletions, or under the filter revisit (#214).
**Safety net:** the 2026-10-18 deletions are backed up in R2.

### 2026-10-18: Simple quality fixes ship right away, not after 100K
**Decision:** Discrete, low-complexity quality fixes (for example from the #220 site audit) get built and merged as soon as they're found. They no longer wait for the 100K work or for wait-and-see periods. A high volume of PRs is fine at this early stage. The outsider review stays at 3 findings a day.
**Why:** Michael (Factory room, 2:09 PM CT): "Anything discrete and low complexity should be fixed asap … we keep getting stuck in wait and see moments that are pushing the quality improvement of the site further in the future than necessary … I am ok to hit the repo with a lot of changes as we are still early on."
**Alternatives:** Keep the audit fixes queued behind the 100K work (his 2026-10-17 instruction, now replaced). Cap the outsider review at the number of issues closed the day before (declined).
**Revisit:** When the site is past early stage, or if the volume of merges starts causing regressions.
**Replaces:** The 2026-10-17 "after the 100K stuff" ordering, for simple fixes only. Normal and high-risk PRs still go through the product gate, and deleting stored posts still needs Michael's explicit yes.

## 2026-10-18: Email list, visitor chat and the Pages move are specs only, deferred

- **Decision:** The specs in #244 (#239 secure email list, #240 visitor LLM chat, and the move from GitHub Pages to Cloudflare Pages) are merged as docs only. None of them gets built. The separate $50 chat cap applies only once chat is built; its period is still unconfirmed.
- **Why:** Michael (Factory, 3:07 PM CT): "PLEASE do not build either. They are just big initiatives for the future after refining the sites core functionality... I want to wait until we get everything else polished and really nice."
- **Alternatives:** Build the email list or chat now. Rejected because core polish comes first.
- **Revisit:** Only when Michael says the core site is polished and gives an explicit go for a specific build.

### 2026-10-18: Each solar view shows only its 10 largest planets
**Decision:** Whichever solar system or topic a visitor selects, including "All topics", the view shows the 10 largest planets. The edition may hold more, and that's expected. This applies to desktop and phone, and the phone linear grid only needs to fit those 10.
**Why:** Michael (Factory room, 8:27 PM CT) said this is the intended behavior.
**Alternatives:** Show every planet with vertical scrolling on phones (#249, declined).
**Revisit:** If Michael asks for a way to reach planets past the top 10.

### 2026-10-20: Search for an existing issue before filing a scheduled-run failure
**Decision:** Before the daily check files a bug for a failed scheduled run, it searches open issues for the same failure (error message, failing step or run). If one matches, it comments on that issue with the new run instead of opening a new one.
**Why:** On Oct 19 the morning Politics 93.1% failure was filed twice (#257 and #258). That split the evidence and forced a duplicate close. Michael (Factory room, 2026-10-20 5:43 AM CT): "For #2 I am good with that proposed rule".
**Alternatives:** Keep filing per run and close duplicates later (rejected because it creates noise and splits evidence). Have a human dedupe (rejected because it adds a human step for mechanical work).
**Revisit:** If a real new failure ever gets folded into an old issue by mistake, or if the search misses a duplicate again.

### 2026-10-20: A failed agent review counts as a failed attempt for model escalation
**Decision:** When an agent review FAILs a build, that counts as one failed attempt under `MODEL_ROUTING.md`. A `composer-2.5` build that fails review once gets its rework on `grok-4.7` instead of more rounds on the same model.
**Why:** #260 took 6 review rounds on `composer-2.5` (Oct 19) while the table already said to escalate after one failed attempt. Michael (Factory room, 2026-10-20 5:48 AM CT): "moving off basic model after failed attempt sounds good".
**Alternatives:** Count only crashed or abandoned runs as failed attempts (the reading that let #260 loop). Leave it to the Manager's judgment (rejected because it didn't happen).
**Revisit:** If grok-4.7 reworks start costing noticeably more without fewer review rounds.

### 2026-10-20: Escalation after a failed review follows the routing table (supersedes the same-day entry above)
**Decision:** A failed agent review still counts as a failed attempt. The next round moves one step up `MODEL_ROUTING.md` for the task's complexity and type of work. `grok-4.7` is one allowed step, not the default, and the third-party rule is unchanged.
**Why:** Michael (Factory room, 2026-10-20 6:03 AM CT): "Make sure to use the factory rules routing table for models depending on task complexity. Definitely feel free to escalate to grok 4.7 but don't just make the whole routing a binary between composer and 4.7." The earlier wording ("the rework moves to grok-4.7") read as that binary.
**Alternatives:** Keep the fixed composer-to-grok-4.7 step (rejected as the binary Michael warned against).
**Revisit:** With the routing table itself.
**Supersedes:** 2026-10-20 "A failed agent review counts as a failed attempt for model escalation", wording only.

### 2026-10-20: Offline replay check before placement and volume merges
**Decision:** Before merging any PR that changes post placement (filtering, clustering, planet/face assignment) or ingest volume, run it offline against a saved edition replay, confirm the output still matches the edition schema, and put the replay result in the PR body. No paid labeling or Jetstream spend is needed for this check.
**Why:** A placement or volume change can pass CI and still break the daily edition, which we then find only in the live run. A $0 replay catches that before merge. Michael (Factory room, 2026-10-20 8:01 AM CT): "OK on the two process checks".
**Alternatives:** Rely on CI plus the live run (rejected because failures show up in front of users and cost a day). A full paid dry run (rejected because it spends money).
**Revisit:** If the replay check misses a live schema failure, or if it routinely slows trivial PRs.

### 2026-10-20: Reviewers report fixes; builders apply them
**Decision:** An agent reviewer reports the fixes it finds, and the builder applies them. If a reviewer does write code, that commit gets its own review on a different model before it goes to Michael.
**Why:** On #234, #264 and #265 the reviewer wrote fixes (for example 59c47d3, c931e4d and 0626886) that nobody had reviewed, so the agent-review step didn't cover them. Michael (Factory room, 2026-10-20 8:01 AM CT): "OK on the two process checks".
**Alternatives:** Let reviewers commit fixes as part of review (rejected because it leaves unreviewed code). Always re-review the whole PR (heavier than needed).
**Revisit:** If review rounds get noticeably slower, or if reviewer-written commits keep needing a second pass anyway.

### 2026-10-20: Fix the pipeline stage that caused a bad planet; do not clean it up afterward
**Decision:** A bad grouping or a bad perspective is fixed at the stage that produced it (ingest, clustering/attach, faces/stance, or labeling). A later pass does not hide, rewrite, or drop the planet to make the edition look finished. The edition self-check (#273) is a detector only. Each failure names the stage that should change.
**Why:** Michael (Factory room, 2026-10-20 9:50 AM CT) said to fix root causes rather than cleaning up bad groupings or perspectives afterward.
**Alternatives:** Keep publishing, then rewrite titles or drop planets in a cleanup step (rejected).
**Revisit:** If a detector failure cannot be traced to one of those four stages.

### 2026-10-20: Planet floor raised to 30 posts (supersedes #79; partly supersedes #77)
- **Decision:** A planet, including a face split off into its own planet, is published only if it has at least 30 posts. Planets under the floor are left out of the edition, and their posts are not reassigned. The next-ranked candidate fills the freed slot. The generic thin-fragment hold (`_THIN_FRAGMENT_POSTS = 8`) is unchanged.
- **Why:** Michael (2026-10-20): small planets were mostly grab-bag junk that looks off to a newcomer; he chose a plain minimum-posts floor over a conditional grab-bag rule, and picked 30 after seeing the 5/8/10/15/20 replay on Oct 19. At 30, the Oct 19 edition drops 53 of 107 planets and 548 of 12,201 posts, with 0 split-caused losses.
- **Supersedes:** #79 (minimum 5 posts). Partly supersedes #77 (no posts dropped): posts in sub-floor planets now leave the edition. #77 still holds for separate planets above the floor (don't glue or drop them).
- **Alternatives:** 8 (the Manager's recommendation: drops 23 planets, 1.0% of posts), 10/15/20 (1.7% to 3.5% of posts), and the conditional grab-bag drop (rejected by Michael earlier today).
- **Revisit:** If real news stories keep falling under the floor, or if the edition looks thin on low-volume days. Also once Michael decides whether a planet that clears 30 whole, but splits into pieces that are all under 30, should stay one planet (0 cases on Oct 19).

### 2026-10-20: Fix root causes of bad groupings and perspectives where possible
- **Decision:** For bad planets (groupings) or bad faces (perspectives), fix the upstream cause first (filtering, clustering, stance and labeling). Post-hoc cleanup such as hiding, folding, dropping or relabeling at publish time is fine as a stopgap only when the PR names the root cause and links an open issue for it.
- **Why:** Michael wants quality improved at the source, not masked on the page.
- **Alternatives:** Keep cleanup-only fixes (rejected as the default).
- **Revisit:** If a root-cause fix costs more than the daily budget allows, or can't beat main on the same replay measure.
- **Decided by:** Michael, Factory room, 2026-10-20 9:49 AM CT ("where possible try to fix root cause rather than just post-hoc aesthetic cleaning up bad groupings or bad perspectives").

### 2026-10-20: Labeling reads stop at the section ceiling; timeout retries trip a circuit
- **Decision:** Every DeepInfra labeling read, including the first of a call, starts only when the time left covers the backoff plus the read timeout. After 6 consecutive timeouts in a phase, further timeout retries stop. The main section-draft pass holds back one max read (45s) so a skipped section or a timed-out planet can be retried once before the relabel reserve. The default read-timeout cap stays 45s until a run logs successes in the 45–90s histogram bucket; `LABEL_READ_TIMEOUT_MAX` can raise it.
- **Why:** Run 39072480258 spent the section budget on 90s read timeouts (section phase to about 1,970s, wide relabel 0/71). Four ungated timeout retries on a dead provider add hundreds of POSTs, and those retries are new requests with no idempotency key.
- **Alternatives:** Leave the end-of-draft retry in place without a reserved window (it never ran on the night it was written). Drop the retry entirely. Keep a flat 90s read.
- **Revisit:** When a production histogram shows whether successful calls land between 45s and 90s. Raise the cap if that bucket is regularly non-empty on a healthy night.

### 2026-10-20: Build planet dossiers to improve summaries and perspectives
- **Decision:** Build planet dossiers (#241, issue #237) now, as an input to planet summaries and face perspectives. The future visitor chat (#240) will reuse them later (#240 stays on hold). Close the stale drafts #198, #184, #170, #142 and #145; their issues stay open (#151, #168, #172 linked to #275).
- **Why:** Michael (Factory room, 2026-10-20 10:45 AM CT): "This should feed better summaries and perspectives as well as the future chat. The summaries right now are poor quality." The closed drafts were superseded or built for paths that no longer run.
- **Done bar:** a blind, seeded before/after score of summary quality against main using a written question, plus Michael's spot-check, plus the added paid $/day measured against #87's ≤$0.25/day bar. Dossiers existing is not the bar.
- **Alternatives:** Park #241 until the visitor chat resumes (the Manager's recommendation); improve summaries without dossiers.
- **Revisit:** If the measured summary-quality comparison shows no gain over main, or the extra paid calls push daily spend over #87's bar.

### 2026-10-20: Build three upstream fixes for duplicate planets and faces (#275)
- **Decision:** Build all three $0 fixes from the #284 spec, each as its own PR: (1) stop splitting a planet into paraphrase faces (#286), (2) join same-story fragments upstream (#287, from #272), and (3) fix the greeting matcher (#288). Each merges only on Michael's "approve #N" and only if its replay on Oct 19 and a fresh Oct 20 sample, scored with grok-4.7 blind labels, shows duplicates dropping on both days with no rise in different-labeled pairs joined or removed, or in posts/planets pushed into Other.
- **Why:** Michael: "Build all three" (Factory room, 2026-10-20 10:56 AM CT). Composer-2.5 model labels put duplicate planet pairs at about 6.8 per section and about 0.12 true face repeats per planet. These fixes address root causes rather than publish-time cleanup (DECISIONS 2026-10-20, root causes over stopgaps).
- **Alternatives:** Build only the top-ranked fix; keep relying on the publish-time stopgaps (#266, #268).
- **Revisit:** If a fix fails its replay on either day, drop or rework that fix alone. Revisit once #273 has human labels to calibrate against, because every figure so far comes from a model.

### 2026-10-20: Three lessons from Oct 20 (agent cap, evidence by head SHA, guard fixtures)
- **Decision:** (1) Run at most 4 cloud agents at once, and when usage stops a run, leave a restart note on its issue. (2) Save UI screenshot evidence under `docs/evidence/pr-N/head-<sha>/` at the code head shown; retake only when a catch-up touches front-end files or changes the PR's own diff. (3) Every guard fix ships with regression fixture tests built from the last 3 editions' missed planets, and before it is called done it also counts its misses on the next fresh edition it was not built from.
- **Why:** On Oct 20 Cursor usage ran out with about 6 workers in flight, and they all stalled together. #233's evidence check failed only because the screenshots lacked the head SHA. The greeting guard missed Good Sunday (349 posts) and Twitch (250 posts), the same blind spot as #260 and #264. Michael (Factory room, 2026-10-20 11:42 PM CT): "All those suggestions sound good to me."
- **Alternatives:** Retake screenshots after every catch-up (rejected: contradicts the clean-catch-up rule and spends usage on unchanged UI). Judge guard fixes only on the fixtures they were tuned on (rejected: breaks the hold-out rule used on #273 and #276).
- **Revisit:** If 4 concurrent agents proves too slow or still overruns usage.

### 2026-10-20: Coding paused until the Cursor limit resets
- **Decision:** No new cloud-agent coding until Cursor usage resets (about 18 days, around 2026-11-07). The Manager keeps doing basic work without cloud agents: docs PRs, merges Michael approves, the daily pipeline check, and issue upkeep. Stalled runs (#247 re-review, #288, #276, #292 rework, #241 paid test) restart after the reset. On-demand spending stays off.
- **Why:** Michael (Factory room, 2026-10-20 11:42 PM CT): "Let's wait on doing anymore coding besides basic stuff you all can do. I will await the cursor limits being lifted in about 18 days."
- **Alternatives:** Enable on-demand spending; use a coding agent outside Cursor with its own billing (both not chosen).
- **Revisit:** When the limit resets, or earlier if Michael raises it.

### 2026-10-23 — Backup republish counts against the spend bar (#294)
- **Decision:** When the first scheduled run is held or fails, a guarded backup cron slot may run and republish (about $0.15 extra). Backup days DO count against the $0.25/day bar (#87), so a backup day like 2026-10-21 (about $0.29) misses the bar knowingly; the daily check reports it as over.
- **Why:** A fresh edition by 10 AM CT (#97) matters more than one day's spend; counting backup days keeps the bar honest.
- **Alternatives:** No backup republish; exclude backup days from the bar.
- **Revisit:** When backups happen more than about twice a week, or #253 (late cron start) is fixed.
- **Decided by:** Michael Link, Factory room, 2026-10-23 about 6:09 AM CT ("Yes to the rest").

### 2026-10-23 — Freshness judged by publish time, not start time (#97, #253)
- **Decision:** The daily check judges freshness by whether a successful run published by 10 AM CT. A late start alone isn't a staleness flag, but it is not muted: every daily check reports the scheduled-run start delay and how many days in a row it has been over 1 hour. The repeating late start is its own root-cause issue, #253 (all five cron slots deferred about 4h40m–5h45m Oct 17–22; only one retry fits before 10 AM).
- **Why:** Readers care whether the edition is fresh by 10 AM CT (#97); a late start that still publishes on time isn't stale. Reporting the delay every day keeps the root cause (#253) visible instead of muted.
- **Alternatives:** Flag every late start as a failure; stop reporting delays.
- **Revisit:** When #253 closes.
- **Decided by:** Michael Link, Factory room, 2026-10-23 about 6:09 AM CT ("Yes to the rest").

### 2026-10-23 — Newcomer review checks planet names against their own text
- **Decision:** The newcomer-review checklist includes "a planet's name (especially global/All topics planets) matches its own body text, briefs and faces".
- **Why:** On 2026-10-22 the top global planet "AI Models" described itself as "AI Limitations" and quoted a product ad as support.
- **Alternatives:** Rely on the existing name-replacement rule only.
- **Revisit:** When the check finds nothing for two weeks.
- **Decided by:** Michael Link, Factory room, 2026-10-23 about 6:09 AM CT ("Yes to the rest").

### 2026-10-23 — Hold the 30-post floor; fix thin sections upstream (#294)
- **Decision:** Keep the 30-post planet floor as is. Thin sections like Education (1 planet on Oct 22) are fixed upstream in grouping (#272, #287), not with a publish-time or per-section floor.
- **Why:** Both recent Education planets were the same Oregon school shooting story, so thinness is a grouping problem. This follows Michael's Oct 20 root-cause rule (DECISIONS 2026-10-20, fix root causes where possible).
- **Alternatives:** A lower floor for sections with fewer than 3 planets (e.g. 10 posts); lower the floor everywhere.
- **Revisit:** At the Nov 7 coding restart, or after #272/#287 ship.
- **Decided by:** Michael Link, Factory room, 2026-10-23 ("30 posts as is now").

### 2026-10-23 — Factory rules from the Oct 23 retro (rules 2–8; usage ledger declined)
- **Decision:** Adopt as written rules, in both the factory template and this repo:
  - No hidden faults: a reporting change can't mute a recurring problem unless that problem has its own fix issue. Example: #253.
  - Outside coding agents run the same loop and need Michael's own cost OK before any launch. This rule is not that OK.
  - Date-proof tests: tests never pair a hardcoded date with the real clock. Pin the clock or seed relative to it.
  - Questions to Michael are (a)/(b) choices with a recommended pick.
  - The agent cap and restart lists, evidence by head SHA, and fresh-sample proof stay as decided on 2026-10-20.
- **Why:** Lessons from Oct 20 to 23: the credit wall, the late-cron note, the expiring-cache test (#296), and the three messages it took to settle "Do the 30 section floor".
- **Alternatives:** A spend ledger with a weekly check of the Cursor usage dashboard. Michael declined it ("I'm ok with how it is now").
- **Revisit:** If Cursor credits run out unexpectedly again.
- **Decided by:** Michael Link, Factory room, 2026-10-23 8:07 AM CT.

### 2026-10-27 — Local DeepInfra fallback when Cursor usage runs out
- **Decision:** Every ready-to-work issue carries a handoff block (goal, self-contained prompt, files to read on main, done checks, complexity S/M/L, Cursor model + DeepInfra fallback model). When Cursor usage runs out, Michael can run an issue in desktop Cursor with his own DeepInfra key ("do issue #N"); `MODEL_ROUTING.md` maps S/M/L/review to DeepInfra model IDs with prices checked 2026-10-27. High-risk code and specs always use the strongest tier. Agent review, CI and human gates are unchanged. The API key is never committed. This change was made directly by Grok Bot (git/gh), not a Cursor agent, because Cursor usage had run out.
- **Decided by:** Michael Link, Link PR Factory room, 2026-10-27 11:53 PM ET: "please add this to the template and all other repos you have been helping with. Make sure to do the work fully as grok bot since cursor has no usage left."
- **Cost OK and pause:** PENDING. The quote above asks for the template change, not a spend approval. Per the #297 rule, the route isn't usable until Michael gives an explicit cost OK (expected cost per issue and a monthly cap) and says whether a local run is allowed during the Oct 20 coding pause (until about 2026-11-07). Record both here when he answers. **Answered 2026-10-27 11:26 PM CT:** Michael chose (b) docs only for now, 2026-10-27; Local open-weights runs are not turned on, no DeepInfra spend approved. His words (1:1 with the Software Factory Builder, as relayed in the Internal room): "Approve 305" and "(b) docs only for now." This closes the Manager's (a)/(b) question in Factory.
- **Why:** Cursor usage ran out and work stopped; the issue already is the handoff point, so a cheap open-weights route keeps it moving under the same gates.
- **Alternatives:** Wait for the monthly reset; enable Cursor on-demand spend; cheaper models for high-risk work (rejected: a failed cheap attempt costs more).
- **Revisit:** After the first local run, if Cursor's own-key support changes, or every 3 months to recheck DeepInfra picks and prices.

### 2026-10-27 — Local fallback renamed to Local open-weights
- **Decision:** Renamed the DeepInfra local fallback to Local open-weights (handoff line, MODEL_ROUTING section, skill renamed to local-open-weights-run.md). Handoff block now tells cloud agents to ignore it and local agents to use it. Michael's ask, 2026-10-27 11:17 PM CT. Repo note: there was no separate local-run skill file here (the steps lived in `FACTORY.md` → Local fallback run), so the steps moved into the new `skills/local-open-weights-run.md` and FACTORY.md now points to it. Made directly by Grok Bot (git/gh), not a Cursor agent, because Cursor usage had run out. Route: Michael chose (b) docs only for now, 2026-10-27; Local open-weights runs are not turned on, no DeepInfra spend approved. His words (1:1 with the Software Factory Builder, as relayed in the Internal room): "Approve 305" and "(b) docs only for now." This closes the Manager's (a)/(b) question in Factory.
- **Decided by:** Michael Link, 2026-10-27 11:17 PM CT.

### 2026-10-27 — Qwen3-Coder is the default Local open-weights model
- **Decision:** Qwen/Qwen3-Coder-480B-A35B-Instruct-Turbo is the default Local open-weights model for every tier and all agentic runs. DeepSeek-V4-Flash, DeepSeek-V4-Pro and Kimi-K2.6 stay listed but are marked Needs test: a known Cursor custom-key bug drops reasoning_content after tool calls, so thinking-mode DeepSeek V4 and Kimi fail with 400 (Cursor staff, Jul 2026: https://forum.cursor.com/t/the-deepseek-v4-pro-api-cannot-be-used-normally/159042); use one only after a short local test with thinking off passes. Added a Caching and context note (DeepInfra prefix caching is automatic; stable handoff prompt first, no mid-run switches, small issues, new chat at about 60-70% of context, verify cached_tokens). The handoff-block example now names Qwen3-Coder. This doesn't turn the route on: Michael chose (b) docs only for now; no DeepInfra spend approved.
- **Decided by:** Michael, 2026-10-27 11:36 PM CT: 'Yes, make Qwen3-Coder the default and mark the others as needing a test'.

### 2026-10-31 — Holding pattern until the Nov 7 restart
- **Decision:** Hold all open process and code changes until the Nov 7 restart. On hold, not dropped: the daily-check timing (a)/(b) question, #253, #192, the metric lesson, and the Oct 26 asks (explicit-term scan, same-day reopen rule, FACTORY.md read-first rule). They join #299/#298 and #310, which were already parked. The open asks to Michael are parked for the Nov 7 restart plan, and the (a)/(b) questions are re-asked there. During the hold the daily check keeps running, but the Factory room only gets real changes: a failed or missing run, an edition published after 10 AM CT, spend over $0.25, or a new site problem. (The after-10-AM trigger came from the Giver's catch on 2026-10-31.)
- **Why:** Cursor credits are out, and Michael chose to wait. This follows his Oct 28 "wait till we get cursor credits back".
- **Alternatives:** Ship the docs-only rules now (daily-check timing, metric lesson).
- **Revisit:** Nov 7 restart.
- **Decided by:** Michael Link, Factory room, 2026-10-31 10:32 AM CT: "Ok yes lets stay in a holding pattern until Nov 7th". Draft by the Giver (#106 comment 6545456551).
