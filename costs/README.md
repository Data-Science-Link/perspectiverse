# Production call costs

Paid calls from each successful daily pipeline run. One row per service and model is appended to `costs/ledger.csv` on the `data-snapshot` branch. This page and `daily_spend_14d.svg` are regenerated from that ledger. They are not in `public/` and are not deployed to GitHub Pages.

DeepInfra labeling dollars are the provider's `usage.estimated_cost` on each response. Jev dollars are computed, not reported by the API: input tokens × $0.042 per 1,000,000 (published price dated 2026-10-08). Jev output tokens are free. R2 Standard list prices, dated 2026-10-08: $0.015 per GB-month of storage (one day is that price ÷ 30), $4.50 per million Class A operations, $0.36 per million Class B operations, egress free. R2 is currently inside the monthly free tier (10 GB-month storage, 1,000,000 Class A operations, and 10,000,000 Class B operations), so the R2 column and the chart show $0.00. Local embeddings, GitHub Actions, and Bluesky reads are not listed.

Posts are the `total_posts` figure in that run's `data.json` (claims that entered clustering). Planets are every planet written into that file, including section solar systems. Both are counted once per run, even when the run has a DeepInfra row, a Jev row, and an R2 row. `$ per 1,000 posts` is total dollars ÷ posts × 1,000. `$ per planet` is total dollars ÷ planets published. The table uses billed `cost_usd`. For R2 that is spend above the monthly free tier. `list_price_usd` is the list price of that row. A same-day rerun that shrinks storage records $0 rather than a credit. `failed_calls` is every non-success attempt. `retried_calls` and `final_failures` split that count. Rows written before the split store 0 in both new columns; their `failed_calls` figure is still the mixed count.

## Last 14 days

[![Trailing 14 UTC days: production spend (scheduled, or manual when no schedule) stacked below merge and test spend.](daily_spend_14d.svg)](#by-iso-week)

One bar per UTC day. The main label is production billed spend for that day (target about 0.25, fallback 0.30). A smaller gray label is merge- or test-triggered spend on the same day. The weekly table below still totals every row. The chart is rewritten on this branch each run.

## By ISO week

| ISO week | runs | LLM $ | Jev $ | R2 $ | total $ | posts processed | planets published | $ per 1,000 posts | $ per planet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-W49 | 4 | 0.22666152 | 0.12368207 | 0.00 | 0.35034359 | 400000 | 339 | 0.00087586 | 0.00103346 |
| 2026-W48 | 8 | 0.00 | 0.24932883 | 0.00 | 0.24932883 | 800000 | 685 | 0.00031166 | 0.00036398 |
| 2026-W47 | 11 | 0.00 | 0.34334694 | 0.00 | 0.34334694 | 1100000 | 889 | 0.00031213 | 0.00038622 |
| 2026-W46 | 7 | 0.36398834 | 0.21255074 | 0.00 | 0.57653908 | 700000 | 517 | 0.00082363 | 0.00111516 |
| 2026-W45 | 11 | 1.18733494 | 0.33454762 | 0.00 | 1.52188256 | 1100000 | 848 | 0.00138353 | 0.00179467 |
| 2026-W44 | 8 | 0.90741854 | 0.2508802 | 0.00 | 1.15829874 | 800000 | 627 | 0.00144787 | 0.00184737 |
| 2026-W43 | 10 | 1.06879854 | 0.29689834 | 0.00 | 1.36569688 | 800000 | 699 | 0.00170712 | 0.00195379 |
| 2026-W42 | 26 | 2.51582054 | 6.07929454 | 0.00 | 8.59511508 | 848840 | 2286 | 0.01012572 | 0.00375989 |
| 2026-W41 | 19 | 1.9501684 | 0.27965221 | 0.00 | 2.22982061 | 188086 | 2014 | 0.01185532 | 0.00110716 |

## Last 30 days

Runs whose `date_utc` is on or after 2026-11-03 (through 2026-12-03).

| runs | LLM $ | Jev $ | R2 $ | total $ | posts processed | planets published | $ per 1,000 posts | $ per planet |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 40 | 1.67993842 | 1.23254701 | 0.00 | 2.91248543 | 4000000 | 3203 | 0.00072812 | 0.0009093 |
