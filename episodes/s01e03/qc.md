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
