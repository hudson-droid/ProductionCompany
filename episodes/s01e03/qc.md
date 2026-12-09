# S01E03 The Witch of Aiaia: QC log

**Item reviewed:** `episodes/s01e03/script.md` v0.1 (Writer agent, 2026-12-09) and `beat-map.md`.
**Reviewer:** QC Inspector (independent instance; did not write the script or the beat map). Date: 2026-12-09.
**References:** Governance Sections 7 to 9; `sops/QC-RUBRIC.md`; `sops/BANNED-NAMES.md`; `styles/true-crime/STYLE-BIBLE.md` (Sections 3, 4, 5, 9, 13); `episodes/s01e01/qc.md` (format and pilot lessons); `episodes/s01e01/script.md` v0.2 and `episodes/s01e02/script.md` v0.1 (for cross-episode consistency).
**Fidelity basis:** the reviewer's own knowledge of *Odyssey* Book X (and I, II, IX, XI, XII). Line numbers are approximate Greek line numbers given from memory; the Researcher must verify them against Murray 1919 (Butler 1900 is prose and has no line numbers). Everything marked "Judgment" is the reviewer's opinion, not a sourced fact.

## Summary

| Gate | Status | Score |
|---|---|---|
| G1 Script | **FAIL** (2 x S2 open) | **16 / 20** |
| G2 Compliance | See `compliance.md` (PASS WITH CONDITIONS) | pass/fail |
| G3 Visual | Not applicable (no media yet) | n/a |
| G4 Audio | Not applicable (no media yet) | n/a |
| G5 Assembly | Not applicable (no media yet) | n/a |
| G6 Packaging | Not applicable (no media yet) | n/a |

Defects: **S1: 0. S2: 2. S3: 13** (D14 and D15 are pending research; the rest are writer fixes). Missed defects (Owner-found S1/S2 that QC missed): none recorded yet.
Projection: with 16/20 here, G3 to G6 would need 64/80 (80%) to reach 80/100. Both S2 fixes are rewrites of a few sentences; a re-score of 17 to 18 is realistic after v0.2 (judgment).

Overall judgment: the Book X narrative is told accurately and in close order, and the Circe bed scene is handled correctly (see the dedicated check below). The weaknesses are in the argument: two places where the script states its own interpretation, or a misremembered version of the previous cases, as fact.

## Word count and runtime

Method (same as the pilot review): narration from COLD OPEN to the end of NEXT CASE; excluded `[V: ...]` notes (including nested brackets), `[X]`-style citations, `[E: ...]` notes, headings, `---`, the script header (including the content note) and footer, and `{{W1}}` to `{{W3}}`. Spoken bold labels ("Day three.", "Exhibit one", "Charge:") are counted. Two tokenizers (whitespace split and a word regex) agree.

| Section | Words | Minutes at 150 wpm | Style bible target |
|---|---|---|---|
| Cold open | 43 | 0.3 | 0:45 |
| 1. The Scene | 228 | 1.5 | about 3 min |
| 2. The Timeline | 402 | 2.7 | about 4 min |
| 3. The Evidence | 865 | 5.8 | about 4 min |
| 4. The Suspects | 362 | 2.4 | about 4 min |
| 5. The Twist | 242 | 1.6 | about 2 min |
| 6. The Verdict | 387 | 2.6 | about 2 min |
| Next case | 53 | 0.4 | 20 to 30 s |
| **Total** | **2,582** | **17.2 min** | 2,700 to 3,600 words; 18 to 25 min |

The Writer's footer count (2,583) is within one word. With W1 to W3 at the 40-word cap (up to 120 words) the total is at most about 2,702 words, about 18.0 min, plus title card and holds. The script sits at the floor of the target range (D13).

## Hook check (first 40 words)

| Element | Words | Approx. time at 150 wpm | Result |
|---|---|---|---|
| Crime ("Twenty-two men walked into a stranger's house. Every one of them came out on four legs.") | words 1 to 16 | about 6 s | Pass. Count correct (22 enter; Eurylochus stays outside, X ~208 to 232) |
| Question ("Was it a crime? Or was a goddess defending her island from a crew with a reputation?") | words 17 to 33 | ends about 13 s | Pass on timing. Note: the premise "a crew with a reputation" is never shown to be something Circe knew (see D1) |

**Result: PASS.** Advisory for G5: keep any pre-roll under the voice or under about 1 s.

## Circe bed-scene check (style bible Section 9; script content note line 5)

| Line | Text | Judgment |
|---|---|---|
| 135 | Hermes predicts "she will invite him to her bed. He should not refuse, because he needs her help to free his men." | Factual summary of Hermes' instructions (X ~296 to 299). Plain, no description. |
| 137 | "The sword, the fear, the invitation and the oath are all part of the plan." | Reference only. |
| 151 | "She asks him to put the sword away and come to her bed, so that they can trust each other." | Factual (X ~333 to 335). Plain. |
| 153 | "Only then, Odysseus says, does he go to her bed." | **The act itself: one plain, attributed, factual sentence.** (X ~347) |
| 277 | "he sat on the bed and wept" | A different moment (X ~496 to 499), not sexual. |

**Result: PASS.** The act is narrated in exactly one plain sentence (153). The two invitation lines are factual plot setup with no description, and they are needed for the "god scripted it" argument (Exhibit three, Suspect four). Hermes' warning that she could "unman" him when stripped (X ~301) is omitted, which is a reasonable taste choice and not a fidelity defect (judgment). No V note depicts the scene: the nearest notes are a blade and a still loom (145), a text card (155) and a sty door at dawn (163). Visual conditions for the storyboard are in `compliance.md` (Condition 3). Optional polish (not logged as a defect): merge 137's "the invitation" into "the bargain" to keep bed references to three.

## G1 score (20)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | Crime by word 16, question by word 33, correct count. |
| Fidelity | 2 / 4 | The Book X sequence is accurate and in order (see table). But Suspect one's defense invents facts that contradict Case 02 (D1, S2), and the Twist misstates the Case 01 verdict and presents Eurylochus's accusation as established truth (D2, S2). Smaller errors: day count (D3), Antiphus and Polites (D4), the prophecy's content (D5), "the poem does not say" when it hints (D6), the sword "drawn" on Eurylochus (D7). Beat-map line ranges counted as pending research. |
| Style | 3 / 4 | Persona, plural POV, two honesty cards, labeled verdict with real counter-evidence (259), bed scene handled per Section 9, one Greek-derived term (moly) explained. Lost a point for structure (Evidence 5.8 min and no on-screen quotation in it, D12), unlabeled interpretation outside the verdict (D2, D8), and Suspect four without a defense (D9). |
| Originality | 4 / 4 | Judgment: all narration original. Shared renderings ("fawn on them the way dogs fawn on a master", "younger than before, taller", "dearest and most trusted", "a kinsman by marriage") are literal translations of the Greek. Assumes W1 to W3 are filled verbatim per compliance Condition 1. |
| Length and flow | 3 / 4 | Clear act turns, labeled verdict, good next-case hook (about 21 s). But 2,582 words / 17.2 min is under the floor before quotations (D13). |
| **Total** | **16 / 20** | |

