# Connectors: what we have, what we need

Checked 2026-12-09 against the Owner's claude.ai connector list and the connector directory. Follows [00-GOVERNANCE.md](00-GOVERNANCE.md).

## Already connected and useful

| Connector | What it is for in this business |
|---|---|
| ClickUp | Task system: the daily list, "needs a human in the loop" escalations, agent status |
| Google Drive / Docs / Sheets | Shareable copies of the plan; cost ledger and KPI dashboard in Sheets |
| Dropbox | Asset storage for masters and generations (alternative to Backblaze B2) |
| Zapier | Glue: YouTube actions (upload, update metadata), Slack alerts, webhooks from generation APIs |
| Slack | Daily Showrunner report and budget alerts |
| Gmail | Drafts to lawyers and vendors (Owner sends) |
| Google Calendar | Holds Owner review blocks and lawyer calls |
| Render / DigitalOcean | Queue workers for long-running generation and render jobs at scale |
| Adobe for creativity | Thumbnails, fonts, quick image edits |
| Stripe | Later: memberships, merch, school licenses sold direct |
| Xero | Bookkeeping of AI and tool spend |
| Pipedrive / PandaDoc | Later: sponsor pipeline and sponsor contracts |
| Calendly | Later: sponsor and educator calls |

Not used for this business: Easton OS (wedding operations), GHL, Gusto, QWILR, Fathom, Wispr Flow, Zoom (no need unless meetings with counsel are recorded).

## Connectors we need (Owner adds them in claude.ai > Settings > Connectors)

| Priority | Connector | What it is for | Found in directory? |
|---|---|---|---|
| 1 | **GitHub** | Agents read and write the repo from any Claude surface (this cloud session already has git access; the GitHub plugin failed to connect here because of the network proxy) | Yes (built in) |
| 2 | **vidIQ** | Keyword research, outlier videos, competitor channel stats for the Researcher and Packaging agents | Yes |
| 3 | **ElevenLabs** | Directory connector manages ElevenLabs voice *agents*; useful for voice design and account checks. Production TTS runs through the ElevenLabs API key | Yes |
| 4 | **n8n** | Optional: if we move pipeline steps into n8n workflows | Yes |
| 5 | **Windsor.ai** | YouTube Analytics data for the Analytics agent without building the API integration | Yes |
| 6 | **Fourthwall** | Later: merch | Yes |
| – | **Higgsfield** | Not found in the connector directory search. Use through its web app (Claude in Chrome on the Mac Mini) or its API key | No |
| – | **fal.ai / Replicate / Runway / Kling / Suno** | No directory connector found. Use API keys stored as secrets on the Mac Mini and in the cloud environment | No |
| – | **YouTube (direct)** | No first-party connector found; covered by Zapier (connected), Windsor.ai, or our own YouTube Data API script | No |

## API keys the pipeline needs (Owner creates; never stored in the repo)

| Key | Where it is used | Notes |
|---|---|---|
| Anthropic API key (with monthly spend limit) | All production agents | Separate workspace "Polytropos" with a spend cap |
| fal.ai API key | Kling 3.0, Veo 3.1, image models | Set a prepaid balance, no auto-reload at launch |
| ElevenLabs API key | Narration, SFX | Creator plan |
| Google AI (Gemini) API key | Nano Banana images, Veo direct | Billing alert at $50 |
| YouTube Data API OAuth client | Uploads and metadata | Submit the API audit on day one |
| Suno | Music (web app; no public API) | Used through Claude in Chrome on the Mac Mini |
