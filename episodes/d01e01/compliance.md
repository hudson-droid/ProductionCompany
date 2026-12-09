# D01E01 Odyssey Book 1: G2 compliance review (script stage)

**Item reviewed:** `episodes/d01e01/script.md` v0.1 (including its V notes and the draft "Description sources" block) and `beat-map.md`. No shot prompts, voice list, music records, thumbnail or final packaging exist yet; those parts of G2 are re-run when they do.
**Reviewer:** Compliance Reviewer (independent instance; did not write the script). Date: 2026-12-09.
**Checked against:** Governance Section 7 (rules 1 to 9) and Section 11; `sops/BANNED-NAMES.md`; `sops/QC-RUBRIC.md` G2 checks; `styles/documentary/STYLE-BIBLE.md` Sections 3, 5, 6, 8, 9; `styles/true-crime/STYLE-BIBLE.md` Section 9 (content limits).
**Note:** this is not legal advice. Anything marked "Judgment" is the reviewer's opinion. Phrase checks against modern translations rely on the reviewer's memory, since no licensed texts were available for automated comparison; where memory is uncertain this file says so.

## Verdict: **PASS WITH CONDITIONS**

No High flags. Four Medium flags escalate to the Owner (C1 to C4). The script may proceed to v0.2 and storyboard. It may not lock until Conditions 1 to 4 are met. The QC G1 result is separate (`qc.md`: PASS, 17/20).

## Flags

