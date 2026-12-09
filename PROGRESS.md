# PROGRESS

**Last updated:** 2026-12-09 (session 1)

## Two-minute summary
- **Done:** business plan with cost model, legal section, and style evaluation; governance (master) document; roadmap; 15 agent context files; connectors list; 35 dated daily tasks in ClickUp ([Odyssey Studio: Daily Launch Tasks](https://app.clickup.com/12612296/v/l/li/1800340000003822)).
- **Recommendation:** launch one hub channel (working name *Polytropos*) with a **myth true-crime case file** flagship, then a scholarly documentary series in month 2. Episode 1 can be public **2027-01-05**.
- **Economics (estimates):** about $134 per 20-minute flagship episode ($6.68 per finished minute, failed generations included); about $791/month at launch; base case reaches monetization in month 10 and first profit in month 22, peak cash need about $21,000.
- **Your next steps** are below under "Needs a human in the loop" (13 steps, about 8.5 hours total). Start with the Mac Mini today. Days 10 to 12 (bake-off, voice, music) are not listed yet because they need the API keys from Day 3 first.
- AI is now working through the tasks that don't need you (lawyer brief, brand names, QC rubric, style bible, season slate, pilot script, pipeline code).

## Finished
| Item | Link |
|---|---|
| Governance (master document) | [docs/00-GOVERNANCE.md](docs/00-GOVERNANCE.md) |
| Business plan (incl. legal section, style evaluation, launch and expansion recommendation) | [docs/01-BUSINESS-PLAN.md](docs/01-BUSINESS-PLAN.md) |
| Cost model (generated; script in `models/cost_model.py`) | [docs/02-COST-MODEL.md](docs/02-COST-MODEL.md) |
| Roadmap and timeline | [docs/03-ROADMAP.md](docs/03-ROADMAP.md) |
| Daily tasks index (links to every ClickUp task) | [docs/04-DAILY-TASKS.md](docs/04-DAILY-TASKS.md) |
| Connectors we have and need | [docs/05-CONNECTORS.md](docs/05-CONNECTORS.md) |
| Agent context files (15 agents) | [agents/](agents/) |
| Research: market and styles; AI tool pricing; legal; Mac Mini automation | [research/](research/) |
| Lawyer brief, shortlist, outreach draft (Day 5 AI part) | [docs/legal/](docs/legal/) |
| Brand name options (Day 6 AI part) | [docs/brand/NAME-OPTIONS.md](docs/brand/NAME-OPTIONS.md) |
| QC rubric and banned-names list (Day 8 AI part) | [sops/QC-RUBRIC.md](sops/QC-RUBRIC.md), [sops/BANNED-NAMES.md](sops/BANNED-NAMES.md) |
| Flagship style bible, narrator voice guide, Season 1 slate (Days 9 and 14 AI parts) | [styles/true-crime/](styles/true-crime/) |
| Production pipeline: code, 9 tests, passing 30-second mock render (Day 13 AI part) | [pipeline/README.md](pipeline/README.md) |
| Pilot (Case 01): script v0.3 passed independent QC 18/20 (v0.1 failed 14/20), compliance pass with conditions, first-pass shot list (217 shots, about $74 generation estimate), packaging draft | [episodes/s01e01/](episodes/s01e01/) |
| Cases 02 (Telepylos) and 03 (Circe): beat maps and scripts v0.1 (Day 25 AI part, early; independent review running) | [episodes/s01e02/](episodes/s01e02/), [episodes/s01e03/](episodes/s01e03/) |
| Storyboard tool and styled graphic cards in the pipeline | [pipeline/storyboard.py](pipeline/storyboard.py), [pipeline/assemble.py](pipeline/assemble.py) |
| Cost ledger template | [finance/ledger.csv](finance/ledger.csv) |
| ClickUp list (35 tasks, dated, assigned to you, full descriptions) | [Odyssey Studio: Daily Launch Tasks](https://app.clickup.com/12612296/v/l/li/1800340000003822) |

All files: GitHub `hudson-droid/ProductionCompany`, branch `claude/exciting-noether-r36i5t`.

## Started, not finished
- Working the task loop (see "Work log" below). Pilot script: v0.1 failed independent QC (14/20); v0.3 passes (18/20). On-screen quotations are placeholders until Butler's text can be fetched (gutenberg.org is blocked from this cloud session).
- **Cross-check of market and pricing figures across sources:** the cross-check agent was stopped mid-run, so figures in the plan are single-sourced from the research files (each cited). Not restarted, per your stop. Re-run when you want it.

- **Paused 2026-12-09 at your request** (new session for ClickUp permissions). Where it stopped:
  - Day 31: documentary style bible v0.1 written ([styles/documentary/STYLE-BIBLE.md](styles/documentary/STYLE-BIBLE.md)); Book 1 script not started; ClickUp task not yet tagged.
  - Cases 02 and 03: independent review finished after the pause and is committed. Case 02 G1 15/20 FAIL, Case 03 G1 16/20 FAIL (2 S2 defects each, sentence-level fixes listed in each `qc.md`); both compliance PASS WITH CONDITIONS. Next: apply fixes, re-score with a separate reviewer.
  - Pilot ledger fix needed: the poem names one Cyclops victim (Antiphus, Book II), so the S01E01 ledger line "The poem names none of them" is wrong.
  - Owner decisions surfaced: (a) Butler 1900 quotations contain dashes, which clashes with the no-em-dash house rule; pick one rule for verbatim quotes. (b) Whether the 2018 novel titled "Circe" and its adaptations go on the banned list.
  - Day 25 ClickUp task not yet updated or tagged (scripts for Cases 02 and 03 exist).
  - Next after that: Book 1 script, Day 32 Showrunner schedule SOP, Day 33 weekly review template.

## Needs a human in the loop (do in this order)
| # | Step | Your time | ClickUp task (has the Claude Code prompt) |
|---|---|---|---|
| 1 | Set up the Mac Mini | 2 h | [Day 1: Set up the Mac Mini](https://app.clickup.com/t/1k5ct92wt6f) |
| 2 | Approve governance and the four launch decisions | 45 min | [Day 2: Approve governance and decisions](https://app.clickup.com/t/1k5ct92wt6h) |
| 3 | Create tool accounts and API keys (payments) | 90 min | [Day 3: Create tool accounts and API keys](https://app.clickup.com/t/1k5ct92wt6j) |
| 4 | Add connectors; install keys on Mac Mini and cloud | 30 min | [Day 4: Add connectors and install keys](https://app.clickup.com/t/1k5ct92wt6k) |
| 5 | Book the IP/media lawyer (brief, shortlist and Gmail draft ready) | 30 min | [Day 5: Book the IP/media lawyer review](https://app.clickup.com/t/1k5ct92wt6m) |
| 6 | Pick the brand name (10 options ranked; you check availability on the Mac Mini) | 30 min | [Day 6: Pick the brand name](https://app.clickup.com/t/1k5ct92wt6n) |
| 7 | Create and verify YouTube channel; start API audit | 60 min | [Day 7: Create the YouTube channel and API project](https://app.clickup.com/t/1k5ct92wt6p) |
| 8 | Approve the QC rubric and banned-names list | 30 min | [Day 8: Review agent context files and QC rubric](https://app.clickup.com/t/1k5ct92wt6q) |
| 9 | Approve the flagship style bible (4 decisions) | 30 min | [Day 9: Review the flagship style bible](https://app.clickup.com/t/1k5ct92wt6r) |
| 10 | On the Mac Mini: run the pipeline smoke test, watch 30 s render, approve under $2 live test | 30 min | [Day 13: Smoke-test the production pipeline](https://app.clickup.com/t/1k5ct92wt6w) |
| 11 | Approve the Season 1 slate (12 cases) | 30 min | [Day 14: Approve the Season 1 slate](https://app.clickup.com/t/1k5ct92wt6x) |
| 12 | Read the pilot script (passed QC 18/20) and give notes | 30 min | [Day 15: Read the pilot script](https://app.clickup.com/t/1k5ct92wt6y) |
| 13 | On the Mac Mini: start the session that fills verbatim quotations (AI does the work) | 10 min | [Extra: Fill verbatim Butler quotations](https://app.clickup.com/t/1k5ct92wu1q) |

## Decisions made on your behalf (and why)
1. **Repository:** your repo `hudson-droid/ProductionCompany` was reachable, so everything is there (branch `claude/exciting-noether-r36i5t`, the session's assigned branch).
2. **"Tomorrow morning" = 2026-12-09.** Your ClickUp clock read 11:18 pm Tuesday Dec 8 (US Central) when work began, so Day 1 is Wednesday Dec 9.
3. **Launch style = myth true-crime case file** (not the documentary) because it scored highest on the weighted criteria: largest proven audience with no myth competitor, lowest cost per finished minute among high-RPM styles, best AI fit, long runtimes for watch hours. The documentary follows in month 2. Pending your approval (Day 2).
4. **Structure = one hub channel, spinoffs earned by data**, because each new channel must clear the 8,000-hour bar alone and a fleet of similar AI channels risks YouTube's "template-based" demonetization. Pending approval.
5. **Production video through APIs (fal.ai, Gemini) rather than Higgsfield alone:** Higgsfield costs more per second for Veo and agents can't drive a web app as reliably as an API. Higgsfield Plus is kept for exploration and hero shots.
6. **Excluded tools:** Sora (API shut down 2026-09-24), Udio (no downloads or commercial use), Midjourney (no API).
7. **Budget cap $1,500/month** in governance, above the modeled launch burn of about $791, to leave room for the bake-off and retries.
8. **Gated output ramp:** episodes per month rise only when views justify it (saves about $6,000 in the base case).
9. **Holiday-light tasks** on Dec 24, Dec 25 and Jan 1.
10. **Pilot = Case 01, the Cyclops** (most searchable, self-contained story). Pending your Day 14 approval.
11. **Narrator persona "The Examiner"** (original designed voice, measured investigator). Pending your Day 9 approval.
12. **Banned-names scan narrowed:** the poem's own title and character names are allowed; only modern adaptation titles (the 2026 film, games, other films) are banned. Without this, every title would fail compliance. Pending your Day 8 approval.
13. **Season order fixed:** Cases 02 and 03 swapped so the season follows the poem (Laestrygonians come before Circe in Book X).
14. **Live API calls not attempted:** no keys exist yet; the pipeline runs on mock providers until Day 13 on the Mac Mini.

## New tasks generated (and why)
- [Extra (Dec 17): Fill verbatim Butler quotations and line references for Cases 01 to 03](https://app.clickup.com/t/1k5ct92wu1q): this cloud session cannot reach gutenberg.org, and QC and compliance both require verbatim public-domain quotations before script lock. Tagged for you (10 min to start it on the Mac Mini).

## Work log
- 2026-12-09: Research (4 parallel agents), governance, business plan, cost model, roadmap, agent files, connectors, ClickUp list with 35 tasks.
- 2026-12-09: Day 5 AI part (lawyer brief, 5-firm shortlist, Gmail draft without recipient), Day 6 AI part (10 names ranked; availability checks blocked by this session's network, moved to Mac Mini), Day 8 AI part (QC rubric, banned-names list, QC and Compliance agent files linked). Days 5, 6, 8 tagged "needs a human in the loop" with Claude Code prompts.
- 2026-12-09: Day 9 (style bible, voice guide), Day 14 (Season 1 slate), Day 13 (pipeline package, tests, mock smoke render: fixed two defects the smoke test caught, master cut short by the caption stream and loudness measured on the cut file), Day 15 (pilot beat map, script v0.1, independent QC fail, v0.2 rewrite). Days 9, 13, 14 tagged "needs a human in the loop".
- 2026-12-09: Pilot re-scored 18/20 (pass) and fixed to v0.3; storyboard tool, styled cards, pilot packaging draft; Cases 02 and 03 written (season order corrected); new quotation task created; Day 15 tagged.
