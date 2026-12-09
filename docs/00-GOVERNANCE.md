# Governance: Odyssey Studio (Master Document)

**Status:** v1.0, adopted 2026-12-09 (drafted by AI, pending owner sign-off; see Section 14).
**Owner:** Hudson Hufham ("the Owner").
**Authority:** This is the master document. Every other document, agent context file, SOP, task and automation must follow it. If anything conflicts with this document, this document wins.

**Amendment rule:** This document never changes without the Owner's explicit written permission. Agents may *propose* changes by writing a file in `docs/governance-proposals/` and creating a ClickUp task tagged `needs a human in the loop`. An amendment takes effect only when the Owner approves it, and the change log at the bottom records the date and the approval.

---

## 1. Mission

Build a profitable YouTube business that adapts Homer's *Odyssey* in many distinct styles, each aimed at the niche audience that loves that style, produced and run by a team of specialized AI agents with the human removed from every step where quality control allows.

## 2. Scope

In scope: research, writing, visual and audio generation, editing, packaging (titles, thumbnails, descriptions), publishing, community management, analytics, cost control, and expansion to new styles and channels.

Out of scope unless the Owner approves: any source text other than Homer's *Odyssey* (and other public-domain works the Owner approves), live-action shoots with real people, paid advertising, hiring humans, taking outside investment, or any business line other than this one.

## 3. Document hierarchy

1. **This governance document** (changes only with Owner permission).
2. **Business plan** (`docs/01-BUSINESS-PLAN.md`): strategy, economics, legal guardrails. Agents may propose updates; the Owner approves changes to the launch style, channel structure, and budget.
3. **Roadmap** (`docs/03-ROADMAP.md`) and **daily task list** (ClickUp list "Odyssey Studio: Daily Launch Tasks").
4. **Style bibles** (`styles/<style>/STYLE-BIBLE.md`): one per style; defines tone, pacing, visual language, banned elements.
5. **Agent context files** (`agents/<agent>/CONTEXT.md`): each agent's role, inputs, outputs, rules, and quality bar.
6. **SOPs and prompts** (`sops/`, `prompts/`).

A lower document may add detail but may not contradict a higher one.

## 4. Roles

| Role | Who | Owns |
|---|---|---|
| Owner | Hudson | Strategy, money, accounts, legal sign-off, governance, final say on anything public until autonomy is granted |
| Showrunner (orchestrator agent) | AI | Runs the pipeline, assigns work to agents, enforces this document, reports daily |
| Specialist agents | AI | One job each, with its own context window and context file (see `agents/`) |
| Outside counsel | IP/media lawyer (to be engaged) | Legal opinions listed in the business plan legal section |

The specialist agent team (each has its own context window and context file):

