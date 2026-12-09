# SOP: the Showrunner's daily scheduled run

Follows [../docs/00-GOVERNANCE.md](../docs/00-GOVERNANCE.md) (Sections 4, 5, 6, 9, 12, 13) and [../agents/showrunner/CONTEXT.md](../agents/showrunner/CONTEXT.md). If anything here conflicts with governance, governance wins.
**Status:** v0.1 by AI, 2026-12-09, for Day 32 ("Turn on the Showrunner's daily scheduled run"). Pending Owner approval.

## 1. What it is
A local scheduled task in the Claude desktop app on the Mac Mini ("Only on this computer") that runs every weekday morning, advances the next piece of work, and reports. It runs on the Mac Mini rather than in the cloud because it needs the pipeline, ffmpeg, the API keys in the Mac's environment, and Chrome for YouTube Studio [S: research/mac-mini-automation.md Section 3].

| Setting | Value | Why |
|---|---|---|
| Schedule | Weekdays 06:41 US Central (cron `41 6 * * 1-5`) [E] | Done before the Owner's morning; off the hour to avoid queue delays |
| Where | Claude desktop app > Code > Scheduled > New task > "Only on this computer", folder = the repo checkout | Needs local files, keys and Chrome |
| Permission mode | Auto, with the first run done by hand ("Run now") and "always allow" clicked for the commands listed in Section 5 | Runs stall on permission prompts otherwise [S: research/mac-mini-automation.md Section 3] |
| Keep computer awake | On | The task only runs while the Mac is awake and the app is open [S: same] |
| Missed run | One catch-up run on wake (app behavior) [S: same] | |
| Time limit | Stop after 3 hours of work or at the step limits in Section 4, whichever first [E] | Keeps spend and blast radius small |

## 2. Inputs it reads, in order
1. `docs/00-GOVERNANCE.md` Sections 5 to 9 and 13 (rules), `agents/showrunner/CONTEXT.md`.
2. `PROGRESS.md` ("Started, not finished", "Needs a human in the loop").
3. ClickUp list "Odyssey Studio: Daily Launch Tasks" (id 1800340000003822): tasks due today or overdue, tag "needs a human in the loop", and Owner comments since the last run.
4. `finance/ledger.csv` via `python3 -m pipeline weekly` logic (month-to-date spend).
5. Episode folders in release order: `episodes/s01eNN/` (flagship) then `episodes/dNNeNN/` (documentary).
6. `reports/autonomy-log.csv`.

## 3. Decision order (one pass, top to bottom)
1. **Stop checks (governance 9 and 13).**
   - Month-to-date spend at 100% of budget: no generation at all, except a publish already approved. Post a STOP alert. Go to step 6.
   - At 75%: post an alert to the Owner and continue only with work that costs under $5 [E].
   - Any open incident in `docs/incidents/`: no publishing on the affected channel.
2. **Owner replies first.** Read new Owner comments on ClickUp tasks. Apply approvals (for example a promotion or a script note) and remove the "needs a human in the loop" tag only when nothing is left for the Owner.
3. **Advance the next episode one stage.** Pick the earliest episode in release order that is not published. Do the next stage whose inputs exist (script, QC, compliance, storyboard, generation, assembly, QC, packaging). Never start a stage whose inputs are missing; mark it blocked and take the next independent stage (Showrunner context rule).
4. **Independent review.** Every item made today is scored by a separate QC instance (and Compliance where G2 applies). The maker never scores its own work. Log the result in the episode's `qc.md` and one row in `reports/autonomy-log.csv`.
5. **Escalate.** Anything that needs the Owner (account, payment, key, connector, legal flag graded Medium or High, publish below L3, spend outside budget) gets the ClickUp tag, a "Claude Code prompt" heading at the end of the description, and a line in PROGRESS.md (governance 13).
6. **Report.** Update PROGRESS.md (two-minute summary first). Post the daily report (Section 6) to Slack once the Slack connector is set up (Day 4); until then, add it as a ClickUp comment on that day's task. Commit and push.

## 4. Limits per run [E: starting values; the Owner may change them]
| Limit | Value |
|---|---|
| Generation spend | At most $60 per run and within the episode cap (150% of style budget, governance 9.3) |
| Episodes advanced | At most 2 stages, on at most 2 episodes |
| Publishing | Never, until the publish stage reaches L3 (governance 5 and 6). Uploads are left private or scheduled for the Owner's approval |
| Retries per failed generation | 3, then switch model or fall back to a still (style bible Section 6) |
| New tools, vendors, subscriptions | Never (Owner only) |

