# Production pipeline

Turns an episode folder into a rendered master with captions, logging every generation cost (kept and discarded attempts) to `finance/ledger.csv` and enforcing governance Section 9 limits ($1,500/month budget, alert at 75%, stop at 100%, per-episode stop at 150% of the style budget).

## Status (2026-12-09)
| Part | State |
|---|---|
| Episode tables (`shots.csv`, `narration.csv`) with validation | Done, tested |
| Ledger and budget guards | Done, tested |
| Mock providers (no keys, no network) | Done |
| Assembly: shot normalization, stills push-in, styled text cards (papyrus quotations, red case stamps, plain titles), concat, narration placement, music ducking, two-pass loudnorm to -14 LUFS, captions (.srt sidecar and embedded) | Done; `make smoke` passes in the cloud build session (30.0 s, -14.0 LUFS, true peak -4.6 dBTP) |
| QC frame extraction (4 per clip; 1 every 2 s on master) | Done |
| Live providers: fal.ai (video, image), ElevenLabs (narration) | Written, **not yet run**: request shapes and model IDs are UNVERIFIED until keys exist (Days 3, 4) and the bake-off picks models (Day 10) |
| Weekly finance report and autonomy review (`weekly`, `autonomy`) | Done, tested; see `sops/WEEKLY-REVIEW.md` and `sops/SHOWRUNNER-SCHEDULE.md` |
| Music | Mock only; real tracks come from Day 12 (`episodes/<id>/music.wav`) |

## Commands
```bash
make test                                  # unit tests, no network
make smoke                                 # 30-second mock episode end to end
python3 -m pipeline render s01e01          # mock render of a real episode folder
python3 -m pipeline render s01e01 --live   # paid APIs; needs FAL_KEY, ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID
python3 -m pipeline frames s01e01          # QC frames for every generated clip
python3 -m pipeline weekly --week-start 2027-01-04   # reports/weekly-<Sunday>.md (finance part)
python3 -m pipeline autonomy               # reports/autonomy-review-<today>.md
```
Requirements: Python 3.11+, ffmpeg 6+ with libx264, libfreetype (drawtext); pytest for tests. On the Mac Mini: `brew install ffmpeg python && pip3 install pytest`.

## Episode folder
```
episodes/<id>/
  script.md beat-map.md qc.md compliance.md
  narration.csv   seg_id,text
  shots.csv       shot_id,kind(video|still|card),duration_s,prompt,model,narration_id,text
  music.wav       licensed track (record license in music-licenses.md)
  gen/ out/       generated media and renders (not committed)
```

## Keys
Read from the environment only (governance Section 10). Never put keys in the repo, ClickUp or chat.

## Claude Code prompt (Day 13, run on the Mac Mini)
```
You are on Hudson Hufham's Mac Mini, helping finish Day 13 of the Odyssey Studio launch: smoke-testing the production pipeline for an AI-produced YouTube series adapting Homer's Odyssey.

Repo: GitHub hudson-droid/ProductionCompany, branch claude/exciting-noether-r36i5t (clone or pull it). Read first: docs/00-GOVERNANCE.md (master; never edit without Hudson's permission, especially Sections 9 and 10), pipeline/README.md, PROGRESS.md.

Already done (in a cloud session): the pipeline package, 11 passing unit tests, and a passing mock smoke render. Not done: anything on the Mac Mini, and any live API call.

Do this:
1. Install ffmpeg and pytest if missing (brew install ffmpeg; pip3 install pytest). Run `make test` and `make smoke`; fix anything that fails on macOS.
2. Open episodes/_smoke/out/master.mp4 for Hudson to watch (open command). Ask for his comments.
3. Only if FAL_KEY, ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID are set in the environment (do not ask Hudson to paste keys into chat): run one live test of each provider with the cheapest settings (one 5-second clip, one image, one short narration line), confirm the request shapes against the vendors' current docs, fix pipeline/providers.py and pipeline/config.py model IDs, and confirm the costs appear in finance/ledger.csv as kind "actual". Expected spend under $2.
4. Commit and push fixes. Never use em dashes in any file.

Needs Hudson: watching the 30-second render and approving live spend (under $2). Done looks like: make test and make smoke pass on the Mac Mini; live providers verified or the gap documented; ClickUp task "Day 13: Smoke-test the production pipeline code on the Mac Mini" (list "Odyssey Studio: Daily Launch Tasks") updated and its "needs a human in the loop" tag removed; PROGRESS.md updated (remove Day 13 from "Needs a human in the loop", log the result).
```
