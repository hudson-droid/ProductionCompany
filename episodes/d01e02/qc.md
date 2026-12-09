# D01E02 Odyssey Book 2: QC log

**Item reviewed:** `episodes/d01e02/script.md` v0.1 (Writer agent, documentary instance, 2026-12-09, commit 03a4554) and `beat-map.md`.
**Reviewer:** QC Inspector (independent instance; did not write the script or the beat map). Date: 2026-12-09.
**References:** Governance Sections 7 to 9; `sops/QC-RUBRIC.md`; `sops/BANNED-NAMES.md`; `sops/BANNED-NAMES-PROPOSED.md` (P2, quotation dashes); `styles/documentary/STYLE-BIBLE.md` (governing: Sections 2, 4, 5, 7, 10); `styles/true-crime/STYLE-BIBLE.md` Section 9 (content limits) and slate (Cases 01, 10, 11); flagship ledger cards in `episodes/s01e01` to `s01e05` (Antiphus).
**Fidelity basis:** the reviewer's own knowledge of *Odyssey* Book II (and Books I, III, IX, XV, XVII, XIX, XXIV and *Iliad* I and II for the cross-references). All Greek line numbers below are approximate and given from memory; the Researcher must verify every one against Murray 1919 (original Loeb edition; Butler 1900 is prose and has no line numbers). Everything marked "Judgment" is the reviewer's opinion, not a sourced fact. Where the reviewer is not sure of a detail, this log says so.

## Summary

| Gate | Status | Score |
|---|---|---|
| G1 Script | **PASS** (0 S1, 0 S2 open; 15 S3, of which 2 wait on research) | **17 / 20** |
| G2 Compliance | See `compliance.md` (PASS WITH CONDITIONS) | pass/fail |
| G3 Visual | Not yet applicable (no media) | n/a |
| G4 Audio | Not yet applicable (no media) | n/a |
| G5 Assembly | Not yet applicable (no media) | n/a |
| G6 Packaging | Not yet applicable (no media) | n/a |

Defects: **S1: 0. S2: 0. S3: 15.** Missed defects (Owner-found S1/S2 that QC missed): none recorded yet (first review).
Projection: with 17/20 here, G3 to G6 need 63/80 (78.75%) to reach 80/100.
Pending, not defects: `{{Q1}}` to `{{Q3}}` are unfilled (Researcher on the Mac Mini). They are clearly marked and covered by compliance Condition 1. G1 and G2 re-check the cards once filled.

Headline: Book II is told accurately, completely and in the poem's order. All three of the Writer's least-sure claims hold up (one needs a wording fix), and the Antiphus line that the flagship ledger depends on is confirmed. The main work for v0.2 is (a) five small fidelity and over-statement fixes (D1 to D6), and (b) the runtime: Section 2 runs 7.3 min against about 5, and the whole episode, with cards, ident and image holds, sits near the 18-minute ceiling (D8).

## Word count and runtime

Method: narration from COLD OPEN to the end of NEXT BOOK. Excluded `[V: ...]` notes, bracket citations (`[II]`, `[I]`, `[IX]`, `[XIX, XXIV]`, `[*Iliad* I]`, `[III]`), headings (including the `###` passage headings), `---`, the header, the footer ("Writer count", "Description sources", "Notes for QC and Compliance") and `{{Q1}}` to `{{Q3}}`. Two tokenizers: whitespace split, and a word regex. They differ by 2 words in total. The count matches the Writer's footer exactly (2,493).

| Section | Words (whitespace / regex) | Minutes at 150 wpm | Style bible Section 4 target |
|---|---|---|---|
| Cold open | 77 / 77 | 0.5 (31 s) | 0:00 to 0:40 (40 s incl. image holds) |
| Title | 0 | (10 s ident) | 0:40 to 0:50 |
| 1. Where we are | 133 / 133 | 0.9 | about 1 min |
| 2. The book in brief | 1,099 / 1,099 | **7.3** | about 5 min |
| 3. Close reading | 594 / 594 | 4.0 (about 4.8 with cards) | about 4 min |
| 4. Behind the poem | 334 / 335 | **2.2** | about 3 min |
| 5. Why it lasts | 190 / 190 | 1.3 | about 1.5 min |
| Next book | 66 / 67 | 0.4 (26 s) | 20 s |
| **Total** | **2,493 / 2,495** | **16.6 min** | 12 to 18 min (1,800 to 2,700 words) |

With the three quotation cards at the 40-word cap (up to 120 words) the total is about 2,613 words, about 17.4 min, plus the 10 s ident and the image holds implied by about 30 V notes. Inside the range on paper, but with little margin: d01e01 ran 15.0 min on the same method. See D8.

**Hook check.** The question "Why does the town do nothing?" ends at word 34 (the footer says word 33), about 13.6 s at 150 wpm. **Pass** (style bible 10: question within 15 s; rubric: about 40 words). The margin is only about 1.4 s, and the cold open begins on an establishing shot of the seats "filling slowly" (V note, line 10). See D12.

