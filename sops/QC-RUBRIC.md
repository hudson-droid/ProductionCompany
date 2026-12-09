# QC Rubric (gates G1 to G6)

Follows [../docs/00-GOVERNANCE.md](../docs/00-GOVERNANCE.md) Section 8. Used by the QC Inspector agent and by the Owner while stages are at L1/L2. Every score and defect is logged in `episodes/<id>/qc.md`.

**Pass bar:** total score at least 80/100 **and** zero Severity 1 or 2 defects. Each gate is scored on its own; the episode total is the weighted sum.

| Gate | Weight | Scored when |
|---|---|---|
| G1 Script | 20 | After each script draft |
| G2 Compliance | pass/fail (not scored; any fail blocks) | After script, after shot prompts, before publish |
| G3 Visual | 30 | After generation, per shot and for the reel |
| G4 Audio | 15 | After mix |
| G5 Assembly | 20 | After render |
| G6 Packaging | 15 | Before upload |

## Severity
| Severity | Definition | Effect |
|---|---|---|
| **S1** | Legal or policy risk; offensive or harmful content; broken or unwatchable video | Blocks publish; incident log if it reached the public; stage drops to L1 |
| **S2** | A defect a typical viewer would notice and that hurts trust or comprehension | Blocks publish |
| **S3** | Minor polish issue a professional would notice | Logged; may publish |

## G1 Script (20 points)
| Criterion | Points | What earns full points |
|---|---|---|
| Hook | 4 | The episode's crime/question is stated within the first 15 seconds (about 40 words) |
| Fidelity | 4 | Every plot claim maps to a book and line range in the beat map; interpretations are labeled as interpretations |
| Style | 4 | Follows the style bible structure, voice, and pacing targets; would not be mistaken for another series of ours |
| Originality | 4 | Every line original; no phrasing from modern translations, films, shows, or sketches |
| Length and flow | 4 | Within runtime target (words / 150 per minute); clear act turns; ends on a verdict and a hook to the next case |

**Defect examples:** S1: a sentence copied from a modern translation; a real person named as a suspect in a modern crime. S2: a factual error about the poem (wrong character, wrong book); hook after 30 seconds. S3: a clunky sentence; repeated adjective.

## G2 Compliance (pass/fail)
Checks: Governance Section 7 rules 1 to 9; banned-names list (`sops/BANNED-NAMES.md`); no property names in prompts or packaging; designed voices only; music license recorded; synthetic-content disclosure set where required; no graphic violence beyond the style bible's limit (advertiser suitability); no sensitive-topic advice. Flags graded Low/Medium/High; any High fails; Medium escalates to the Owner.

## G3 Visual (30 points)
| Criterion | Points | Full points when |
|---|---|---|
| Anatomy | 6 | No extra or fused fingers, broken limbs, melting faces, wrong eye direction in any frame at shot boundaries and midpoints |
| Character consistency | 6 | Each recurring character matches the reference sheet (face shape, hair, costume, age) across shots |
| Artifacts and text | 5 | No warping backgrounds, flicker, morphing objects, garbled text or fake letters on screen |
| Style match | 5 | Palette, lighting, grain and lens feel match the style bible |
| Period and setting | 4 | No anachronisms (modern objects, wrong architecture, metal that should be bronze) unless the style calls for it |
| Shot purpose | 4 | Each shot shows what the narration says at that moment |

**Defect examples:** S1: a face that resembles a real actor or public figure; nudity or gore beyond limits. S2: six fingers visible for more than 6 frames; a character's face changes between consecutive shots; on-screen gibberish text. S3: brief background shimmer; slightly mismatched color grade.

## G4 Audio (15 points)
| Criterion | Points | Full points when |
|---|---|---|
| Intelligibility | 4 | Every narration line clear at normal volume on phone speakers |
| Pronunciation | 3 | Greek names match `styles/<style>/VOICE.md` pronunciation guide |
| Levels | 4 | Integrated loudness -14 LUFS (+/- 1), true peak below -1 dBTP, no clipping, music ducks under voice |
| Music and SFX | 4 | Cues fit the beat; no abrupt cuts; every cue has a license record |

**Defect examples:** S1: an unlicensed or artist-imitating track. S2: mispronounced main character; clipping; music drowning narration. S3: a slightly late sound effect.

## G5 Assembly (20 points)
| Criterion | Points | Full points when |
|---|---|---|
| Pacing | 6 | Average shot length within the style bible's range; no dead air over 1.5 s unless intended |
| Sync | 4 | Visuals land on the narration beats they illustrate (within 10 frames) |
| Captions | 4 | Accurate captions (.srt), correct spelling of names, readable timing |
| Technical | 6 | Correct resolution and frame rate, no black or duplicate frames, no audio gaps over 300 ms, chapters present |

**Defect examples:** S1: render truncated or missing audio. S2: captions wrong for a whole section; shot clearly contradicting narration. S3: one caption slightly late.

## G6 Packaging (15 points)
| Criterion | Points | Full points when |
|---|---|---|
| Accuracy | 5 | Title and thumbnail promise what the episode delivers (no bait) |
| Clarity | 4 | Thumbnail readable at mobile size; at most 4 words on it |
| Compliance | 3 | No property names; AI-production line and sources in description; disclosure setting correct |
| Metadata | 3 | Chapters, playlist, tags, end screen, not made for kids |

**Defect examples:** S1: a property name or real person's likeness in the thumbnail. S2: title promises something the video doesn't cover. S3: one chapter title unclear.

## Procedure for the QC Inspector
1. Never score your own work (Governance Section 4).
2. G3: extract 4 frames per clip (first, 1/3, 2/3, last) and inspect every face and hand; for the final master, 1 frame every 2 seconds plus every shot boundary.
3. Log every defect: gate, severity, timestamp or shot ID, description, fix request.
4. Compute the score; pass only if the bar is met.
5. When the Owner reviews, record any S1/S2 defect the Owner found that QC missed ("missed defect"). This count drives autonomy promotion (Governance Section 6).
