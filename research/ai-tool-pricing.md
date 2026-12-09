# AI Tool Pricing: AI-Generated Odyssey Adaptations (YouTube Studio)

Research date: **2026-12-09**. All prices in USD unless noted, and exclude tax.

## How to read the labels

This session ran with limited network access. Only Anthropic/Claude pages could be fetched directly. Every other vendor domain (higgsfield.ai, ai.google.dev, platform.openai.com, fal.ai, runwayml.com and others) failed DNS resolution in the sandbox. Those figures come from the web-search index, which returns text from the cited page. Each figure carries one of these labels:

| Label | Meaning | Confidence |
|---|---|---|
| **SOURCED-FETCH** | I fetched and read the page directly on 2026-12-09. | Highest |
| **SOURCED-OFFICIAL** | The search index attributed the figure to the vendor's own page (URL given). I could not open the page. | High, but check before you buy |
| **SOURCED-3P** | From a third-party blog, aggregator or reseller page (URL given). | Medium. These sources often disagree. |
| **ESTIMATED** | Calculated or inferred by me. The reasoning is shown. | Planning use only |

All URLs were accessed on 2026-12-09. Where sources conflict, both figures are shown.

**Major changes since early 2026 that affect planning:**
- **Sora is discontinued.** OpenAI announced the shutdown on 2026-03-24. The Sora app closed on 2026-04-26, and the Sora 2 / Sora 2 Pro API was removed on 2026-09-24 with no replacement. (SOURCED-3P, several sources agree: https://en.wikipedia.org/wiki/Sora_(text-to-video_model), https://twinailabs.com/en/blog/sora-api-shutdown-september-2026, https://www.aistackcurrent.com/news/openai-sora-api-shutdown/)
- **Imagen 4 on the Gemini API** was deprecated, with shutdown set for 2026-08-17. Google points users to the Gemini image models ("Nano Banana"). (SOURCED-OFFICIAL, https://ai.google.dev/gemini-api/docs/pricing and https://ai.google.dev/gemini-api/docs/image-generation)
- **Claude "Max 20x" was renamed "Ultra"** on 2026-10-30 at the same $200 price. "Max 5x" is now just "Max". (SOURCED-FETCH https://claude.com/pricing; SOURCED-OFFICIAL https://claude.com/changelog/ultra-plan)
- **Udio has disabled downloads** on every plan since its UMG deal (reported 2025-10-29). It is not usable for publishing YouTube soundtracks. (SOURCED-3P)

---

## 1. Video generation

### 1.1 Higgsfield (aggregator: Kling, Veo, Seedance, Wan, own models)

Plans:

| Plan | Monthly | Annual (per-month equivalent) | Credits / month | Notes | Label / source |
|---|---|---|---|---|---|
| Free | $0 | – | 0 monthly credits | Watermark, no "Unlimited" models | SOURCED-OFFICIAL https://higgsfield.ai/creator-hub/help-center/plans/what-does-the-free-plan-include |
| Starter | $19 | $19 ($228/yr) | 270 | | SOURCED-OFFICIAL https://higgsfield.ai/blog/higgsfield-pricing-explained ; https://higgsfield.ai/pricing.md |
| Plus | $59 | $30 ($360/yr) per pricing.md snapshot dated 2026-12-04 | 1,200 | Some Higgsfield blog posts say $49 ($39 annual) for 1,000 credits, probably an older lineup | SOURCED-OFFICIAL (search snippet of https://higgsfield.ai/pricing.md) |
| Ultra | from $129 | $115/mo annual quoted for the 9,000-credit tier | 3,000 / 6,000 / 9,000 | Includes "Unlimited" access to selected models (no credit deduction on those) | SOURCED-OFFICIAL https://higgsfield.ai/blog/higgsfield-pricing-explained |
| Team | $79 / seat | – | 1,000 / seat | | SOURCED-OFFICIAL (same) |
| Scale | $215 / seat | – | 2,500 / seat | | SOURCED-OFFICIAL (same) |
| Credit packs | 100 to 100,000 credits | – | – | Needs an active subscription. Packs expire after 90 days. | SOURCED-OFFICIAL / SOURCED-3P |

Credit cost per generation on Higgsfield (vendor blog figures; Higgsfield posts disagree with each other):

| Model | Spec | Credits | $ (vendor-stated) | Label / source |
|---|---|---|---|---|
| Veo 3.1 | 720p, 8 s | 80 | $3.93 (on Plus) | SOURCED-OFFICIAL, pricing guide checked 2026-12-01 (higgsfield.ai blog) |
| Veo 3.1 Fast | 4 s | 40 (another post says 16) | – | SOURCED-OFFICIAL, conflicting |
| Seedance 2.5 / Cinema Studio 4.0 | 720p, 10 s | 70 | $3.43 | SOURCED-OFFICIAL https://higgsfield.ai/blog/seedance-2-5-pricing-2026 |
| Seedance 2.5 | 720p, 5 s / 1080p, 5 s | 35 / 80 | – | SOURCED-3P https://www.wireflow.ai/blog/higgsfield-ai-pricing |
| Seedance 2.0 | 720p / 1080p, 5 s | ~22 / ~45 to 60 | – | SOURCED-3P |
| Kling 4.0 | 1080p, 10 s | 37.5 | – | SOURCED-OFFICIAL (higgsfield.ai blog) |
| Kling 4.0 | 720p, 5 s / 1080p, 5 s | 12.5 to 13.75 / 18.75 to 20 | – | SOURCED-3P |
| Kling 3.0 | 720p, 5 s / 1080p, 10 s | 10 / 25 | – | SOURCED-OFFICIAL (higgsfield.ai blog) |
| Wan 3.0 | 10 s | 15 | – | SOURCED-OFFICIAL |
| MAGI-2 | 10 s | 25 | – | SOURCED-OFFICIAL |
| Sora 2 / Sora 2 Pro | – | was ~10 (720p, 4 s) / ~50 (1080p) | – | SOURCED-3P. **Discontinued.** Higgsfield's own post is titled "Sora 2 Is Closing". |
| Nano Banana Pro (image) | 1 image | 2 | – | SOURCED-OFFICIAL |
| Higgsfield API: DoP | per generation | – | $0.125 / generation | SOURCED-OFFICIAL https://higgsfield.ai/blog/higgsfield-api |

- ESTIMATED cost per credit: Starter $0.070, Plus $0.049 (monthly), Ultra-3000 $0.043.
- ESTIMATED effective cost per second on Plus at $0.049/credit: Veo 3.1 720p ≈ $0.49/s; Seedance 2.5 720p ≈ $0.34/s; Kling 4.0 1080p ≈ $0.18/s; Kling 3.0 720p ≈ $0.10/s. Higgsfield is **more expensive per second than the direct APIs for Veo**, and roughly at parity for Kling. Its advantage is one subscription covering many models, plus the "Unlimited" models on Ultra.
- Commercial use: paid plans remove the watermark. I could not confirm the exact commercial-use clause from Higgsfield's terms of service (higgsfield.ai blocked). **Unverified.**

### 1.2 Google Veo 3.1

**Gemini API (pay-per-second, paid tier only, no free tier).** SOURCED-OFFICIAL https://ai.google.dev/gemini-api/docs/pricing (via search index; the same figures appear on several 3P sites, e.g. https://www.cloudzero.com/blog/veo-3-pricing/)

| Model | 720p | 1080p | 4K | Audio |
|---|---|---|---|---|
| Veo 3.1 (Standard) | $0.40/s | $0.40/s | $0.60/s | included (no audio-off SKU on Gemini API) |
| Veo 3.1 Fast | $0.10/s | $0.12/s | $0.30/s | included |
| Veo 3.1 Lite | $0.05/s | $0.08/s | n/a | included |

- ESTIMATED: an 8 s 1080p Standard clip costs $3.20, a Fast clip $0.96 and a Lite clip $0.64.
- Clip length is 4, 6 or 8 s per generation. Extension adds 7 s per step, up to a documented 148 s. (SOURCED-3P https://wavespeed.ai/blog/ai-comparisons/kling-4-0-vs-veo-3-1-vs-seedance-2-5/)
- Commercial use: Gemini API paid-tier output may be used commercially under Google's API terms. **Not re-verified this session.**

**Google AI plans and Flow (consumer app).**

| Plan | Price | Flow credits / month | Label / source |
|---|---|---|---|
| Google AI Plus | ~$4.99/mo | (small) | SOURCED-3P https://www.ai-media-studio.com/google-flow-pricing |
| Google AI Pro | $19.99/mo | 1,000 | SOURCED-3P (same) |
| Google AI Ultra ($100 tier) | $99.99/mo | +10,000 | SOURCED-OFFICIAL https://support.google.com/flow/answer/16526234 ; https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/ |
| Google AI Ultra ($200 tier; was $249.99 before I/O 2026) | $199.99/mo | +25,000 | SOURCED-OFFICIAL (same) |
| All users | – | 50 daily Flow credits | SOURCED-OFFICIAL https://labs.google/fx/tools/flow |

Flow credits per generation (SOURCED-OFFICIAL https://support.google.com/flow/answer/16526234):

| Model | Non-Ultra | Ultra |
|---|---|---|
| Veo 3.1 Lite (720p, 4/6/8 s) | 10 | 5 |
| Veo 3.1 Fast | 20 | 10 |
| Veo 3.1 Quality (8 s) | 100 | 100 |

- ESTIMATED: on Ultra $100, if all credits are used, 10,000 credits cost about $0.01 each. That makes Quality ≈ $1.00 per 8 s clip ($0.125/s) and Fast ≈ $0.10 per clip ($0.0125/s). **Flow on Ultra is by far the cheapest Veo route**, but it is a manual UI with no API, so agents cannot drive it.
- Warning (SOURCED-3P, ai-media-studio.com): Fast and Quality were reported to be retiring from Flow on 2026-12-05. That date has passed. The official help page still listed them in the search index. **Verify in the Flow UI.**
- Unused credits do not roll over. (SOURCED-OFFICIAL)

### 1.3 OpenAI Sora 2: discontinued

| Item | Price (historical) | Status | Label / source |
|---|---|---|---|
| sora-2 API | $0.10/s (720p); Batch $0.05/s | **Removed 2026-09-24** | SOURCED-3P https://queststudio.io/blog/sora-2-pricing-limits-prompt-tips ; https://framesurfer.com/blogs/sora-2-pricing |
| sora-2-pro API | $0.30/s 720p, $0.50/s 1024p, $0.70/s 1080p | **Removed 2026-09-24** | SOURCED-3P (same) |
| Azure OpenAI sora-2 | $0.10/s 720p | Retired 2026-10-15 (reported) | SOURCED-3P https://www.aifreeapi.com/en/posts/cheapest-sora-2-api |
| Sora app | – | Closed 2026-04-26 | SOURCED-3P (Wikipedia and others) |
| ChatGPT Plus / Pro | $20 / $100 (new tier, Apr 2026) / $200 | ChatGPT still exists. Sora video inside ChatGPT is **unresolved** (sources conflict), probably gone. | SOURCED-3P https://businesstoday.in/technology/story/openai-introduces-new-chatgpt-pro-plan-check-price-features-and-upgrades-525099-2026-04-10 |

**Recommendation: do not plan around Sora.**

### 1.4 Kling (Kuaishou), direct

Consumer plans. Prices vary by region, first-month promotions and snapshot date. SOURCED-OFFICIAL (Kling blog/membership via search): https://klingai.com/blog/kling-video-3-0-credit-cost-guide, https://app.klingai.com/global/membership/membership-plan

| Plan | First month | Renewal monthly | Credits / month | Annual | Label |
|---|---|---|---|---|---|
| Free (Basic) | $0 | $0 | 0 monthly (daily login credits reported) | – | SOURCED-3P |
| Standard | $6.99 | ~$8.80 to $10 | 660 | $79.20/yr | SOURCED-OFFICIAL / 3P |
| Pro | $25.99 | ~$32.56 to $37 | 3,000 | $293.04/yr | SOURCED-OFFICIAL / 3P |
| Premier | $64.99 | ~$80.96 to $92 | 8,000 (sub-grades up to 38k) | $728.64/yr | SOURCED-OFFICIAL / 3P |
| Ultra | $127.99 | ~$159.99 (other sources $180 to $619) | 26,000 | – | SOURCED-OFFICIAL (conflicting) |

Kling VIDEO 3.0 credit rates in the app (SOURCED-OFFICIAL, https://app.klingai.com/global/quickstart/klingai-video-3-model-user-guide):

| Spec | Credits / second |
|---|---|
| 1080p with native audio | 12 |
| 720p with native audio | 9 |
| 1080p, no audio | 8 |
| 720p, no audio | 6 |
| Voice control add-on | +2 |
| Native 4K (VIDEO 3.0 series) | 30 (SOURCED-OFFICIAL Kling blog) |

- ESTIMATED: on Pro at $32.56 / 3,000 credits ≈ $0.011/credit, 1080p with audio ≈ $0.13/s and 720p silent ≈ $0.065/s.
- Clip length: 3 to 15 s per generation for Kling 3.0. Kling 4.0 is reported at up to 30 s native. (SOURCED-3P)
- Commercial use: paid plans allow commercial use and remove the watermark. The free tier does not. Per Kling's Terms of Paid Service (https://klingai.com/global/docs/payment-policy), monthly credits are valid for 1 month. **The commercial clause was not read verbatim.**

**Kling API** (prepaid "units"; SOURCED-OFFICIAL https://klingai.com/global/dev/pricing, https://app.klingai.com/global/dev/document-api/productBilling/prePaidResourcePackage):

| Model | 720p | 1080p | 4K | Notes |
|---|---|---|---|---|
| Kling 4.0 (no input video) | 1.0 unit/s | 1.5 unit/s | 3.5 unit/s | HDR +0.3 (1080p) / +0.5 (4K) unit/s |
| Kling 3.0, native audio | 0.9 unit/s | 1.2 unit/s | 3.0 unit/s | |
| Kling 3.0, no audio | 0.6 unit/s | 0.8 unit/s | | |
| Resource package | $700 = 5,000 units ($0.14/unit), 180-day validity, 20 concurrency; $2,100 = 15,000 units | | | SOURCED-3P-hosted Kling page; other unit prices on that page could not be reconciled |

- ESTIMATED: Kling 3.0 1080p with audio ≈ 1.2 × $0.14 = **$0.168/s**, which matches fal's Kling 3.0 Pro audio-on price exactly. The $700 minimum buy-in is a cash-flow consideration for a small studio. fal or Replicate avoid it.

### 1.5 Runway

Plans (SOURCED-OFFICIAL https://runwayml.com/pricing, https://help.runwayml.com/hc/en-us/articles/49191105352339-Standard-plan-details, …52070807060755-Pro-plan-details, …52067870667411-Max-plan-details):

| Plan | Monthly | Annual (per month) | Credits / month | Notes |
|---|---|---|---|---|
| Free | $0 | – | one-time | |
| Standard | $15 | $12 | 625 | No watermark; Act-Two needs Standard or higher |
| Pro | $35 | $28 | 2,250 | |
| Max (replaces legacy "Unlimited") | $95 | $76 | 9,500 | Up to 1 month of credit rollover |
| Team | $69 / seat | $55 / seat | 6,900 / seat (pooled) | |
| Extra credits | minimum 1,000 credits | | | |

Credit rates. The app and API use the same per-second credit rates. **API credits cost $0.01 each.** SOURCED-OFFICIAL https://docs.dev.runwayml.com/guides/pricing/, https://dev.runwayml.com/pricing:

| Model | Credits / s | API $/s | Notes |
|---|---|---|---|
| Gen-4.5 | 12 | $0.12 | 2 s minimum; ProRes/PNG output +5 credits/s |
| Gen-4 Turbo | 5 | $0.05 | |
| Aleph 2.0 (video-to-video edit) | 28 | $0.28 | 56-credit minimum. The older Gen-4 Aleph was 15 credits/s. |
| Veo 3.1 via Runway | 40 with audio / 20 without | $0.40 / $0.20 | The models page instead says "from $0.15/s". Unresolved. |
| Act-Two (performance capture) | 5 | $0.05 | 3 s minimum (15 credits); up to 30 s. The models page says "from $0.10/s". The pricing page figure is used here. |

- ESTIMATED effective app cost for Gen-4.5: Standard monthly $0.288/s; Pro monthly $0.187/s; Max monthly $0.12/s (same as the API).
- Clip length: around 10 s for Gen-4.5. One guide says up to 16 s for Gen-4 in a single pass. (SOURCED-3P; no official figure found)
- Commercial use: paid plans include commercial use, and Runway's ToS assigns output to the user. **Not re-verified this session.**

### 1.6 Luma (Dream Machine / Ray3)

| Plan | Monthly | Annual | Credits / month | Commercial | Label / source |
|---|---|---|---|---|---|
| Plus | $30 | $300/yr | 10,000 | Yes ("all plans include commercial use") | SOURCED-OFFICIAL https://lumalabs.ai/pricing , https://lumalabs.ai/llm-info |
| Pro | $90 | – | 40,000 | Yes | SOURCED-OFFICIAL |
| Ultra | $300 | – | 150,000 | Yes | SOURCED-OFFICIAL |

Older Luma help pages list Lite / Plus / Unlimited at $9.99 / $29.99 / $94.99, and say commercial use only applies on Plus and higher. Those pages are stale (SOURCED-OFFICIAL, outdated: https://lumalabs.ai/learning-hub/licensing).

- Ray3.14 credit rates: Draft 4 credits/s, 540p 10/s, 720p 20/s, 1080p 80/s. (SOURCED-3P https://www.screenweaver.ai/blog/luma-dream-machine-review-2026)
- ESTIMATED on Plus ($0.003/credit): 720p ≈ $0.06/s, 1080p ≈ $0.24/s.
- Luma API (Ray3.2, per 5 s clip): $0.15 at 540p, $0.30 at 720p, $1.20 at 1080p (≈ $0.24/s). HDR costs 2x and HDR+EXR 3x. (SOURCED-3P https://www.eesel.ai/blog/luma-ai-pricing)

### 1.7 MiniMax Hailuo

API pay-as-you-go (SOURCED-OFFICIAL https://platform.minimax.io/docs/guides/pricing-video):

| Model | 768P 6 s | 768P 10 s | 1080P 6 s | 512P 6 s / 10 s |
|---|---|---|---|---|
| Hailuo 2.3 | $0.28 | $0.56 | $0.49 | – |
| Hailuo 2.3-Fast | $0.19 | $0.32 | $0.33 | – |
| Hailuo-02 | $0.28 | $0.56 | $0.49 | $0.10 / $0.15 |

- ESTIMATED: Hailuo 2.3 at 1080p ≈ $0.082/s and at 768p ≈ $0.047/s. This is the cheapest mainstream API per second.
- A newer MiniMax-H3 is reported at $0.08/s for 768p. (SOURCED-3P https://framesurfer.com/blogs/hailuo-ai-video; unverified)
- Consumer plans conflict: Standard ~$9.99 to $10.50 for ~1,000 credits; Pro $34.99 to $38 for 4,500 credits; Master $89 for 10,500; Max $216 for 27,000. Hailuo 2.3 costs 25 credits (6 s, 768p) or 80 credits (6 s, 1080p). (SOURCED-3P https://www.atlascloud.ai/blog/tips/hailuo-ai-pricing-cost, https://diyai.io/ai-tools/video-generation/hailuo-ai-pricing/)

### 1.8 ByteDance Seedance (BytePlus direct, fal, Replicate)

| Route | Model | 480p | 720p | 1080p | 4K | Label / source |
|---|---|---|---|---|---|---|
| BytePlus ModelArk (token-billed: $7/M tokens at 480/720p, $7.70 at 1080p, $4 at 4K) | Seedance 2.0 | ~$0.07/s | ~$0.15/s | ~$0.37/s | ~$0.78/s | SOURCED-3P https://argolink.io/en/blog/seedance-2-0-api-pricing ; https://anglr.co/ai-video-pricing/seedance |
| BytePlus example | Seedance 2.0, 5 s 720p | | $0.76/clip ($0.84 with a 2 to 4 s reference video) | | | SOURCED-3P quoting BytePlus |
| BytePlus | Seedance 2.0 Fast / Mini | $0.06 / $0.04 | $0.12 / $0.08 | | | SOURCED-3P |
| fal.ai | Seedance 2.0 standard | | $0.3034/s (T2V), $0.3024/s (I2V) | $0.682/s | | SOURCED-OFFICIAL (fal pages via search) https://fal.ai/learn/tools/seedance-2-0-vs-kling-3-0 |
| fal.ai | Seedance 2.0 fast | | $0.2419/s | | | SOURCED-OFFICIAL (same) |
| Replicate | Seedance 2.5 | $0.1028 | $0.2312 | | | SOURCED-OFFICIAL (cited in Higgsfield blog; unit assumed per second) |

- Clip length: Seedance 2.0 up to 15 s; Seedance 2.5 4 to 30 s. (SOURCED-3P)
- Note: fal's Seedance 2.0 720p price is about **2x BytePlus direct**. BytePlus needs a business account.

### 1.9 fal.ai and Replicate: per-second summary

fal.ai (SOURCED-OFFICIAL via search; fal model/learn pages, e.g. https://fal.ai/models/fal-ai/veo3.1, https://fal.ai/learn/tools/seedance-2-0-vs-kling-3-0):

| Model | Price |
|---|---|
| Veo 3.1 Standard | $0.20/s no audio, $0.40/s with audio (720p/1080p); 4K higher |
| Veo 3.1 Fast | $0.10/s no audio, $0.15/s with audio |
| Veo 3.1 Lite | $0.03/s silent, $0.05/s with audio (720p) |
| Kling 3.0 Pro | $0.112/s audio off, $0.168/s audio on, $0.196/s with voice control; with elements $0.224 / $0.336 |
| Kling 3.0 Standard | $0.084/s |
| Kling O3 4K | $0.42/s |
| Seedance 2.0 | $0.30/s 720p, $0.68/s 1080p; Fast $0.24/s |
| Wan 3.0 | $0.05/s 480p, $0.10/s 720p, $0.20/s 1080p |
| Wan 2.7 | $0.10/s 720p, $0.15/s 1080p |
| sync lipsync v2 Pro | $5/min (~$0.083/s) |

Replicate (SOURCED-OFFICIAL via search; https://replicate.com/kwaivgi/kling-v4.0, https://replicate.com/pricing):

| Model | Price |
|---|---|
| Kling 4.0 (text/image input) | $0.157/s 720p, $0.235/s 1080p |
| Kling 4.0 (video input) | $0.094/s 720p, $0.141/s 1080p (billed seconds include the input length) |
| Seedance 2.5 | $0.1028 (480p), $0.2312 (720p), per second (assumed) |
| Veo 3 (old snapshot, ~520 days) | $6 per 8 s ($0.75/s); Veo 3 Fast $3.20 per 8 s. **Stale.** Current Veo 3.1 price on Replicate not found. |

Commercial use on fal and Replicate follows each model provider's license. Kling, Veo and Seedance outputs are generally commercial-OK on paid API use. **Not verified per model this session.**

---

## 2. Lip-sync and talking characters

| Tool | Plan / unit | Price | What it buys | Commercial | Label / source |
|---|---|---|---|---|---|
| **Hedra** | Basic | $15/mo ($24 "billed yearly" figure also shown; tier mapping unclear) | 1,500 credits | Yes (paid plans; no watermark) | SOURCED-OFFICIAL https://www.hedra.com/plans |
| | Creator | $30/mo | 5,400 credits; can buy extra | Yes | SOURCED-OFFICIAL |
| | Professional | $75/mo | 14,400 credits | Yes | SOURCED-OFFICIAL |
| | Free | $0 | watermarked | **Non-commercial** | SOURCED-OFFICIAL https://hedra.com/uses/ai-character-generator |
| | Character-3 rate | 6 credits/s (another source says 7/s at 720p) | Basic ≈ 250 s/month | | SOURCED-3P https://usagepricing.com/blueprint/hedra |
| | ESTIMATED $/s | ≈ $0.06/s (Basic), ≈ $0.033/s (Creator), ≈ $0.031/s (Professional) | | | ESTIMATED (plan price ÷ credits × 6) |
| **Sync.so** | lipsync-2-pro | $0.067 to $0.083/s (billed per frame; equivalent at 25 fps) | | All paid plans include API (per docs) | SOURCED-OFFICIAL https://sync.so/docs/billing |
| | Plans | Hobbyist $5/mo, Creator $19/mo, Growth $49/mo, Scale $249/mo, plus usage ($0.05 to $0.04/s for standard lipsync) | | Replicate says lipsync-2-pro via API needs Scale | SOURCED-3P https://freedom251.com/apps/sync-labs/ |
| | Free | 3 generations/month, ≤ 20 s | | | SOURCED-OFFICIAL |
| | Resellers | fal $5/min Pro; WaveSpeed $0.08/s | | | SOURCED-3P |
| **HeyGen** | Creator | $29/mo ($24 annual) | 600 credits, 1080p | Yes on paid | SOURCED-3P https://www.lilachbullock.com/heygen-pricing/ |
| | Pro | from $49/mo | 1,000 credits (tiers up to 100,000); 4K | Yes | SOURCED-OFFICIAL https://help.heygen.com/en/articles/15125761-heygen-credit-based-pricing-explained |
| | Business | $149/mo + $20/seat | 1,500 credits, videos up to 60 min | Yes | SOURCED-3P |
| | API | separate prepaid USD wallet (from $5). Avatar IV ≈ 20 credits/min (3P estimate). **Official per-minute rate not found.** | | | SOURCED-3P https://www.arcade.software/post/heygen-pricing |
| **Runway Act-Two** | per second | 5 credits/s = $0.05/s on API; 3 s minimum; up to 30 s; needs Standard plan or higher | Drives a character image/video from a filmed performance | Paid plans | SOURCED-OFFICIAL https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two |
| **Kling native lip-sync** | Kling VIDEO 3.0 Omni has native audio and lip sync; voice control +2 credits/s in the app; $0.196/s on fal | | | | SOURCED-OFFICIAL https://klingai.com/blog/kling-video-3-omni-native-lip-sync-audio-guide ; fal |

For dialogue scenes, the cheapest routes are Hedra Character-3 (~$0.03/s on Creator+) and Act-Two (performance capture, $0.05/s). Kling 3.0 Omni or Veo 3.1 with native audio can produce speaking characters directly, which may remove the separate lip-sync pass. ESTIMATED.

---

## 3. Image generation (keyframes, character sheets, thumbnails)

| Tool | Plan / model | Price | Quota / unit | Commercial | Label / source |
|---|---|---|---|---|---|
| **Midjourney** | Basic / Standard / Pro / Mega | $10 / $30 / $60 / $120 per month; 20% off annual | Fast GPU ≈ 3.3 / 15 / 30 / 60 h; extra Fast hour $4; Relax unlimited on Standard and higher | Paid plans commercial. Companies over $1M/yr revenue need Pro/Mega (**from memory, not verified**). No API. | Prices SOURCED-OFFICIAL https://docs.midjourney.com/docs/plans ; GPU hours SOURCED-3P https://www.eesel.ai/en/blog/midjourney-pricing |
| | Video | Uses Fast time heavily. One guide says ~34 HD video batches exhaust Standard's 15 h. | | | SOURCED-3P |
| **FLUX (BFL API)** | FLUX.2 [pro] | $0.03 first MP + $0.015 per extra MP (edit from $0.045/MP) | 1 credit = $0.01; resolution rounds up | Commercial on API | SOURCED-OFFICIAL https://bfl.ai/pricing , https://docs.bfl.ai/quick_start/pricing |
| | FLUX.2 [flex] | $0.05/MP (edit $0.10/MP) | | | SOURCED-OFFICIAL https://help.bfl.ai/articles/7986977817 |
| | FLUX.2 [max] | from $0.07/image | | | SOURCED-3P |
| | FLUX 3 | exists. Per-image price not found ($0.041 at 768² reported by one 3P). | | | SOURCED-3P, unverified |
| **Ideogram** | Plus | $20/mo monthly, $15/mo annual | 2,400 credits | Paid = commercial (not verified) | SOURCED-OFFICIAL https://docs.ideogram.ai/plans-and-pricing/available-plans |
| | Pro | $60/mo monthly, $42/mo annual | 7,500 credits; slow queue after credits run out | | SOURCED-OFFICIAL https://ideogram.ai/pricing |
| | Credits per image (3.0) | Turbo 3, Default 6, Quality 9 | | | SOURCED-OFFICIAL |
| | API | 1¢/credit; ≈ $0.03 / $0.06 / $0.10 per image (Turbo / Default / Quality); 4.0 and 4.5 have their own rates | | | SOURCED-OFFICIAL https://ideogram.ai/features/api-pricing ; per-image SOURCED-3P |
| **OpenAI gpt-image** (1024×1024, per image, output only) | gpt-image-2 | low $0.006 / medium $0.053 / high $0.211 | plus input tokens | Commercial on API | SOURCED-3P https://www.aifreeapi.com/en/posts/openai-image-generation-api-pricing (OpenAI page unreachable) |
| | gpt-image-1.5 (deprecated) | $0.009 / $0.034 / $0.133 | | | SOURCED-3P |
| | gpt-image-1 | $0.011 / $0.042 / $0.167 | | | SOURCED-3P |
| | gpt-image-1-mini | $0.005 / $0.011 / $0.036 | | | SOURCED-3P |
| | "GPT Image 2.5" | reported ~$0.013 medium | | | SOURCED-3P, **unverified** |
| **Google Gemini image** | Nano Banana Pro (gemini-3-pro-image) | $0.134 per 1K or 2K image; $0.24 per 4K ($120/M output tokens; 1,120 tokens for 1K/2K, 2,000 for 4K) | Thinking tokens billed extra. Users report real 4K cost ≈ $0.23. | Commercial on paid API | SOURCED-OFFICIAL https://ai.google.dev/gemini-api/docs/pricing ; forum https://discuss.ai.google.dev/t/…/121299 |
| | Nano Banana 2 (Gemini 3.1 Flash Image) | $0.045 (0.5K), $0.067 (1K), $0.101 (2K), $0.151 (4K) | | | SOURCED-OFFICIAL (same) |
| | Nano Banana 2.1 | $0.0336 (1K), $0.0504 (2K), $0.113 (4K); batch output half price | | | SOURCED-OFFICIAL https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1 |
| | Nano Banana 3 | newly announced; ~$0.034 at 1K (same as 2.1); 2K/4K price not found | | | SOURCED-OFFICIAL https://cloud.google.com/blog/products/ai-machine-learning/announcing-nano-banana-3 |
| | Imagen 4 Fast / Std / Ultra | $0.02 / $0.04 / $0.06 | **Deprecated; shutdown 2026-08-17** | | SOURCED-OFFICIAL |

---

## 4. Voice

### 4.1 ElevenLabs

Plans (SOURCED-OFFICIAL https://elevenlabs.io/pricing; credit counts agree across 3P sources such as https://www.gradually.ai/en/elevenlabs-pricing/):

| Plan | Monthly | Credits / month | Key features | Commercial |
|---|---|---|---|---|
| Free | $0 | 10,000 | Voice Design included | **No.** Attribution required. |
| Starter | $6 | 30,000 | Instant Voice Cloning | Yes |
| Creator | $22 | 121,000 | Professional Voice Cloning; extra-minute overage ~$0.18 | Yes |
| Pro | $99 | 600,000 | overage ~$0.17/min | Yes |
| Scale | $299 | 1,800,000 (3 seats) | | Yes |
| Business | $990 | 6,000,000 | | Yes |

- What a credit buys: TTS ≈ 1 credit per character. (SOURCED-3P https://www.cartesia.ai/learn/elevenlabs-pricing; Flash/Turbo models may cost less per character. Unverified.) ESTIMATED: Creator's 121k chars ≈ 2.2 h of narration at ~900 chars/min.
- ElevenLabs API pay-as-you-go (SOURCED-OFFICIAL https://elevenlabs.io/pricing/api):

| API product | Price |
|---|---|
| TTS: Eleven v4, v3, Multilingual v2 | $0.08 per 1K characters |
| TTS: v4 Turbo, v3 Conversational, Flash/Turbo | $0.04 per 1K characters |
| Eleven Music | $0.15 per minute (+ $1.50 per finetune) |
| Sound effects | $0.12 per minute (FAQ); the API overview also says "per generation" |
| Dubbing v2 | $2.20 per source minute per target language |
| Dubbing v1 | $0.33/min with watermark, $0.50/min without |

Another ElevenLabs page lists $0.05 (Flash) and $0.10 (Multilingual) per 1K. That may be an older figure.

### 4.2 Alternatives

| Tool | Plan / unit | Price | Label / source |
|---|---|---|---|
| **Cartesia (Sonic)** | Pro | $5/mo, 100K credits | SOURCED-3P https://www.cekura.ai/blogs/cartesia-pricing ; official https://cartesia.ai/pricing not readable |
| | Startup | $49/mo ($39 annual), 1.25M credits | SOURCED-3P |
| | Scale | $299/mo, 8M credits | SOURCED-3P |
| | Usage | 1 credit/char (~750 to 800 credits per audio minute); Pro voice clone ~1.5 credits/char; overage $65 / $45 / $38 per M credits | SOURCED-OFFICIAL https://docs.cartesia.ai/pricing.md (via search) |
| **OpenAI TTS** | tts-1 | $15 per 1M characters | SOURCED-OFFICIAL https://developers.openai.com/api/docs/models/tts-1 |
| | tts-1-hd | $30 per 1M characters | SOURCED-OFFICIAL https://developers.openai.com/api/docs/models/tts-1-hd |
| | gpt-4o-mini-tts | $0.60/M text input tokens, $12/M audio output tokens (≈ $0.015/min, 3P estimate) | SOURCED-OFFICIAL https://developers.openai.com/api/docs/models/gpt-4o-mini-tts |

ESTIMATED: a 20-minute episode script of ~18,000 characters costs about $1.44 on ElevenLabs API Multilingual v2 or v3, $0.27 on tts-1, and ~$0.30 on gpt-4o-mini-tts. Voice cost is negligible next to video cost.

---

## 5. Music and SFX

| Tool | Plan | Price | Quota | Commercial rights | Label / source |
|---|---|---|---|---|---|
| **Suno** | Free | $0 | daily credits | **Non-commercial** | SOURCED-3P https://dynamoi.com/learn/ai-music-distribution/suno-commercial-rights-explained |
| | Pro | $10/mo ($8 annual) | 2,500 credits (~500 songs); reported cap of 20 downloads/month | Yes, for songs made while subscribed. Terms since 2026-09-03 require a permitted download through Suno. | SOURCED-3P (several sources agree on price; download caps from one source) |
| | Premier | $30/mo ($24 annual) | 10,000 credits (~2,000 songs); 60 downloads/month (no cap inside Suno Studio); Suno Studio | Same rights as Pro | SOURCED-3P |
| **Udio** | Free / Standard / Pro | $0 / $10 ($8 annual) / $30 ($24 annual) | credits | **No downloads on any plan; terms bar commercial use.** Not viable for YouTube. | SOURCED-3P https://www.eesel.ai/blog/udio-pricing , https://sunowatermark.com/blog/udio-review-2026/ |
| **ElevenLabs Music & SFX** | Included in ElevenLabs plan credits (paid plans = commercial) | API: Music $0.15/min; SFX $0.12/min | | Paid plans commercial | SOURCED-OFFICIAL https://elevenlabs.io/pricing/api |
| **Epidemic Sound** | Creator | $9.99/mo annual, $19.99 monthly | Unlimited library; covers personal channels | Personal or monetized creator channels (verify). Ads need Pro. | SOURCED-3P https://www.freevisuals.net/post/artlist-vs-epidemic-sound-2026-the-definitive-guide-for-video-creators ; ads rule SOURCED-OFFICIAL https://www.epidemicsound.com/pricing/?plans=creators |
| | Pro | $16.99/mo annual, $30 monthly | | Commercial and client work | SOURCED-3P |
| **Artlist** | Music & SFX Social | $9.99/mo annual, $14.99 monthly | | Personal channels only | SOURCED-3P https://www.sirency.com/blog/epidemic-sound-vs-artlist |
| | Pro | $24.92/mo annual ($16.58 music-only) | | Commercial; license survives cancellation for published content | SOURCED-3P |

The Suno Warner Music settlement or deal was **not found in search results**. Its effect on rights could not be confirmed.

---

## 6. Editing and finishing

| Tool | Plan | Price | Quota / notes | Label / source |
|---|---|---|---|---|
| **Descript** | Hobbyist | $24/mo, or $16/mo annual | 10 media hours, 400 AI credits; no top-ups | SOURCED-3P https://www.withorb.com/pricing-atlas/descript ; https://dev.to/techsifted/descript-pricing-2026-… |
| | Creator | $35/mo, or $24/mo annual | 30 h, 800 AI credits; up to 3 seats | SOURCED-3P |
| | Business | $65/mo, or $50/mo annual | 40 h, 1,500 AI credits; up to 5 seats | SOURCED-3P |
| **CapCut Pro** | Pro | $19.99/mo; $179.99/yr (web, US) | "Full commercial license" on Pro; check music track categories | SOURCED-3P https://www.gamsgo.com/en/blog/capcut-pricing ; official https://www.capcut.com/help/how-much-does-capcut-pro-cost not readable |
| **Adobe Creative Cloud Pro** | All apps | $69.99/mo list (monthly); a $34.99/mo figure also appears (meaning unclear) | Unlimited "standard" generations. Premium features use credits (e.g. Generative Extend 125 credits/s). | SOURCED-OFFICIAL https://www.adobe.com/za/creativecloud/pro.html (search snippet), conflicting |
| | Premiere Pro single app | **Not found.** Historically $22.99/mo annual. | | ESTIMATED (prior list price; verify) |
| | Firefly Pro | $19.99/mo, 4,000 credits | | SOURCED-OFFICIAL (Adobe merch card via search) |
| **DaVinci Resolve Studio** | Perpetual | **$295 one-time** (seen at $236 during a 20%-off sale) | Free version also available | SOURCED-3P (consistent across https://fluxnote.io/guides/davinci-resolve-pricing-guide-2026 and others) |
| **Topaz Video** (upscaling) | Personal | $59/mo no commitment; $39/mo on annual commitment; $299/yr upfront | Subscription-only since Oct 2025 | SOURCED-OFFICIAL https://www.topazlabs.com/pricing |
| | Pro | $74/mo (12-month commitment); $699/yr | Commercial use with no revenue threshold | SOURCED-OFFICIAL |
| | Topaz Studio (all apps) | Personal $69/mo or $399/yr; Pro $75/mo or $799/yr (600 cloud video credits) | | SOURCED-OFFICIAL https://www.topazlabs.com/studio-pro |
| **Shotstack** (render API) | Free | 20 min video + 100 images/month (watermarked/dev) | | SOURCED-OFFICIAL https://shotstack.io/learn/introducing-subscriptions/ |
| | Subscription | from $39/mo for 200 credits (1 credit = 1 rendered minute ≈ $0.20/min); overage +30% | | SOURCED-3P https://apis.io/plans/shotstack/shotstack-plans-pricing/ |
| | Pay-as-you-go | $0.30 per rendered minute | | SOURCED-3P |
| **Creatomate** (render API) | Essential | $54/mo monthly, $45/mo annual; 2,000 credits | ~14 credits per minute of 720p25 video; 1 credit per image | SOURCED-3P https://orshot.com/blog/creatomate-api-alternative ; https://www.wireflow.ai/blog/creatomate-pricing |
| | Growth / Beyond | $99 to $119 / $249 to $299 per month | Beyond 50k to 200k credits | SOURCED-3P |
| **Remotion** (React video, self-render) | Free | Individuals and companies of ≤ 3 people | | SOURCED-OFFICIAL https://www.remotion.dev/docs/license/pricing |
| | Remotion for Creators | $25 / seat / month, no minimum | | SOURCED-OFFICIAL |
| | Remotion for Automators | $0.01 per render, $100/mo minimum | Rendering infrastructure (e.g. Lambda) billed separately | SOURCED-OFFICIAL |
| | Enterprise | same rates, $500/mo minimum | | SOURCED-OFFICIAL |

ESTIMATED: a studio of 3 or fewer people qualifies for **free Remotion**, which makes it the cheapest agent-driven assembly and render path (cost is compute only).

---

## 7. Automation, orchestration, hosting and storage

| Tool | Plan | Price | Quota | Label / source |
|---|---|---|---|---|
| **n8n Cloud** | Starter | €24/mo monthly, €20/mo annual | 2,500 executions | SOURCED-OFFICIAL https://n8n.io/pricing (via search) + 3P |
| | Pro | €60/mo monthly, €50/mo annual | 10,000 executions (50k tier available) | SOURCED-OFFICIAL / 3P |
| | Business | €667/mo annual (self-hosted license) | ~40,000 executions | SOURCED-3P |
| | Community Edition | **Free** to self-host | unlimited executions (you pay hosting) | SOURCED-OFFICIAL / 3P |
| **Make** | Free | $0 | 1,000 credits/mo, 2 active scenarios | SOURCED-3P https://zapier.com/blog/make-com-pricing/ |
| | Core | ~$10.59/mo annual to $16/mo monthly | 10,000 credits | SOURCED-3P |
| | Pro / Teams | ~$21 / ~$38 per month | | SOURCED-3P https://www.activepieces.com/blog/comparing-make-com-pricing-2026-plans-and-real-costs |
| **Zapier** | Free | $0 | 100 tasks/mo | SOURCED-OFFICIAL (zapier.com blog) |
| | Professional | $29.99/mo, or $19.99/mo annual | 750 tasks | SOURCED-OFFICIAL https://zapier.com/blog/zapier-pricing/ |
| | Team | not reliably found | | – |
| **Render** | Workspace | Hobby $0; Pro $25/mo; Scale $499/mo | | SOURCED-3P https://www.activepieces.com/blog/render-pricing-2026-free-tier-workers-total-cost.md |
| | Web service / worker Starter | $7/mo (512 MB, 0.5 CPU) | | SOURCED-3P (render.com/pricing not readable) |
| | Standard | $25/mo (2 GB, 1 CPU) | bandwidth overage reported $0.15/GB | SOURCED-3P |
| **Hetzner VPS** | CX23 (2 vCPU, 4 GB; replaced CX22) | €5.49/mo ex VAT (+ €0.50 IPv4) after the 2026-06-15 price rise | availability intermittent in Oct 2026 | SOURCED-3P https://www.bitdoze.com/hetzner-cloud-review/ ; official https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/ |
| **Cloudflare R2** | Standard / Infrequent Access | $0.015 / $0.010 per GB-month; **egress free**; Class A $4.50/M ops, Class B $0.36/M | 10 GB free tier (not re-verified) | SOURCED-3P quoting Cloudflare docs https://leanopstech-web.pages.dev/blog/cloudflare-r2-pricing-2026/ |
| **Backblaze B2** | Pay-as-you-go | $6.95/TB-month (rose from $6.00 in Mar 2026, reported); first 10 GB free; egress free up to 3x stored, then $0.01/GB; API calls free | | SOURCED-3P https://hackceleration.com/labs/pricing-index/object-storage-pricing |
| **Dropbox** | Plus (2 TB) | $11.99/mo, or $9.99/mo annual | 1 user | SOURCED-3P https://blog.internxt.com/dropbox-pricing/ |
| | Essentials (3 TB) | ~$18/mo annual, $22 monthly (sources conflict: $16.58 to $19.99) | | SOURCED-3P |
| | Business | $15/user/mo annual, $18 monthly; minimum 3 users | pooled storage | SOURCED-3P |
| **vidIQ** | Boost | $19/mo or $199/yr | 1 channel (US list) | SOURCED-OFFICIAL https://vidiq.com/fr/plans/ |
| | Max | $49/mo or $468/yr | | SOURCED-OFFICIAL |
| **TubeBuddy** | Pro / Legend | Conflicting: ~$3 to $12/mo Pro, ~$27/mo Legend annual; 50% off for channels under 1k subs | | SOURCED-3P https://1of10.com/blog/tubebuddy-pricing-review/ (unreliable) |

ESTIMATED storage need: one 20-minute 1080p master (~10 to 20 GB ProRes or ~3 GB H.264) plus generations at ~3x is roughly 50 to 100 GB per episode. 1 TB on B2 costs about $7/month. On R2 it costs about $15/month with free egress.

---

## 8. Claude (Anthropic)

### 8.1 API (SOURCED-FETCH https://platform.claude.com/docs/en/about-claude/pricing, read 2026-12-09)

| Model | Input $/MTok | 5-min cache write | 1-h cache write | Cache hit | Output $/MTok | Batch in / out |
|---|---|---|---|---|---|---|
| Claude Fable 5.2 | $8 | $10 | $16 | $0.20 | $40 | $4 / $20 |
| Claude Opus 5.5 | $4 | $5 | $8 | $0.20 (0.05x) | $20 | $2 / $10 |
| Claude Opus 5 / 4.8 / 4.7 / 4.6 / 4.5 | $5 | $6.25 | $10 | $0.50 | $25 | $2.50 / $12.50 |
| Claude Sonnet 5.5 | $2 | $2.50 | $4 | $0.10 (0.05x) | $10 | $1 / $5 |
| Claude Sonnet 5 | $2 | $2.50 | $4 | $0.20 | $10 | $1 / $5 |
| Claude Sonnet 4.6 | $3 | $3.75 | $6 | $0.30 | $15 | $1.50 / $7.50 |
| Claude Haiku 5.5 (prompt ≤ 100k tokens) | $0.10 | $0.125 | $0.20 | $0.01 | $0.50 | $0.05 / $0.25 |
| Claude Haiku 5.5 (prompt > 100k tokens) | $0.50 | $0.625 | $1 | $0.05 | $2.50 | $0.25 / $1.25 |
| Claude Haiku 4.5 | $1 | $1.25 | $2 | $0.10 | $5 | $0.50 / $2.50 |

Modifiers (SOURCED-FETCH, same page):
- Batch API: 50% off input and output. Stacks with caching.
- Cache multipliers: 5-minute write 1.25x, 1-hour write 2x, read 0.1x on most models (0.05x on Opus/Sonnet 5.5; 0.025x on Fable/Mythos 5.1 and 5.2).
- 1M-token context at standard price for 4.6+ models (except Haiku 5.5, which has the 100k tier).
- US-only inference (`inference_geo: "us"`) costs 1.1x.
- Fast mode: Opus 5.5 at $8 / $40.
- Web search costs $10 per 1,000 searches. Web fetch has no extra charge.
- Managed Agents runtime costs $0.08 per session-hour.
- Claude 4.7+ models use a tokenizer that produces ~30% more tokens for the same text.
- Mythos models have limited availability.

### 8.2 Subscriptions (SOURCED-FETCH https://claude.com/pricing, read 2026-12-09)

| Plan | Price | Usage | Monthly API credits included |
|---|---|---|---|
| Free | $0 | limited | – |
| Pro | $20 monthly; $17/mo annual ($200 upfront) | more than Free | – |
| Max (formerly "Max 5x") | $100/mo | 5x Pro | $100 |
| Ultra (formerly "Max 20x", renamed 2026-10-30) | $200/mo | 10x Pro per week; no 5-hour limit (verified accounts) | $200 |
| Team Standard / Premium seat | $25 / $125 monthly; $20 / $100 annual | | up to $500 pooled |
| Enterprise | $20/seat/mo + usage at API rates; 20-seat minimum, annual | | – |

ESTIMATED: Max ($100) includes $100/month of API credit, so for an agentic pipeline it effectively pays for itself if API usage is at least that much.

---

## 9. Failure and discard rates, and clip lengths

### 9.1 Generations per usable clip (no rigorous published study found)

| Finding | Figure | Label / source |
|---|---|---|
| invideo FAQ: share of generated clips that make the final cut | ~25%; plan for ~3 generations per usable shot; example: 164 clips generated, 41 used | SOURCED-3P (vendor FAQ, anecdotal) https://invideo.io/faq/what-percentage-of-ai-generated-video-clips-are-actually/ |
| Same source: horror short film | ~400 video generations; ~4.4 generations per second of finished film | SOURCED-3P (same) |
| Practitioner guides (Runway Gen:48 context) | "assume 2 to 4 takes per usable shot"; "keeping 1 in 3 is decent on demanding shots"; "plan 5 to 10 generations per usable shot" | SOURCED-3P https://www.screenweaver.ai/runway-gen-48 and related guides |
| Kling cost guide | assumes ~3 iterations per 10 s 1080p clip (~360 credits) | SOURCED-3P https://www.cloudzero.com/blog/kling-ai-pricing/ |
| Academic | Map2Video (UIST '26) surveyed 34 filmmakers. It reports consistency and camera-control problems qualitatively, with no yield rate. | SOURCED-3P https://arxiv.org/html/2512.17883 |
| Vibedex filmmaker survey (June 2026, n=11) | tool choice only (Seedance 2.0 most-used); no yield data | SOURCED-3P https://vibedex.ai/blog/the-ai-filmmaking-report |

**ESTIMATED planning assumption:**
- Simple establishing or atmospheric shots (seas, ships, landscapes): about 2x generations per usable clip.
- Character action with consistency requirements: 3 to 5x.
- Dialogue or complex multi-character fights (e.g. Cyclops, Scylla): 5 to 10x.
- Use a **blended 4x** for budgeting. Wasted seconds also include drafts generated at lower tiers (Fast or Lite) before the final render.

### 9.2 Typical clip length per generation

| Model | Seconds per generation | Label / source |
|---|---|---|
| Veo 3.1 (all tiers) | 4 / 6 / 8 s; extend +7 s per step up to 148 s | SOURCED-3P https://wavespeed.ai/blog/ai-comparisons/kling-4-0-vs-veo-3-1-vs-seedance-2-5/ |
| Kling 3.0 | 3 to 15 s (older sources say 10 s) | SOURCED-3P |
| Kling 4.0 | up to 30 s native (headline) | SOURCED-3P https://www.atlascloud.ai/es/blog/tips/seedance-vs-kling-vs-sora-vs-veo |
| Seedance 2.0 / 2.5 | up to 15 s / 4 to 30 s | SOURCED-3P |
| Runway Gen-4.5 | ~10 s (Gen-4 up to 16 s single pass, per one guide) | SOURCED-3P |
| Hailuo 2.3 | 6 or 10 s | SOURCED-OFFICIAL (MiniMax price table) |
| Luma Ray3 | priced per 5 s clip | SOURCED-3P |
| Runway Act-Two | up to 30 s | SOURCED-OFFICIAL |
| Hedra Character-3 | billed per second; length limited by credits | SOURCED-OFFICIAL |

In practice, finished AI films cut shots to about 2 to 5 s on screen even when the model generates 8 to 15 s. ESTIMATED.

---

## 10. Cost per *usable* second: quick comparison (ESTIMATED)

Method: list price per generated second × 4 (blended generation multiplier, §9.1). 1080p with audio where available.

| Route | $/generated s | ≈ $/usable s (x4) | ≈ $ per finished 20-min episode (1,200 s), video only |
|---|---|---|---|
| Veo 3.1 Quality via Flow on AI Ultra $100 (credits fully used) | ~$0.125 | ~$0.50 | ~$600, but capped by 10k credits (= 100 Quality clips = 800 s/month) |
| Veo 3.1 Fast, Gemini API (1080p) | $0.12 | $0.48 | ~$576 |
| Veo 3.1 Standard, Gemini API | $0.40 | $1.60 | ~$1,920 |
| Kling 3.0 1080p + audio (fal or Kling API) | $0.168 | $0.67 | ~$806 |
| Kling 3.0 1080p + audio (Kling Pro app) | ~$0.13 | ~$0.52 | ~$624, but needs ~3,000 credits per 250 s |
| Seedance 2.0 1080p (BytePlus direct) | ~$0.37 | ~$1.48 | ~$1,776 |
| Seedance 2.0 720p (BytePlus direct) | ~$0.15 | ~$0.60 | ~$720 |
| Hailuo 2.3 1080p (MiniMax API) | ~$0.082 | ~$0.33 | ~$394 |
| Runway Gen-4.5 (API or Max) | $0.12 | $0.48 | ~$576 |
| Higgsfield Veo 3.1 720p (Plus) | ~$0.49 | ~$1.96 | ~$2,350 |
| Wan 3.0 1080p (fal) | $0.20 | $0.80 | ~$960 |

Notes:
- A realistic mixed pipeline (cheap model for drafts and atmosphere, premium for hero shots) would likely land at **$400 to $1,200 per 20-minute episode for video generation**. ESTIMATED.
- Voice adds under $5 per episode. Music adds $0 to $30/month on subscription. Images add ~$5 to $20 per episode.

---

## 11. Could not verify / gaps

1. **Direct vendor page access was blocked** for every vendor except Anthropic/Claude. All non-Anthropic figures come from the search index (official pages where possible, otherwise third-party). Re-check before purchase.
2. **The web-search budget ran out** before these lookups: Higgsfield's full current plan table (the pricing.md snapshot conflicts with blog posts); the official HeyGen API per-minute rate; Kling lip-sync credit cost; current Replicate Veo 3.1 price.
3. **Commercial-use clauses** were not read verbatim for Higgsfield, Kling, Runway, Midjourney (the $1M revenue rule is from memory), Ideogram, or the Gemini/Veo API.
4. **Veo 3.1 Fast/Quality in Flow** may have been retired on 2026-12-05 (one 3P report). Verify.
5. **Sora inside ChatGPT**: status is unresolved and probably discontinued.
6. **Adobe Premiere Pro single-app price** was not found. CC Pro shows conflicting $69.99 and $34.99 figures.
7. **TubeBuddy** pricing is inconsistent across sources.
8. **Suno and Warner deal**: nothing found.
9. **Discard rates**: no rigorous study exists. The best data is one vendor FAQ (25% keep rate) plus practitioner rules of thumb.