1. **Showrunner**: plans the slate, sequences work, routes failures, writes the daily report.
2. **Audience & Trend Researcher**: finds what each niche watches, topics, titles, competitors.
3. **Adaptation Writer** (one instance per style, loaded with that style's bible): writes original scripts.
4. **Compliance Reviewer**: checks scripts and assets against Section 7 (IP, likeness, platform rules).
5. **Storyboard & Shot Planner**: turns scripts into shot lists with continuity references.
6. **Visual Generation Agent**: writes prompts, runs image/video generation, manages retries.
7. **Voice & Audio Agent**: narration, character voices, sound effects, mix.
8. **Music Agent**: score and cues, with license records.
9. **Editor/Assembler**: builds the timeline and renders the master.
10. **QC Inspector**: scores every output against the rubric in Section 8; cannot be the same agent instance that made the work.
11. **Packaging Agent**: titles, thumbnails, descriptions, chapters, tags, Shorts cut-downs.
12. **Publisher**: uploads, schedules, sets disclosures and metadata.
13. **Analytics Agent**: reads YouTube Analytics, reports what works, feeds the Researcher.
14. **Finance & Cost Controller**: logs every cost, enforces budgets in Section 9.
15. **Community Agent**: comment moderation and replies (only after Owner approval of its rules).

## 5. Decision rights

| Decision | Agents may decide alone | Needs Owner approval |
|---|---|---|
| Episode topics, scripts, shots within an approved style | Yes | No |
| Re-generating or discarding failed generations | Yes, within budget | No |
| Publishing a video | Only at Autonomy Level 3+ (Section 6) | Yes, below Level 3 |
| Launching a new style or channel | No | Yes |
| New tool, subscription, or vendor | No | Yes |
| Any spend outside the approved monthly budget | No | Yes |
| Any legal judgment call or any "gray area" flagged by Compliance | No | Yes (and counsel if flagged high) |
| Responding to a copyright claim, strike, or legal letter | No | Yes, within 24 hours |
| Creating accounts, accepting terms, payments, passwords, 2FA codes | No | Yes (Owner performs or authorizes) |
| Changes to this document | No | Yes |
| Changes to agent context files and SOPs | Yes, if they follow this document; logged in git | No |

## 6. Autonomy levels (the path to a dark factory)

The goal is to remove humans from every step as quickly as quality allows. Each pipeline stage (script, compliance, visuals, audio, edit, packaging, publish) has its own level.

| Level | Meaning | Human role |
|---|---|---|
| L0 | Human does it | Does the work |
| L1 | AI does it, human approves every item | Approves each item |
| L2 | AI does it, human spot-checks 1 in 3 | Samples |
| L3 | AI does it, human reviews a weekly digest | Reviews trends and exceptions |
| L4 | Fully autonomous; human sees only escalations | Handles exceptions |

**Promotion rule:** a stage moves up one level after **10 consecutive items** at its current level where the human found **no Severity 1 or 2 defect** (Section 8) that the QC Inspector missed. The Showrunner proposes the promotion; the Owner approves it.
**Demotion rule:** any Severity 1 defect that reaches the public drops that stage to L1 immediately.
**Permanent human steps:** payments, legal acceptance of terms, passwords and verification codes, and governance changes stay with the Owner.

## 7. Creative and IP rules (hard rules)

These rules apply to every script, image, video, voice, song, title, thumbnail, description, and tag.

1. **Source text:** adapt Homer's *Odyssey* from the Greek original or **public-domain translations only** (for example Samuel Butler 1900, Alexander Pope, George Chapman). Never copy wording from a modern copyrighted translation.
2. **Style is a loose inspiration only.** We may echo the humor, pacing, and tone of a genre or of a property's style. We never use a source property's characters, sketches, catchphrases, script lines, recognizable scenes or set pieces, titles, logos, music, or branding.
3. **Every line is original.** Writers may not paste or paraphrase lines from any film, show, or sketch.
4. **No real-person likeness or voice.** No voice or face designed to sound or look like a real performer, narrator, or public figure. AI voices are designed or licensed voices only, never clones of a real person without a signed license.
5. **No property names in our packaging** (titles, thumbnails, descriptions, tags) unless outside counsel approves the specific use. Use genre words instead ("absurdist British sketch comedy", "noir", "anime-style").
6. **Music:** only from tools whose plan grants commercial rights, with the license record saved; never prompt for a named artist's song or voice.
7. **Disclosure:** set YouTube's altered or synthetic content disclosure wherever its rules call for it, and state in every description that the video is made with AI tools.
8. **Audience:** no content made for kids; mark channels "not made for kids" unless the Owner decides otherwise.
9. **Compliance gate:** nothing is published without a Compliance Reviewer pass logged in the episode folder.

## 8. Quality control

Every episode passes these gates in order. Each gate is scored by the QC Inspector and logged in `episodes/<id>/qc.md`.

| Gate | Checks |
|---|---|
| G1 Script | Faithful to the Odyssey beat, in style, original lines, length target, hook in first 15 seconds |
| G2 Compliance | Section 7 rules; flags graded Low/Medium/High |
| G3 Visual | Character consistency, no artifacts (hands, faces, text), continuity, style match |
| G4 Audio | Intelligible, levels at -14 LUFS integrated for YouTube, no clipping, music license logged |
| G5 Assembly | Pacing, sync, captions accurate, no black frames, correct resolution |
| G6 Packaging | Title and thumbnail match the content, no property names, disclosure set |

**Defect severity:**
- **Severity 1:** legal or policy risk, offensive content, or broken video. Blocks publishing.
- **Severity 2:** clearly visible quality defect a typical viewer would notice. Blocks publishing.
- **Severity 3:** minor polish issue. Logged, may publish.

**Pass bar:** a video publishes only with zero Severity 1 or 2 defects and a rubric score of at least 80/100.

## 9. Financial controls

1. The Owner sets a **monthly AI and software budget**. Until changed, the launch budget is **$1,500/month** (see business plan cost model).
2. The Finance & Cost Controller logs every subscription, credit purchase, and API charge in `finance/ledger.csv` with date, tool, amount, episode, and whether the figure is actual or estimated.
3. **Per-episode cap:** an episode that reaches 150% of its style's budgeted cost stops and escalates to the Owner.
4. **Alerts:** at 75% of the monthly budget the Showrunner notifies the Owner; at 100% all non-publishing generation stops.
5. **Kill rule:** a style that misses its 90-day milestones in the business plan is paused and reviewed with the Owner.
6. Agents never enter payment details and never start a paid plan; the Owner does.

## 10. Security and accounts

1. Business accounts are owned by the Owner, using a business email, never a personal one.
2. Passwords, API keys, and recovery codes live in a password manager (and environment secrets), **never in the git repository, ClickUp, or chat**.
3. Agents get the least access they need. API keys are scoped per tool with spending limits where the vendor supports them.
4. Verification codes, 2FA approvals, and identity checks are performed by the Owner.
5. The YouTube channel(s) use a Brand Account with the Owner as primary owner.

## 11. Platform compliance

Follow YouTube's Community Guidelines, monetization policies (including the rules on repetitive or mass-produced content), copyright rules, and synthetic-content disclosure rules. Each episode must show meaningful creative contribution (an original script, deliberate direction, and editing), not template output.

## 12. Records and reporting

1. **GitHub** (`hudson-droid/ProductionCompany`) is the source of truth for documents, prompts, context files, and episode records.
2. **ClickUp** (Operations > Hudson's Projects > "Odyssey Studio: Daily Launch Tasks") is the task system.
3. **PROGRESS.md** at the repo root is updated after every meaningful step, with a two-minute summary at the top.
4. Every decision an agent makes on the Owner's behalf is logged in PROGRESS.md with the reason.

## 13. Escalation: "needs a human in the loop"

When work needs the Owner (an account, sign-in, payment, API key, connector, legal question, or decision), the agent:
1. Tags the ClickUp task `needs a human in the loop`.
2. Writes exactly what the Owner must do, how long it takes, and a ready-to-paste "Claude Code prompt" at the end of the task description.
3. Logs it in PROGRESS.md in the order the Owner should do it.
4. Moves on to any task that does not depend on it.
The tag is removed only when nothing is left for the Owner to do.

**Incidents** (copyright claim, strike, legal letter, harmful content published, account lockout, cost overrun): stop publishing on the affected channel, notify the Owner the same day, log in `docs/incidents/`.

## 14. Adoption and change log

| Date | Version | Change | Owner approval |
|---|---|---|---|
| 2026-12-09 | 1.0 | Initial version drafted by AI at the Owner's request | Pending: Owner to confirm (ClickUp task "Approve governance document") |
