# S01E01 The Cyclops Case: G2 compliance review (script stage)

**Item reviewed:** `episodes/s01e01/script.md` v0.1 and `beat-map.md`. No shot prompts, voice list, music records or packaging exist yet; those parts of G2 are re-run when they do.
**Reviewer:** Compliance Reviewer (independent instance; did not write the script). Date: 2026-12-09.
**Checked against:** Governance Section 7 (rules 1 to 9) and Section 11; `sops/BANNED-NAMES.md`; `sops/QC-RUBRIC.md` G2 checks; style bible Sections 3, 8 and 9.
**Note:** this is not legal advice. Anything marked "Judgment" is the reviewer's opinion. Phrase checks against modern translations rely on the reviewer's memory, since no licensed texts were available for automated comparison.

## Verdict: **PASS WITH CONDITIONS**

No High flags. Two Medium flags escalate to the Owner (C1, C2). The script may proceed to v0.2 and storyboard. It may not lock until the conditions below are met. This pass does not cover the QC G1 result, which is a separate FAIL (see `qc.md`).

## Flags

| ID | Grade | Line(s) | Rule | Finding | Action |
|---|---|---|---|---|---|
| C1 | **Medium** | 56, 86, 146, 238 (`{{W1}}` to `{{W4}}`) | Gov 7.1; style bible 3.1, 13 | The on-screen quotations are unfilled, so the main S1 risk (modern-translation wording) cannot yet be cleared. Butler 1900 uses Ulysses, Neptune, Jove and "Noman", so there will be pressure to "fix" the names. Changing words inside a quote labeled Butler would be misattribution. Murray 1919 is public domain only in its original form; the 1995 Dimock revision of the Loeb is still in copyright. | Condition 1. Escalated to the Owner as a pending item, not a defect. |
| C2 | **Medium** | 254 ("the *Odyssey*"); every use of "Odysseus" | BANNED-NAMES Section 2 | A case-insensitive scan matches "The Odyssey" (listed for the 2026 film and the 1997 miniseries) and "Odysseus (any game or film title)". In this script both refer to Homer's poem and its hero, a neutral and necessary use, so this is fine in the script. For packaging, the list as written would High-flag the poem's own title and the hero's name. | Owner to clarify the list: the poem's title as "Homer's *Odyssey*" and the hero's name are allowed in packaging; film and game titles are not. Needed before G6. |
| C3 | Low | 150, 152, 166 ("Nobody", "Nobody is killing me") | Gov 7.1, 7.3 | Judgment: these are literal renderings of the Greek *Outis* and *Outis me kteinei*, shared by many translations, and not distinctive to any one modern version. The script does not reproduce any modern translation's longer phrasing of this exchange. | None. Keep it short; do not extend it into a quoted modern line. |
| C4 | Low | 232 ("sacker of cities") | Gov 7.1 | Judgment: the standard literal rendering of the epithet *ptoliporthos*. It is common to several translations, including (from memory) public-domain Murray 1919. Not distinctive. | None. Optional: verify it appears in Murray. |
| C5 | Low | Whole script | Gov 7.1, 7.3 | No phrase recognized as distinctive to Fagles, Lattimore, Wilson, Fitzgerald, Lombardo, Rieu, Green or Mendelsohn (judgment, from memory). Paraphrased facts ("twenty-two wagons", "screened with laurel", "pails of whey", "far better to listen") are generic or factual. The scan hit "green" (line 140, "green olive wood") is a false positive for the translator Peter Green. | None. |
| C6 | Low | 202 and its bracket note | Style bible 8; Gov 7.1 | Euripides' satyr play *Cyclops* (5th century BCE, public domain, not on the banned list) is handled correctly: as later tradition, unnamed in the narration, with the narration saying it is not used as evidence. | Condition 4 (description wording). |
| C7 | Low | 3, 4 (working series title "The Ithaca Files"; persona "The Examiner") | Gov 7.2, 7.5 | Neither is on the banned list. Judgment: "<Place> Files" is a common naming pattern also used by existing TV and book properties, and "Examiner" is a common publication name. Both are low risk but are packaging-level names. | Include both in the Day 6 brand and trademark check. |
| C8 | Low | 14, 24, 106, 172, 296 to 304 | Gov 7.2, 7.3; style bible 3.2 | The true-crime devices (case number, stamp, evidence board, red thread, "Tonight:", "Next time:") are generic genre conventions. Judgment: no signature phrase, title card, or structure of any specific show, podcast or host was recognized. None of the shows or hosts in BANNED-NAMES Section 1 is named. | None. Storyboard and Music must keep the ident and stamp sound original. |
| C9 | Low | 16, 18, 128 to 132 (cannibalism); 42 (Cicones killings); 160 (blinding) | Style bible 9; YouTube advertiser-friendly guidelines | The narration states the events plainly and without gore. The poem's graphic details (brains, the hissing eye) are omitted. The V notes comply: "Shadows only... No figures" (130), "Darkness... ember... cut to black" (158), never a face (98). Judgment: within Section 9, and likely ad-suitable as narrated mythological violence. The risk rises only if visuals depict it, especially in the cold open, where the first seconds mention cannibalism. | Condition 5. |
| C10 | Low | 258 to 262 (ram sacrifice); 210 to 218 (rams) | Style bible 9 (animals) | The sacrifice is described, not shown: the V note shows only altar smoke. The men are bound under live rams, with no harm shown. Compliant. | Visuals: no knife, no carcass. |
| C11 | Low | 42 | Style bible 9; YouTube | The raid is summarized as "kill the men and divide the spoils". The poem's capture of women is omitted, which avoids a sexual-violence implication. Compliant. | None. |
| C12 | Low | 182, 190, 292 ("trespass", "reckless endangerment", "GUILTY") | Gov 7; style bible 3.3; G2 "no sensitive-topic advice" | Modern legal terms are used as framing for a myth. No real crime, victim, suspect, case or legal advice is named or implied. | Keep the VERDICT card labeled as interpretation (also QC D3). |
| C13 | Low | Narrator (header line 4) | Gov 7.4 | The Examiner is to be a designed ElevenLabs voice per the style bible. The script describes no real person's voice. | Re-run G2 on the voice list (Day 11). |
| C14 | Low | Whole episode | Gov 7.8 | The content includes cannibalism and maiming and is not suitable for children. | Set "not made for kids" (Condition 6). |

