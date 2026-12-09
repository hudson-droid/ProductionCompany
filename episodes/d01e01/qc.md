# D01E01 Odyssey Book 1: QC log

**Item reviewed:** `episodes/d01e01/script.md` v0.1 (Writer agent, documentary instance, 2026-12-09) and `beat-map.md`.
**Reviewer:** QC Inspector (independent instance; did not write the script or the beat map). Date: 2026-12-09.
**References:** Governance Sections 7 to 9; `sops/QC-RUBRIC.md`; `sops/BANNED-NAMES.md`; `styles/documentary/STYLE-BIBLE.md` (governing: Sections 4, 5, 7, 10); `styles/true-crime/STYLE-BIBLE.md` Section 9 (content limits).
**Fidelity basis:** the reviewer's own knowledge of *Odyssey* Book I (and Book II for the teaser, and *Iliad* VI for the cross-references). All Greek line numbers below are approximate and given from memory; the Researcher must verify every one against Murray 1919 (original Loeb edition; Butler 1900 is prose and has no line numbers). Everything marked "Judgment" is the reviewer's opinion, not a sourced fact. Where the reviewer is not sure of a citation detail, this log says so.

## Summary

| Gate | Status | Score |
|---|---|---|
| G1 Script | **PASS** (0 S1, 0 S2 open; 14 S3, of which 2 wait on research) | **17 / 20** |
| G2 Compliance | See `compliance.md` (PASS WITH CONDITIONS) | pass/fail |
| G3 Visual | Not yet applicable (no media) | n/a |
| G4 Audio | Not yet applicable (no media) | n/a |
| G5 Assembly | Not yet applicable (no media) | n/a |
| G6 Packaging | Not yet applicable (no media) | n/a |

Defects: **S1: 0. S2: 0. S3: 14.** Missed defects (Owner-found S1/S2 that QC missed): none recorded yet (first review).
Projection: with 17/20 here, G3 to G6 need 63/80 (78.75%) to reach 80/100.
Pending, not defects: `{{Q1}}` to `{{Q3}}` are unfilled because gutenberg.org is unreachable from this session. They are clearly marked and covered by compliance Condition 1. G1 and G2 re-check the cards once filled.

## Word count and runtime

Method: narration from COLD OPEN to the end of NEXT BOOK. Excluded `[V: ...]` notes, `[I]`, `[IX]`, `[I; *Iliad* VI]` and `[*Iliad* VI]` citations, headings (including the `###` passage headings), `---`, the header, the footer ("Writer count" and "Description sources") and `{{Q1}}` to `{{Q3}}`. Two tokenizers: whitespace split, and a word regex that splits hyphenated words ("sea-trader", "guest-friendship"). They differ by 6 words in total.

| Section | Words (whitespace / regex) | Minutes at 150 wpm | Style bible Section 4 target |
|---|---|---|---|
| Cold open | 56 / 56 | 0.4 (22 s) | 0:00 to 0:40 (40 s incl. image holds) |
| Title | 0 | (10 s ident) | 0:40 to 0:50 |
| 1. Where we are | 170 / 170 | 1.1 | about 1 min |
| 2. The book in brief | 876 / 877 | 5.8 | about 5 min |
| 3. Close reading | 507 / 507 | 3.4 (about 4.2 with cards) | about 4 min |
| 4. Behind the poem | 360 / 364 | 2.4 | about 3 min |
| 5. Why it lasts | 212 / 212 | 1.4 | about 1.5 min |
| Next book | 62 / 63 | 0.4 (25 s) | 20 s |
| **Total** | **2,243 / 2,249** | **15.0 min** | 12 to 18 min (1,800 to 2,700 words) |

With the three quotation cards at the 40-word cap (up to 120 words, read or held on screen) the total is about 2,363 words, about 15.8 min, plus the 10 s ident and image holds. Comfortably inside the 12 to 18 min range. The Writer's target in the footer (about 2,200 words) is within 2% of the count.

**Hook check.** The question "Why does a poem about a famous wanderer begin without him?" is words 1 to 11, about 4.4 s at 150 wpm. **Pass** (style bible 10: question within 15 s). Advisory for G5: the cold open starts on a "slow drift" over the sea; the first word must land early enough that the question ends before 15 s (keep pre-roll under about 10 s).

## G1 score (20)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | One image (the island at dawn, then the hall) and one question, complete by about 4 s. Strong and honest: Odysseus really does not appear in Book I. The "strangers" framing (D2) is a fidelity point, not a hook failure. |
| Fidelity | 3 / 4 | Book I is told accurately and in order up to Athena's departure (see the verified table: about 45 claims correct). Line ranges exist for every beat (approximate, from memory, flagged for verification). Lost a point for small errors and gaps: the suitors are said to have "moved into the house" and "never left", which Book I itself contradicts (D1); "strangers" for the suitors (D2); the Muse as goddess of memory (D4); an unattested "at dawn" (D9); "stands" in his father's seat (D10); the last quarter of the book and Eurycleia are skipped (D6); Athena's advice is softened and loses the Orestes payoff (D7). |
| Style | 3 / 4 | Follows Section 4 structure; The Reader's "we" voice; uncertainty named aloud ("the poem does not tell us", "still debated", "does not settle the question"); no verdict language; both readings of the Penelope scene attributed; later-book material flagged in five places; quotation cards each followed by what the Greek word or image does; ends with the flagship pointer to Case 09 (matches the slate). Could not be mistaken for The Ithaca Files. Lost a point for: "The book in brief" not covering the book to its end (D6); one later-book claim stated as known (D8); section balance drifts (D13). |
| Originality | 3 / 4 | Judgment: every narration line reads as original paraphrase, and no line was recognized as copied from a modern translation. Lost a point for open wording risk: the on-screen "Tell me, Muse..." card is not the public-domain wording and matches the opening words of Lattimore (D3); "speech is the business of men, and his most of all" sits close to the wording of this passage as quoted in Mary Beard's 2014 lecture, whose source translation the reviewer cannot confirm (D11; compliance C2, Medium). Several other short phrases are literal renderings of the Greek shared with Murray 1919 (compliance C6, Low). |
| Length and flow | 4 / 4 | 2,243 words, 15.0 min (about 15.8 with cards), mid-range. Clear turns between sections; Section 2 ends on a bridge into the close reading; Section 5 states one idea plainly; the next-book teaser runs about 25 s and points to the matching case. |
| **Total** | **17 / 20** | |

