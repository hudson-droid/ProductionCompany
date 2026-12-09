"""Odyssey Studio cost and revenue model.

Run:  python3 models/cost_model.py  > docs/02-COST-MODEL.md

Every input is labeled SOURCED (see research/ai-tool-pricing.md and
research/market-and-styles.md for URLs, accessed 2026-12-09) or ESTIMATED.
Change an input here and re-run; the markdown report regenerates.
"""

from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# 1. Unit prices (USD)
# ---------------------------------------------------------------------------
P = {
    # Claude API, $ per million tokens. SOURCED: platform.claude.com pricing (fetched 2026-12-09)
    "opus_in": 4.00, "opus_out": 20.00, "opus_cache_read": 0.20,
    "sonnet_in": 2.00, "sonnet_out": 10.00, "sonnet_cache_read": 0.10,
    "haiku_in": 0.10, "haiku_out": 0.50, "haiku_cache_read": 0.01,
    "web_search_per_1k": 10.00,  # SOURCED
    # Video, $ per generated second, audio off (we make our own audio). SOURCED via fal.ai / vendor pages (search index)
    "veo31_fast_1080": 0.10,     # fal, no audio (Gemini API $0.12 with audio)
    "veo31_lite": 0.03,          # fal, silent 720p (drafts)
    "veo31_std": 0.20,           # fal, no audio
    "kling30_std": 0.084,        # fal
    "kling30_pro": 0.112,        # fal, audio off
    "hailuo23_1080": 0.082,      # MiniMax ($0.49 per 6 s)
    # Lip-sync, $ per second. SOURCED
    "lipsync": 0.05,             # Runway Act-Two API (Hedra Creator ~$0.033/s ESTIMATED from plan)
    # Images, $ per image. SOURCED (Gemini API, Nano Banana 2.1 at 1K/2K)
    "image": 0.05,
    # Voice, $ per 1,000 characters. SOURCED (ElevenLabs API v3/Multilingual)
    "voice_per_1k_chars": 0.08,
    "sfx_per_min": 0.12,         # SOURCED (ElevenLabs API)
}

# Blended video $/s by mix. ESTIMATED: shares of each model per style family.
MIXES = {
    "cinematic":  {"kling30_std": 0.5, "veo31_fast_1080": 0.3, "hailuo23_1080": 0.2},
    "nature":     {"veo31_fast_1080": 0.5, "kling30_std": 0.3, "veo31_std": 0.2},
    "stylized":   {"kling30_std": 0.6, "hailuo23_1080": 0.4},
    "action":     {"kling30_pro": 0.5, "veo31_std": 0.3, "veo31_fast_1080": 0.2},
    "dialogue":   {"kling30_pro": 0.6, "veo31_fast_1080": 0.4},
}


def blended_rate(mix):
    return sum(P[k] * share for k, share in mix.items())


# ---------------------------------------------------------------------------
# 2. Claude token budget per agent for a reference 15-minute episode
#    (input tokens, output tokens, model, share of input that is cache hits,
#     scales_with_runtime). All ESTIMATED; assumptions in the report.
# ---------------------------------------------------------------------------
AGENTS = [
    # name,                 in_tok,   out_tok, model,   cache, scales
    ("Showrunner",          400_000,  25_000, "opus",   0.70, False),
    ("Researcher",          250_000,  20_000, "sonnet", 0.50, False),
    ("Adaptation Writer",   180_000,  45_000, "opus",   0.50, True),
    ("Compliance Reviewer", 120_000,  10_000, "opus",   0.50, True),
    ("Storyboard Planner",  120_000,  40_000, "sonnet", 0.50, True),
    ("Visual Generation",   600_000,  90_000, "sonnet", 0.70, True),
    ("QC Inspector (frames)", 2_500_000, 60_000, "haiku", 0.20, True),
    ("QC Inspector (final)", 700_000, 25_000, "sonnet", 0.30, True),
    ("Voice & Audio",       100_000,  15_000, "haiku",  0.50, True),
    ("Music",                40_000,   5_000, "haiku",  0.50, False),
    ("Editor/Assembler",    250_000,  60_000, "sonnet", 0.60, True),
    ("Packaging",           120_000,  15_000, "sonnet", 0.50, False),
    ("Publisher",            40_000,   5_000, "haiku",  0.50, False),
    ("Analytics (share)",    60_000,   8_000, "sonnet", 0.50, False),
    ("Finance (share)",      30_000,   4_000, "haiku",  0.50, False),
]
AGENT_LOOP_OVERHEAD = 1.3   # ESTIMATED: tool-call loops, retries, re-reads
WEB_SEARCHES_PER_EP = 40    # ESTIMATED (Researcher + Compliance)


