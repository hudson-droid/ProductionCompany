# PROGRESS

**Last updated:** 2026-12-10 (session 2)

## Two-minute summary
- **Done:** business plan with cost model, legal section, and style evaluation; governance (master) document; roadmap; 15 agent context files; connectors list; 35 dated daily tasks in ClickUp ([Odyssey Studio: Daily Launch Tasks](https://app.clickup.com/12612296/v/l/li/1800340000003822)).
- **Recommendation:** launch one hub channel (working name *Polytropos*) with a **myth true-crime case file** flagship, then a scholarly documentary series in month 2. Episode 1 can be public **2027-01-05**.
- **Economics (estimates):** about $134 per 20-minute flagship episode ($6.68 per finished minute, failed generations included); about $791/month at launch; base case reaches monetization in month 10 and first profit in month 22, peak cash need about $21,000.
- **Your next steps** are below under "Needs a human in the loop" (13 steps, about 8.5 hours total). Start with the Mac Mini today. Days 10 to 12 (bake-off, voice, music) are not listed yet because they need the API keys from Day 3 first.
- **Session 2 so far:** Cases 02 and 03 pass independent QC (19/20 each, v0.3); documentary Book I script passes (17/20, v0.3); Showrunner daily-run SOP and weekly review SOP written, with tested report generators; launch kit and 48-hour report template drafted; Cases 04 (Elpenor), 05 (The Strait), 06 (The Cattle of the Sun) and 07 (Every Man on His Crew) pass (19/20, 19/20, 18/20, 18/20, v0.3); documentary Book II passes (18/20, v0.3). Six more steps now need you (Days 25, 31, 32, 33, a new Jan 13 script skim, and three proposals added to Day 8). The Mac Mini quotation task now covers all eight scripts.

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
| Cases 02 (Telepylos) and 03 (Circe): scripts v0.3; v0.1 failed independent QC (15/20, 16/20), v0.2 passed 19/20 each; compliance pass with conditions (Day 25 AI part) | [episodes/s01e02/](episodes/s01e02/), [episodes/s01e03/](episodes/s01e03/) |
| Documentary style bible v0.1 and Book I ("A House Full of Suitors"): beat map, script v0.3, independent QC 17/20 twice, compliance pass with conditions (Day 31 AI part) | [styles/documentary/](styles/documentary/), [episodes/d01e01/](episodes/d01e01/) |
| Showrunner daily scheduled-run SOP (Day 32 AI part) and weekly review SOP (Day 33 AI part) | [sops/SHOWRUNNER-SCHEDULE.md](sops/SHOWRUNNER-SCHEDULE.md), [sops/WEEKLY-REVIEW.md](sops/WEEKLY-REVIEW.md) |
| Weekly finance and autonomy report generators (`python3 -m pipeline weekly`, `autonomy`), autonomy log, first autonomy review (all stages L1); 13 tests pass | [pipeline/reports.py](pipeline/reports.py), [reports/](reports/) |
| Launch kit draft (Day 27 AI part) and 48-hour analytics template (Day 30) | [docs/launch/LAUNCH-KIT.md](docs/launch/LAUNCH-KIT.md), [reports/TEMPLATE-48h.md](reports/TEMPLATE-48h.md) |
| Case 04 (Elpenor): script v0.3; v0.1 failed independent QC (19/20 with one S2: it claimed the poem never speaks well of Elpenor), v0.2 passed 19/20, v0.3 applies the last S3 fixes; compliance pass with conditions; Season 1 hook and Shorts for Case 04 revised | [episodes/s01e04/](episodes/s01e04/) |
| Case 05 (The Strait): script v0.3; v0.1 failed independent QC (18/20 with one S2: it left out the crew's fear at Charybdis), v0.2 passed 19/20; compliance pass with conditions | [episodes/s01e05/](episodes/s01e05/) |
| Case 06 (The Cattle of the Sun): script v0.3; v0.1 failed independent QC (17/20 with two S2: dropped the condition in Teiresias's prophecy; credited both prophets with a warning Odysseus gives to Circe alone), v0.2 passed 18/20; compliance pass with conditions; Season 1 hook and Shorts for Case 06 superseded | [episodes/s01e06/](episodes/s01e06/) |
| Case 07 (Every Man on His Crew, the full ledger): script v0.3; v0.1 failed independent QC (17/20 with two S2: left out the Telepylos scouting when testing the season's claim; said Eurylochus's death is untold), v0.2 passed 18/20; compliance pass with conditions; an Iliad line was cut as outside governance scope (returns only with your written approval) | [episodes/s01e07/](episodes/s01e07/) |
| Documentary Book II ("Telemachus Faces the Assembly"): beat map, script v0.3; v0.1 passed 17/20, v0.2 passed 18/20; compliance pass with conditions | [episodes/d01e02/](episodes/d01e02/) |
| Banned-name and quotation proposals P1 to P3 (for Day 8) | [sops/BANNED-NAMES-PROPOSED.md](sops/BANNED-NAMES-PROPOSED.md) |
| Storyboard tool and styled graphic cards in the pipeline | [pipeline/storyboard.py](pipeline/storyboard.py), [pipeline/assemble.py](pipeline/assemble.py) |
| Cost ledger template | [finance/ledger.csv](finance/ledger.csv) |
| ClickUp list (35 tasks, dated, assigned to you, full descriptions) | [Odyssey Studio: Daily Launch Tasks](https://app.clickup.com/12612296/v/l/li/1800340000003822) |

All files: GitHub `hudson-droid/ProductionCompany`, branch `claude/exciting-noether-r36i5t`.

## Started, not finished
- **Next in the loop:** Case 08 (Seven Years on Ogygia).
- **Quotations and line ranges:** every on-screen quotation card (Cases 01 to 04, Book I) is a placeholder until the Mac Mini quotation task runs (gutenberg.org is blocked here). Line ranges are from memory until checked against Murray 1919.
- **Cross-check of market and pricing figures across sources:** stopped mid-run in session 1, per your stop. Plan figures are single-sourced from the research files (each cited).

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
| 14 | Skim the Case 02 and 03 scripts (both passed 19/20) and approve or give notes. Tagged 2026-12-09 ~09:40 CT | 30 min | [Day 25: Skim the scripts for episodes 2 and 3](https://app.clickup.com/t/1k5ct92wt78) |
| 15 | Approve the documentary style bible and Book I script; decide five items incl. series title. Tagged 2026-12-09 ~10:05 CT | 30 min | [Day 31: Review the documentary series style bible and Book 1 script](https://app.clickup.com/t/1k5ct92wt7e) |
| 16 | On the Mac Mini: create the Showrunner's daily scheduled task, sit with the first run, approve promotions. Tagged 2026-12-09 ~09:10 CT | 45 min | [Day 32: Turn on the Showrunner's daily scheduled run](https://app.clickup.com/t/1k5ct92wt7f) |
| 17 | Read the first weekly review and approve next week's plan (report needs real data that week). Tagged 2026-12-09 ~09:10 CT | 30 min | [Day 33: Weekly review](https://app.clickup.com/t/1k5ct92wt7g) |
| 18 | Skim Cases 04 to 07 and documentary Book II (all passed independent QC), approve or give notes, and decide on Case 07's Iliad line. Created and tagged 2026-12-09 afternoon CT; Cases 06 and 07 added 2026-12-10 | 70 min | [Extra (Jan 13): Skim the scripts for Cases 04 to 07 and documentary Book II](https://app.clickup.com/t/1k5ct92ww8x) |

Row 13 (quotation task) was widened 2026-12-09 and 2026-12-10 to Cases 01 to 06 and Books I and II (Case 07 has its own W1 to W4 placeholders; add it when the task runs) (Case 05 W3 and W4 from Murray 1919). Day 8 (row 8) was updated 2026-12-09 ~10:25 CT: three new proposals (P1 Circe novel, P2 dashes in Butler quotes, P3 Pound's Canto I wording); now 35 min.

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
15. **Pushing to two branches:** this session's assigned branch is `claude/sweet-turing-imyuae`; every commit is also pushed to `claude/exciting-noether-r36i5t`, the branch you named, so your ClickUp prompts stay correct.
16. **Writer and reviewer are always separate agents:** one subagent writes or revises, a different one scores, so the writer never scores its own work.
17. **Documentary working title changed to "Homer's Odyssey, Book by Book":** compliance flagged "The Odyssey, Book by Book" because it starts with the 2026 film's exact title. Pending your Day 31 decision.
18. **Series-standard ledger card wording:** "Carried forward: 78 (77 unnamed; one, Antiphus, named in Book II), plus one scout and the crews of eleven ships at Telepylos (number not given)." The 500 estimate stays in Case 02 narration (labeled [E]) but is off the card, because the cards drifted between episodes (Case 04 QC D7).
19. **Day 27 and Day 30 AI parts drafted early,** since nothing else could move; both tasks stay untagged because they wait on the pilot upload and launch, not on you.
20. **Added `.claude/settings.json` allowing ClickUp tools** at your request, to stop approval prompts.
21. **Ledger wording from Case 05 on:** "plus Elpenor at Aiaia (named), plus six at the strait (unnamed)". Case 06 follows it; the brief's alternative wording was dropped to keep one form.

## New tasks generated (and why)
- [Extra (Jan 13): Skim the scripts for Cases 04 and 05 and documentary Book II](https://app.clickup.com/t/1k5ct92ww8x): scripts written ahead of the launch plan need your L1 approval before production, and no existing task covered them.
- [Extra (Dec 17): Fill verbatim Butler quotations and line references](https://app.clickup.com/t/1k5ct92wu1q) (now Cases 01 to 05 and Books I and II): this cloud session cannot reach gutenberg.org, and QC and compliance both require verbatim public-domain quotations before script lock. Tagged for you (10 min to start it on the Mac Mini).

## Work log
- 2026-12-09: Research (4 parallel agents), governance, business plan, cost model, roadmap, agent files, connectors, ClickUp list with 35 tasks.
- 2026-12-09: Day 5 AI part (lawyer brief, 5-firm shortlist, Gmail draft without recipient), Day 6 AI part (10 names ranked; availability checks blocked by this session's network, moved to Mac Mini), Day 8 AI part (QC rubric, banned-names list, QC and Compliance agent files linked). Days 5, 6, 8 tagged "needs a human in the loop" with Claude Code prompts.
- 2026-12-09: Day 9 (style bible, voice guide), Day 14 (Season 1 slate), Day 13 (pipeline package, tests, mock smoke render: fixed two defects the smoke test caught, master cut short by the caption stream and loudness measured on the cut file), Day 15 (pilot beat map, script v0.1, independent QC fail, v0.2 rewrite). Days 9, 13, 14 tagged "needs a human in the loop".
- 2026-12-09: Pilot re-scored 18/20 (pass) and fixed to v0.3; storyboard tool, styled cards, pilot packaging draft; Cases 02 and 03 written (season order corrected); new quotation task created; Day 15 tagged.
- 2026-12-09 (session 2): Cases 02 and 03 independently reviewed (fail), revised, re-scored 19/20 (pass), v0.3; Day 25 tagged. Documentary style bible and Book I script, passed 17/20 twice, v0.3; Day 31 tagged. Days 32 and 33 AI parts (SOPs, report generators, tests); both tagged. Launch kit and 48-hour template. Proposals P1 to P3; Day 8 updated. Case 04 written, reviewed (19/20, one S2), revised to v0.2, passed 19/20, v0.3; ledger wording standardized across Cases 02 to 04. Case 05 written, failed 18/20 (one S2), v0.2 passed 19/20, v0.3. Book II written, passed 17/20 then 18/20, v0.3; style bible Parry and Lord dates corrected. New task created for the Jan 13 skim; quotation task widened.
- 2026-12-10 (session 2): Case 06 written, failed 17/20 (two S2), v0.2 passed 18/20, v0.3 with S3 fixes and about 70 words trimmed; SEASON-1 Case 06 hook and Shorts superseded; skim and quotation tasks extended to Case 06. Case 07 written, failed 17/20 (two S2), v0.2 passed 18/20, v0.3; skim task extended to Case 07.