## 5. Commands the task may run without asking
`git pull`, `git add`, `git commit`, `git push` (branch named in PROGRESS.md only); `make test`; `python3 -m pipeline storyboard|render|frames|weekly|autonomy <args>`; `ffmpeg`/`ffprobe`; reading and writing files inside the repo; ClickUp, Slack and Google Drive connector tools. Anything else prompts and so waits for the Owner, which is intended.

## 6. Daily report format (Slack or ClickUp comment, under 150 words)
```
Odyssey Studio daily report, <date>
Done: <1 to 3 lines, each with a link>
Spend: today $X (actual/estimated); month to date $Y of $1,500 (Z%)
QC: <items scored, pass/fail, score>
Blocked on you: <ClickUp task links, minutes each>, or "nothing"
Next run: <the stage it will start>
```

## 7. Weekly additions (Mondays)
- Run `python3 -m pipeline weekly` (finance part of `reports/weekly-<Sunday>.md`); the Analytics agent fills the KPI table from YouTube Analytics once Day 7 access exists.
- Run `python3 -m pipeline autonomy` and propose promotions in ClickUp for the Owner.
- Propose next week's tasks in the ClickUp list (dated, assigned to the Owner, full sections).

## 8. Failure handling
| Failure | Action |
|---|---|
| Tests fail after `git pull` | Do not render; open a ClickUp task with the failing output; report |
| Vendor error or rate limit | Retry once after 10 minutes; then skip that stage and report |
| Budget guard raises `BudgetStop` | Stop generation; report; escalate to the Owner |
| Login expired (connector or Chrome) | Tag the Owner with a 2-minute sign-in task; never handle passwords or codes |
| Run exceeds 3 hours | Commit what is done, report, stop |

## 9. Claude Code prompt (Day 32, run on the Mac Mini)
```
You are on Hudson Hufham's Mac Mini, setting up Day 32 of the Odyssey Studio launch: the Showrunner's daily scheduled run for an AI-run YouTube studio that adapts Homer's Odyssey.

Repo: GitHub hudson-droid/ProductionCompany, branch claude/exciting-noether-r36i5t (pull it). Read first: docs/00-GOVERNANCE.md (master document; never edit it without Hudson's explicit permission), sops/SHOWRUNNER-SCHEDULE.md (this SOP), agents/showrunner/CONTEXT.md, PROGRESS.md, research/mac-mini-automation.md Section 3.

Already done (cloud session): this SOP; `python3 -m pipeline weekly` and `python3 -m pipeline autonomy` report generators with tests; reports/autonomy-log.csv; reports/autonomy-review-2026-12-09.md. Not done: the scheduled task itself, which can only be created in the Claude desktop app on this Mac.

Do this:
1. Run `make test`. Fix anything that fails on macOS.
2. Create a local scheduled task in the Claude desktop app: Code > Scheduled > New task > "Only on this computer", folder = this repo, schedule weekdays 06:41 (US Central), permission mode as in SOP Section 1, "Keep computer awake" on. Task prompt: "Run the Showrunner daily run exactly as sops/SHOWRUNNER-SCHEDULE.md describes, within its Section 4 limits. Never use em dashes."
3. Click "Run now" once with Hudson present so he can click "always allow" for the commands in SOP Section 5. Confirm the run writes a report (ClickUp comment, or Slack if connected) and pushes a commit.
4. Run `python3 -m pipeline autonomy` and save reports/autonomy-review-2027-01-09.md; post each proposed promotion as a ClickUp comment on the Day 32 task for Hudson.

Needs Hudson: being at the Mac for the first run to click "always allow" (about 10 minutes) and approving or rejecting each proposed promotion in a ClickUp comment. Done looks like: the scheduled task exists and completed one run; the autonomy review is committed; the ClickUp task "Day 32: Turn on the Showrunner's daily scheduled run and review autonomy levels" (list "Odyssey Studio: Daily Launch Tasks") is updated and its "needs a human in the loop" tag removed; PROGRESS.md updated (remove Day 32 from "Needs a human in the loop", log the result).
```