def agent_cost(in_tok, out_tok, model, cache, runtime_factor, scales):
    f = (runtime_factor if scales else 1.0) * AGENT_LOOP_OVERHEAD
    tin, tout = in_tok * f, out_tok * f
    fresh, cached = tin * (1 - cache), tin * cache
    cost = (fresh * P[f"{model}_in"] + cached * P[f"{model}_cache_read"] + tout * P[f"{model}_out"]) / 1e6
    return tin, tout, cost


def claude_cost_per_episode(runtime_min):
    rf = runtime_min / 15
    rows, total = [], 0.0
    for name, i, o, m, c, s in AGENTS:
        tin, tout, cost = agent_cost(i, o, m, c, rf, s)
        rows.append((name, m, tin, tout, cost))
        total += cost
    search = WEB_SEARCHES_PER_EP * P["web_search_per_1k"] / 1000
    total += search
    return rows, search, total


# ---------------------------------------------------------------------------
# 3. Style profiles (ESTIMATED unless noted)
# ---------------------------------------------------------------------------
@dataclass
class Style:
    key: str
    name: str
    runtime_min: float        # long-form episode length
    video_share: float        # share of runtime covered by AI video
    lipsync_share: float      # share of runtime with lip-synced dialogue
    attempts: float           # generations per usable clip (incl. failures)
    mix: str
    stills_per_min: float     # stills/graphics per minute of non-video runtime
    rpm: float                # long-form RPM, ESTIMATED from research/market-and-styles.md
    avd_min: float = 5.0      # average view duration, minutes (ESTIMATED)
    trim: float = 1.6         # generated seconds per on-screen second kept from a usable clip
    note: str = ""


STYLES = [
    Style("doc", "Scholarly cinematic documentary", 15, 0.50, 0.00, 2.5, "cinematic", 6, 7.0, avd_min=6.0,
          note="Narration-led; maps, artifacts, seascapes; no lip-sync"),
    Style("crime", "Myth true-crime case file", 20, 0.30, 0.00, 2.0, "cinematic", 5, 5.0, avd_min=8.0,
          note="Audio-first narration; evidence boards and moody stills"),
    Style("nature", "Nature-documentary narration", 10, 0.85, 0.00, 2.5, "nature", 4, 4.5, avd_min=4.0,
          note="Creatures, seas, landscapes; original narrator voice only"),
    Style("philo", "Philosophical dialogue (Socratic)", 12, 0.55, 0.40, 4.0, "dialogue", 4, 6.0, avd_min=5.0,
          note="Dialogue-driven: lip-synced two-hander scenes"),
    Style("comedy", "Irreverent animated comedy summary", 8, 0.60, 0.15, 3.5, "stylized", 8, 3.5, avd_min=4.0,
          note="Stylized limited animation; timing made in the edit"),
    Style("sketch", "Absurdist British sketch comedy (genre)", 10, 0.80, 0.35, 5.0, "action", 4, 3.0, avd_min=4.0,
          note="Effects-heavy, many characters, dialogue and sight gags"),
    Style("retro", "Retro 8/16-bit game", 6, 0.10, 0.00, 1.5, "stylized", 20, 2.5, avd_min=3.0,
          note="Pixel sprites animated in code (Remotion); little AI video"),
    Style("anime", "Anime action", 10, 0.80, 0.10, 5.0, "action", 4, 3.0, avd_min=4.0,
          note="Fights and effects drive retries"),
]


