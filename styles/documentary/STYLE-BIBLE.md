# Style Bible: Scholarly Cinematic Documentary, "Book by Book" (series 2)

**Working title:** *The Odyssey, Book by Book*
**Status:** v0.1 draft by AI, pending Owner review (Day 31). Follows [../../docs/00-GOVERNANCE.md](../../docs/00-GOVERNANCE.md); governance wins any conflict. Starts month 2, alternating weeks, once the flagship holds its quality bar for 3 episodes (business plan Section 5.3).

Labels: **[S]** sourced, **[E]** estimate or our creative choice.

## 1. Premise
One episode per book of the poem, 24 in all. Each tells what happens in the book, reads two or three passages closely, and gives the context a curious adult needs (how the poem was made, what the world behind it looked like, what scholars debate), without jargon and without pretending certainty where there is none.

## 2. How it differs from the flagship (so the two never blur)
| | Flagship: The Ithaca Files | Book by Book |
|---|---|---|
| Question | Who is guilty? | What happens, and what does it mean? |
| Order | By case, across books | Strictly Book I to XXIV |
| Narrator | The Examiner (dry investigator) | The Reader (warm, unhurried scholar; a different designed voice) |
| Look | Low-key, desaturated, evidence boards | Painterly light, seascapes, maps, museum-style artifacts, illuminated text |
| AI video share | About 30% | About 50% [E, matches cost model `doc`] |
| Runtime | 18 to 25 min | 12 to 18 min |
| Verdicts | Yes, labeled interpretation | No verdicts; "readings" attributed to schools of thought |
Cross-promotion: each Book episode ends by pointing to the case that covers the same events, and vice versa.

## 3. Rules (from governance Section 7)
Same as the flagship style bible Section 3: public-domain quotations only (Butler 1900, Murray 1919 original edition), no imitation of any real documentary presenter, channel or series look, no real-person likeness, violence told not shown. Never use the names in `sops/BANNED-NAMES.md` in prompts or packaging. No property names in packaging.

## 4. Episode structure
| Section | Time | Content |
|---|---|---|
| Cold open | 0:00 to 0:40 | One image and one question from this book; question stated within 15 s |
| Title | 0:40 to 0:50 | Series ident with the book's Roman numeral |
| 1. Where we are | about 1 min | Recap; map; who is where |
| 2. The book in brief | about 5 min | What happens, in order, with book citations |
| 3. Close reading | about 4 min | 2 to 3 short public-domain passages on screen, each followed by what the Greek word or image does |
| 4. Behind the poem | about 3 min | One context topic per episode (oral composition, guest-friendship, ships, bronze and iron, women's work, archaeology of Ithaca, the gods); claims sourced in the description |
| 5. Why it lasts | about 1.5 min | One idea from this book that still matters, stated plainly |
| Next book | 20 s | Teaser and pointer to the flagship case |

## 5. Narrator: The Reader
- Original voice designed in ElevenLabs (Day 31 casting, same rules as `styles/true-crime/VOICE.md`): "warm, mid register, unhurried, gently amused, clear diction, neutral accent; a teacher reading aloud to adults." [E]
- Uses "we" for reading together; never lectures; names uncertainty out loud ("scholars disagree", "we do not know").
- Pronunciations: same table as `styles/true-crime/VOICE.md`.

## 6. Visual language
| Element | Spec [E] |
|---|---|
| Palette | Warm parchment, wine-dark sea blues, terracotta, gold leaf accents |
| Light | Natural, golden-hour and dawn ("rosy-fingered" is not quoted from a modern translation; use the image, not a phrase) |
| Shots | About 50% AI video (seascapes, landscapes, hands at work, ships, interiors without faces in close-up); 35% stills with motion (artifact-style objects, painted scenes); 15% graphics (maps, family trees, illuminated quotation cards) |
| Artifacts | Generic "museum-style" objects generated in the period style; never reproduce a specific real museum object photo unless licensed (public-domain museum images allowed with credit, logged in `episodes/<id>/sources.md`) |
| Text | Added in the edit only |
Prompt suffix: "painterly cinematic, warm parchment and wine-dark blue palette, golden-hour light, late Bronze Age to early Iron Age Aegean, no text, no modern objects, no real person likeness".

## 7. Accuracy standard
- Every plot claim: book citation; line ranges in the beat map.
- Scholarship: state the idea, attribute it generally ("the oral-formulaic theory, developed by Milman Parry and Albert Lord from the late 1920s to 1960" [S: general scholarship, cite a public reference in the description]); never invent a scholar, a date or a statistic.
- Archaeology: separate "what was found" from "what it might mean".

## 8. Content limits
As flagship Section 9. Sexual content stated, never depicted. The maids' hanging (Book XXII) discussed seriously, never depicted.

## 9. Packaging
- Title formula: "Odyssey Book [N]: [plain description of what happens]", for example "Odyssey Book 1: A House Full of Enemies". Clear, searchable, study-friendly.
- Thumbnail: one painterly image, large Roman numeral, at most 3 words.
- Description: chapters, sources (book, translation, scholarship references), AI-production disclosure, link to the matching case.

## 10. Quality checks specific to this style (adds to `sops/QC-RUBRIC.md`)
- Question within 15 s (G1, S2 if missed).
- No verdict language; readings attributed (G1, S3).
- Every scholarly claim attributed or labeled general knowledge (G1, S2 if a claim is invented or misattributed).
- Book order strictly followed; nothing from later books stated as already known without flagging ("as we will see in Book IX") (G1, S3).

## 11. Open items for the Owner (Day 31)
1. Approve "The Reader" as a second narrator (cost: about $0.08 per 1,000 characters, same as the flagship [S: cost model]).
2. Approve the title formula (searchable "Odyssey Book N" versus a more branded title).
3. Approve the start gate (flagship passes QC at L1 for 3 episodes).
