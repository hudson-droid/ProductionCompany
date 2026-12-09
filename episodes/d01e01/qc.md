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
