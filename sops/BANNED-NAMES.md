# Banned names and phrases (compliance list)

Follows [../docs/00-GOVERNANCE.md](../docs/00-GOVERNANCE.md) Section 7. The Compliance agent checks every script, shot prompt, title, thumbnail, description and tag against this list (case-insensitive). Any hit in a **prompt or packaging** is a High flag and fails G2. A hit in a **script** is allowed only as neutral factual reference approved by the Owner (for example a documentary noting that a film exists), never as a selling point.

The Owner adds to this list; agents may propose additions in `sops/BANNED-NAMES-PROPOSED.md`. This is a starting list (estimate of the highest-risk names), not a legal clearance. Counsel confirms the final list (Lawyer brief question set, `docs/legal/LAWYER-BRIEF.md`).

## 1. Inspiration properties (style may be loosely evoked, names never used)
- Monty Python, Flying Circus, Holy Grail, Life of Brian, Spamalot, Ministry of Silly Walks, any Python sketch title or catchphrase
- Saturday Night Live, SNL, Key & Peele, Horrible Histories, Drunk History, Blackadder
- Serial, Making a Murderer, Dateline, Forensic Files, Unsolved Mysteries, The Jinx, Mindhunter, Law & Order, CSI
- Studio Ghibli, Ghibli, Pixar, Disney, Hercules (Disney 1997), Epic: The Musical
- Wes Anderson, Christopher Nolan, Ken Burns, David Attenborough, Planet Earth, Werner Herzog

## 2. Modern adaptations of the Odyssey (never cite as packaging; no visual or line borrowing)
**Allowed everywhere (public domain):** the poem's title in the form "Homer's Odyssey" or "the Odyssey" when it refers to the poem, and the names of the poem's characters and places (Odysseus, Penelope, Ithaca, Polyphemus, and so on). The scan must not flag these. *Added after compliance review of S01E01 (flag C2); pending Owner approval on Day 8.*

**Banned in prompts and packaging:** the titles of specific modern adaptations and anything that implies a tie to them:
- "The Odyssey" as the 2026 film (any reference to the film, its year, studio, director, cast, poster or trailer), "The Odyssey" 1997 miniseries, O Brother, Where Art Thou?, Ulysses (1954 film), Assassin's Creed Odyssey, Percy Jackson, and any game, film or show title that uses Odysseus or Odyssey as its brand
- Scan rule: flag "Odyssey" or "Odysseus" only when it appears next to "film", "movie", "2026", "trailer", "cast", a studio or director name, or a game title
- Modern translations: Emily Wilson, Robert Fagles, Robert Fitzgerald, Richmond Lattimore, Stanley Lombardo, E. V. Rieu, Peter Green, Daniel Mendelsohn. Their wording is copyrighted. Script lines must come from public-domain translations (Butler 1900, Pope, Chapman) or be original.

## 3. Real people (no likeness, voice imitation, or impersonation)
- Any living actor, narrator, host, comedian or public figure, including the cast and director of the 2026 film
- Any real true-crime victim, suspect, investigator or podcast host

## 4. Generation prompt words that invite imitation
- "in the style of <named artist, director, studio, or show>"
- "voice like <named person>"
- "<named actor> as Odysseus"