## Defects

Format: ID, severity, script line(s), quote, finding, fix request.

### S2 (block publish)

- **D1 (S2), line 189 (also cold open 15).** Quote: "Defense: she lives alone on an island, and this crew's last two landings ended with a blinded host and a burned harbor's worth of enemies. Or perhaps she does this to everyone."
  **Finding:** three errors presented as fact. (a) Nothing burned at Telepylos and the crew killed no one there; they were the victims (Case 02, and X ~118 to 132). (b) The "last two landings" before Aiaia were Aeolia (second visit) and Telepylos, not the Cyclops. (c) Circe does not live alone: four nymphs serve as her handmaids (X ~348 to 351). Underneath all three: nothing in the poem says Circe knew anything about this crew; the only thing she knew was a prophecy about Odysseus himself (X ~330 to 332). The cold-open question ("defending her island from a crew with a reputation") rests on the same unsupported premise, and the episode never returns to it with evidence. Judgment: S2 because it contradicts the episode a returning viewer watched a week earlier, and it is the main defense of the main suspect.
  **Fix:** "Defense (our speculation; the poem offers none): she is a goddess on a remote island, and strangers who land there may be a threat. The poem never says she knew who these men were." Cold open, optional: "Or was a goddess defending her island from armed strangers?" so the question does not assume knowledge the text never gives her.

- **D2 (S2), lines 233, 243, 255, 259.** Quotes: "The verdict we reached in Case 01, that the captain's choices cost his men their lives, is spoken aloud, inside the poem" (233); "for saying out loud what the evidence shows" (243); "He was right about the house, and right about the Cyclops." (255); "nearly killed his own kinsman for speaking the truth" (259).
  **Finding:** (a) This misstates Case 01. The pilot's v0.2 verdict found Polyphemus guilty of murdering the six men, the guests technically first to breach guest-friendship, and Odysseus guilty of **reckless endangerment for the taunts on the water**, with an explicit "the text never says the taunts caused the later deaths" card (S01E01 script lines 308 to 324). Eurylochus's charge is different: that Odysseus's recklessness in going into the cave got the men killed (X ~435 to 437). (b) Lines 243 and 259 then treat that charge as established fact ("what the evidence shows", "the truth"); 243 sits in The Twist, outside the labeled verdict. Style bible 13: interpretation presented as fact is S2. (c) "Right about the house" (255): at the time of this speech Circe has sworn the oath and freed the men; his prediction that she will turn them all into pigs, wolves or lions (X ~431 to 434) is wrong, and the poem shows it wrong when the crew is feasted for a year.
  **Fix:** 233: "Listen to that. The charge we weighed in Case 01, Odysseus's recklessness, is spoken aloud inside the poem by one of the survivors. And he makes it about the cave, not the taunts." 243: "...is the one Odysseus thinks of killing, for saying out loud what he believes." 255: "Eurylochus: not guilty. He was right about the house the first time. Whether he is right about the Cyclops is the question Case 01 left open." 259: "the same man thought of killing his own kinsman for saying it." Optional and strong (Evidence or Twist): the Greek word Eurylochus uses for Odysseus's recklessness is the same word the poem's first lines use for the crew's recklessness (I ~7; X ~437). That is a genuine "detail most retellings miss" for the twist, and it counts as the episode's second Greek term.

### S3 (log; fix before lock where cheap)

