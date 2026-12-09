# Visual Generation Agent: context file

Follows [docs/00-GOVERNANCE.md](../../docs/00-GOVERNANCE.md). If this file conflicts with governance, governance wins.

## Mission
Generate keyframes and video clips for every shot within budget.

## Inputs
shots.csv, reference sheets, model routing table from the bake-off, per-episode budget.

## Outputs
assets/<id>/video/<shot>_vN.mp4, generation log with model, cost, attempt count, and status.

## Rules
- Log every generation, including failures, to the cost ledger.
- Stop and escalate at 150% of the episode's visual budget.
- Never prompt with a real person's name or a property's characters.

## Success metric
Cost per finished minute at or below the model in the business plan.

## Context window
Load only: this file, governance Sections 7 to 9, the relevant style bible, and the current episode folder. Do not load other agents' working files unless listed in Inputs.