## G1 score (20)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | One image (the stone seats filling at dawn) and one question, complete by about 13.6 s. Honest and well chosen: the town's silence really is the centre of Book II, and Sections 4 and 5 answer the question. Margin is thin (D12, advisory for G5). |
| Fidelity | 3 / 4 | About 60 plot claims checked; Book II is told completely and in order, from the heralds at dawn (II ~1) to the ship running all night (II ~434). Every beat has a line range (approximate, from memory, flagged for verification). The flagship's Antiphus line is correct (see the Antiphus check). Lost a point for small errors and over-statements: Telemachus throws the staff "in tears" set against Achilles "in fury", but the poem says he too spoke in anger (D1); "Mentor answers" Leocritus, who in fact spoke after him (D2); "the text never says" whether Telemachus knows the god, against II ~297 and ~372 (D3); "an omen in Homer is not a puzzle with one answer" (D4); the "first number" line sits right after Antinous's three and four years (D5); "not yet" adds hope the Greek lacks (D6). |
| Style | 3 / 4 | Follows the Section 4 structure; The Reader's "we" voice; uncertainty named ("as far as the poem lets us see", "the poem never says"); no verdict language; the two original readings are labeled "In our reading"; later-book material flagged ("in Book IX", "Books XIX and XXIV", "until later books"); each quotation followed by what the Greek word or image does; ends with the flagship pointers. Could not be mistaken for The Ithaca Files (see the differentiation table). Lost a point for section balance (D8) and for a Section 4 whose central scholarly reading is one-sided and unsourced in the description (D9). |
| Originality | 4 / 4 | Judgment: every narration line reads as original paraphrase of the Greek sense; where a line is close to a translation, it is close to Murray 1919 or Butler 1900 (public domain). No line was recognized as copied from a modern copyrighted translation; the few literal phrases that might coincide with one are graded Low in `compliance.md` (C4). No borrowing from any film, show or adaptation. |
| Length and flow | 3 / 4 | 16.6 min of narration, 17.4 min with cards, near the 18-minute ceiling once the ident and image holds are added. Clear turns: assembly, shore, house, ship; Section 2 ends on the ship running into the dawn; the close reading closes the *histos* loop it opened; Section 5 states one idea plainly; teaser and pointers. Lost a point because the runtime has almost no margin and the extra length comes from material told twice (D8). |
| **Total** | **17 / 20** | |

## Defects

Format: ID, severity, script line(s), quote, finding, fix request. Script line numbers refer to v0.1 (`cat -n`).

### S1 / S2 (block publish)

None.

The S2 triggers in style bible Section 10 were checked: the question lands at about 13.6 s (inside 15 s); no scholarly claim was found to be invented or misattributed (see the scholarship table); the plot errors found do not change a character, a count or a book.

### S3 (log; fix before lock where cheap)

