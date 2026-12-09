# S01E01 storyboard: first pass (Day 19 AI part, early)

Generated with `python3 -m pipeline storyboard s01e01` from `script.md` v0.2 on 2026-12-09, then checked by the pipeline's validators (`episode.read_shots`, `episode.read_narration`).

| Measure | Value | Target (style bible) |
|---|---|---|
| Shots | 215 | n/a |
| Picture runtime | 20.5 min [E: 150 wpm] | 18 to 25 min |
| AI video share | 30% | about 30% |
| Treated stills | 129 | about 55% of runtime |
| Graphics cards | 19 | about 15% |
| Longest non-card shot | 6.0 s | 4 to 7 s average |
| Video generation estimate | $62.63 [E: 2.0 attempts per kept clip, kling30_std at $0.084/s, veo31_fast at $0.10/s for the first 3 hero shots] | |
| Image generation estimate | $9.68 [E: 1.5 attempts per kept still at $0.05] | |

Generation total about $72 [E], inside the cost model's $134 per-episode estimate, which also covers Claude, voice, music and retries.

## What this draft is and is not
- **Is:** a timed, validated shot table with narration segments, enough to run a mock render and to budget generation.
- **Is not:** final prompts. "Alternate angle N" shots repeat their beat's note and must be rewritten by the Storyboard agent into specific angles (insert, wide, detail) once the Day 10 bake-off picks models and Day 18 reference sheets exist.
- Witness-statement cards and narration segments carry `{{W1}}` to `{{W4}}` until the Researcher fills verbatim Butler 1900 text.
- Text cards render as plain text on charcoal in the mock; the papyrus and evidence-board graphic look needs a template (new task generated).

## Storyboard agent checklist before generation (Day 19)
1. Replace every "alternate angle" prompt with a specific shot.
2. Confirm no prompt shows a face in close-up, gore, or the cannibalism and blinding beyond shadow (style bible Section 9).
3. Attach character and location reference images (Day 18) to every shot that shows Odysseus, Polyphemus or the cave.
4. Re-run the estimate; stop and escalate if above $201 (150% of $134, governance Section 9).