- **D3 (S3), lines 47, 53, 55 and V note 103.** Quotes: "Then he tells them about the smoke." "Day three. Odysseus divides the crew into two companies." V note "Timeline: same day, afternoon." **Finding:** the stag, the meal and the feasting run until sunset on day three (X ~144 to 186). He tells the men about the smoke at the next dawn (X ~187 to 197), and the lots are cast then: day four. "Afternoon" is not in the text. **Fix:** "They feast until sunset. At dawn, he tells them about the smoke." and "**Day four.**" V note 103: "Timeline: same day."
- **D4 (S3), line 79 (and V note 29).** Quotes: "In three cases, this is almost the first time the poem has named one of the ordinary crew. Seventy-eight dead at Ismarus and in the cave ... and not one of them named." **Finding:** (a) One of the cave dead is named elsewhere in the poem: Antiphus, son of Aegyptius, the Cyclops's last meal (II ~17 to 20). This error is series-wide (S01E01 ledger "The poem names none of them"; S01E02 ledger "78 unnamed"). (b) Polites is not ordinary crew: the poem calls him a "leader of men" (X ~224). **Fix:** "In three cases, the poem has named almost none of the crew. Of the seventy-eight dead at Ismarus and in the cave, only one is ever named, and not here, but in another book. Polites, a leader of men and Odysseus's dearest companion, gets a name, ..." Ledger V note 29: "78 (77 unnamed)".
- **D5 (S3), line 147.** Quote: "Hermes had told her, long ago, that a man named Odysseus would come one day on his way home from Troy, and that her drugs would not work on him." **Finding:** in her speech the prophecy is only that Odysseus would come on his way home from Troy (X ~330 to 332). She infers who he is from the fact that no other man has resisted her drugs (X ~326 to 329). **Fix:** "...would come one day on his way home from Troy. No man has ever resisted her drugs before, she says, so this must be him."
- **D6 (S3), line 189 and line 73.** Quote: "Or perhaps she does this to everyone. The poem does not say." **Finding:** the poem hints. Circe says no other man who drank her drugs has withstood them (X ~327 to 329), which implies others have drunk them; the beasts at her door are bewitched (X ~212 to 213); and Eurylochus says she will make them "pigs or wolves or lions" (X ~432 to 433), which is the poem's only hint that the beasts were once men. Line 73 ("The poem, in our reading, leaves it open") is fair, but the script never connects it to Eurylochus's line at 223. **Fix:** 189: "Or perhaps she does this to everyone. The poem hints at it: she says no man has ever resisted her drugs." At 223, add: "Pigs, wolves or lions. It is the closest the poem comes to saying what those animals at her door once were."
- **D7 (S3), lines 243 and 259, V note 239.** Quotes: "the one who gets a sword drawn on him"; "nearly killed his own kinsman"; V note "A sword half-drawn and then lowered ... Hands on a shoulder." **Finding:** line 235 is correct: he only thought of drawing his sword (X ~438 to 442). His comrades checked him "with soothing words" (X ~442 to 445), not with hands. Same error the pilot corrected in its D5. **Fix:** see D2 wording; V note: "A hand resting on a sword hilt, not drawn. Firelight. Men speaking around it."
- **D8 (S3), lines 121, 174 to 176, 273.** Quotes: "Which means Circe's crime has the same shape as the Cyclops's." (121); "In this poem, the most dangerous place to be is someone else's home." (176); "once again the crew has to remind him where home is." (273). **Finding:** interpretation stated as fact. Line 176 is also contradicted by the poem itself: Nestor (III), Menelaus (IV), the Phaeacians (VI to VIII, XIII), Eumaeus (XIV) and Aeolus's first welcome are all good hosts. Line 273 omits that he agrees at once (X ~475), and in Case 02 he steered nine days without rest to get home sooner (X ~31 to 33). **Fix:** 121: "In our reading, Circe's crime has the same shape..."; 176: "So far on this voyage, in our reading, the most dangerous place to be is someone else's home."; 273: "...once again it is the crew who say it first. He agrees at once. [X]"
- **D9 (S3), lines 208 to 213.** Suspect four (the gods) has no Defense line; suspects one to three here, and all four in Case 02, have one. **Fix:** add e.g. "Defense: Hermes saved the men; no one died; and the poem never puts a god on trial."
- **D10 (S3), line 285.** Quote: "Nobody notices he is missing." **Finding:** not stated. The poem says he fell in the bustle of departure (X ~552 to 560) and that they left his body "unwept and unburied" because another task pressed them (XI ~51 to 54). Whether anyone noticed is a question for Case 04, not a fact for its teaser. **Fix:** "In the rush to leave, he is left behind, unburied. Until they meet him again, ..."
- **D11 (S3), line 149.** Quote: "That is the second prophecy in two islands that names Odysseus in advance." **Finding:** wording. The Cyclopes' land is not called an island (the goat island lies off it, IX ~116 to 118). **Fix:** "That is the second prophecy so far that names Odysseus in advance."
- **D12 (S3), structure.** Section balance drifts from style bible 4.1: Scene 1.5 min (about 3), Evidence 5.8 (about 4), Suspects 2.4 (about 4). Exhibits three to five (Hermes, confrontation, release) continue the timeline rather than close-reading evidence; W1 and W2 sit in the Timeline and W3 in the Twist, so The Evidence has **no** on-screen quotation (4.1 asks for 2 to 4). Same pattern as pilot D16. **Fix:** move Hermes, the confrontation and the release into The Timeline; keep The Evidence for close reading (the menu, minds intact, "no man has resisted", the oath) and re-show W2 there; grow The Scene with the despairing assembly speech (X ~189 to 197) and the men's fear of the beasts (X ~219); grow The Suspects with the D1 and D6 material.
- **D13 (S3), whole script.** Runtime at the floor: 2,582 narration words (17.2 min) before quotations; at most about 2,702 (18.0 min) with cards. **Fix:** D2, D6 and D12 additions should reach 2,750 to 2,900 words.
- **D14 (S3, pending research), beat-map.md.** No line ranges. Script claims missing as beats: the assembly speech and the men weeping (X ~187 to 202), the bath and handmaids (X ~348 to 372), "no other man has withstood these drugs" and the prophecy (X ~325 to 335), Eurylochus's "pigs or wolves or lions" (X ~431 to 434), the crew reminding him and his consent (X ~471 to 475), Circe sending him to the dead and his weeping on the bed (X ~487 to 499), cross-references (Antiphus II ~17 to 20; Elpenor X ~552 to 560 and XI ~51 to 54; Eurylochus on Thrinacia XII ~339 to 365). Answers to the beat map's open "Verify" items, from memory: beat 2, daughter of Helios and Perse, sister of Aeetes (X ~135 to 139); beat 3, two days and two nights (X ~142 to 143); beat 6, **22 comrades went with Eurylochus**, so 23 in his party and 22 enter (X ~208 to 209); beat 7, the poem says she bewitched them with drugs and does not say they were men (X ~212 to 213); Virgil's *Aeneid* VII is the later tradition that does; beat 11, cheese, barley meal, yellow honey, Pramnian wine (X ~234 to 235); beat 12, minds unchanged (X ~240); beat 16, black root, milk-white flower (X ~304 to 306); beat 17, oath (X ~299 to 301, ~343 to 347); beat 23, kinsman by marriage (X ~441); beat 24, a full year (X ~467 to 470). **Fix:** Researcher fills ranges from Murray 1919 and adds the beats.
- **D15 (S3, pending research), W1 to W3.** Placeholders clearly marked. Butler uses "Ulysses" and "Mercury"; W3 (Eurylochus's accusation) will almost certainly contain "Ulysses" and needs the bracketed gloss. Butler's prose uses dashes (house no-em-dash rule; see compliance Condition 1). **Fix:** Researcher fills verbatim, cited "Butler (1900), Book X", 40 words max, gloss Latin names in brackets outside the quoted words.

## Fidelity check: every plot claim (reviewer's knowledge)

| Claim (script line) | Verdict | Approx. Greek lines |
|---|---|---|
| Cold open: 22 men go in; all come out as animals (13) | Correct (driven into sties as pigs) | X ~208 to 243 |
| One ship left of twelve; eleven crews died in a trap-shaped harbor (33) | Correct | X ~87 to 132 |
| Aiaia, home of Circe, a goddess, daughter of the Sun (37) | Correct | X ~135 to 139 |
| Two days and two nights on the shore, exhausted and grieving (39) | Correct | X ~142 to 143 |
| Third day: spear and sword, lookout, smoke from a house in the woods (41) | Correct | X ~144 to 152 |
| Decides to feed the men first; kills a huge stag; the men eat and recover (45) | Correct | X ~153 to 186 |
| Tells them about the smoke; hearts broken; they remember the Cyclops and the Laestrygonians; they weep (47) | Correct in content; **timing off** (next dawn) (D3) | X ~187 to 202 |
| Two companies; Eurylochus a kinsman by marriage; lots in a helmet; his comes out (55, 57) | Correct (bronze helmet; kinship stated at X ~441); **day off** (D3) | X ~203 to 207 |
| Sets off with 22 men (61) | Correct | X ~208 to 209 |
| House of polished stone in a clearing; wolves and lions fawn like dogs on a master back from a feast (63) | Correct (the men were frightened, omitted) | X ~210 to 219 |
| Beasts bewitched by her drugs (69) | Correct | X ~212 to 213 |
| Card: the text does not clearly say they were once men; later retellings do (71, 73) | Correct (Virgil, *Aeneid* VII); see D6 for the in-text hint | X ~432 to 433 |
| Circe singing at her loom, weaving a goddess's fine shining web (75) | Correct | X ~220 to 223 |
| Polites, dearest and most trusted, says call out (77) | Correct ("leader of men", D4) | X ~224 to 228 |
| Not one of the earlier dead named (79) | **Inaccurate** (Antiphus, D4) | II ~17 to 20 |
| She opens shining doors, invites them; all go in but Eurylochus, who suspects a trap (81, 83) | Correct | X ~229 to 232 |
| Chairs and couches; cheese, barley, yellow honey and wine, with drugs to make them forget home (87) | Correct (Pramnian wine) | X ~233 to 236 |
| They drink; she strikes them with her wand (89) | Correct | X ~237 to 238 |
| Heads, voices, bristles and bodies of pigs; minds unchanged (95) | Correct | X ~239 to 240 |
| Penned in sties; acorns and berries; they weep (99) | Correct (mast, acorns, cornel fruit) | X ~241 to 243 |
| Eurylochus waits long; returns, unable to speak, in tears; reports only that they vanished (101, 105) | Correct | X ~244 to 260 |
| Odysseus takes sword and bow; asks to be led back (111) | Correct | X ~261 to 263 |
| Eurylochus clasps his knees; leave me; you won't bring anyone back; let's flee (113) | Correct | X ~264 to 269 |
| Stay by the ship eating and drinking; he will go; no choice (115) | Correct ("strong necessity") | X ~271 to 273 |
| Case 01 comparison: men begged him to leave, he stayed, they died (117) | Correct in substance (six of the twelve died) | IX ~224 to 230, ~287 to 344 |
| Menu is ordinary hospitality food; crew ate a host's cheese in Case 01 (119) | Correct (the same mixture is served as a restorative in *Iliad* XI); cheese, IX ~231 to 232 | X ~234 to 235 |
| Hermes as a young man with first beard (125) | Correct (golden wand) | X ~277 to 279 |
| He will end up like his men; gives him a plant (129) | Correct | X ~281 to 287 |
| Moly: black root, white flower, hard for mortals to dig; for gods nothing is hard (131) | Correct | X ~302 to 306 |
| Hermes' plan: drug fails; sword at the wand; she invites him to bed; do not refuse, to free the men; first the great oath (135) | Correct (the "unmanned" reason omitted, acceptable) | X ~287 to 301 |
| Silver-studded chair; golden cup; he drinks; nothing happens (139) | Correct | X ~314 to 318 |
| Wand; "go to the sty" (141) | Correct | X ~319 to 320 |
| Draws sword; she cries out, runs under the blade, clasps his knees (143, 147) | Correct | X ~321 to 324 |
| Recognizes him from Hermes' prophecy; "drugs would not work on him" (147) | Partly inferred (D5) | X ~325 to 332 |
| Second prophecy naming Odysseus; the Cyclops had one (149) | Correct (Telemus); wording (D11) | IX ~507 to 512 |
| Put the sword away, come to bed, to trust each other (151) | Correct | X ~333 to 335 |
| He refuses until she swears; she swears; then he goes to her bed (153) | Correct | X ~336 to 347 |
| Card: the poem gives no motive for what she did (155) | Correct | n/a |
| Bath and feast; he will not eat; Circe asks why (157) | Correct (four handmaid nymphs) | X ~348 to 381 |
| No decent man could eat while his companions are penned (159) | Correct | X ~383 to 387 |
| She drives the pigs out, anoints each with another drug; bristles fall; younger, taller, better looking (161) | Correct ("like nine-year-old swine") | X ~388 to 396 |
| They recognize him, cling to his hands, weep; house echoes; goddess moved (165) | Correct | X ~397 to 399 |
| Scorecard of four hosts (171 to 174) | Correct as a summary of Cases 01 to 03; line 176 overgeneralizes (D8) | n/a |
| Suspect one defense: lives alone; blinded host; burned harbor of enemies (189) | **Inaccurate** (D1) | X ~348 to 351; Case 02 |
| "The poem does not say" whether she does this to everyone (189) | Understated (D6) | X ~327 to 329 |
| Eurylochus and Case 06 cattle (206) | Correct | XII ~339 to 365 |
| Circe was told Odysseus would come; Hermes told Odysseus how to beat her (211, 213) | Correct | X ~330 to 332, ~287 to 301 |
| Back at the ship; crew overjoyed; most come at once (219) | Correct (they also haul the ship ashore) | X ~406 to 428 |
| Eurylochus: she will make them pigs or wolves or lions to guard her house (223) | Correct | X ~431 to 434 |
| Cyclops: Odysseus's recklessness got the companions killed (229) | Correct (his words) | X ~435 to 437 |
| Case 01 verdict was that "the captain's choices cost his men their lives" (233) | **Misstates the series' own verdict** (D2) | S01E01 v0.2 |
| Thought of cutting off Eurylochus's head, kinsman or not (235) | Correct | X ~438 to 442 |
| Men hold him back: leave him to guard the ship, take us to the goddess (237) | Correct (with soothing words, D7) | X ~442 to 445 |
| Eurylochus follows, fearing Odysseus's rebuke (241) | Correct | X ~446 to 448 |
| "Gets a sword drawn on him" (243) | Inaccurate (D7) | X ~438 to 442 |
| Released men are better than before (251) | Correct | X ~395 to 396 |
| They stay a full year feasting on meat and sweet wine (267) | Correct | X ~467 to 470 |
| The crew, not the captain, raise going home; ask if he has forgotten Ithaca (271) | Correct (he consents at once, D8) | X ~471 to 475 |
| That night he kneels to Circe, asks her to keep her promise; she agrees; first the house of the dead and a prophet (275) | Correct (Teiresias; the script omits that he goes to her bed to ask, which is fine) | X ~480 to 495 |
| Heart broke; sat on the bed and wept; did not want to live or see the sun (277) | Correct | X ~496 to 499 |
| Ledger: no new deaths on Aiaia, "Yet." (265) | Correct within the episode's scope (Elpenor's fall, X ~552 to 560, comes after the events covered) | n/a |
| Teaser: youngest man, roof, wine; hurried departure; met again among the dead (283 to 285) | Correct, except "Nobody notices" (D10) | X ~552 to 560; XI ~51 to 58 |