- **D1 (S3), line 170 (and 62).** Quote: "Achilles throws it in fury. Telemachus throws it in tears." **Finding:** the poem says Telemachus spoke "in anger" and then dashed the staff to the ground "bursting into tears" (II ~80 to 81, *chōomenos* ... *dakru anaprēsas*, from memory). He throws it in anger and in tears, so the neat contrast misstates the text. The real link is better than the contrast: the half-line for the throw ("dashed the staff to the ground") is, to the reviewer's knowledge, the same Greek in *Iliad* I ~245 and *Odyssey* II ~80. **Fix:** "Achilles throws it down in fury. Telemachus is angry too, the poem says, but he throws it down in tears. The Greek words for the throw are the same in both poems." (Researcher verifies the shared half-line against Murray 1919 and 1924.) Line 62 optional: "Then, angry and in tears, he throws the staff to the ground."
- **D2 (S3), line 172.** Quote: "Leocritus puts it as plain arithmetic: more men win. Mentor answers that the many are the people sitting silent ... From where each man sits, both are right". **Finding:** order reversed. Mentor speaks first (II ~224 to 241); Leocritus answers him (II ~242 to 256). "Both are right" is the episode's judgment, stated as fact and unlabeled. Also, Leocritus's opening lines about fighting "more men" over a feast (II ~244 to 245) are ambiguous in the Greek; his clear point is that Odysseus alone would die fighting more men (II ~246 to 251). **Fix:** "Mentor had said the many are the people sitting silent, if they would only stand up. Leocritus answers with his own count: one man, even Odysseus, against many, dies. Each counts a different crowd, and the assembly ends unresolved."
- **D3 (S3), line 150.** Quote: "The text never says whether Telemachus, in Book II, knows who is really beside him." **Finding:** too absolute. After Athena-as-Mentor's speech the narrator says he went at once "since he had heard the voice of the god" (II ~297, from memory), and he tells Eurycleia "this plan is not without a god" (II ~372). What the text leaves open is whether he knows which god, and whether "Mentor" is the god. **Fix:** "The poem says he has heard a god's voice, and he tells his nurse the plan is not without a god. Whether he knows the god is Athena, standing beside him in Mentor's shape, it does not say." Add II ~297 and ~372 to the beat map (beats 29, 36).
- **D4 (S3), line 134.** Quote: "An omen in Homer is not a puzzle with one answer." **Finding:** an absolute without warrant. Homer often has omens read point by point: Calchas and the sparrows (*Iliad* II ~299 to 330), Helen and the eagle with the goose (*Od.* XV ~160 to 178), Penelope's dream of the eagle and the geese, which the eagle explains itself (*Od.* XIX ~535 to 553); all from memory, verify. The contrast the script draws next (line 138: Halitherses does not explain the picture point by point) is accurate and is the better point. Also on line 134: "the eagle is the bird of Zeus. [II]" carries a Book II tag, but Book II says only that Zeus sent the eagles (II ~146); the eagle as Zeus's own bird is general knowledge or *Iliad* XXIV ~310 to 316 (beat map lead). **Fix:** "Omens in Homer are often explained piece by piece, as we will see in Books XV and XIX. Halitherses does something else." Tag the eagle sentence `[II; *Iliad* XXIV]` or "general knowledge" in the description.
- **D5 (S3), line 78.** Quote: "It is the first time the poem has put a number on the years. [II]" **Finding:** the claim is correct in substance (the Writer's least-sure claim 2; see below): to the reviewer's knowledge nothing in Book I or in II ~1 to 174 says how long Odysseus has been gone. But about 85 lines earlier the episode itself narrated Antinous's "three years ... in the fourth" (line 68; II ~89, ~106 to 107), so a viewer will hear "the first time ... a number on the years" as wrong. The `[II]` tag also understates a negative claim that covers Books I and II. **Fix:** "It is the first time the poem tells us how long Odysseus has been away." Tag `[I; II]`.
- **D6 (S3), line 58.** Quote: "He is not able to stop them, not yet. [II]" **Finding:** "not yet" adds a hope the Greek does not give. Telemachus says he and his household are not the men to ward it off, that even later they would prove weaklings untaught in fighting, and that he would defend himself if he had the strength (II ~60 to 62, from memory; Murray "nay, we shall even thereafter prove weaklings"). The beat map's beat 9 repeats "not yet". **Fix:** "He cannot stop them himself, he says; he would if he had the strength." Correct beat 9.
- **D7 (S3), one-line fixes: lines 28, 54, 186, 96.** (a) Line 28: "At the end of Book I, a goddess in disguise gave Telemachus two pieces of advice." The advice comes in the middle of Book I (I ~269 to 302); the sleepless night is the end. **Fix:** "In Book I". (b) Line 54: "His question is the one everyone is wondering." Unattested mind-reading, and the next sentence repeats the cold open (line 12). **Fix:** cut both sentences (saves 16 words for D8). (c) Line 186: "But look at what Homer actually gives him: one brave speech, which nobody acts on." Across the whole poem the real Mentor is also seen elsewhere (with Halitherses and an older Antiphus beside Telemachus, XVII ~68; Noemon's puzzle over having seen him, IV ~654 to 656; from memory). **Fix:** "But look at what Book II gives the real Mentor". (d) Line 96, optional: in the Greek, Eurycleia swears the oath and only then draws the wine and meal (II ~377 to 380); the script reverses the order. Harmless; fix only if the line is rewritten for D8.
- **D8 (S3), structure and runtime.** Section 2 runs 1,099 words (7.3 min) against about 5; Section 4 runs 334 words (2.2 min) against about 3; Section 3 runs about 4.8 min with cards against about 4. Total 17.4 min with cards, near the 18-minute ceiling once the ident and holds are added. Much of the excess is material told twice: the loom trick in full in Section 2 (line 68) and again on the `{{Q1}}` card, which quotes the same lines (II ~103 to 110); the eagles' flight at line 76, again on the `{{Q2}}` card, and a third time in prose at line 132; the cold open's "no assembly since the king sailed" repeated at line 54; the mast and sail at line 104 and again at line 154. **Fix (target about 2,300 words, about 15.3 min, about 16 with cards):** in Section 2, cut line 52 to two sentences ("As far as the poem lets us see, he does not know. The narrator knows, and now so do we."; saves about 29); D7(b) (saves 16); line 58 compress the double-trouble speech by about 40; line 68 keep the shroud-for-Laertes setup and the discovery in one sentence and let the card carry the rest (saves about 50); lines 72, 84, 92 to 96 and 100 to 104 trim about 75 together. In Section 3, cut line 132, which restates the `{{Q2}}` card (saves 40). In Section 4, add about 80 words for D9 and D1. Net about minus 200.
- **D9 (S3), lines 168 and 209.** Quote: "One long-standing reading of scenes like this holds that the Homeric assembly could listen and react, but had no power to decide. Book II, at least, fits that reading well." **Finding:** this is Section 4's central context claim. It is labeled (not invented), but (a) style bible 4 asks that Section 4 claims be "sourced in the description", and the description says "no single source cited"; (b) style bible 2 asks for readings "attributed to schools of thought", and the narration gives only one side. To the reviewer's knowledge (from memory; verify before naming anyone) the "no power to decide" view is associated with M. I. Finley, *The World of Odysseus* (1954), while later historians (for example Kurt Raaflaub, and Dean Hammer, *The Iliad as Politics*, 2002) argue that the people's assembly carried real political weight, through the leaders' need for its approval. Mentor's speech is a natural bridge to that second view. **Fix:** add one sentence: "Other historians argue that the crowd mattered more than that: leaders needed its approval, which is why Mentor's rebuke stings." Researcher checks Finley's passage and one counter-view source before either goes in the description; until then keep both readings unnamed in narration.
- **D10 (S3), lines 124, 182, 186; line 4 format key; description 208.** Figures with no tag: "in work from the 1930s to the 1960s" (124), "more than two and a half thousand years old" (182), "a French novel of 1699" (186). Every other figure in the script carries a book tag. The format key (line 4) defines only book citations, so non-poem figures have no tag to carry. Also, Milman Parry's foundational work began with his Paris theses of 1928 (from memory, confident), so "from the 1930s" starts the story late; the style bible's own model sentence (Section 7) has the same "1930s" wording. **Fix:** add a tag for scholarship and estimates to the format key (for example `[S: description]` and `[E]`) and tag all three figures; line 124 "in work from the late 1920s to 1960". Showrunner: correct the style bible Section 7 model sentence (logged here, not a Writer task).
- **D11 (S3, pending research), lines 112 to 118 and the `{{Q1}}` card.** From memory (the beat map says the same), Butler renders Penelope's loom as a "tambour frame" and the work as "needlework", with "stitches" unpicked at night: embroidery, not weaving. The card must keep Butler's words, but it will then sit over a V note of "a tall upright loom" and be followed by "the tall upright frame Penelope weaves on". An attentive viewer sees a contradiction on screen. **Fix:** once the Researcher confirms Butler's wording, add one sentence after the card: "Butler, our translator, pictured embroidery on a frame. Homer's word is a loom, and it matters." Also: the card must stay within 40 words and contain no dash (proposal P2, not yet approved).
- **D12 (S3, advisory for G5), lines 10 to 12.** The question is the 34th word (about 13.6 s). The cold open starts on a slow establishing shot of the seats filling. Any pre-roll longer than about 1.4 s pushes the question past 15 s, which style bible 10 treats as S2 at assembly. **Fix (preferred):** lead with the question: "A young man stands up before his whole town and asks it for help. Why does the town do nothing? Since its king sailed for Troy, no one in Ithaca has called a public meeting." (Question ends at word 19, about 7.6 s.) Otherwise, G5 must keep pre-roll under 1 s.
- **D13 (S3), lines 16, 132 and 138.** Lines 16 and 132 state that the eagles "tear at each other"; line 138 then lists "whose cheeks and necks the talons tear" among the things Halitherses leaves unexplained. The Greek (II ~153) is ambiguous, and readers have taken it as each other's, their own, or (rarely) the onlookers'; "each other" is the common reading and matches Butler and Murray as the reviewer recalls them. As written, the script asserts the reading and then implies it is open. **Fix:** line 138: "which eagle is which, why they tear at each other, why they fly to the right" (or keep 138 and say at 132 "tearing, it seems, at each other").
- **D14 (S3), Writer notes, lines 203 and 222.** Line 222 lists "the poison joke" as narration only, but the narration does not include it (line 92 has only the lost-at-sea joke; the Ephyre poison joke at II ~328 to 330 is not used). Line 203: the question ends at word 34, not 33. Housekeeping only. **Fix:** correct both notes.
- **D15 (S3, partly pending research), beat-map.md.** Rows and corrections needed: II ~297 (he heard the god's voice) and II ~372 ("not without a god") for D3; the shared half-line II ~80 / *Il.* I ~245 for D1; beat 9 "not yet" (D6); beat 22 note that Antinous's "third year ... fourth" (II ~89, ~106) counts the courtship, not the absence (D5); Book XV, XIX and *Iliad* II omen cross-references (D4); Mentor at XVII ~68 and IV ~654 to 656 (D7c); the counter-view source for Section 4 (D9). **Fix:** Researcher adds these rows and verifies all line ranges against Murray 1919 and 1924.

## The Writer's three least-sure claims

| # | Claim (line) | Reviewer's finding | Approx. Greek lines |
|---|---|---|---|
| 1 | The same word (*histos*) and verb ("set up") for Penelope's loom and the ship's mast (118, 154) | **Verified to the reviewer's knowledge.** Antinous: *stēsamenē megan histon* ("having set up a great loom"), II ~94. The mast: *histon d' eilatinon ... stēsan aeirantes* ("the fir mast ... they raised and set up"), II ~424 to 425. Same verb, *histēmi*, in two forms (aorist middle participle; aorist active, with "lifting"). The narration's "the same verb, 'set up'" is accurate. Optional enrichment, general knowledge: *histos* is itself formed from the same root, "the thing set up". Note for the Researcher: *histos* also appears at II ~109 (the web itself) and at I ~357 (Telemachus sends Penelope to her loom), which does not affect the claim. The formula at II ~94 recurs at XIX ~139 and XXIV ~129. | II ~94; II ~424 to 425 |
| 2 | Halitherses' "twentieth year" is the first number the poem gives for Odysseus's absence (78) | **Verified in substance, wording to fix (D5).** *eeikostōi eniautōi*, II ~175. To the reviewer's knowledge Book I gives no count (I ~16 says only "when the year came round" for his return); Book I ~280 has twenty oarsmen, not years. The one earlier number of years in Book II is Antinous's "third year ... fourth" for the courtship (II ~89, ~106 to 107), which is why the line needs rewording. Negative claim from memory; the Researcher confirms by searching Murray's Books I and II for numerals. | II ~175; I passim; II ~89 |
| 3 | English "mentor" came mainly through Fénelon (186) | **Verified to the reviewer's knowledge.** *Les Aventures de Télémaque* was published in 1699 (written in the mid-1690s for the young Duke of Burgundy; from memory). In it Mentor is Minerva in disguise, guiding Telemachus. English translations followed at once (from 1699 to 1700, from memory). The common noun "mentor" is recorded in English from the mid-18th century, and the standard dictionaries the reviewer recalls (the OED; also the Online Etymology Dictionary) trace that sense to Fénelon's character. "Largely by way of" is the right hedge. **Before lock:** Researcher names the dictionary in the description after checking its wording (description line 210 currently says only "standard dictionary etymology"). | n/a |

## Antiphus check (flagship dependency)

| Point | Finding |
|---|---|
| Book II text (48) | **Correct.** Aegyptius's son Antiphus the spearman went with Odysseus to Ilios in the hollow ships; the savage Cyclops killed him in the hollow cave, *pumaton d' hōplissato dorpon*, "and made him the last of his meals" (II ~17 to 20, from memory). |
| "The last of the men it ate" | **Consistent with the Greek.** Book IX: two men eaten at the first evening meal (IX ~289), two at the morning meal (IX ~311), two at the second evening (IX ~344): six in all. Antiphus is in the final meal. Strictly, that meal was two men together, so "made him his last meal" is the more exact wording; "the last of the men it ate" is fair and need not change. Book IX itself names none of the six. |
| Flagship ledger (S01E01 to S01E05) | **No change needed.** "Carried forward: 78 (77 unnamed; one, Antiphus, named in Book II)" and the beat-map note "the Cyclops's last meal" (s01e03, s01e04) agree with II ~17 to 20. The script narrates only what Book II says and leaves the count of six to Book IX, flagged ("We will hear that story ... in Book IX"). |
| Same name, different man | Correct as the beat map says: the Antiphus who sits with Mentor and Halitherses at XVII ~68 is an old friend of Odysseus's house, not this man. |
| Aegyptius's ignorance (52) | Correctly labeled interpretation: the poem says he still grieves (II ~23 to 24) and asks for news of the army (II ~30), and no news has reached Ithaca. |
| Optional | The script calls the Cyclops "it" ("its cave", "it ate"). Homer gives him a name, a father and speech; "he" would be more faithful. Style choice, not a defect. From memory (uncertain), Butler renders II ~20 as "had cooked his last dinner for him", which reads oddly; do not use it on a card. |

## Fidelity check: claims verified as correct (reviewer's knowledge)

| Claim (script line) | Verdict | Approx. Greek lines |
|---|---|---|
| No public meeting since the king sailed (12, 54) | Correct (Aegyptius) | II ~26 to 27 |
| Book II covers one day and the night after (34) | Correct | II ~1 to 434 |
| Butler uses Ulysses, Minerva, Jove (36) | Correct | n/a |
| Heralds summon the people at dawn (44) | Correct | II ~1 to 8 |
| Bronze spear, two dogs; Athena sheds grace; all gaze; father's seat; elders make way (44) | Correct (D10 of d01e01 now consistent) | II ~10 to 14 |
| Aegyptius speaks first; Antiphus; Eurynomus among the suitors; still grieves (48) | Correct (two other sons keep his farms, omitted, fine) | II ~15 to 24 |
| Who has called it? News of the army? May Zeus grant him good (54) | Correct | II ~28 to 34 |
| Glad at the words as an omen; stands in the middle; herald puts the staff in his hand (54) | Correct (herald Peisenor, unnamed, fine) | II ~35 to 38 |
| Not public business; his own double trouble; father king and gentle as a father (58) | Correct | II ~40 to 47 |
| Sons of the best men here court his mother against her will; shrink from Icarius; slaughter and drink (58) | Correct | II ~50 to 59 |
| Be indignant; shame before neighbours; fear the gods (58) | Correct | II ~64 to 67 |
| Better if you ate my goods; then repayment (58) | Correct | II ~74 to 79 |
| Throws the staff, tears; pity; silence (62) | Correct; omits his anger (D1) | II ~80 to 84 |
| Antinous: blame your mother; hope to all, mind elsewhere (64) | Correct | II ~85 to 92 |
| Loom set up; shroud for Laertes; no woman to blame her (68) | Correct | II ~93 to 102 |
| By day weave, by night undo by torchlight; three years; fourth, a woman told; finished unwillingly (68) | Correct | II ~103 to 110 |
| Send her to her father to marry; suitors will not leave until she does (68) | Correct | II ~113 to 114, ~123 to 128 |
| Refuses: repayment to Icarius; Furies; blame; feast elsewhere or die in the house unavenged (72) | Correct | II ~130 to 145 |
| Zeus sends two eagles from the mountain peak; the crowd marvels (76) | Correct | II ~146 to 156 |
| Halitherses best of his age at birds; Odysseus near, planting death (78) | Correct | II ~157 to 166 |
| Prophecy at the sailing: lose all comrades, unknown to all, home in the twentieth year (78) | Correct (D5 wording) | II ~171 to 176 |
| Eurymachus: go home and prophesy to your children; Odysseus died; would you had died with him (80) | Correct | II ~178 to 184 |
| Asks for a fast ship and twenty comrades, Pylos and Sparta (80) | Correct; matches Athena's plan (I ~280) | II ~208 to 223 |
| Mentor, entrusted with the household; no king kind hereafter; gentle as a father; angry at the silent many, suitors few (84) | Correct ("does not attack the suitors" is fair: he says he does not begrudge them, II ~235 to 238) | II ~224 to 241 |
| Leocritus: Odysseus would die outnumbered; dissolves the assembly (86) | Correct | II ~242 to 257 |
| Shore; prayer to the god of yesterday; Athena as Mentor in shape and voice; ship promised; home for supplies (90) | Correct (hands washed in the grey sea, V note 88, correct) | II ~260 to 295 |
| Antinous laughs, takes his hand; "you ate my goods while I was a child; I am grown"; draws hand away (92) | Correct (in the Greek he speaks first, then pulls his hand free; trivial) | II ~301 to 321 |
| Suitors joke he may perish like his father and they divide his goods (92) | Correct | II ~332 to 336 |
| Storeroom; nurse Eurycleia; twelve jars; twenty measures; only son; oath, eleventh or twelfth day (96) | Correct (order, D7d) | II ~337 to 380 |
| Athena as Telemachus gathers a crew; Noemon's ship (100) | Correct | II ~382 to 387 |
| Sleep on the suitors; as Mentor calls him down (100) | Correct | II ~393 to 404 |
| Athena in the stern, he beside her; west wind (104) | Correct (Zephyr) | II ~416 to 421 |
| Mast, white sail, libations most of all to Athena; all night and into dawn (104) | Correct | II ~422 to 434 |
| Tyro, Alcmene, Mycene; *kleos* for her, loss of livelihood for him (122) | Correct | II ~118 to 126 |
| Loom account repeated almost line for line in XIX and XXIV (124) | Correct; flagged as later books | XIX ~138 to 156; XXIV ~128 to 146 |
| Eagles: side by side, wheel over the assembly, look down on every head, tear, fly right over the town (132) | Correct (D13 on "each other") | II ~146 to 154 |
| Halitherses does not explain the picture point by point (138) | Correct | II ~161 to 176 |
| Eurymachus: many birds under the sun, not all meaningful (138) | Correct | II ~181 to 182 |
| Book I: no one can know his own father (148) | Correct | I ~215 to 216 |
| Not base nor witless hereafter if his father's spirit is in him; few sons like their fathers, most worse, few better; "few" twice (148) | Correct (*pauroi* twice) | II ~270 to 277 |
| Assembly procedure: heralds, the middle, the staff (162) | Correct for Book II; "whoever wants to speak" generalizes from one instance (acceptable with "clues rather than rules") | II ~6 to 8, ~37 to 38 |
| Themis dismisses and seats assemblies (164) | Correct | II ~68 to 69 |
| No vote; nothing decided (168) | Correct | II ~6 to 259 |
| Achilles throws the staff to the ground in the *Iliad*'s first assembly (170) | Correct; contrast see D1 | *Il.* I ~245 to 246 |
| The poem never names who governs Ithaca; Mentor had the household (172) | Correct to the reviewer's knowledge for Books I and II ("all his house", II ~226). Optional nuance for a later episode: in Book XI his mother says no one yet holds his royal honour (XI ~184 to 187, from memory) | II ~225 to 227 |
| Laertes lives far off on a farm (172) | Correct | I ~189 to 193 |
| Teaser: Pylos at sunrise; the people sacrificing to Poseidon on the shore; "no practice in speaking"; Nestor (196) | Correct | III ~1 to 8, ~22 to 24 |
| Pointers: Case 11 The Loom (II, XIX, XXIV); Case 01 The Cyclops Case (IX) (198) | Correct per flagship slate | true-crime bible slate |

## Scholarship claims: verified or challenged

| Claim (line) | Reviewer's finding |
|---|---|
| Repeated lines among the features that led Milman Parry and Albert Lord, "in work from the 1930s to the 1960s", to argue for composition in performance (124; description 208) | **Accurate in substance; one date to fix (D10).** Parry's Paris theses appeared in 1928; his articles on oral verse-making in *Harvard Studies in Classical Philology* in 1930 and 1932; his fieldwork in Yugoslavia in 1933 to 1935; he died in 1935 (all from memory). Albert B. Lord, *The Singer of Tales*, Harvard University Press, 1960 (Harvard Studies in Comparative Literature 24; second edition 2000, edited by Stephen Mitchell and Gregory Nagy): correct to the reviewer's knowledge. "Composition in performance" is Lord's own phrase, fairly used. Parry's starting evidence was the noun-epithet formula; repeated lines and whole repeated passages belong to the same picture, so "one of the features" is fair. Optional second reference, from memory, verify: Adam Parry (ed.), *The Making of Homeric Verse: The Collected Papers of Milman Parry* (Oxford, 1971). |
| "Mentor" in English largely via Fénelon, 1699 (186; description 210) | **Accurate to the reviewer's knowledge.** See least-sure claim 3. |
| The Homeric assembly could listen but not decide, "one long-standing reading" (168; description 209) | **Real, but one-sided and unsourced (D9).** Lead from the beat map, Finley 1954, is plausible (from memory). A counter-view exists (from memory: Raaflaub; Hammer 2002). Do not name either until checked. |
| *Histos* = upright loom, the web, and a ship's mast (118) | **Correct** (standard lexicon senses; verify in LSJ as the beat map says). |
| *Kleos* is usually won by men, in war or on voyages (122) | **Fair** with "usually". Penelope is promised *kleos* again by Agamemnon's ghost (XXIV ~196 to 198, later book; optional). |
| Common Greek words for a bird can also mean "omen" (134) | **Correct** (*oiōnos*, *ornis*; general knowledge). Over-statement on the same line: D4. |
| *Agorē* names the gathering and its place; later *agora* the public square (162) | **Correct**; general knowledge. |
| Dating "more than two and a half thousand years" (182; description 211) | **Fair as general knowledge**, as accepted in d01e01. Needs a tag (D10). |
| *Iliad* I cross-reference and editions (170; description 207) | Correct. Butler *Iliad* 1898 and Murray *Iliad* 1924 original editions are right. |

No scholar, quotation, date or statistic was found to be invented. No quotation is attributed to a scholar.

## Style bible Section 10 checks

| Check | Result |
|---|---|
| Question within 15 s | **Pass.** About 13.6 s (word 34). Thin margin; D12. |
| No verdict language; readings attributed | **Pass with notes.** No verdicts. Original readings labeled "In our reading" (122, 154); "one long-standing reading" (168) labeled but one-sided (D9); "both are right" (172) unlabeled (D2). |
| Every scholarly claim attributed or labeled general knowledge | **Pass.** Parry and Lord named; Fénelon named; assembly reading labeled; description entries present (two marked "verify"). |
| Book order; later-book material flagged | **Pass.** Flagged: Book V (32), Book IX (48), XIX and XXIV (124), "until later books" (138), Book III teaser. D4's fix adds a flagged forward reference to XV and XIX. |

Other checks requested for this review:

| Check | Result |
|---|---|
| Interpretation labeled in words | Pass, except D2 ("both are right") and D3 (an interpretation of the text stated as a fact about it). |
| No absolutes without warrant | Four found: D3 ("never says"), D4 ("an omen in Homer is not..."), D7c ("what Homer actually gives him"), D2 ("both are right"). Section 5's "that complaint has not aged at all" is the episode's plainly stated idea, as Section 4 of the bible asks; acceptable. |
| Every figure marked [II] or [E] | Pass for all figures from the poem. Three non-poem figures untagged (D10). |
| No em dashes (U+2014) | **Pass.** Zero em dashes and zero en dashes in the script and the beat map (checked by code point). |
| No modern-translation wording | Pass (judgment; see `compliance.md` C4, Low). |
| No modern adaptation titles or branding, including the 2026 film | **Pass.** No film, game, show, cast, studio or trailer reference. "Ulysses" (36) is Butler's name form, not the 1954 film. Fénelon's 1699 novel is a public-domain source, named once in narration. |
| Violence told, not shown | **Pass.** Antiphus's death, the eagles' tearing, the suitors' deaths prayed for and foretold: narration only. V notes say "No blood" (74) and show no Cyclops, no wounds, no faces in close-up. |
| Quotation cards cited "Butler (1900), Book II" | Pass (pending card text; D11). |
| Flagship pointer | Pass: Case 11 (The Loom) and Case 01 (The Cyclops Case) match the slate. |

## Differentiation from the flagship (style bible Section 2)

| | Style bible | This script | Result |
|---|---|---|---|
| Question | What happens, and what does it mean? | "Why does the town do nothing?", answered by the assembly context and Mentor | Pass. A meaning question, not a guilt question. |
| Order | Strictly Book I to XXIV | Book II in the poem's order; eagles told briefly in place and read closely in Section 3 | Pass |
| Narrator | The Reader, warm, "we" | "we", unhurried, names uncertainty | Pass |
| Look | Painterly light, seascapes, maps, artifacts, illuminated text | Dawn seats, map, loom by torchlight, ship under stars, illuminated cards; no evidence boards | Pass |
| Verdicts | None; readings attributed | None; "In our reading" for two original readings | Pass. Judgment: "In our reading" is honest and better than an invented attribution; keep it rare, since it is the nearest thing here to the flagship's labeled-interpretation voice. |
| Case 11 overlap | No fraud framing, no three-tellers structure | Loom read for *histos* and *kleos*; later tellings mentioned once for the repetition point | Pass. Case 10 (ambush) not previewed. |
| Runtime | 12 to 18 min | 16.6 min (17.4 with cards) | Pass, near the ceiling (D8) |

## Fix requests for Writer (v0.2), in priority order

1. D1 to D6: the fidelity and over-statement fixes (fury and tears with the shared half-line; Mentor before Leocritus; "heard the god's voice"; omens read piece by piece; "how long Odysseus has been away"; drop "not yet").
2. D8 with D9: trim Section 2 by about 210 words and line 132 by 40, add about 80 words to Section 4 (the counter-view on the assembly, plus D1's shared half-line). Target about 2,300 words.
3. D12: lead the cold open with the question.
4. D7, D10, D13, D14: one-line fixes, tags for non-poem figures, Parry's start date, eagle wording, Writer notes.
5. Researcher: fill `{{Q1}}` to `{{Q3}}` verbatim from Butler (check "tambour frame", D11; 40 words; no dash, P2); add the beat-map rows in D15; verify all line ranges against Murray 1919 and 1924; check Finley and one counter-view source (D9); name the dictionary for "mentor" (least-sure claim 3).
6. Showrunner: correct the style bible Section 7 model sentence ("1930s to 1960s") (D10).

## Verdict

**G1: PASS, 17/20.** Zero S1, zero S2, 15 S3 (2 pending research). The script may proceed to v0.2 and storyboard; it may not lock until the cards are filled and compliance Conditions 1 to 4 are met. Re-submit for a short G1 re-check after v0.2 and after the cards are filled.

## Re-score of v0.2 (independent reviewer, 2026-12-09)

**Item reviewed:** `script.md` v0.2 (commit 3c43b6b, including its "Changes in v0.2" table, Writer notes and description block) and `beat-map.md` v0.2.
**Reviewer:** QC Inspector, independent instance (did not write v0.1, v0.2 or the beat map, and did not write the v0.1 review above). Read first: `sops/QC-RUBRIC.md`, `styles/documentary/STYLE-BIBLE.md`, `sops/BANNED-NAMES.md`, the v0.1 `qc.md` and `compliance.md`.
**Method:** every v0.1 defect checked against the v0.2 text and the `git diff 03a4554 3c43b6b`; the whole script then read fresh, line by line, against the reviewer's knowledge of Book II (Greek line numbers approximate, from memory; the Researcher verifies against Murray 1919 and 1924). Script line numbers below refer to v0.2 (`cat -n`). Dashes checked by code point (U+2012 to U+2015): zero in the script and the beat map. Banned-names scan (translators, films, 2026 film terms, Section 1 properties): no hits beyond the header date and Butler's "Ulysses", both already cleared.

### Word count and runtime (v0.2)

Same method as v0.1 (narration from COLD OPEN to the end of NEXT BOOK; V notes, bracket tags, headings and `{{Q}}` placeholders excluded). Two tokenizers: 2,364 (whitespace) and 2,366 (word regex). Matches the Writer's footer.

| Section | Words | Minutes at 150 wpm | Style bible Section 4 target | Result |
|---|---|---|---|---|
| Cold open | 77 | 0.5 | 0:00 to 0:40 | Pass; question ends at word 20 (about 8 s) |
| Title | 0 | (10 s ident) | 0:40 to 0:50 | n/a |
| 1. Where we are | 130 | 0.9 | about 1 min | Pass |
| 2. The book in brief | 906 | **6.0** | about 5 min | About 1 min over (v0.1: 7.3) |
| 3. Close reading | 584 (+ up to 120 on cards) | 3.9 (about 4.7 with cards) | about 4 min | Slightly over |
| 4. Behind the poem | 409 | 2.7 | about 3 min | Pass (v0.1: 2.2) |
| 5. Why it lasts | 192 | 1.3 | about 1.5 min | Pass |
| Next book | 66 | 0.4 (26 s) | 20 s | Slightly over (unchanged) |
| **Total** | **2,364** | **15.8** (about 16.6 with cards, about 17 with ident and image holds) | 12 to 18 min | **Pass**, about 1 min of margin |

**Hook check:** "Why does the town do nothing?" ends at word 20, about 8 s. Pass with a comfortable margin; D12 is closed.

### Status of v0.1 defects

| ID | v0.1 issue | v0.2 status | Note |
|---|---|---|---|
| D1 | Staff thrown "in tears" set against Achilles "in fury" | **Fixed** | Lines 62 and 168. The shared half-line (*Od.* II ~80, *Il.* I ~245, "dashed the staff to the ground") matches the reviewer's knowledge; Researcher still verifies against Murray (beat 12). |
| D2 | Mentor and Leocritus out of order; "both are right" unlabeled | **Fixed** | Line 170: Mentor first, then Leocritus; "as we read them". |
| D3 | "The text never says" whether Telemachus knows the god | **Fixed** | Line 148 cites II ~297 and ~372 correctly; beat map rows 30 and 36 added. |
| D4 | "An omen in Homer is not a puzzle"; eagle tagged [II] only | **Fixed** | Line 132, flagged as later books; tag `[II; *Iliad* XXIV]`. See D20 for a flow side effect. |
| D5 | "First time the poem has put a number on the years" | **Fixed** | Line 78, tagged `[I; II]`; beat 13 and 22 notes added. |
| D6 | "not yet" | **Fixed** | Line 58; beat 9 corrected. |
| D7 | (a) end of Book I; (b) mind-reading line; (c) "what Homer actually gives him"; (d) oath order | **Fixed** (all four) | Lines 28, 54, 184, 96. |
| D8 | Runtime and section balance | **Fixed in substance** | Total 2,364 (target about 2,300); Section 4 now on target. Section 2 still about 1 min over (906 words, 6.0 min); the Writer's reason (further cuts would drop verified beats) is accepted, and the residual overage is scored under Style. Cutting the prose omen description created D20. |
| D9 | One-sided, unsourced assembly reading | **Fixed in narration; sources pending** | Line 166 adds the counter-view, both readings unnamed; description entry updated. Researcher checks one source for each before anything is cited (compliance Condition 4). The opening sentence of the same paragraph now conflicts with it: see D17. |
| D10 | Untagged non-poem figures; Parry's start date | **Fixed** | `[E]` defined in the format key (line 4) and applied at lines 124, 180, 184; "late 1920s to 1960". **Still open (Showrunner, not a script defect):** style bible Section 7 model sentence still reads "1930s to 1960s" (STYLE-BIBLE.md line 55). |
| D11 | Butler's "tambour frame" against "tall upright loom" | **Pending research (correctly left)** | Waits on the Researcher confirming Butler's wording for `{{Q1}}`. |
| D12 | Hook margin | **Fixed** | Word 20, about 8 s. (The Changes table says word 19; see D22.) |
| D13 | Tearing "each other" asserted, then implied open | **Fixed** | Line 136 now "why they tear at each other". |
| D14 | Writer notes (poison joke; hook word) | **Fixed** | Footer line 201 and notes line 222 correct. |
| D15 | Beat-map rows and verification | **Rows added; verification pending (correctly left)** | Beats 9, 12, 13, 22, 26, 29, 30, 36, 42 and the cross-reference and scholarship tables carry the requested rows. Every line number is still [E] until the Researcher checks Murray 1919 and 1924. |

### New defects (fresh read of v0.2)

S1: none. S2: none. S3: 7.

- **D16 (S3), line 186.** Quote: "The help that matters arrives in the shape of the one man who stood up and told the crowd it was failing." **Finding:** an absolute the episode itself contradicts. Telemachus turned on the crowd first (line 58: "So he turns on the crowd. Be ashamed before your neighbours"; II ~64 to 67), and Halitherses also urged the people to stop the suitors (II ~167 to 169). Mentor's is the sharpest rebuke, not the only one. **Fix:** "...arrives in the shape of the old friend who stood up and told the crowd it was failing."
- **D17 (S3), line 166.** Quote: "What the assembly cannot do is just as telling." **Finding:** unlabeled interpretation. "Cannot" states the no-power reading as fact, and three sentences later the paragraph (new in v0.2, D9) presents that reading as one of two. Book II shows only what the assembly does not do. **Fix:** "What the assembly does not do is just as telling."
- **D18 (S3), line 136.** Quote: "The crowd has to decide whom to believe, and, until later books, so do we." **Finding:** not accurate to the episode's own telling. By this point the narration has said that Zeus sent the eagles (lines 76, 132) and that Odysseus is alive on Calypso's island (line 32), so the audience already knows Eurymachus is wrong that the birds mean nothing and that Odysseus is dead. What stays open is only how and when Halitherses' reading comes true. **Fix:** "The crowd has to decide whom to believe. We know a little more than the crowd: the poem has told us that Zeus sent the birds, and that Odysseus is alive." (About +8 words.)
- **D19 (S3), line 16.** Quote: "Telemachus speaks in public for the first time." **Finding:** v0.2 wording, broader than v0.1's "addresses the whole town for the first time". In Book I he already speaks out openly to the suitors in the hall, announces the assembly, and they marvel at how boldly he speaks (I ~368 to 385, from memory). The assembly is the first public meeting he addresses (implied by II ~26 to 27). **Fix:** "Telemachus addresses his whole town for the first time."
- **D20 (S3), lines 130 to 136; beat-map Q2 row.** **Finding:** D8 cut the prose description of the omen (v0.1 line 132). The flight "to the right" is now told only on the `{{Q2}}` card, which must be trimmed to 40 words from a longer passage (beat map: "trim to 40 words with a marked ellipsis"). Line 136 lists "why they fly to the right" among the things Halitherses leaves unexplained; if the trim drops that clause, the narration points at a detail the viewer never got. Also, "Halitherses does something else" (line 136) now sits two sentences and a V note away from the "piece by piece" sentence it answers (line 132). **Fix:** add to the beat-map Q2 row "the trim must keep the tearing and the flight to the right"; if it cannot, cut "why they fly to the right" from line 136. Optional: open line 136 with "Halitherses, unlike those later readers, does something else."
- **D21 (S3), lines 58 and 48; polish.** (a) "neighbours" (line 58) is the only British spelling in narration; the rest is American ("unrecognized" 78, "skeptic" 136, "harbor" in V notes; d01e01 uses "honor"). Captions are built from the script. **Fix:** "neighbors" (or set one house spelling). (b) Line 48: "the poem tells us in passing his fate" is clunky. **Fix:** "the poem tells us his fate in passing".
- **D22 (S3, housekeeping), line 239.** Quote: "Cold open leads with the question (ends at word 19)". **Finding:** the question ends at word 20 (the footer, line 201, is right; the v0.1 fix text also said 19). **Fix:** correct the Changes table to word 20.

Checked and passed on the fresh read: no detail the poem does not give stated as fact beyond D18 and D19 (checked: "borrowed ship", "vanish at sea", "his old nurse" (Book I), "Mentor's anger is not aimed at the suitors" (II ~235 to 238, he does not begrudge them), "a mast raised by night" (after sunset, II ~388)); interpretations otherwise labeled ("As far as the poem lets us see", "In our reading", "as we read them", "One long-standing reading", "Other historians argue", "On that view", "Perhaps"); every figure tagged [II], [I], a book numeral or [E]; scholarship claims at the right strength (Parry and Lord hedged "one of the features"; Fénelon "largely by way of"; the assembly counter-view unnamed and pending a checked source, not invented); zero em dashes or en dashes; no modern-translation wording found (the two C4 phrases now follow Murray 1919); no modern adaptation titles, studio, cast or film references. *Iliad* and later-book material flagged throughout.

### G1 score (v0.2)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | Question by word 20 (about 8 s), honest, answered by Sections 4 and 5. |
| Fidelity | 3 / 4 | D1 to D6 all fixed; plot remains complete and in order, and the Iliad half-line, II ~297 and ~372 match the reviewer's knowledge. Lost a point for new small over-statements and one unlabeled interpretation: D16 ("the one man"), D17 ("cannot"), D18 ("so do we"), D19 ("speaks in public for the first time"). |
| Style | 3 / 4 | Structure, Reader voice and labeled readings follow the bible; Section 4 now balanced with two attributed schools of thought (D9). Lost a point because Section 2 still runs about 6 min against about 5, and for the flow gap in the omen passage (D20). |
| Originality | 4 / 4 | All narration reads as original paraphrase; the C4 phrases now follow public-domain Murray 1919; no film, show or adaptation borrowing. |
| Length and flow | 4 / 4 | 15.8 min narration, about 16.6 with cards and about 17 with ident and holds: inside 12 to 18 with about 1 min of margin. Clear turns (assembly, shore, house, ship); close reading closes the *histos* loop; ends on the plainly stated idea, the Book III teaser and the flagship pointers (no verdict, as the bible requires). |
| **Total** | **18 / 20** | |

### Verdict

**G1: PASS, 18/20** (pass bar 16/20 and zero open S1/S2). Open: S1 0, S2 0. New S3: 7 (D16 to D22). Pending research, correctly left open: D11 (Butler's loom wording, `{{Q1}}`), D15 (line verification), the sources for both assembly readings (D9), and the Showrunner's fix to the style bible Section 7 model sentence (D10). The script may proceed to storyboard. Before lock: apply D16 to D22 (all one-line fixes), fill and re-check `{{Q1}}` to `{{Q3}}` (G1 and G2), and meet compliance Conditions 1, 3 and 4.