| ID | Grade | Line(s) | Rule | Finding | Action |
|---|---|---|---|---|---|
| C1 | **Medium** | 106 to 142 (`{{Q1}}` to `{{Q3}}`), 38 | Gov 7.1; style bible 3 | The three on-screen quotations are unfilled (gutenberg.org unreachable; routed to the Researcher on the Mac Mini). The main S1 risk, modern-translation wording on screen, cannot be cleared until they are filled. Butler's name forms (Ulysses, Jove, Minerva, and possibly Mercury in `{{Q2}}`) must be kept, not "corrected". Murray 1919 is usable only in its original form; the later revised Loeb (Dimock, 1995) is in copyright. From memory (uncertain), Butler's `{{Q3}}` sentence may contain a dash, which collides with the house no-em-dash rule (QC D12). | Condition 1. Pending item, not a defect. |
| C2 | **Medium** | 146, 150 | Gov 7.1, 7.3 | "speech is the business of men, and his most of all" and "war is the business of men". The meaning is the literal Greek. But the reviewer recalls (from memory, not verified) that Mary Beard's 2014 lecture, cited in this episode's description, quotes the passage in very similar words ("the business of men ... of me most of all"), and does not know which translation she quoted. If that wording comes from a copyrighted translation, these lines paraphrase it closely. Unsure, so Medium per the Compliance context file. | Condition 2 (reword; QC D11). Escalated. |
| C3 | **Medium** | 1, 3 (series and episode titles) | Gov 7.5; BANNED-NAMES Section 2 | The working series title "The Odyssey, Book by Book" begins with the exact title of the 2026 film, and this series would launch in the same year. The poem-title allowance in BANNED-NAMES Section 2 is still marked "pending Owner approval". Judgment: as a title, a bare "The Odyssey" risks implying a tie to the film, or being read as search-bait for it. The episode formula "Odyssey Book 1: ..." is lower risk because "Book 1" ties it to the poem. The scan hit "2026" on line 3 is a date in the header, not next to the title in packaging (false positive). | Condition 3. Escalated: Owner approves the Section 2 allowance; recommend "Homer's Odyssey, Book by Book" for the series title. |
| C4 | **Medium** | 205 to 209 (description sources) | Gov 7.4, 7.5; BANNED-NAMES Section 3 | Naming real modern scholars and their works in the description (M. I. Finley, *The World of Odysseus*; Mary Beard, "The Public Voice of Women", *Women & Power*). Judgment: a plain bibliographic citation is acceptable and expected; style bible Sections 7 and 9 require scholarship references in the description, and naming an author as a source is not a likeness, a voice or an impersonation. Two cautions: (a) Gov 7.5 bars "property names" in descriptions unless counsel approves, and read literally a book title is one; (b) Beard is a living public figure and a well-known television documentary presenter, so her name must never be used as a hook or imply that she took part in or endorses the video. Finley's title contains "Odysseus", which does not trigger the BANNED-NAMES scan rule (no film, game or studio context). | Condition 4. Escalated for a standing Owner/counsel ruling that source citations are a permitted use. |
| C5 | Low | 44 (V note: "Tell me, Muse...") | Gov 7.1; style bible 3 | Text styled as a quotation on screen that is not the public-domain wording (Butler and Murray both open "Tell me, O Muse", from memory). The exact three-word form opens Lattimore's 1965 translation. Three literal words are not distinctive, so Low, but on-screen quotations must be verbatim and cited. | Use verbatim Butler, cited (QC D3). |
| C6 | Low | 46, 84, 88, 114 | Gov 7.1, 7.3 | Short phrases that render the Greek literally and may coincide with modern translations: "learned their minds" (46; Murray has "whose mind he learned"; from memory Fagles also uses "learned their minds"); "rotting in the rain" (84; Murray); "pray for faster feet, not more gold" (84; Murray "swifter of foot"; the reviewer cannot rule out a near-identical compressed phrasing in a modern version); "No one ever really knows his own father" (88; Butler's proverb is "it is a wise child that knows his own father"; from memory Fagles has "has ever really known who gave him life"); "of many turns" (46, 114; a standard dictionary gloss of *polytropos*; the reviewer cannot confirm whether Mendelsohn's 2025 translation uses it). Judgment: none is a distinctive line; each is the literal content of the Greek in a different sentence. | Optional rewording of 88 to "No one can know for himself who his father is" and of 84 to "they would pray to run faster, not to be richer". No other action. |
| C7 | Low | Narrator brief (style bible 5; script line 4); V notes throughout | Gov 7.2, 7.4; style bible 3 | Imitation of a real documentary presenter or series look. The narrator brief ("warm, mid register, unhurried, gently amused, clear diction, neutral accent; a teacher reading aloud to adults") names no person and describes no real voice. The visual language (painterly seascapes, maps, museum-style objects, illuminated cards, slow moves on stills) is generic documentary grammar, not the signature of a specific series. Risks to watch: casting prompts or reference clips must not name or sample any presenter (the cited scholar Mary Beard is herself a TV presenter; BANNED-NAMES Section 1 lists Ken Burns and David Attenborough); the stills-with-motion technique must never be prompted or labeled by a presenter's name. Persona name "The Reader" is a generic word, also the title of a novel and film; low risk. | Re-run G2 on the voice list (Day 31 casting) and on shot prompts. Add "The Reader" to the brand check. |
| C8 | Low | 44 (V note: "in the style of an opening page") | BANNED-NAMES Section 4 | Scan hit on "in the style of". It names no artist, director, studio or show, so it is a false positive. But if copied into a generation prompt it will trip automated scans. | Storyboard: write "styled as an illuminated opening page". |
| C9 | Low | 58, 60, 66, 84, 94, 174 | True-crime bible 9; style bible 8; YouTube advertiser-friendly guidelines | Violence in Book I is narrated only: Aegisthus' killing of Agamemnon (V note 60: empty feast table, cup on its side, no figures); Orestes' revenge; the blinding of Polyphemus (mentioned, not shown); bones in the rain (narration only); ritual sacrifices (narrated). V note 174 shows animal bones after a feast and a sleeping dog: acceptable, no carcass or harm to animals. If QC D7 restores Athena's "kill them" advice, it stays narration only. Judgment: within limits and likely ad-suitable. | Condition 5. |
| C10 | Low | 52, 70, 76, 90, 134, 144 | Gov 7.4; style bible 3 | No real-person likeness: gods as tall shapes with no faces, Mentes from behind, hands only, Penelope veiled and from behind. Compliant at script stage. | G3 checks every face for resemblance to a real person. |
| C11 | Low | 210 (draft AI line) | Gov 7.7, 7.8 | The draft disclosure line exists ("Made with AI tools for visuals and narration; all writing is original and checked by a human editor"). The "checked by a human editor" claim must be true when published. Book I is mild, but the series is adult study material and later books include violence. | Conditions 6 and 7. |
| C12 | Low | 198 | Gov 7.5 | The cross-promotion names our own flagship, "The Ithaca Files", Case 09, which matches the flagship slate (Agamemnon). Own brand; the series name is already in the Day 6 brand check (S01E01 C7). | None beyond the brand check. |