No error changes a character, a count or a book in the main narrative. The two S2s are argument-level: invented support for a defense, and a misremembered prior verdict presented as truth.

## Interpretation presented as fact (requested focus)

| Line | Statement | Labeled? | Logged |
|---|---|---|---|
| 15 | "a crew with a reputation" (premise of the question) | Question form | D1 |
| 121 | "Which means Circe's crime has the same shape as the Cyclops's." | No | D8 |
| 123 | "it is not a merciful spell" | No, but a fair reading of "minds unchanged" (judgment: acceptable) | n/a |
| 176 | "In this poem, the most dangerous place to be is someone else's home." | No, and contradicted by the poem | D8 |
| 189 | Circe's defense facts | Stated as fact; partly false | D1 |
| 233, 243 | Eurylochus speaks "the verdict we reached", "what the evidence shows" | No (Twist) | D2 |
| 255, 259 | "right about the Cyclops", "speaking the truth" | Inside the labeled verdict, but conflicts with Case 01 | D2 |
| 273 | "once again the crew has to remind him" | No | D8 |
| 285 | "Nobody notices he is missing." | No | D10 |
| 248 to 263 | Verdict | **Yes**: "What follows is our reading", both cards (INTERPRETATION), counter-evidence paragraph (259) | Pass |

## Style bible Section 13 checks

