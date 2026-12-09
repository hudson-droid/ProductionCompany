# Style Bible: Myth True-Crime Case File (flagship)

**Working series title:** *The Ithaca Files* (final title confirmed after Day 6 brand checks)
**Status:** v0.1 draft by AI, pending Owner review (Day 9). Follows [../../docs/00-GOVERNANCE.md](../../docs/00-GOVERNANCE.md); governance wins any conflict.
**Used by:** Writer, Researcher, Storyboard, Visuals, Audio, Music, Editor, Packaging, QC, Compliance agents.

Labels: **[S]** sourced (citation given), **[E]** estimate or our own creative choice.

---

## 1. Premise in one sentence
Each episode treats one death, disappearance, deception or act of violence in Homer's *Odyssey* as an open case: we lay out the scene, the timeline, the evidence (the poem's own words, cited by book), the suspects and their motives, then deliver a reasoned verdict, while being honest about what the text does and does not say.

## 2. Why this works (design intent)
- True-crime structure (hook, timeline, suspects, twist, verdict) drives long watch time [E]; the genre's structure is an idea and method, not protected expression (see business plan Section 11) [S].
- The *Odyssey* is full of real "cases": a home invasion and maiming (the Cyclops), a captivity (Calypso), a mass killing (the suitors), a fraud (Penelope's loom), a murder plot (the suitors against Telemachus), and a total loss of crew. No myth channel uses this frame [S: research/market-and-styles.md].
- Audio-first: narration carries the story, so it works with the screen off, and AI visuals support rather than carry it (about 30% AI video, 70% treated stills and graphics) [E, matches cost model `crime` style].

## 3. What we must never do (from governance Section 7, applied)
1. No lines from modern translations (Wilson, Fagles, Fitzgerald, Lattimore, Lombardo, Rieu, Green, Mendelsohn). Quotations come only from Butler (1900) or Murray (1919) prose, or Pope and Chapman verse, and carry an on-screen citation.
2. No imitation of any real true-crime host, podcast or show: no sound-alike voice, no signature phrases, no recreated title cards or music. We evoke the genre, never a specific program. See [../../sops/BANNED-NAMES.md](../../sops/BANNED-NAMES.md).
3. No real crimes, victims or suspects, and no comparisons that name them.
4. No images resembling the 2026 film's cast, costumes, posters or sets.
5. Violence is told, not shown (Section 9).

## 4. Episode format
| Item | Target |
|---|---|
| Runtime | 18 to 25 min (model assumes 20) [E] |
| Narration pace | 145 to 155 words per minute; script 2,700 to 3,600 words [E] |
| Cadence | Weekly, same day and time |
| Shorts | 3 to 5 per episode (Section 12) |
| Chapters | One per act, titled as case-file sections |

### 4.1 Structure (the "case file")
| Section | Time | Purpose | Must contain |
|---|---|---|---|
| **Cold open** | 0:00 to 0:45 | Hook | The crime stated in the first 15 s; one striking detail; the central question |
| **Title card** | 0:45 to 0:55 | Brand | Series ident (original), case number, case name |
| **1. The Scene** | about 3 min | Orientation | Where, when, who; map; how we know (which books) |
| **2. The Timeline** | about 4 min | Facts | Events in order, each with book citation; on-screen timeline graphic |
| **3. The Evidence** | about 4 min | Close reading | 2 to 4 short public-domain quotations on screen; what the Greek word means where it matters |
| **4. The Suspects** | about 4 min | Tension | 3 to 5 suspects or explanations, each with motive, means, opportunity |
| **5. The Twist** | about 2 min | Payoff | A detail most retellings miss, or a reading that reframes the case |
| **6. The Verdict** | about 2 min | Resolution | Our reasoned conclusion, labeled as interpretation; what remains open |
| **Next case** | 20 to 30 s | Retention | A one-line teaser for the next case; end screen |

### 4.2 Recurring devices (all original to us)
- **The case number and file stamp.** Each episode is "Case 01", "Case 02". A stamped manila-and-papyrus file is our ident.
- **The evidence board.** A dark wood board with pinned clay tablets, papyrus scraps and red thread between suspects. Updated as the episode goes.
- **"What the text says / What it doesn't."** A two-column card used at least once per episode, separating the poem's facts from later tradition and our inference. This is our honesty device and our differentiator.
- **The witness statement.** A quoted public-domain line set on aged papyrus, with book citation (for example "Butler, Book IX").
- **The ledger of the dead.** A running count of named and unnamed dead across the season, shown at the end of each case.

## 5. Narrator
- **Persona:** "The Examiner": an unnamed, measured investigator of indeterminate age. Calm, precise, dry; never shouts, never sneers at the characters. Curious, a little wry, respectful of the dead.
- **Voice:** an original voice designed in ElevenLabs Voice Design (Day 11). Never cloned from or modeled on a real person. Prompt guidance: "low-mid register, unhurried, close-mic, warm but restrained, neutral transatlantic accent, slight gravel." [E]
- **Point of view:** first person plural for the investigation ("we have three suspects"), second person sparingly for the viewer ("you are standing in the cave").
- **Pronunciations:** see [VOICE.md](VOICE.md).

### 5.1 Writing voice rules
- Short declarative sentences in the hook; longer sentences in analysis.
- Every factual claim about the poem has a book reference in the script's margin (`[IX]`); Researcher supplies line ranges in the beat map.
- Interpretation is flagged in words: "our reading is", "the text never says".
- No modern slang; light dry humor allowed once or twice per episode.
- No em dashes in any script or on-screen text (house rule).
- Gods are treated as characters with motives, not as "fake" or "real".

## 6. Visual language
| Element | Spec [E] |
|---|---|
| Aspect and resolution | 16:9, 3840x2160 master (1920x1080 for generation, upscaled); 24 fps |
| Palette | Desaturated sea-greens and charcoal; warm oil-lamp amber for interiors; blood-red used only for thread and stamps |
| Lighting | Low-key, single motivated source (lamp, fire, moon); deep shadows |
| Texture | Fine film grain, slight vignette, papyrus and clay textures on graphics |
| Lens feel | 35 mm and 50 mm equivalents; slow push-ins; no whip pans |
| Mix of shots | About 30% AI video (3 to 6 s clips), about 55% treated stills with slow motion (parallax, push-in), about 15% graphics (maps, board, timeline, text cards) |
| People on screen | Mostly silhouettes, hands, backs, distant figures, masks of shadow; faces rarely and never in close-up dialogue (no lip-sync) |
| Period | Late Bronze Age Aegean flavor: bronze weapons, oil lamps, wool, beeswax, olive wood. No iron swords for heroes, no Roman armor, no stirrups, no glass windows |
| On-screen text | Only added in the edit (never generated in-image, to avoid garbled letters) |
| Average shot length | 4 to 7 s in narration sections; 2 to 4 s in the cold open and twist |

### 6.1 Character reference sheets (built Day 10 after the bake-off)
Odysseus (weathered, late 30s to 40s, beard, salt-stained wool cloak), Penelope, Telemachus, Polyphemus (giant, single eye, never shown in full close-up), Circe, Calypso, Athena (appears in disguise, often as an older man), Eurylochus, the suitors (Antinous, Eurymachus as leads). Each sheet: front, three-quarter and profile stills, costume notes, and the seed and model used. No sheet may resemble a real actor.

### 6.2 Prompt template (Visuals agent)
```
[shot type], [subject and action], [setting], late Bronze Age Aegean,
low-key [light source] lighting, desaturated sea-green and charcoal palette,
fine film grain, 35mm, slow push-in, no text, no modern objects
```
Negative guidance: "text, letters, logos, modern clothing, iron, glass, gore, blood spray, real person likeness".

## 7. Sound and music
- **Music:** original or properly licensed tracks only (Suno Premier tracks generated by us, or library tracks with license recorded). Brooding low strings, frame drum, lyre plucks, drones. No melody that imitates a known score. Every cue logged in `episodes/<id>/music-licenses.md`.
- **Sound design:** sea, wind, fire crackle, sheep, distant thunder, a stamp "thunk" for case-file transitions.
- **Mix:** -14 LUFS integrated, true peak below -1 dBTP, music 18 to 22 dB under narration [E].

## 8. Research and accuracy standard
- Primary text: Butler 1900 (Project Gutenberg #1727) for quotations; Murray 1919 Loeb (public domain in the US) as cross-check.
- Each script has a beat map: every beat lists book and line range.
- Distinguish **the poem**, **later tradition** (for example Euripides' *Cyclops*, Virgil), and **scholarship**. Name scholarship only by general idea unless a source is cited in the description.
- Greek terms used at most 2 per episode, always explained (for example *xenia*, guest-friendship; *nostos*, homecoming; *metis*, cunning).

## 9. Content limits (advertiser suitability and taste)
| Topic | Allowed | Not allowed |
|---|---|---|
| Killing | Narrated; aftermath implied (overturned cups, a dropped bow, shadows) | Visible wounds, blood spray, dismemberment, close-ups of death |
| Cannibalism (Cyclops, Laestrygonians) | Stated plainly in narration; shown as shadows, bones in straw at distance | Any depiction of eating people |
| The hanging of the maids (Book XXII) | Discussed seriously as an injustice in the case; shown as empty loom room or rope silhouette at most | Any depiction of the act or bodies |
| Sexual content (Circe, Calypso) | Stated factually | Any depiction |
| Animals | Ritual sacrifice described | Shown harm to animals |
Rule of thumb: if a frame would fail YouTube's advertiser-friendly guidelines for violence, it is not generated [E; Owner confirms with first monetization review].

## 10. Packaging
- **Title formula:** a crime plus a question, no property names. Examples: "Who Really Killed the 108 Suitors?", "The Cyclops Case: Home Invasion or Self-Defense?", "Every Man on His Crew Died. Whose Fault Was It?"
- **Thumbnail:** one dark image plus a case-file stamp; at most 4 words; consistent red stamp and the series case number in the corner.
- **Description:** first line restates the case question; sources (Butler 1900, book numbers); AI-production disclosure line; chapters.
- **Disclosure:** "This episode was produced with AI tools for visuals and narration; all writing is original and checked by a human editor." (Final wording confirmed by counsel.)

## 11. Season 1 slate (12 cases, summary)
Detailed slate with beats in [SEASON-1.md](SEASON-1.md) (Day 14).

| Case | Working title | Books | Core question |
|---|---|---|---|
| 01 | The Cyclops Case | IX | A home invasion, a maiming, a curse: who wronged whom first? |
| 02 | The Ambush at Telepylos | X | Why did eleven ships die and one escape? |
| 03 | The Witch of Aiaia | X | Did Circe commit a crime, or defend her island? |
| 04 | The Man Who Fell from the Roof | X, XI | Elpenor's death, and testimony from the dead |
| 05 | The Strait | XII | The Sirens and Scylla: a choice to sacrifice six men |
| 06 | The Cattle of the Sun | XII, I | The crime that sank the last ship |
| 07 | Every Man on His Crew | IX to XII | Season mid-point: who is responsible for the loss of the entire crew? |
| 08 | Seven Years on Ogygia | V, VII | Captivity or refuge? |
| 09 | The Homecoming of Agamemnon | I, III, IV, XI, XXIV | The murder the poem keeps retelling, and why |
| 10 | The Plot Against the Prince | IV, XVI | The suitors' failed ambush of Telemachus |
| 11 | The Loom | II, XIX, XXIV | Penelope's three-year deception |
| 12 | The Massacre in the Hall | XXII, XXIV | Justice or vendetta, and the truce that ends the poem |

## 12. Shorts (3 to 5 per episode)
| Type | Length | Content |
|---|---|---|
| Cold open cut | 45 to 60 s | The episode's hook, re-cut vertical |
| Case fact | 20 to 40 s | One surprising detail with citation |
| Suspect card | 30 to 45 s | One suspect, motive, "guilty or not?" prompt |
| Verdict tease | 30 s | The question without the answer, link to full case |
Vertical 1080x1920; captions burned in; no property names.

## 13. Quality bar specific to this style (adds to sops/QC-RUBRIC.md)
- Hook: crime and question within 15 s (G1, S2 if missed).
- At least one "What the text says / What it doesn't" card (G1, S3 if missing).
- Every on-screen quotation matches Butler or Murray verbatim and is cited (G2; S1 if a modern translation is used).
- No face close-ups that require lip-sync (G3, S2).
- Verdict labeled as interpretation (G1, S2 if presented as fact).

## 14. Open items for the Owner (Day 9)
1. Approve "The Examiner" narrator persona.
2. Approve content limits in Section 9 (especially the maids in Case 12).
3. Approve the 12-case slate order (Case 01 as the pilot, Case 07 as the mid-season crew case; Cases 02 to 06 follow the voyage in the poem's order).
4. Approve the disclosure line wording (pending counsel).