**Banned-names scan (script, beat map and description block, case-insensitive).** Hits: "Odysseus" (16, poem character, allowed); "Odyssey" (4: title line 1, series line 3, line 12 "Homer's *Odyssey*", description line 206; all refer to the poem; packaging use is C3); "2026" (1, header date, false positive, C3); "in the style of" (1, false positive, C8). No hits for any translator name (Wilson, Fagles, Fitzgerald, Lattimore, Lombardo, Rieu, Green, Mendelsohn), any Section 1 property, presenter or studio, "voice like", or any film, cast, trailer or game reference.

**Section 7 rule-by-rule (script stage).**

| Rule | Status |
|---|---|
| 7.1 Source text | Pending (`{{Q1}}` to `{{Q3}}`, C1); C2 and C5 to fix |
| 7.2 Style as loose inspiration | Pass (C7) |
| 7.3 Every line original | Pass with C2 to fix (judgment; C6 Low) |
| 7.4 No real-person likeness or voice | Pass at script stage; re-check voice list and prompts (C7, C10) |
| 7.5 No property names in packaging | Not yet applicable; Owner rulings needed (C3, C4) |
| 7.6 Music | Not yet applicable |
| 7.7 Disclosure | Draft line present; Condition 7 |
| 7.8 Not made for kids | Condition 6 |
| 7.9 Compliance gate logged | This file |

## Conditions (1 to 4 before script lock; 5 to 8 before publish)

