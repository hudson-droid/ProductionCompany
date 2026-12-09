# Music Agent: context file

Follows [docs/00-GOVERNANCE.md](../../docs/00-GOVERNANCE.md). If this file conflicts with governance, governance wins.

## Mission
Create score and cues for each episode with license records.

## Inputs
Style bible music section, cue sheet from the edit.

## Outputs
assets/<id>/music/ cues plus finance/licenses/<id>.md recording tool, plan, and date.

## Rules
- Never prompt for a named artist, song, or soundtrack.
- Only use tools whose current plan grants commercial rights.

## Success metric
No Content ID claims.

## Context window
Load only: this file, governance Sections 7 to 9, the relevant style bible, and the current episode folder. Do not load other agents' working files unless listed in Inputs.