def episode_cost(s: Style):
    secs = s.runtime_min * 60
    video_s = secs * s.video_share
    gen_s = video_s * s.trim * s.attempts
    rate = blended_rate(MIXES[s.mix])
    video = gen_s * rate
    lip_s = secs * s.lipsync_share
    lipsync = lip_s * s.attempts * P["lipsync"]
    still_min = s.runtime_min * (1 - s.video_share)
    images = (still_min * s.stills_per_min * 3 + 30) * P["image"]   # 3 attempts per still + 30 reference/thumbnail images
    chars = s.runtime_min * 900 * 1.5                                 # ~150 wpm, 1.5x retakes
    voice = chars / 1000 * P["voice_per_1k_chars"]
    sfx = s.runtime_min * 0.5 * P["sfx_per_min"] * 3
    _, _, claude = claude_cost_per_episode(s.runtime_min)
    storage = 1.0                                                     # ESTIMATED ~70 GB on B2 at $6.95/TB, rounded up
    total = video + lipsync + images + voice + sfx + claude + storage
    return {
        "video": video, "lipsync": lipsync, "images": images, "voice": voice, "sfx": sfx,
        "claude": claude, "storage": storage, "total": total,
        "gen_s": gen_s, "rate": rate, "per_min": total / s.runtime_min,
        "gen_per_min": (video + lipsync + images) / s.runtime_min,
    }


# Shorts: cut from long-form masters, plus some native ones. ESTIMATED
SHORT_COST = 4.00   # ESTIMATED: ~20 s of new generation x 3 attempts at ~$0.09/s + Claude + voice

# ---------------------------------------------------------------------------
# 4. Fixed monthly costs (USD). SOURCED price, ESTIMATED choice of plan.
# ---------------------------------------------------------------------------
FIXED = [
    ("Claude Max plan (build + interactive agents; includes $100 API credit)", 100.00, "SOURCED claude.com/pricing"),
    ("Higgsfield Plus (model exploration, hero shots)", 59.00, "SOURCED higgsfield.ai (search index)"),
    ("ElevenLabs Creator (voice design, commercial rights)", 22.00, "SOURCED elevenlabs.io/pricing"),
    ("Suno Premier (score, commercial rights while subscribed)", 30.00, "SOURCED 3P"),
    ("vidIQ Boost (keyword and outlier research)", 19.00, "SOURCED vidiq.com"),
    ("Backblaze B2 storage, ~1 TB", 7.00, "SOURCED 3P ($6.95/TB)"),
    ("1Password (business vault for agent sign-ins)", 8.00, "ESTIMATED (not researched)"),
    ("Remotion + ffmpeg + DaVinci Resolve (already owned)", 0.00, "SOURCED free for teams of 3 or fewer; Resolve already owned"),
    ("Mac Mini power and internet", 0.00, "Existing"),
]
FIXED_SCALE = [  # added at 16+ episodes / month
    ("Upgrade Claude Max to Ultra", 100.00, "SOURCED ($200 vs $100)"),
    ("Upgrade ElevenLabs Creator to Pro", 77.00, "SOURCED ($99 vs $22)"),
    ("Topaz Video Personal (annual commit)", 39.00, "SOURCED topazlabs.com"),
    ("Render worker (Standard) for queued jobs", 25.00, "SOURCED 3P"),
]
ONE_TIME = [
    ("IP/media lawyer: launch review package (research range $3,000-12,000)", 6000.00, "ESTIMATED"),
    ("Trademark clearance and one US filing, 1 class", 2000.00, "SOURCED range $1,000-2,500 + ~$350/class"),
    ("Model bake-off credits (fal.ai top-up)", 300.00, "ESTIMATED"),
]


def fixed_monthly(eps_per_month):
    base = sum(x[1] for x in FIXED)
    if eps_per_month >= 16:
        base += sum(x[1] for x in FIXED_SCALE)
    return base