| Check | Result |
|---|---|
| Hook: crime and question within 15 s | **Pass.** Crime by word 16 (about 6 s); question by word 33 (about 13 s) |
| At least one "What the text says / What it doesn't" card | **Pass.** Two (lines 71, 155) |
| On-screen quotations verbatim Butler or Murray, cited | **Pending.** W1 to W3 unfilled; every card note carries "Butler (1900), Book X"; beat map requires glosses for Ulysses and Mercury (D15) |
| No face close-ups requiring lip-sync | **Pass at script level.** V notes use hands, backs, silhouettes, "No transformation shown". Re-check at G3, especially for Circe and Hermes |
| Verdict labeled as interpretation | **Pass for the verdict section; fail in the Twist** (243 presents a judgment as "what the evidence shows"; D2, S2) |

Other style checks: no em dashes or en dashes in script or beat map (pass); Greek terms: moly only, explained (pass; D2 offers a second); no modern slang (pass); persona and "we" POV (pass); violence and sexual content told, not shown (pass; see bed-scene check); suspect cards complete except Suspect four's defense (D9); ledger present (D4 carry-over).

## G3 to G6

Not applicable at script stage (no media, prompts, mix, render or packaging exist).

## Fix requests for Writer (v0.2), in priority order

1. D1: rewrite Circe's defense as labeled speculation; remove the invented "burned harbor" and "alone"; optionally reword the cold-open premise.
2. D2 and D7: restate the Case 01 verdict correctly, stop presenting Eurylochus's charge as truth, fix "right about the house", and fix the sword (thought, not drawn). Consider the shared Greek word for recklessness as the twist.
3. D3 to D6, D8 to D11: day four; Antiphus and Polites; the prophecy's content; the in-text hint about the beasts; label the remaining interpretations; Suspect four's defense; the teaser; "two islands".
4. D12, D13: move the Hermes, confrontation and release material into the Timeline, put quotations back in The Evidence, and grow to 2,750 to 2,900 words.
5. Researcher: D4 ledger fix series-wide (S01E01 and S01E02 too), D14 line ranges and beats, D15 W1 to W3 verbatim with glosses.

Re-submit for G1 re-score and G2 re-check after v0.2.

---

## Re-score of v0.2 (2026-12-09)

**Item reviewed:** `episodes/s01e03/script.md` v0.2 (Writer agent, 2026-12-09) and the v0.2 update of `beat-map.md`.
**Reviewer:** QC Inspector (independent instance; did not write v0.1, v0.2, the beat map, or the v0.1 review above). Date: 2026-12-09.
**References:** as for v0.1 (Governance Sections 7 to 9; `sops/QC-RUBRIC.md`; `sops/BANNED-NAMES.md`; style bible), plus `episodes/s01e01/script.md` and `episodes/s01e02/script.md` (current versions) for cross-episode consistency only.
**Fidelity basis:** the reviewer's own knowledge of *Odyssey* Books I, II, IX, X, XI and XII. Line numbers are approximate Greek line numbers **from memory**, to verify against Murray 1919. Greek wording quoted below is also from memory and has not been checked against a text in this session. Script line numbers below refer to v0.2.

### Summary

| Gate | Status | Score |
|---|---|---|
| G1 Script | **PASS** (0 open S1/S2) | **19 / 20** (v0.1: 16 / 20) |
| G2 Compliance | See `compliance.md`, "Re-check of v0.2": PASS WITH CONDITIONS | pass/fail |
| G3 to G6 | Not applicable (no media yet) | n/a |

Defects: **S1: 0. S2: 0 open** (D1 and D2 fixed). **S3 open: 6** (D14 and D15 pending research; D16 to D19 new, all one-line writer fixes). D3 to D13 fixed.
Missed defects (Owner-found S1/S2 that QC missed): none recorded. For the record, not counted as "missed defects" under the rubric (none is Owner-found or S1/S2): D17 and part of D19 come from wording the v0.1 review itself suggested as fixes, and both D18 items were already in v0.1 and the v0.1 review missed them.
Projection: with 19/20 here, G3 to G6 need 61/80 (about 76%) to reach 80/100.
**Not yet lockable:** D14 (line ranges, including verification of the atasthalia claim below) and D15 (W1 to W3) are pending research, and compliance Condition 1 is open.

### Word count and runtime

Method unchanged from the v0.1 review (narration from COLD OPEN to the end of NEXT CASE; `[V: ...]` notes including nested brackets, `[X]`-style citations, `[E...]` notes, headings, `---`, header, footer and `{{W1}}` to `{{W3}}` excluded; spoken bold labels counted). The same counter reproduces the v0.1 figure of 2,582 exactly. Whitespace split and word regex agree on v0.2. The Writer's footer (2,895) is confirmed.