**Banned-names scan (script, case-insensitive).** Hits: "Odysseus" (32, poem character, allowed; see C2); "the *Odyssey*" (1, poem title, allowed; see C2); "green" (1, false positive; see C5). No other hits from BANNED-NAMES Sections 1 to 4. No prompt wording such as "in the style of" or "voice like" appears in any V note.

**Section 7 rule-by-rule (script stage).**

| Rule | Status |
|---|---|
| 7.1 Source text | Pending (W1 to W4, C1) |
| 7.2 Style as loose inspiration | Pass (C8) |
| 7.3 Every line original | Pass (judgment; C3 to C5) |
| 7.4 No real-person likeness or voice | Pass at script stage; re-check the voice list (C13) |
| 7.5 No property names in packaging | Not yet applicable; policy clarification needed (C2, C7) |
| 7.6 Music | Not yet applicable |
| 7.7 Disclosure | Not yet applicable (Condition 7) |
| 7.8 Not made for kids | Condition 6 |
| 7.9 Compliance gate logged | This file |

## Conditions (all must be met before script lock; items 5 to 8 before publish)

1. **Witness statements.** Fill `{{W1}}` to `{{W4}}` with verbatim Butler 1900 text (Project Gutenberg #1727), or verbatim Murray 1919 (original edition, not the 1995 revision). Verify each word against the source file. Record the source and the paragraph or line location in the beat map. Each card carries an on-screen citation ("Butler, Book IX"). Use at most 40 words per card. Mark any trim with an ellipsis, and add no words. Keep Butler's name forms (Ulysses, Neptune, Jove, Noman) or use a bracketed gloss; never silently change them.
2. **No modern-translation wording in v0.2.** Any new lines (for example the restored third taunt and false gift offer, QC D4) must be original paraphrase or verbatim public-domain text. Compliance re-checks v0.2.
3. **Owner clarification of BANNED-NAMES Section 2** (C2) before any packaging uses "Odyssey" or "Odysseus".
4. **Description.** If Euripides is mentioned, present it as later tradition: e.g. "Later tradition: Euripides' satyr play *Cyclops* (5th century BCE) retells this episode as comedy; it is not a source for this case." Do not list it under "Sources". Sources line: Homer, *Odyssey* Book IX (also I, X, XII, XIII), trans. Samuel Butler (1900).
5. **Visuals (Section 9).** No depiction of eating, wounds, blood or the eye. Blinding: one shadowed frame only (beat map 17). Killings: fire and shadow, no figures. Nothing graphic in the first 30 s. Prompts use the style bible negative guidance ("gore, blood spray, real person likeness"). G2 re-runs on the shot prompt list.
6. **Audience setting:** "not made for kids".
7. **Disclosure:** set YouTube's altered or synthetic content disclosure as required, and include the AI-production line in the description (wording pending counsel).
8. **Re-run G2** on the voice list, music license records, shot prompts, title, thumbnail, description and tags; the series title and persona name go through the Day 6 brand check (C7).

## Escalations to the Owner (Medium)

- C1: witness-statement source text pending (informational; it clears when Condition 1 is met).
- C2: clarify that "Homer's *Odyssey*" and "Odysseus" (the poem and its hero) are permitted in packaging despite the case-insensitive BANNED-NAMES Section 2 entries.