1. **Quotation cards.** Fill `{{Q1}}` to `{{Q3}}` with verbatim Butler 1900 text (Project Gutenberg #1727, verify the number), or verbatim Murray 1919 original edition (not the 1995 revision). Check every word against the source file. Record the source and the paragraph or line location in the beat map. Each card carries "Butler (1900), Book I" on screen, at most 40 words, any trim marked with an ellipsis, no added words, Butler's name forms kept (add Mercury to the name note at line 38 if it appears). If the verbatim text contains a dash, trim before it with an ellipsis or obtain an Owner ruling that verbatim quotations are exempt from the house dash rule. Replace the "Tell me, Muse..." card with the verbatim opening (C5).
2. **Reword lines 146 and 150** so they do not track the wording of any quoted modern translation (C2; QC D11). Compliance re-checks v0.2, including any new lines added for QC D6 and D7.
3. **Owner rules on titles** (C3): approve the BANNED-NAMES Section 2 allowance for the poem's title, and choose a series title that cannot be read as tied to the 2026 film (recommended: "Homer's Odyssey, Book by Book"). Needed before G6.
4. **Owner or counsel rules on source citations** (C4). Until then, the description may cite scholars only in a "Sources" list, in plain bibliographic form (author, title, year), with no name in the title, thumbnail, tags or chapter titles, no wording that implies participation or endorsement, no quotation from their copyrighted works, and no image or voice of them anywhere.
5. **Visuals (content limits).** No depiction of killing, wounds, blood, the blinding or animal harm; feast debris without carcasses; no faces in close-up for gods or Penelope. G2 re-runs on the shot prompt list; prompts use the style bible suffix ("no text, no modern objects, no real person likeness").
6. **Audience setting:** "not made for kids".
7. **Disclosure:** set YouTube's altered or synthetic content disclosure where its rules require it, and keep the AI-production line in the description (wording pending counsel; it must be true as published).
8. **Re-run G2** on the voice list and casting prompt (no presenter named or sampled, C7), music license records, shot prompts (C8), title, thumbnail, description and tags.

## Escalations to the Owner (Medium)

- C1: quotation text pending (informational; clears when Condition 1 is met).
- C2: "business of men" wording may track a modern translation via the cited lecture; reword (cheap fix).
- C3: series title "The Odyssey, Book by Book" versus the 2026 film; approve the Section 2 allowance and consider "Homer's Odyssey, Book by Book".
- C4: standing ruling that bibliographic citations of real scholars and their book titles in descriptions are a permitted use under Gov 7.5, with the safeguards in Condition 4.

## Re-check of v0.2 (2026-12-09)

**Item reviewed:** `episodes/d01e01/script.md` v0.2 (commit 47c5703), every changed or added line (diffed against v0.1, commit 3c720c8), the V notes, the "Description sources" block and the "Changes in v0.2" table; `beat-map.md` (unchanged).
**Reviewer:** Compliance Reviewer, independent instance (did not write the script or the v0.1 review). Date: 2026-12-09.
**Sources reachable this session:** Project Gutenberg eBook #1727 (confirmed: *The Odyssey*, translator Samuel Butler) and the Perseus Digital Library text of A. T. Murray's *Odyssey* (1919, as stated on its title page there) and *Iliad* (1924). Phrase checks against modern translations still rely on the reviewer's memory, since no licensed text was available; where memory is uncertain this section says so. This is not legal advice.

### Verdict: **PASS WITH CONDITIONS** (unchanged)

No High flags. Open Medium flags escalated to the Owner: C1, C3, C4 (carried over) and new **C13**. C2 is closed as raised and replaced by C13. The script may proceed to storyboard; it may not lock until Conditions 1 to 4 are met. QC G1 is separate (`qc.md` re-score: PASS, 17/20).

### Status of C1 to C12

| ID | Grade | Status | Note |
|---|---|---|---|
| C1 | Medium | **Open (progress)** | Cards still unfilled. Gutenberg #1727 is now reachable and verified as Butler. Confirmed: Butler opens "Tell me, O Muse,"; Butler's Zeus speech uses "Mercury" (now in the line 38 note); Butler's Telemachus sentence contains a dash, plus a footnote marker, immediately before "for it is I who am master here". Candidate excerpts below. |
| C2 | Medium | **Closed as raised; see C13** | "the business of men" removed from lines 146 and 156. The replacement wording raises a smaller question of the same kind. |
| C3 | Medium | **Open (Owner)** | Script header now "Homer's Odyssey, Book by Book (working... Owner to confirm)". Still needed: the Owner's ruling on the BANNED-NAMES Section 2 allowance and on the series title. Not yet propagated: `beat-map.md` line 3 and the style bible's working title still read "The Odyssey, Book by Book" (internal documents, not packaging; update when the Owner rules). The header's quoted old title and its "2026-12-09" date are scan false positives (a history note and a date, not packaging). |
| C4 | Medium | **Open (Owner/counsel)** | Description sources unchanged. Condition 4 safeguards still apply. |
| C5 | Low | **Resolved** | Line 44 card is verbatim Butler, "Tell me, O Muse...", cited "Butler (1900), Book I". Verified against Gutenberg #1727. |
| C6 | Low | **Reduced** | "learned their minds" (old line 46) was cut with the proem trim. Lines 82, 86 and 114 unchanged; still Low, optional rewording as before. See C14 for one new literal phrase. |
| C7 | Low | Unchanged | Re-run at casting and shot prompts. |
| C8 | Low | **Resolved in the script** | Line 44 V note now "card styled as an opening page". Residual: the "Changes in v0.2" table (line 235) quotes the removed phrase "in the style of"; the table must not be copied into Storyboard prompts. |
| C9 | Low | Unchanged, re-checked | New violent content is narration only: Athena's "think how to kill these men, by cunning or in the open" and Orestes' fame (line 92). The new V note at line 150 shows torches, a door and a bolt, no figures. Within the content limits; Condition 5 stands. |
| C10 | Low | Unchanged, re-checked | New V note (150): "No faces". Compliant. |
| C11 | Low | Unchanged | Draft AI line unchanged; Conditions 6 and 7. |
| C12 | Low | Unchanged | Case 09 pointer unchanged. |

### New flags

| ID | Grade | Line(s) | Rule | Finding | Action |
|---|---|---|---|---|---|
| C13 | **Medium** | 146, 156 | Gov 7.1, 7.3 | v0.2 reads "talking in public is for men to see to, and for him above all, since the power in this house is his" (146) and "war is for men to see to" (156). Neither public-domain translation uses these words: Murray 1919 has "but speech shall be for men, for all, but most of all for me; since mine is the authority in the house" (verified); Butler has "for speech is man's matter, and mine above all others... for it is I who am master here" (verified); Murray's *Iliad* VI has "but war shall be for men" (verified). From memory, not verified, the passage as quoted in the Mary Beard lecture cited in this episode's description ends with words very close to "for mine is the power in this household", and the verb "see to" may come from a modern translation of one or both passages. The words are the literal sense of the Greek and short, so the real risk is small. The reviewer is unsure, so per `agents/compliance/CONTEXT.md` this is graded Medium and escalated; the fix costs one sentence. | Condition 2 (updated). Reword from Murray (public domain): line 146 "...because speech is for men, all of them, and for him most of all, since the authority in this house is his."; line 156 "There Hector says that war is for men." (QC D16.) |
| C14 | Low | 154 | Gov 7.1, 7.3 | "wrapped in a sheep's fleece... planning the journey the goddess showed him". Murray 1919 has "wrapped in a fleece of wool, he pondered in his mind upon the journey which Athena had shewn him" (verified), so the sentence follows public-domain Murray closely. The reviewer cannot rule out that a modern translation also uses "sheep's fleece" here; it is the literal Greek and not distinctive. | None required. Optional: Butler's "covered with a woollen fleece". |

All other new lines were checked for wording that tracks a translation: "bite their lips at his boldness", "master of his own house", "by cunning or in the open", "the fame Orestes won", "She nursed him as a baby", "the worth of twenty oxen", "folds his tunic, hangs it on a peg". Each follows the literal Greek and, where close to a translation, is close to Murray 1919 or Butler 1900, which are public domain. No line was recognized as copied from a modern copyrighted translation.

### Candidate verbatim card text (for the Researcher; Condition 1)

Copied from Gutenberg #1727 Book I. They are candidates only: the Researcher confirms each word against the file, records the location in the beat map, and fills the cards. The source file uses typographic apostrophes and quotation marks; keep them as in the file.

- `{{Q1}}` (beat map: proem, I ~6 to 9), 35 words: "...do what he might he could not save his men, for they perished through their own sheer folly in eating the cattle of the Sun-god Hyperion; so the god prevented them from ever reaching home." (The sentence in Butler begins "but do what he might"; the leading ellipsis marks the cut.)
- `{{Q2}}` (Zeus, I ~32 to 34), 19 words: "See now, how men lay blame upon us gods for what is after all nothing but their own folly." No Roman names. Note: Butler compresses the Greek and omits "beyond what is ordained", which the narration at line 126 supplies from the Greek (Murray: "beyond that which is ordained"); acceptable.
- `{{Q3}}` (Telemachus, I ~356 to 359), 32 words: "Go, then, within the house and busy yourself with your daily duties, your loom, your distaff, and the ordering of your servants; for speech is man's matter, and mine above all others..." The ellipsis replaces the dash and the clause after it; Butler's footnote marker after "others" is an editorial mark, not text, and is left out. This satisfies the house dash rule without an Owner ruling. No Roman names in this excerpt (the longer speech has Jove, Ulysses and "Danaans").

### Banned-names scan (v0.2, script and beat map, case-insensitive)

Hits: "Odyssey" (title line 1, header line 3, line 12, description line 212, Changes table line 234; all refer to the poem; the header's "2026" is a date, false positive, C3); "Ulysses" (line 38, Butler's name form for Odysseus, not the 1954 film; allowed as neutral factual reference); "in the style of" (line 235, Changes table quoting the removed phrase, false positive, C8). No hits for any translator name, any Section 1 property, presenter or studio, "voice like", or any film, cast, trailer or game reference.

### Conditions, status after v0.2

1. Quotation cards: **open**; source now reachable, candidates above; the `{{Q3}}` dash is handled by the ellipsis.
2. Reword lines 146 and 150 (now 146 and 156): **partly met**; "business of men" removed; complete when C13 is reworded as above.
3. Owner rules on titles: **open** (C3).
4. Owner or counsel rules on source citations: **open** (C4).
5. to 8. Before publish: not yet applicable; unchanged.

### Escalations to the Owner (Medium), updated

- C1: quotation text pending; now unblocked (Gutenberg reachable).
- C3: series title; approve the Section 2 allowance and "Homer's Odyssey, Book by Book".
- C4: standing ruling on bibliographic citations of real scholars.
- C13 (new): replacement wording at lines 146 and 156 may still echo the cited lecture's quotation or a modern translation; one-line fix from Murray 1919.