| Section | v0.1 words | v0.2 words | v0.2 minutes at 150 wpm | Style bible target |
|---|---|---|---|---|
| Cold open | 43 | 42 | 0.3 | 0:45 |
| 1. The Scene | 228 | 340 | 2.3 | about 3 min |
| 2. The Timeline | 402 | 728 | 4.9 | about 4 min |
| 3. The Evidence | 865 | 409 | 2.7 | about 4 min |
| 4. The Suspects | 362 | 567 | 3.8 | about 4 min |
| 5. The Twist | 242 | 362 | 2.4 | about 2 min |
| 6. The Verdict | 387 | 391 | 2.6 | about 2 min |
| Next case | 53 | 56 | 0.4 (about 22 s) | 20 to 30 s |
| **Total** | **2,582** | **2,895** | **19.3 min** | 2,700 to 3,600 words; 18 to 25 min |

With W1 to W3 at the 40-word cap the total is at most about 3,015 words (20.1 min); if the narrator re-reads W1 and W2 in The Evidence, at most about 3,095 (20.6 min), plus title card and holds. Within target.
Balance (advisory, not a defect): the drift has moved rather than vanished. The Evidence is now short (2.7 min, about 3.2 with re-read cards) and the Timeline long (4.9). Each section is within about 1.3 min of target; acceptable for this case. The Verdict section includes a 138-word coda (lines 286 to 298: the year, the request to leave, the despair) that bridges to Case 04; it does not dilute the verdict, which is complete and labeled before it.

**Hook check:** crime by word 16 (about 6 s), question ends at word 32 (about 13 s). **PASS.** The question no longer assumes Circe knew anything about the crew (D1).

### Verification of the new twist: atasthalia (lines 246 to 252; V note 248)

| Claim in script | Reviewer finding (from memory) | Confidence |
|---|---|---|
| Eurylochus's word for Odysseus's recklessness is atasthalia (X ~437) | X ~437 reads, from memory, τούτου γὰρ καὶ κεῖνοι ἀτασθαλίῃσιν ὄλοντο ("for through this man's recklessness they too perished"). In the line before (X ~436) he also calls Odysseus "rash" (θρασύς). Correct. | High |
| The proem uses the same word for the crew (I ~7) | I ~7 reads, from memory, αὐτῶν γὰρ σφετέρῃσιν ἀτασθαλίῃσιν ὄλοντο ("for they perished through their own recklessness"), and I ~8 to 9 give the reason: they ate the cattle of Helios. Correct. | High (the line number I ~7 is the one I am most sure of) |
| "In the Greek, the two lines even close the same way: through recklessness, they perished." | To my knowledge both lines end with the same two words, ἀτασθαλίῃσιν ὄλοντο (the dative plural of atasthalia, then the verb "perished"). Correct. | High, but **not verified against a text**. Murray 1919 prints the Greek facing the English, so the Researcher can confirm it in minutes |
| "We cited that line in Case 01." | Correct: S01E01 Verdict (line 318) cites the proem's "died through their own recklessness, because they ate the cattle of the Sun. [I]" | Checked in file |
| "It means reckless folly, the kind of wrong a man brings down on himself." | A fair gloss. Zeus uses the same word near the start of Book I (I ~32 to 34) for mortals who suffer beyond their share through their own acts, which supports "brings down on himself". | High for the gloss; line numbers from memory |
| "And the poem has used that word before." / "Same word, two accusations." | Accurate as written. Note: the word is **not** unique to these two lines. Zeus uses it in Book I (above), and the poem uses it repeatedly for the suitors in the last books (exact lines not given here). The script does not claim uniqueness, so no defect. Do not add "only" or "twice" in later edits or Shorts. | High that it recurs; exact lines not stated |

Grading: correct to the best of the reviewer's knowledge, so **not logged as a defect**. Because it is an on-screen claim that is not yet verified, it is a **lock condition under D14**: the Researcher confirms both line numbers and both line-endings against Murray 1919 before lock. If either line-ending does not match, cut the sentence "In the Greek, the two lines even close the same way..." (left in, it would be an S2 factual error). The on-screen "Line numbers approx. (I ~7; X ~437)" must be replaced with verified numbers; "approx." must not ship. Greek-term count is now moly plus atasthalia: 2, the style bible Section 8 cap. No further Greek term may be added.

### Fidelity of new or changed lines

