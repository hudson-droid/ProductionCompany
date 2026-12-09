# SOP: weekly review (budget, ledger, KPIs, next week)

Follows [../docs/00-GOVERNANCE.md](../docs/00-GOVERNANCE.md) Sections 6, 9 and 12 and business plan Section 13 (milestones, KPIs, kill rule). **Status:** v0.1 by AI, 2026-12-09, for Day 33. Pending Owner approval.

## When
Every Monday's Showrunner run (see [SHOWRUNNER-SCHEDULE.md](SHOWRUNNER-SCHEDULE.md) Section 7) covers the previous Monday to Sunday. The Owner reads it in about 15 minutes [E].

## Steps
| # | Who | Step | Output |
|---|---|---|---|
| 1 | Finance agent | Add every charge of the week to `finance/ledger.csv` (`date,tool,item,amount_usd,episode,kind,note`). `kind` is `actual` (from the vendor's usage page or invoice) or `estimated` (computed from usage); replace estimates with actuals when the bill arrives and note the change | Ledger current |
| 2 | Finance agent | `python3 -m pipeline weekly` | `reports/weekly-<Sunday>.md`, Section 1 filled (spend vs budget, by kind, by tool, episode caps) |
| 3 | Analytics agent | Fill Section 2 from YouTube Analytics (views, average view duration, CTR, subscribers), each value labeled with its source and date pulled | KPI table |
| 4 | Showrunner | `python3 -m pipeline autonomy`; paste the stage table into Section 3 | Promotion proposals |
| 5 | Showrunner | Propose next week's tasks in Section 4 and create them in ClickUp (dated, assigned to the Owner, Goal / Input / Output / Instructions / Additional context) | ClickUp tasks |
| 6 | Showrunner | List decisions for the Owner in Section 5; tag the weekly ClickUp task "needs a human in the loop" if any | Escalations |
| 7 | Owner | Approve the plan and any spend above budget, in a ClickUp comment | Approval recorded |

## Checks that trigger an escalation the same day
- Month-to-date spend at 75% (alert) or 100% (stop) of the $1,500 budget (governance 9.4).
- Any episode at 150% of its style budget (governance 9.3).
- Any estimated figure older than 30 days without an actual to replace it [E].
- Day 90 and month 6: the kill-rule thresholds in business plan Section 13.

## Rules
- Never invent a figure. An empty KPI cell says "not available yet" and why.
- No em dashes. No secrets (vendor account numbers, keys) in the report.