## Defects

Format: ID, severity, script line(s), finding, fix request. Script line numbers refer to v0.1.

### S1 / S2 (block publish)

None.

The S2 triggers in style bible Section 10 were checked: the question lands at about 4 s; no scholarly claim was found to be invented or misattributed (see the scholarship table below); the plot errors found do not change a character, a count or a book.

### S3 (log; fix before lock where cheap)

- **D1 (S3), lines 74 and 176.** "who have moved into the house to wait for her answer" (74) and "guests who were never invited, who have never left" (176). Book I contradicts this: at nightfall the suitors go off, each to his own house, to sleep (I ~421 to 424; the beat map's own beat 39 says "suitors dance and leave"). They feast in the house every day; they do not live in it. This is the most important fix because it is repeated in the episode's thesis. **Fix:** line 74 "who come to the house every day to feast while they wait for her answer"; line 176 "guests who were never invited, who come back every day, and who eat what they did not bring."
- **D2 (S3), line 16 (and the working title, line 1).** "strangers eat his family's food". The suitors are not strangers: they are nobles of Ithaca and the nearby islands, known to Telemachus by name (the script's own line 74; I ~245 to 248). In Book I the one true stranger (*xenos*) in the house is the disguised Athena, which is the point of Section 4. Calling the suitors strangers blurs the episode's own *xenia* theme. **Fix:** line 16 "while other men eat his family's food" or "while his mother's suitors eat his family's food". The title is a G6 decision; options: "A House Full of Suitors", or the style bible's own example "A House Full of Enemies".
- **D3 (S3), line 44 (V note).** The illuminated card reads "Tell me, Muse...". From memory, Butler 1900 opens "Tell me, O Muse," and Murray 1919 also opens "Tell me, O Muse,"; the exact three-word form "Tell me, Muse" is how Lattimore (1965) opens. Three literal words are not distinctive, but any text styled as a quotation on screen must be verbatim public-domain text with a citation (style bible 3). **Fix:** "Tell me, O Muse..." with the citation "Butler (1900), Book I", taken from the same verified source text as `{{Q1}}`.
- **D4 (S3), line 46.** "the Muse, the goddess of memory and song". In Greek myth the Muses are daughters of Memory (Mnemosyne) and goddesses of song; the Muse is not herself the goddess of memory. General mythological knowledge (Hesiod's *Theogony*), not in Book I. **Fix:** "the Muse, a goddess of song (in Greek myth, a daughter of Memory)".
- **D5 (S3), line 34.** "It calls it the navel of the sea, which tells us only that it is very far from anywhere." The phrase is right (I ~50), but the gloss is stated as fact; "navel" more naturally suggests the centre of the sea, and readings differ. Also, Book I does name the island: Ogygia (I ~85). "The poem does not tell us where that island is" stays true. **Fix:** "It calls it the navel of the sea. Most readers take that to mean somewhere in the middle of the open sea, far from any shore." Optional: name Ogygia when Athena makes her plan (line 68).
- **D6 (S3), lines 92 to 100 and 188.** "The book in brief" stops at Athena's departure (I ~324). The final quarter of the book (I ~365 to 444) is never told in order: Telemachus silences the suitors and announces the assembly at dawn; they bite their lips at his boldness; Antinous hopes Zeus never makes him king, and he answers; Eurymachus asks about the stranger and Telemachus says "Mentes" while knowing it was a goddess; Eurycleia, bought by Laertes for twenty oxen, lights him to bed; he lies awake all night planning the voyage (beat map 36 to 40). Section 5 summarizes only three of these in one sentence (188). Style bible 4: "What happens, in order". Eurycleia, a major character from Book II onward, is never introduced. **Fix:** add a 70 to 100 word in-order coda after line 148 ("And she goes.") or at the end of Section 2, and fund it with the D13 trim.
- **D7 (S3), line 94.** "then decide how to deal with these men". Athena says plainly: plan how to kill the suitors in the house, by trick or openly (I ~294 to 296), and then holds up the fame Orestes won by killing Aegisthus as his model (I ~298 to 302). Omitting Orestes loses the payoff of line 62 ("Hold on to that story ... it is not here by accident"), which the book itself provides 260 lines later. **Fix:** "then think how to kill them, by cunning or in the open. Remember, she says, the fame Orestes won." Narration only; within content limits (true-crime bible 9).
- **D8 (S3), line 170.** "The poem also places this custom under the protection of Zeus, as guardian of strangers and suppliants." This is later-book material (IX ~270 to 271; also VI ~207 to 208) stated as already known; the `[IX]` tag is not spoken. Style bible 10 (S3). **Fix:** "Later in the poem, as we will see in Book IX, Zeus himself is called the guardian of strangers and suppliants."
- **D9 (S3), line 188.** "At dawn on this day". Book I does not give the hour of Athena's arrival (the suitors are at games before a meal). Unattested detail. **Fix:** "When this book began".
- **D10 (S3), line 196 (teaser).** "stands in his father's seat". In Book II he sits in his father's seat and the elders make way (II ~14); he stands to speak only later, when the herald gives him the staff (II ~35 to 38). **Fix:** "takes his father's seat".
- **D11 (S3), lines 146 and 150.** "speech is the business of men, and his most of all" and "war is the business of men". Content is accurate (Od. I ~358 to 359; *Il.* VI ~492 to 493). But from memory, Mary Beard's 2014 lecture, cited in this episode's description, quotes the passage as "speech will be the business of men, all men, and of me most of all". The reviewer does not know which translation she quoted, so the wording may come from a copyrighted translation. Compliance C2 (Medium). **Fix:** reword from the Greek sense or from Murray, e.g. line 146 "because talking in public is for men to see to, and for him above all, since the power in this house is his"; line 150 "There Hector says that war is for men to see to."
- **D12 (S3, pending research), line 38 and the Q cards.** The Butler name note lists Ulysses, Jove and Minerva. If `{{Q2}}` runs past I ~34 into the Aegisthus lines, Butler's text brings in "Mercury" (from memory), which the note does not cover. Also, from memory (not certain), Butler's sentence for `{{Q3}}` may contain a dash before "for it is I who am master here"; the house rule bans em dashes, but text inside a verbatim quotation must not be altered. **Fix:** keep `{{Q2}}` within Zeus's first sentences (I ~32 to 34) or add "Mercury for Hermes" to line 38. If the verified `{{Q3}}` text contains a dash, end the card before it with a marked ellipsis, or ask the Owner to rule that verbatim quotations are exempt. Closes when the Researcher fills the cards.
- **D13 (S3), structure.** Section balance: "The book in brief" runs 5.8 min against about 5, and "Behind the poem" 2.4 min against about 3. The proem is told twice: in Section 2 (lines 46 to 48) and again in the close reading of passage one (lines 112 to 118). **Fix:** in Section 2, cut lines 46 to 48 to a single sentence ("The poem opens by asking the Muse to tell of a man, unnamed, who could not save his crew.") and leave the detail to the close reading. That saves about 60 words, which pays for most of D6. Optional: add 60 to 80 words to Section 4 (for example, what the suitors' behaviour costs a household in a world of gift exchange).
- **D14 (S3, partly pending research), beat-map.md.** Script claims with no beat or line reference: "ten years at war, and nearly ten more" (line 36; suggest II ~174 to 176, Halitherses' "twentieth year", and the Book V/VII account of the years on Ogygia, verify); "a guest ... does not overstay" (line 162; not in Book I, e.g. XV ~68 to 74, Menelaus on speeding a guest, verify); the Book II teaser claims (line 196: II ~14, ~26 to 27, ~93 to 110). The beat map also lacks a row for D6's coda if added. **Fix:** Researcher adds these rows and verifies all line ranges against Murray 1919.

## Fidelity check: claims verified as correct (reviewer's knowledge)

| Claim (script line) | Verdict | Approx. Greek lines |
|---|---|---|
| Odysseus never appears in person in Book I (12) | Correct (he first appears in Book V) | Book I passim |
| Other survivors of war and sea are home; he alone is held by Calypso, who wants him as husband (28, 30) | Correct | I ~11 to 15 |
| "Navel of the sea" (34) | Correct phrase; gloss see D5 | I ~50 |
| Book I gives no number of years (36) | Correct to the reviewer's knowledge; flagged as later-book for the numbers (see D14) | n/a |
| Butler uses Ulysses, Jove, Minerva (38) | Correct (also Neptune, Mercury; see D12) | n/a |
| Proem: unnamed man of many turns; sacked Troy; saw cities, learned minds; suffered at sea for his life and his comrades' return (46) | Correct | I ~1 to 5 |
| Crew died by their own recklessness, eating the cattle of the Sun (48) | Correct | I ~6 to 9 |
| "Begin anywhere, goddess": the story starts near the end (50) | Correct (paraphrase of "from some point, goddess ... tell us too") | I ~10 |
| Poseidon among the Ethiopians at the ends of the earth, enjoying sacrifices (54) | Correct | I ~22 to 26 |
| All gods pity him except Poseidon (54) | Correct | I ~19 to 21 |
| Zeus speaks first, of Aegisthus, not of Odysseus (56) | Correct | I ~26 to 31 |
| Aegisthus took Agamemnon's wife, killed him on his return, despite a warning messenger (Hermes); Orestes' revenge (58) | Correct ("on the day he came home" is specific; Book I says "on his return", Books IV and XI give the feast) | I ~35 to 43 |
| The Agamemnon story recurs (62) | Correct (I, III, IV, XI, XXIV; flagged as future) | n/a |
| Athena: Aegisthus deserved it; Odysseus longs to see even the smoke of his land and wishes to die; why so angry, Zeus? (64) | Correct | I ~44 to 62 |
| Zeus: has not forgotten him; Poseidon angry for the blinding of Polyphemus, the Cyclops; does not kill him but keeps him from home; plan his return (66) | Correct (Book I itself names Polyphemus and his mother Thoosa) | I ~63 to 79 |
| Athena's two-part plan: Hermes to Calypso (Book V); herself to Ithaca to rouse Telemachus (68) | Correct | I ~80 to 95 |
| Disguised as Mentes, leader of the Taphians, at the gate (72) | Correct ("sea-trader": he says he sails with iron to Temese for bronze, I ~182 to 184) | I ~96 to 105, ~180 to 184 |
| Suitors at a board game before the doors, on hides of cattle they slaughtered; servants mix wine, wipe tables, carve meat (74) | Correct | I ~106 to 112 |
| Suitors from Ithaca and nearby islands want to marry Penelope (74) | Correct; "moved into the house" is not (D1) | I ~245 to 251, ~421 to 424 |
| Telemachus sees the guest first, sitting among the suitors, imagining his father scattering them (78) | Correct | I ~113 to 117 |
| Vexed that a guest waited; takes hand and spear; welcome; talk after the meal (80) | Correct ("embarrassed" is a loose rendering of the Greek for indignant or ashamed; acceptable) | I ~118 to 124 |
| Spear in the rack among Odysseus's spears; guest seated apart from the noise, so he can ask of his father (80) | Correct | I ~125 to 135 |
| Golden pitcher and silver basin for hand-washing (V note 158) | Correct detail | I ~136 to 138 |
| Phemius sings for the suitors under compulsion (82) | Correct | I ~150 to 155 |
| Bones rotting in the rain or rolled by the waves; suitors would pray for swifter feet rather than gold (84) | Correct | I ~156 to 168 |
| Name and story; Odysseus not dead but held; will come home; are you his son? (86) | Correct (Mentes says "savage men" hold him on an island) | I ~178 to 212 |
| "My mother says I am ... but I myself do not know" (88) | Correct | I ~214 to 216 |
| Suitors from four islands; she neither refuses nor ends it; they eat the house bare (92) | Correct (Dulichium, Same, Zacynthus, Ithaca) | I ~245 to 251 |
| Assembly tomorrow; ship with twenty oarsmen; Nestor at Pylos, Menelaus at Sparta; endure a year if alive; mound if dead; no longer a child (94) | Correct; softened ending (D7) | I ~269 to 302 |
| Offers bath and gift; gift declined until her return; leaves like a bird; he senses a god (96) | Correct (the V note's roof opening follows one ancient reading of the rare word *anopaia*; acceptable) | I ~306 to 324 |
| *Polytropos*, "of many turns"; ambiguity wandering / versatile (114) | Correct; general knowledge | I ~1 |
| Name Odysseus first appears about twenty lines in, after gods are introduced (114) | Correct | I ~21 |
| *Atasthaliai* for the crew (118) and in Zeus's speech (128) | Correct (dative *atasthaliēisin* at both places) | I ~7, ~34 |
| Zeus's speech is the first speech in the poem; mortals blame gods but suffer beyond their lot by their own folly (126) | Correct | I ~32 to 34 |
| Both statements within the first forty or so lines (130) | Correct | I ~7 to 43 |
| Phemius sings the hard return of the Greeks from Troy (136) | Correct (the poem adds that Athena laid it on them; optional) | I ~325 to 327 |
| Penelope comes down with two maids, stands by a roof-post, veil before her face, in tears; asks for another song (136) | Correct | I ~328 to 344 |
| Singers not to blame; go to your room, loom and spinning; speech is men's concern, and his most of all (146) | Correct content; wording see D11 | I ~345 to 359 |
| She is amazed, takes his words to heart, weeps for her husband until Athena sends sleep (148) | Correct | I ~360 to 364 |
| Echo of Hector to Andromache, "war" there, "speech" here (150) | Correct. The Greek is nearly word for word (three and a half lines shared); "closely echo" understates it (optional). The same lines recur in XXI with "the bow" (later book) | Od. I ~356 to 359; *Il.* VI ~490 to 493 |
| Host feeds the guest before asking who he is (162, 164) | Correct for Book I; repeated in III and IV (flagged as future) | I ~123 to 124; III ~69 to 74; IV ~60 to 62 |
| Mentes claims inherited guest-friendship from the fathers' time (168) | Correct (ask old Laertes) | I ~187 to 193 |
| *Iliad*: two enemies discover their grandfathers were guest-friends and exchange armor (168) | Correct (Glaucus and Diomedes; Bellerophon and Oeneus) | *Il.* VI ~119 to 236 |
| Athena: not a meal where each brings his share (176) | Correct | I ~224 to 229 |
| By nightfall: mother sent away, suitors told to leave at tomorrow's assembly, goddess's identity kept secret (188) | Correct (but not told in order; D6) | I ~345 to 420 |
| Ends the day planning a voyage (188) | Correct | I ~443 to 444 |
| Book II: first assembly since Odysseus left; Penelope's loom told for the first time (196) | Correct ("stands" see D10) | II ~6 to 34, ~93 to 110 |
| Case 09 of the flagship covers Agamemnon's murder (198) | Correct per flagship slate (Case 09, Books I, III, IV, XI, XXIV) | n/a |

## Scholarship claims: verified or challenged

| Claim (line) | Reviewer's finding |
|---|---|
| Gift exchange as a real institution; source M. I. Finley, *The World of Odysseus* (1954) (172; description 208) | **Accurate to the reviewer's knowledge.** First published 1954 (New York); a revised edition followed in the late 1970s (reviewer not certain of the exact year; verify). Gift exchange and guest-friendship are central to Finley's account. The narration attributes the idea generally ("historians of early Greece") and does not repeat Finley's specific dating of the society (10th to 9th century BCE), which is good, because that dating is contested. The narration's "still debated" is fair. Optional second reference, from memory and to be verified before use: A. M. Snodgrass, "An Historical Homeric Society?", *Journal of Hellenic Studies* 94 (1974), which argues against a single coherent society. |
| Telemachus silencing Penelope as an early scene of a woman's public voice being shut down; source Mary Beard, "The Public Voice of Women", *LRB* (2014); *Women & Power* (2017) (152; description 209) | **Accurate to the reviewer's knowledge.** The lecture (the LRB Winter Lecture, given at the British Museum in early 2014 and printed in the *London Review of Books* in March 2014; the reviewer is not certain of the volume and issue number, verify) opens with exactly this scene and calls it the first recorded example of a man telling a woman to be silent in public. It was expanded in *Women & Power: A Manifesto* (2017). The narration's "one of the oldest written scenes" is a fair, slightly softened paraphrase. Two notes: the narration says "some modern critics" (plural) while the description cites one; acceptable as a general attribution, but do not add names the Researcher cannot source. See D11 for the wording issue. |
| *Iliad* VI 490 to 493 echo (150; beat map 34) | **Verified to the reviewer's knowledge.** Hector to Andromache, *Il.* VI ~490 to 493, and Telemachus to Penelope, *Od.* I ~356 to 359, share almost the same Greek, with *polemos* (war) replaced by *mythos* (speech) and a different final half-line. Line numbers from memory; verify against Murray 1924 (*Iliad*) and 1919 (*Odyssey*). |
| Dating: "usually dated to around the late eighth or seventh century before our era" (184) | **Fair as general knowledge.** This is the common range for the written form of the Homeric poems; some scholars date the *Odyssey* later in the seventh century, a few earlier. "Well over two and a half thousand years" holds (about 2,600 to 2,750 years before 2026). Label it in the description as general scholarship. No named source is needed, but none should be invented. |
| *Polytropos* means "of many turns" and can mean much-wandered or versatile (114) | **Accurate; general knowledge** (the ambiguity was discussed already in antiquity). No attribution needed beyond "general knowledge" in the description. |
| Description sources (206, 207) | Butler 1900 *Odyssey* as Project Gutenberg #1727: believed correct, verify (gutenberg.org unreachable here). Murray Loeb *Odyssey* 1919 and *Iliad* 1924 (vol. 1, Books 1 to 12): correct. Butler *Iliad* 1898: correct. |

No scholarly claim was found to be invented or misattributed. No figure or statistic is invented.

## Style bible Section 10 checks

| Check | Result |
|---|---|
| Question within 15 s | **Pass.** About 4.4 s (words 1 to 11). |
| No verdict language; readings attributed | **Pass.** Penelope scene: "many readers" and "some modern critics", then "the poem does not settle the question". "Whether the rest of the poem agrees with Zeus is one of the questions it leaves us to judge" (130). Section 5 states one idea plainly, as Section 4 asks. |
| Every scholarly claim attributed or labeled general knowledge | **Pass.** See table above. Description must label the dating and *polytropos* as general knowledge. |
| Book order; later-book material flagged | **Pass with one miss.** Flagged: 36 ("Later books will"), 62, 68 ("until Book V"), 130 ("as we will see in later books"), 164 ("Books III and IV"). Not flagged: 170 (D8). |

Other checks: no em dashes in script or beat map (pass); The Reader uses "we" and names uncertainty (pass); violence told, not shown, V notes avoid faces in close-up (pass; G3 re-check); Section 3 has three passages each followed by what the Greek word or image does (pass, pending card text); quotation cards each carry "Butler (1900), Book I" (pass); the teaser points to Case 09 (pass).

## Fix requests for Writer (v0.2), in priority order

1. D1 and D2: the suitors go home at night and are not strangers (lines 16, 74, 176; title to G6).
2. D6, D7 and D13 together: trim the duplicated proem in Section 2, add the in-order coda for I ~365 to 444 with Eurycleia, and restore Athena's "kill" and Orestes line.
3. D3 and D11: verbatim Butler for the opening card; reword the "business of men" lines.
4. D4, D5, D8, D9, D10: one-line fixes.
5. Researcher: fill `{{Q1}}` to `{{Q3}}` verbatim (D12), add the missing beat-map rows and verify all line ranges against Murray 1919 (D14).

Re-submit for a short G1 re-check after v0.2 and after the cards are filled.

## Re-score of v0.2 (2026-12-09)

**Item reviewed:** `episodes/d01e01/script.md` v0.2 (commit 47c5703), diffed word by word against v0.1 (commit 3c720c8); `beat-map.md` (unchanged in that commit).
**Reviewer:** QC Inspector, independent instance (did not write v0.1, v0.2 or the beat map, and did not write the v0.1 review above). Date: 2026-12-09.
**Fidelity basis, new this round:** both public-domain texts were reachable from this session today. (a) Project Gutenberg eBook #1727, confirmed as *The Odyssey*, translator Samuel Butler. (b) The Perseus Digital Library text of A. T. Murray's *Odyssey* (title page as given there: Harvard University Press / Heinemann, 1919) and Murray's *Iliad* (1924), English with Greek line markers every five lines. Where this section says **verified**, the claim was read against those texts; line numbers taken from the Perseus markers are accurate to about two lines, because the English does not break exactly at the Greek lines. Anything marked "from memory" was not checked against a source.
**Script line numbers below refer to v0.2.**

### Summary

| Gate | Status | Score |
|---|---|---|
| G1 Script | **PASS** (0 S1, 0 S2 open) | **17 / 20** |
| G2 Compliance | See `compliance.md`, re-check of v0.2 (PASS WITH CONDITIONS) | pass/fail |

Open defects: **S1: 0. S2: 0. S3: 7** (D2 residue, D12, D13, D14, and new D15, D16, D17). Fixed: D1, D3, D4, D5, D7, D8, D9, D10. D6 and D11 are partly fixed; what remains of them is logged as D15 and D16 so it is counted once.

### Status of D1 to D14

| ID | Status | Evidence in v0.2 |
|---|---|---|
| D1 | **Fixed** | Line 72 "come to the house every day to feast while they wait"; line 182 "who come back every day"; line 154 "At nightfall the suitors go home". Verified: Murray I ~421 to 424, Butler "went home to bed each in his own abode". |
| D2 | **Partly fixed** | Line 16 now "his mother's suitors"; title line 1 "A House Full of Suitors" (G6 decides). Not fixed: line 192, Section 5, still says "a house full of strangers". Same issue as v0.1 (the suitors are named nobles of Ithaca and the islands; the one stranger in the house is Athena). Fix: "a house full of his mother's suitors" or "a house full of uninvited guests". |
| D3 | **Fixed** | Line 44 V note "Tell me, O Muse...", cited "Butler (1900), Book I". Verified: Butler (Gutenberg #1727) opens "Tell me, O Muse, of that ingenious hero"; Murray 1919 also opens "Tell me, O Muse,". |
| D4 | **Fixed** | Line 46 "a goddess of song (in Greek myth, a daughter of Memory)". General mythological knowledge, correct. The parenthesis must be read as a light aside in the VO. |
| D5 | **Fixed** | Line 34 gloss now labeled "Most readers take that to mean..."; line 66 names Ogygia. Verified: Murray I ~50 "where is the navel of the sea"; Butler renders the same words "in the very middle of the sea", which supports the reading given; Ogygia at Murray I ~85. |
| D6 | **Partly fixed** | Lines 152 and 154 add an in-order account of I ~365 to 444 and introduce Eurycleia. Every claim verified (table below). But the coda sits inside Section 3, between passage three and its reading. See new D15. |
| D7 | **Fixed** | Line 92 "think how to kill these men, by cunning or in the open... Remember, the guest says, the fame Orestes won"; line 94 ties it to Zeus's story. Verified: Murray I ~293 to 300 ("how thou mayest slay the wooers in thy halls whether by guile or openly"; "what fame the goodly Orestes won"), in that order, with "no longer of such an age" between them, as the script has it. |
| D8 | **Fixed** | Line 176 "Later in the poem, as we will see in Book IX, Zeus himself is called the guardian of strangers and suppliants." Note, from memory and not verified this round: the idea also appears earlier (strangers and beggars "are from Zeus", VI ~207 to 208); "as we will see in Book IX" is still true, so no change needed. |
| D9 | **Fixed** | Line 194 "When this book began". |
| D10 | **Fixed** | Line 202 "takes his father's seat". Verified: Murray II ~14 "he sat down in his father's seat, and the elders gave place"; II ~26 to 27, no assembly since Odysseus left. |
| D11 | **Partly fixed** | "the business of men" is gone from lines 146 and 156. The replacement wording raises a new, smaller wording question. See new D16 and compliance C13. |
| D12 | **Pending research** | Line 38 now adds "Mercury for Hermes". Cards still unfilled. Two facts are now settled from Gutenberg #1727: Butler's Zeus speech does bring in "Mercury" (twice), so the name note is right; and Butler's Telemachus sentence for `{{Q3}}` does contain a dash (and a footnote marker) right before "for it is I who am master here". The card must stop before the dash with a marked ellipsis, or the Owner must rule that verbatim quotations are exempt from the house dash rule. Candidate verbatim excerpts for the Researcher are in `compliance.md` (re-check, C1). |
| D13 | **Partly fixed** | Duplicate proem removed (line 46 now one sentence plus a pointer to the close reading). Section balance not improved: Section 2 is 873 words (5.8 min) against about 5; Section 4 is 362 words (2.4 min) against about 3 (the optional addition was not made); and Section 3 has grown to 685 words (4.6 min, about 5.1 min with the cards) against about 4, because of the coda. |
| D14 | **Pending research** | `beat-map.md` was not changed. Still missing rows for "ten years at war, and nearly ten more" (line 36), "does not overstay" (line 168), and the Book II teaser (line 202). Progress this round: the beat map's ranges for beats 1 to 15, 29 to 31 and 33 to 40 match the Murray 1919 line markers on Perseus to within about two lines, including all five coda beats (36: I 365 to 382; 37: 383 to 398; 38: 399 to 420; 39: 421 to 442; 40: 443 to 444). The Researcher still records the Butler location for each card and verifies the rest. Also: the beat map header (line 3) still carries the old series title (see D17). |

### New defects (v0.2)

- **D15 (S3), lines 150 to 158, structure and flow.** The 165-word end-of-book coda (lines 152 and 154, with the V note at 150) is placed inside Section 3, after Penelope goes upstairs (148) and before "How should we read this? The lines closely echo another poem..." (156). Three effects. (a) The reading of passage three no longer follows the passage: after Antinous, Eurymachus, Eurycleia and the sheep's fleece, "this" and "The lines" in line 156 have lost their referent, and a viewer has to reach back about a minute to Telemachus's words to his mother. (b) Style bible Section 4 gives Section 3 "2 to 3 short public-domain passages on screen, each followed by what the Greek word or image does", and gives "what happens, in order" to Section 2. A plot recap of the end of the book now sits in the middle of the close reading, and Section 2 still stops at Athena's departure (line 100). (c) Section 3 runs about 5.1 min with the cards against about 4 (D13). The coda's content is correct and in order. This does not break the episode's structure badly enough to be an S2: every section is still present, and in order, and a viewer can follow. **Fix (Writer chooses):** minimum, move lines 150 to 154 to after line 158, so the reading follows the passage at once and the coda closes Section 3 as a bridge ("The rest of the day, in order." already works as an opener); better, tell the Penelope scene in two sentences at the end of Section 2, follow it with the coda there, keep passage three in Section 3 as card plus reading, and fund the roughly 150 words by trimming Section 2 elsewhere (D13). Optional either way: line 194 in Section 5 repeats three coda beats about a minute later; it can be cut to "By nightfall he has found his voice." or similar.
- **D16 (S3; compliance C13, Medium), lines 146 and 156, wording.** The v0.2 rewording (which follows the v0.1 fix request) reads "talking in public is for men to see to, and for him above all, since the power in this house is his" and "war is for men to see to". Two points. (a) Originality: neither public-domain translation uses "power" here (Murray 1919: "since mine is the authority in the house"; Butler: "for it is I who am master here"). From memory, not verified, the passage as quoted in the Mary Beard lecture cited in the description ends with words very close to "for mine is the power in this household", and "see to" may be the verb of at least one modern translation of both passages. The phrases are the literal sense of the Greek and short, so the risk is small, but it is the same risk C2 was raised for, and the fix is cheap. (b) Fidelity: "talking in public" glosses the Greek word for speech (*mythos*) in a way that leans toward the reading the script later attributes to "some modern critics" (line 158). The plain rendering keeps the two readings balanced, as the style bible asks. **Fix:** follow Murray, which is public domain: line 146 "...because speech is for men, all of them, and for him most of all, since the authority in this house is his."; line 156 "There Hector says that war is for men." Verified Murray: *Od.* I ~358 to 359 "but speech shall be for men, for all, but most of all for me; since mine is the authority in the house"; *Il.* VI ~492 to 493 "but war shall be for men, for all, but most of all for me".
- **D17 (S3), paperwork.** (a) The "Changes in v0.2" table calls the coda "140-word"; it is 165 words (96 + 69). (b) `beat-map.md` line 3 still shows the old series title "The Odyssey, Book by Book" (compliance C3). (c) The "Changes" table quotes the removed phrase "in the style of" (line 235), which trips the automated scan; harmless in the script file, but the table must not travel into Storyboard prompts. **Fix:** correct the count, update the beat map header, strip the Changes table from anything handed to Storyboard.

**Optional note (not a defect):** line 152 "One of their leaders, Antinous". Book I names him but does not call him a leader; from memory, Book IV (~629, not verified) calls Antinous and Eurymachus the leaders of the suitors. As a plain identifier this is acceptable; "One of them, Antinous" avoids the question entirely.

### Fidelity check of new and changed lines

| Line | Claim | Verdict | Source checked |
|---|---|---|---|
| 16 | His mother's suitors eat his family's food | Correct | Murray I ~245 to 251 |
| 34 | "Navel of the sea"; most readers take it as the middle of the open sea | Correct; reading labeled | Murray I ~50; Butler "in the very middle of the sea" |
| 38 | Butler uses Ulysses, Jove, Minerva, Mercury | Correct (Book I also has Neptune and "son of Saturn"; they matter only if a card includes them) | Gutenberg #1727 |
| 44 | Butler opens "Tell me, O Muse" | Correct | Gutenberg #1727 |
| 46 | The Muse asked to tell of an unnamed man who could not save his crew | Correct | Murray I ~1 to 9 |
| 66 | Hermes to Calypso on Ogygia | Correct | Murray I ~84 to 87 |
| 72 | Suitors come every day to feast | Correct | Murray I ~421 to 424 (they go home at night) |
| 92 | Then plan how to kill them, by cunning or openly; no longer a child; the fame Orestes won | Correct, in the poem's order | Murray I ~293 to 300 |
| 94 | Zeus's story handed to the son as a model | Interpretation, fair; Athena holds up Orestes explicitly | Murray I ~298 to 302 |
| 146 | Singers not to blame; go to your loom; speech for men, him most; the power (authority) is his | Correct content; wording see D16 | Murray I ~346 to 359 |
| 152 | Feast quietly; assembly at dawn to tell them in public to leave | Correct | Murray I ~368 to 374 |
| 152 | They bite their lips at his boldness | Correct | Murray I ~381 to 382 |
| 152 | Antinous: may Zeus never make him king; Telemachus: he will be master of his own house | Correct | Murray I ~383 to 398 |
| 152 | Eurymachus asks about the visitor; "a guest-friend of my father's", Mentes; knew it was a goddess | Correct | Murray I ~405 to 420 ("a friend of my father's house from Taphos") |
| 154 | Suitors go home at nightfall | Correct | Murray I ~421 to 424 |
| 154 | Eurycleia lights him with torches; nursed him; Laertes bought her for twenty oxen | Correct | Murray I ~427 to 435 |
| 154 | Folds his tunic, hangs it on a peg, bolts the door | Correct | Murray I ~437 to 442 |
| 154 | All night in a sheep's fleece, planning the journey the goddess showed him | Correct | Murray I ~443 to 444 |
| 150 (V) | Silver handle; strap drawing the bolt | Correct; "wooden stair" is invented visual detail (his room is "high", I ~426), acceptable | Murray I ~425 to 442 |
| 156 | Echo of Hector to Andromache, war there, speech here | Correct; wording see D16 | Murray *Il.* VI ~490 to 493 |
| 176 | Zeus as guardian of strangers and suppliants, Book IX | Correct as flagged (from memory, IX ~270 to 271) | not checked this round |
| 182 | Suitors come back every day | Correct | as line 72 |
| 194 | "When this book began" | Correct | n/a |
| 202 | Takes his father's seat; first assembly since Odysseus left | Correct | Murray II ~14, ~26 to 27 |

No new factual error was found in the changed lines. No scholar, date or statistic was added.

### Word count and runtime (v0.2)

Method as in the v0.1 review: narration from COLD OPEN to the end of NEXT BOOK; excluded `[V: ...]` notes, all bracket citations, headings, `---`, header, footer, `{{Q1}}` to `{{Q3}}`, and the "Description sources" and "Changes in v0.2" tables. Two tokenizers (whitespace / word regex).

| Section | v0.1 | v0.2 (whitespace / regex) | Minutes at 150 wpm | Style bible target |
|---|---|---|---|---|
| Cold open | 56 | 58 / 58 | 0.4 | 0:00 to 0:40 |
| Title | 0 | 0 | (10 s ident) | 0:40 to 0:50 |
| 1. Where we are | 170 | 181 / 181 | 1.2 | about 1 min |
| 2. The book in brief | 876 | 873 / 874 | 5.8 | about 5 min |
| 3. Close reading | 507 | 685 / 686 | 4.6 (about 5.1 with cards) | about 4 min |
| 4. Behind the poem | 360 | 362 / 366 | 2.4 | about 3 min |
| 5. Why it lasts | 212 | 211 / 211 | 1.4 | about 1.5 min |
| Next book | 62 | 61 / 62 | 0.4 | 20 s |
| **Total** | **2,243** | **2,431 / 2,438** | **16.2 min** | 12 to 18 min |

The Writer's footer count (2,431, and every per-section figure) matches this count exactly. With the candidate Butler excerpts in `compliance.md` (35 + 19 + 32 = 86 words) the total is about 2,517 words, 16.8 min; at the 40-word cap per card, about 2,551 words, 17.0 min; plus the 10 s ident and image holds. Inside the range, but with about a minute of headroom left: do not add narration in v0.3 without cutting the same amount (the D15 "better" option is word-neutral only if Section 2 is trimmed).

**Hook check:** unchanged; the question is words 1 to 11, about 4.4 s. Pass.

### G1 score (20)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | Unchanged and strong; question complete by about 4 s. |
| Fidelity | 3 / 4 | Clear improvement: every v0.1 plot error except one is fixed, and every new or changed claim was verified against Murray 1919 and Butler 1900, not memory. One point still withheld: "a house full of strangers" survives at line 192 (D2); "talking in public" narrows the Greek toward one labeled reading (D16b); three claims still have no beat-map row (D14). |
| Style | 3 / 4 | D8 fixed; voice, "we", named uncertainty and attributed readings all intact. Lost a point for D15 (plot coda inside the close reading, passage three no longer followed directly by its reading) and D13 (Section 2 and Section 3 both over target, Section 4 under). |
| Originality | 3 / 4 | D3 fixed and verified verbatim. "The business of men" removed. Lost a point for D16 / C13: the replacement "the power in this house is his" and "for men to see to" may track the passage as quoted in the cited lecture or a modern translation (from memory, unverified); one-line fix from Murray. All other new lines are original paraphrase or follow Murray or Butler, which are public domain. |
| Length and flow | 4 / 4 | 2,431 words, 16.2 min (about 16.8 to 17.0 with cards), inside 12 to 18. Section turns otherwise clear; ends on one plainly stated idea and a teaser to Case 09. The D15 flow break is scored once, under Style. |
| **Total** | **17 / 20** | Pass bar met (at least 16/20, zero open S1/S2). |

The score is unchanged from v0.1: the fixes landed, but D15 and D16 are new. If v0.3 applies D2, D15 (minimum option) and D16, the expected G1 is 19/20, with D14 the last open item.

### Style bible Section 10 checks (v0.2)

| Check | Result |
|---|---|
| Question within 15 s | Pass (about 4.4 s). |
| No verdict language; readings attributed | Pass. Line 158 unchanged ("many readers", "some modern critics", "the poem does not settle the question"); see D16b for one gloss that leans. |
| Every scholarly claim attributed or labeled | Pass. No new scholarly claim; line 34 gloss labeled "most readers". |
| Book order; later-book material flagged | Pass. D8 fixed (line 176). Coda events are told in the poem's order. Optional note on "one of their leaders" above. |

Other checks: no em dashes in the script (pass); new V note at 150 has no faces (pass); quotation card citations present on all three cards and on the opening card (pass, pending text); flagship pointer to Case 09 unchanged (pass).

### Fix requests for Writer (v0.3), in priority order

1. D16: lines 146 and 156 reworded from Murray as given above (also clears compliance C13 and Condition 2).
2. D15: move lines 150 to 154 after line 158 (minimum), or restructure per the "better" option with a Section 2 trim.
3. D2: line 192 "a house full of strangers".
4. D17: coda word count in the Changes table; beat map header title.
5. Researcher: fill `{{Q1}}` to `{{Q3}}` from Gutenberg #1727 (now reachable; candidates in `compliance.md`), handle the `{{Q3}}` dash (D12), add the missing beat-map rows and finish the line-range check (D14).

Re-submit for a short G1 re-check after v0.3 and after the cards are filled.