| Line(s) | Claim | Verdict | Approx. Greek lines (from memory) |
|---|---|---|---|
| 15 | Goddess defending her island "from strangers at her door" | Correct framing; assumes nothing the text does not give | n/a |
| 37 | A goddess the poem calls dread, who speaks with a human voice; daughter of the Sun | Correct | X ~135 to 139 |
| 45 | Some god took pity on him and sent a huge stag across his path; he kills it and carries it to the ship | Correct (he was alone; he ties its legs and carries it on his neck) | X ~156 to 172 |
| 49 | Eat while there is food; not down to the land of the dead before their time; feast until sunset; sleep on the shore | Correct | X ~173 to 186 |
| 51 to 53 | At dawn, an assembly; we cannot tell where the sun rises or sets; is any plan left; he thinks not | Correct in content. In the Greek the "no east or west" and "no plan" lines come before the smoke report; line 51 summarizes first. Acceptable | X ~187 to 197 |
| 55 | Hearts broke; they remember the Cyclops and Antiphates; they weep; it does no good | Correct (the Greek names Antiphates first; order immaterial) | X ~198 to 202 |
| 59 | "they walk toward that smoke afraid" | Fair inference (they weep as they go, X ~209); rhetorical, acceptable | n/a |
| 63 to 65 | **Day four**; two companies; lots in a bronze helmet | Correct (D3) | X ~203 to 207 |
| 69 | Twenty-two men; they weep, and those left behind weep | Correct | X ~208 to 209 |
| 71 | Beasts do not attack; fawn like dogs; the men are terrified | Correct | X ~212 to 219 |
| 85 to 87 | Polites a leader of men; of the 78 dead only one is ever named, in another book | Correct (Antiphus) | X ~224 to 225; II ~17 to 20 |
| 93 | Familiar mixture in Pramnian wine; drugs to make them forget home entirely | Correct | X ~233 to 236 |
| 105 | Eurylochus waits a long time; too shaken at first to speak; reports they never came out | Correct (the long wait is in his own report) | X ~244 to 260 |
| 113 to 117 | Hermes as a young man with first beard (gold staff in V note); warning; moly hard for mortals to dig | Correct (golden wand) | X ~277 to 287, ~302 to 306 |
| 121 to 127 | Chair, cup, no effect; wand and "go to the sty"; sword; she clasps his knees; Hermes always said Odysseus would come from Troy; no man has resisted, so this must be him | Correct (D5 fixed) | X ~314 to 332 |
| 129 | "the second prophecy so far to name Odysseus in advance" | Correct for the voyage; see D19 (Halitherses, Book II) | IX ~507 to 512; II ~171 to 176 |
| 131 | Invitation; refusal until the great oath; oath; then the bed | Correct | X ~333 to 347 |
| 135 to 139 | Four handmaids, nymphs of springs and groves; bath and meal; he will not eat; free them first | Correct (the Greek adds rivers) | X ~348 to 387 |
| 141 | "rubs each one with a different drug" | Ambiguous (D18a) | X ~388 to 396 |
| 151 to 153 | Menu; "The Cyclops did it with a promised gift" (labeled) | Correct and labeled; consistent with Case 01 Exhibit three | IX ~369 to 370 |
| 159 | Minds intact; "not a merciful spell" (labeled) | Correct. "Eating acorns from the mud" is color (the Greek says food that ground-wallowing swine eat, X ~243); acceptable | X ~239 to 243 |
| 165 | "no man who has drunk it has ever withstood it. So other men have drunk it." | Fair inference from her words; the leap to "once men" is flagged ("The text never says") | X ~326 to 329 |
| 167 to 171 | Hermes' instructions in order; "she will be afraid"; oath as hinge (labeled) | Correct | X ~287 to 301 |
| 179 to 186 | Season scorecard of four hosts | Correct for the four named; incomplete for "so far on this voyage" (D16) | IX ~82 to 104; X ~1 to 132 |
| 197 to 198 | Circe's defense as labeled speculation; Odysseus not in the first party; "no man has ever resisted her drugs"; nothing says the men threatened her | Correct (D1, D6 fixed) | X ~229 to 232, ~326 to 332 |
| 206 | Case 01: men begged him to leave and he stayed; here he goes in alone | Correct | IX ~224 to 230; X ~271 to 273 |
| 219 | "a plant no mortal can dig" | Overstates; contradicts line 117 (D18b) | X ~305 to 306 |
| 221 | Gods' defense: Hermes saved the men; no one died | Correct | n/a |
| 228 | Back at the ship; overjoyed; most come at once | Correct | X ~406 to 428 |
| 230 to 232 | Pigs, wolves or lions to guard her house; the poem's closest hint | Correct (D6 fixed) | X ~431 to 434 |
| 240 to 244 | Cyclops charge; "the charge we weighed in Case 01"; cave, not the taunts | Correct; consistent with S01E01 Suspect two (lines 237 to 242) and Verdict (line 314) | X ~435 to 437 |
| 246 to 252 | Atasthalia | See verification above | I ~7; X ~437 |
| 254 to 260 | Thought of drawing; does not draw; companions talk him down gently; Eurylochus follows in fear of rebuke | Correct (D7 fixed) | X ~438 to 448 |
| 262 | Twist summary | Fair; "made the rescue possible" repeats the Suspect three assessment; acceptable | n/a |
| 270 to 280 | Verdict (labeled) | Labeled; counter-evidence present; line 274 see D17 | n/a |
| 286 | A full year; endless meat and sweet wine | Correct | X ~467 to 468 |
| 290 | Crew first say go home; "have you forgotten Ithaca" in effect; he agrees at once | Correct (D8 fixed); "Once again" see D19 | X ~471 to 475 |
| 292 to 294 | Clasps her knees; promise; house of the dead and a prophet; callback to the stag speech | Correct (Teiresias; he asks at her bed, omitted, fine). Sending them "alive" is made explicit by Circe at XII ~21 to 22 | X ~480 to 495 |
| 298 | Heart broke; sat and wept; did not want to live or see the sun | Correct | X ~496 to 499 |
| 304 to 306 | Youngest man; roof; wine; hurried leaving; left behind, unburied; met among the dead | Correct (D10 fixed) | X ~552 to 560; XI ~51 to 54 |
| V 29, 284 | Ledger: 78 (77 unnamed), one scout, eleven crews (number not given) | Correct; consistent with S01E01 and S01E02 ledgers. Advisory: S01E02 adds "our estimate about 500 [E]"; carry the same wording or deliberately drop it series-wide | n/a |

Beat map v0.2: the new beats (7, 22, 24, 28, 32, 34) and cross-references are accurate to the reviewer's knowledge; all ranges are correctly labeled as unverified. No em or en dashes in script or beat map. Beat 6 puts a working paraphrase in quotation marks (see compliance C17).

### G1 score (20)

| Criterion | Points | Reason |
|---|---|---|
| Hook | 4 / 4 | Crime by word 16, question by word 32; premise no longer assumes Circe's knowledge. |
| Fidelity | 3 / 4 | Both S2s and all v0.1 S3 fidelity errors fixed (D1 to D11). The atasthalia twist is correct to the reviewer's knowledge. Lost a point for: the Verdict's description of Case 01 as having left the cave question open (D17, cross-episode); the scorecard leaving out the lotus-eaters under "so far on this voyage" (D16); two carried-over wording errors (D18); two scope words (D19); and line ranges still unverified (D14). |
| Style | 4 / 4 | Case-file structure restored: The Evidence is close reading with two quotation cards; interpretation labeled throughout ("in our reading", "our speculation"); all four suspects complete; two honesty cards (79, 173); two Greek terms, both explained; persona and "we" POV; bed scene handled per Section 9. Section balance is an advisory only (above). |
| Originality | 4 / 4 | Judgment: all new narration original; shared renderings are literal translations of short Greek phrases (see `compliance.md` re-check). Assumes W1 to W3 filled verbatim (D15). |
| Length and flow | 4 / 4 | 2,895 words (19.3 min) before quotations, up to about 20.1 min with cards; clear act turns; labeled verdict with counter-evidence; next-case hook about 22 s. |
| **Total** | **19 / 20** | |

### Status of v0.1 defects