def monthly_cost(style: Style, eps, shorts_per_ep=4):
    ec = episode_cost(style)
    included_api_credit = 100.0 if eps < 16 else 200.0   # SOURCED: Max/Ultra include API credit equal to price
    claude_bill = max(0.0, eps * ec["claude"] - included_api_credit)
    variable = eps * (ec["total"] - ec["claude"]) + claude_bill + eps * shorts_per_ep * SHORT_COST
    return fixed_monthly(eps) + variable, variable


# ---------------------------------------------------------------------------
# 5. Revenue model (ESTIMATED; RPMs from research)
# ---------------------------------------------------------------------------
SCENARIOS = {
    # first-month long-form views, monthly growth months 2-12, monthly growth 13-24
    "Conservative": (1_500, 0.22, 0.08),
    "Base":         (3_000, 0.30, 0.12),
    "Upside":       (6_000, 0.40, 0.15),
}
SUBS_PER_1K_VIEWS = 8        # ESTIMATED conversion for education content
SPONSOR_CPM = 20.0           # SOURCED low end of $20-35 education CPM (Sponsorbloom)
SPONSOR_FILL = 0.35          # ESTIMATED share of long-form views carrying a sponsor once eligible
SPONSOR_MIN_MONTHLY_VIEWS = 40_000   # ESTIMATED threshold before sponsors buy
MEMBER_REV_PER_1K = 0.60     # ESTIMATED memberships/Patreon per 1k views after 500 subs
SHORTS_VIEWS_RATIO = 1.5     # ESTIMATED Shorts views per long-form view
SHORTS_RPM = 0.10            # SOURCED range $0.01-0.33; used low-mid
YPP_HOURS = 8000             # SOURCED new bar from Feb 1, 2027
EPS_PLAN = [4, 6, 6, 8, 8, 8, 8, 8, 8, 8, 8, 8, 10, 10, 10, 10, 12, 12, 12, 12, 12, 12, 12, 12]


def gated_eps(prev_views):
    """Recommended policy (ESTIMATED): raise output only when last month's views justify it."""
    if prev_views < 20_000:
        return 4
    if prev_views < 50_000:
        return 6
    if prev_views < 100_000:
        return 8
    return 12


def project(scenario, style: Style, gated=True):
    v0, g1, g2 = SCENARIOS[scenario]
    rows, cum_hours_window, subs, cum_cash = [], [], 0, 0.0
    ypp_month = None
    views = v0
    for m in range(1, 25):
        if m > 1:
            views *= 1 + (g1 if m <= 12 else g2)
        eps = gated_eps(views) if gated else EPS_PLAN[m - 1]
        hours = views * style.avd_min / 60
        cum_hours_window.append(hours)
        trailing_hours = sum(cum_hours_window[-12:])
        subs += views / 1000 * SUBS_PER_1K_VIEWS
        if ypp_month is None and subs >= 1000 and trailing_hours >= YPP_HOURS:
            ypp_month = m
        ads = views / 1000 * style.rpm if ypp_month and m > ypp_month else 0.0
        shorts = views * SHORTS_VIEWS_RATIO / 1000 * SHORTS_RPM if ypp_month and m > ypp_month else 0.0
        sponsor = views * SPONSOR_FILL / 1000 * SPONSOR_CPM if views >= SPONSOR_MIN_MONTHLY_VIEWS else 0.0
        members = views / 1000 * MEMBER_REV_PER_1K if subs >= 500 else 0.0
        revenue = ads + shorts + sponsor + members
        cost, _ = monthly_cost(style, eps)
        net = revenue - cost
        cum_cash += net
        rows.append((m, eps, views, subs, trailing_hours, revenue, cost, net, cum_cash))
    return rows, ypp_month


def money(x):
    return f"${x:,.0f}" if abs(x) >= 100 else f"${x:,.2f}"


