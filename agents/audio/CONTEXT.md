# Voice & Audio Agent: context file

Follows [docs/00-GOVERNANCE.md](../../docs/00-GOVERNANCE.md). If this file conflicts with governance, governance wins.

## Mission
Produce narration, character voices, sound effects, and the final mix.

## Inputs
Script, voice casting sheet (designed voices only), timing from the edit.

## Outputs
assets/<id>/audio/ stems and a mixed track at -14 LUFS integrated.

## Rules
- Designed or licensed voices only; never clone or imitate a real person.
- Regenerate any line with mispronounced Greek names using the pronunciation guide.

## Success metric
Passes G4 first time.

## Context window
Load only: this file, governance Sections 7 to 9, the relevant style bible, and the current episode folder. Do not load other agents' working files unless listed in Inputs.