| ID | Sev. | Status | Evidence in v0.2 |
|---|---|---|---|
| D1 | S2 | **Fixed** | Line 197 labeled "our speculation; the poem offers none"; "burned harbor", "last two landings" and "alone" removed; handmaids at line 135; cold open line 15 reworded; line 198 answers the opening question. |
| D2 | S2 | **Fixed** | Line 244 states the Case 01 charge correctly (recklessness; cave, not taunts); "what the evidence shows" and "the truth" gone (262, 278); "right about the house the first time" and the second warning shown wrong (274). Residual wording issue in 274 logged separately as D17 (S3). |
| D3 | S3 | **Fixed** | Lines 49, 51, 63, 65, V 107. |
| D4 | S3 | **Fixed** | Line 85 ("a leader of men"), line 87 (one of 78 named, [II]); ledger V notes 29 and 284; S01E01 (line 326) and S01E02 (lines 34, 304) ledgers also corrected. |
| D5 | S3 | **Fixed** | Line 127. |
| D6 | S3 | **Fixed** | Lines 165, 197, 232. |
| D7 | S3 | **Fixed** | Lines 254 to 258, 278; V note 258 is an undrawn hilt. |
| D8 | S3 | **Fixed** | Lines 153, 184, 186, 290. Residual scope issue in 186 logged as D16. |
| D9 | S3 | **Fixed** | Line 221. |
| D10 | S3 | **Fixed** | Line 306. |
| D11 | S3 | **Fixed** | Line 129. Residual scope note in D19. |
| D12 | S3 | **Fixed** | Hermes, confrontation, oath and release moved to The Timeline; The Evidence is close reading with W2 and W1 re-shown; Scene and Suspects grown. Balance advisory only. |
| D13 | S3 | **Fixed** | 2,895 words (target was 2,750 to 2,900). |
| D14 | S3 | **Pending research** | Writer side done: missing beats and cross-references added, ranges labeled unverified. Researcher must still verify every range against Murray 1919, **including the atasthalia line numbers and line-endings** (I ~7, X ~437) before lock. |
| D15 | S3 | **Pending research** | W1 to W3 still placeholders; V notes now carry the full rules (verbatim Butler, 40 words, no dashes or trimmed with a marked ellipsis, glosses outside the quote). |

### New defects (v0.2)

- **D16 (S3), lines 179 to 186.** Quote: "Every case so far has turned on a host." ... "Three of the four hosts have turned on their guests. So far on this voyage, in our reading, the most dangerous place to be is someone else's home." **Finding:** "so far on this voyage" now includes the lotus-eaters (IX ~82 to 104), which Case 01 covers (S01E01 line 52). They are hosts too: the poem says they meant the men no harm but gave them the lotus (IX ~92 to 93), a food that made men forget their homecoming (IX ~94 to 97). That leaves out the strongest parallel to Circe, whose drugs are meant to make the men "forget their home entirely" (line 93; X ~236). The wording "so far on this voyage" came from the v0.1 review's own D8 fix. **Fix (either):** narrow the scope ("Of the four hosts in these cases, three have turned on their guests"), or add a fifth row and change the count: "The lotus-eaters: meant no harm, but their food made men forget home. Kept the law, in our reading." and "Three of the five hosts...". Optional: one sentence in Exhibit one linking Circe's drug to the lotus (both make men forget home).
- **D17 (S3), line 274.** Quote: "Whether he is right about the Cyclops is the question Case 01 left open." **Finding:** Case 01 did not leave it open. Its Suspect two assessment says "by his own admission, staying was the wrong call", and it calls the six dead men "victims" who "died for a decision they argued against" (S01E01 lines 242, 260). Its verdict then found Polyphemus guilty of the killings and chose to rule on the taunts, not the cave; its listed open items are the witness's reliability and Zeus (S01E01 lines 306 to 322). This is the same kind of slip as D2, but smaller and inside the labeled verdict, so S3. The sentence is the v0.1 review's own suggested wording. **Fix:** "Is he right about the Cyclops? Case 01 called staying in the cave the wrong call, but found the Cyclops guilty of the killing. Eurylochus puts both on the captain."
- **D18 (S3), lines 141 and 219 (both present in v0.1 and missed by the v0.1 review).** (a) Line 141: "rubs each one with a different drug" reads as a different drug for each pig. The Greek says she anointed each with another drug, that is, a second drug, not the first one (X ~392). **Fix:** "rubs each one with a second drug". (b) Line 219: "a plant no mortal can dig" contradicts line 117 ("hard for mortals to dig up") and the text (hard, not impossible, X ~305 to 306). **Fix:** "a plant mortals can hardly dig".
- **D19 (S3), lines 129 and 290 (scope words).** (a) Line 129: "the second prophecy so far to name Odysseus in advance". In the poem, Halitherses says in Book II that he foretold, when the army left for Troy, that Odysseus would come home in the twentieth year having lost all his companions (II ~171 to 176). A viewer who knows Book II could read "so far" as wrong. The wording is the v0.1 review's own D11 fix. **Fix:** "the second prophecy on this voyage to name Odysseus in advance." (b) Line 290: "Once again, it is the crew, not the captain, who first say it is time to go home." The only precedent is the Case 01 cave plea (line 206), which was to leave the cave, not to go home. **Fix:** "Once again, it is the crew, not the captain, who first say it is time to leave."

### Style bible Section 13 checks (v0.2)

| Check | Result |
|---|---|
| Hook within 15 s | **Pass** (about 13 s) |
| At least one "What the text says / What it doesn't" card | **Pass** (lines 79, 173) |
| On-screen quotations verbatim Butler or Murray, cited | **Pending** (D15). The atasthalia card (V 248) is a gloss, not a quotation; its line numbers are pending (D14) |
| No face close-ups requiring lip-sync | **Pass at script level** (Circe from behind, no face; Hermes from behind at distance; no faces in crew shots) |
| Verdict labeled as interpretation | **Pass** (lines 266, 268, 282); Twist interpretation now labeled (252) |

### Fix requests (v0.3 or pre-lock edit)

1. Writer: D16 to D19 (four one-line edits). None blocks G1.
2. Researcher: D14, including the atasthalia verification (both line numbers and both line-endings) and replacing "approx." on the V 248 card; D15 (W1 to W3 verbatim with glosses).
3. Optional: carry the S01E02 ledger wording ("our estimate about 500 [E]") or drop it series-wide.

**Re-score verdict: G1 PASS, 19/20, zero open S1/S2.** Script may proceed to storyboard. Not lockable until D14 (with the atasthalia check) and D15 are closed and compliance Condition 1 is met; D16 to D19 recommended before lock.