# ---------------------------------------------------------------------------
# 6. Report
# ---------------------------------------------------------------------------
def main():
    out = []
    w = out.append
    w("# Cost Model (generated)\n")
    w("Generated by `models/cost_model.py`. Do not edit by hand: change the inputs in the script and re-run "
      "`python3 models/cost_model.py > docs/02-COST-MODEL.md`. Follows [00-GOVERNANCE.md](00-GOVERNANCE.md).\n")
    w("**Labels:** SOURCED = vendor or third-party page listed in `research/ai-tool-pricing.md` or "
      "`research/market-and-styles.md` (accessed 2026-12-09; most vendor pages were read through the search index, "
      "so re-check before buying). ESTIMATED = assumption made here, with reasoning.\n")

    w("## 1. Unit prices used (SOURCED)\n")
    w("| Item | Price | Unit |\n|---|---|---|")
    labels = {
        "opus_in": "Claude Opus 5.5 input", "opus_out": "Claude Opus 5.5 output", "opus_cache_read": "Claude Opus 5.5 cache hit",
        "sonnet_in": "Claude Sonnet 5.5 input", "sonnet_out": "Claude Sonnet 5.5 output", "sonnet_cache_read": "Claude Sonnet 5.5 cache hit",
        "haiku_in": "Claude Haiku 5.5 input", "haiku_out": "Claude Haiku 5.5 output", "haiku_cache_read": "Claude Haiku 5.5 cache hit",
        "web_search_per_1k": "Claude web search",
        "veo31_fast_1080": "Veo 3.1 Fast 1080p, no audio (fal)", "veo31_lite": "Veo 3.1 Lite 720p silent (fal)",
        "veo31_std": "Veo 3.1 Standard, no audio (fal)", "kling30_std": "Kling 3.0 Standard (fal)",
        "kling30_pro": "Kling 3.0 Pro, audio off (fal)", "hailuo23_1080": "MiniMax Hailuo 2.3 1080p",
        "lipsync": "Lip-sync (Runway Act-Two API)", "image": "Image (Gemini Nano Banana 2.1, 1K-2K)",
        "voice_per_1k_chars": "ElevenLabs TTS API v3", "sfx_per_min": "ElevenLabs sound effects API",
    }
    units = {k: "per M tokens" for k in labels if k.startswith(("opus", "sonnet", "haiku"))}
    units.update({"web_search_per_1k": "per 1,000 searches", "lipsync": "per second", "image": "per image",
                  "voice_per_1k_chars": "per 1,000 characters", "sfx_per_min": "per minute"})
    for k, v in P.items():
        w(f"| {labels[k]} | ${v:,.3f} | {units.get(k, 'per generated second')} |")
    w("\nSora 2 is excluded: OpenAI removed the API on 2026-09-24 (SOURCED). Udio is excluded: no downloads, no commercial use (SOURCED).\n")

    w("## 2. Claude token usage per agent per episode (ESTIMATED)\n")
    w("Assumptions: reference episode is a 15-minute documentary (~2,300 words of narration, ~150 shots). "
      "Agents marked 'scales' grow with runtime. Input includes re-sent context; the cache column is the share of input "
      f"served from prompt cache. A {AGENT_LOOP_OVERHEAD}x overhead covers tool-call loops and retries. "
      "The QC Inspector screens 4 frames per generated clip with Haiku (about 1,200 tokens per 720p frame) and reviews "
      f"the final master at 1 frame per 2 seconds with Sonnet. {WEB_SEARCHES_PER_EP} web searches per episode.\n")
    rows, search, total = claude_cost_per_episode(15)
    w("| Agent | Model | Input tokens | Output tokens | Cost |\n|---|---|---|---|---|")
    for name, m, tin, tout, cost in rows:
        w(f"| {name} | {m.title()} 5.5 | {tin:,.0f} | {tout:,.0f} | {money(cost)} |")
    w(f"| Web searches | | | | {money(search)} |")
    w(f"| **Total per 15-min episode** | | | | **{money(total)}** |\n")
    w("Claude cost per episode by runtime and per month:\n")
    w("| Output level (episodes/month, 15-min doc) | Claude API per month | Plan cost | Note |\n|---|---|---|---|")
    for eps in (4, 8, 16, 30):
        api = eps * total
        plan = 100 if eps < 16 else 200
        w(f"| {eps} | {money(api)} | ${plan} ({'Max' if plan == 100 else 'Ultra'}) | First ${plan} of API usage is covered by the plan's included API credit (SOURCED) |")
    w("\nThe production pipeline runs on an API key (metered). The subscription covers interactive building and "
      "Owner-facing work; its included API credit offsets the first part of the API bill.\n")

    w("## 3. Cost per episode and per finished minute, by style (ESTIMATED)\n")
    w("Generated seconds = runtime x video share x trim factor (1.6 generated seconds per kept second) x attempts "
      "(generations per usable clip, including failed and discarded ones). Attempt rates follow research section 9.1: "
      "about 2x for atmospheric shots, 3 to 5x for character action, 5 to 10x for dialogue and fights.\n")
    w("| Style | Runtime | AI video share | Lip-sync share | Attempts | Blended $/gen s | Video | Lip-sync | Images | Voice+SFX | Claude | Total/episode | **$/finished min** | Generation $/finished min |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s in STYLES:
        c = episode_cost(s)
        w(f"| {s.name} | {s.runtime_min:.0f} min | {s.video_share:.0%} | {s.lipsync_share:.0%} | {s.attempts}x | ${c['rate']:.3f} | "
          f"{money(c['video'])} | {money(c['lipsync'])} | {money(c['images'])} | {money(c['voice'] + c['sfx'])} | {money(c['claude'])} | "
          f"{money(c['total'])} | **{money(c['per_min'])}** | {money(c['gen_per_min'])} |")
    w("\nStyle notes:\n")
    for s in STYLES:
        w(f"- **{s.name}:** {s.note}. Model mix: {', '.join(f'{k} {v:.0%}' for k, v in MIXES[s.mix].items())}.")
    w("\n**Dialogue-driven vs effects-heavy:** the philosophical dialogue style pays mainly for lip-sync retries "
      "(the research cites about 25% first-pass success on dialogue), while the effects-heavy sketch comedy pays for "
      "premium models and high retry rates on multi-character action. Narration-led styles (documentary, true crime) "
      "are the cheapest per finished minute because they need no lip-sync and accept more stills.\n")

    w("## 4. Monthly cost at several output levels (ESTIMATED)\n")
    w("Claude API usage is netted against the plan's included API credit. "
      f"Each long-form episode also yields 4 Shorts at about ${SHORT_COST:.0f} each. Fixed costs step up at 16+ episodes/month.\n")
    w("| Style | 4 eps/mo | 8 eps/mo | 16 eps/mo | 30 eps/mo |\n|---|---|---|---|---|")
    for s in STYLES:
        cells = [money(monthly_cost(s, e)[0]) for e in (4, 8, 16, 30)]
        w(f"| {s.name} | " + " | ".join(cells) + " |")
    w("\n### Fixed monthly stack (launch)\n")
    w("| Item | $/month | Label |\n|---|---|---|")
    for n, v, l in FIXED:
        w(f"| {n} | {money(v)} | {l} |")
    w(f"| **Total fixed (launch)** | **{money(fixed_monthly(4))}** | |")
    w("\nAdded at 16+ episodes/month:\n")
    w("| Item | $/month | Label |\n|---|---|---|")
    for n, v, l in FIXED_SCALE:
        w(f"| {n} | {money(v)} | {l} |")
    w("\n### One-time launch costs\n")
    w("| Item | Cost | Label |\n|---|---|---|")
    for n, v, l in ONE_TIME:
        w(f"| {n} | {money(v)} | {l} |")

    doc = STYLES[1]   # launch style: myth true-crime case file
    w("\n## 5. Break-even (ESTIMATED)\n")
    w("Effective revenue per 1,000 long-form views once monetized = RPM + sponsorship (CPM x fill) + memberships + Shorts. "
      f"Sponsorship assumes a ${SPONSOR_CPM:.0f} CPM (low end of the sourced $20-35 education range) on {SPONSOR_FILL:.0%} of views.\n")
    w("| Style | Ad RPM (est.) | Effective $/1k views | Monthly cost at 8 eps | Break-even long-form views/month | Views per episode needed |")
    w("|---|---|---|---|---|---|")
    for s in STYLES:
        eff = s.rpm + SPONSOR_CPM * SPONSOR_FILL + MEMBER_REV_PER_1K + SHORTS_VIEWS_RATIO * SHORTS_RPM
        cost, _ = monthly_cost(s, 8)
        be = cost / eff * 1000
        w(f"| {s.name} | ${s.rpm:.2f} | ${eff:.2f} | {money(cost)} | {be:,.0f} | {be / 8:,.0f} |")
    w("\nViews per episode needed assumes each month's views come from that month's 8 episodes; in practice the back catalog "
      "carries a growing share, so the per-episode bar falls over time.\n")

    w("## 6. Path to profitability: 24-month projection for the launch style (ESTIMATED)\n")
    w(f"Style: {doc.name}. Output follows the **gated ramp** (recommended): 4 episodes/month until long-form views reach "
      "20,000/month, 6 until 50,000, 8 until 100,000, then 12. A comparison line shows a fixed ramp "
      f"({EPS_PLAN[:6]}... to 12) regardless of traction. YPP requires 1,000 subscribers and "
      f"{YPP_HOURS:,} watch hours in 12 months (new bar from Feb 1, 2027, SOURCED). Ads and Shorts revenue start the month "
      f"after YPP. Average view duration {doc.avd_min:.0f} min; {SUBS_PER_1K_VIEWS} subscribers per 1,000 views; sponsors only "
      f"above {SPONSOR_MIN_MONTHLY_VIEWS:,} long-form views/month. Growth inputs per scenario (first-month views, monthly growth "
      "months 2-12, months 13-24): " + "; ".join(f"{k} {v[0]:,} / {v[1]:.0%} / {v[2]:.0%}" for k, v in SCENARIOS.items()) + ".\n")
    for sc in SCENARIOS:
        rows, ypp = project(sc, doc)
        first_profit = next((r[0] for r in rows if r[7] > 0), None)
        payback = next((r[0] for r in rows if r[8] > 0), None)
        frows, _ = project(sc, doc, gated=False)
        w(f"### {sc}\n")
        w(f"Fixed-ramp comparison: month 24 cumulative {money(frows[-1][8])} vs gated {money(rows[-1][8])}.\n")
        w(f"YPP reached: month {ypp if ypp else 'not within 24 months'}. First profitable month: "
          f"{first_profit if first_profit else 'not within 24 months'}. Cumulative cash positive: "
          f"{'month ' + str(payback) if payback else 'not within 24 months'}. Month 24 cumulative: {money(rows[-1][8])} "
          f"(excludes one-time costs of {money(sum(x[1] for x in ONE_TIME))}).\n")
        w("| Month | Eps | Long-form views | Subs (cum.) | Trailing 12-mo watch hrs | Revenue | Cost | Net | Cumulative |")
        w("|---|---|---|---|---|---|---|---|---|")
        for m, eps, views, subs, th, rev, cost, net, cum in rows:
            if m in (1, 3, 6, 9, 12, 15, 18, 21, 24):
                w(f"| {m} | {eps} | {views:,.0f} | {subs:,.0f} | {th:,.0f} | {money(rev)} | {money(cost)} | {money(net)} | {money(cum)} |")
        w("")
    w("## 7. Sensitivities\n")
    w("| Change | Effect |\n|---|---|")
    base_ep = episode_cost(doc)["total"]
    for label, attr, val in [("Attempts 2.0x to 4x", "attempts", 4.0), ("AI video share 30% to 60%", "video_share", 0.6),
                             ("Attempts 2.0x to 1.5x (better models)", "attempts", 1.5)]:
        s2 = Style(**{**doc.__dict__, attr: val})
        w(f"| {doc.name}: {label} | {money(base_ep)} to {money(episode_cost(s2)['total'])} per episode |")
    w(f"| Video prices fall 30% (trend, ESTIMATED) | launch-style episode to about {money(base_ep - 0.3 * episode_cost(doc)['video'])} |")
    print("\n".join(out))


if __name__ == "__main__":
    main()
