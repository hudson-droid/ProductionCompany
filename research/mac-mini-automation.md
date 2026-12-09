# Mac Mini as an "AI operator" for the studio: research and recommendation

Researched 2026-12-09. Scope: how a Mac Mini can let Claude-based agents do the steps that normally need a person at a computer (creating accounts, signing in and connecting SaaS tools, entering settings in web dashboards, uploading videos to YouTube) for a small AI-run YouTube studio.

**How to read this:** every claim has a source URL. Anthropic docs (support.claude.com, code.claude.com, platform.claude.com, claude.com) were fetched directly on 2026-12-09. Google (developers.google.com) and Apple (support.apple.com) pages could **not** be fetched from this research environment (network blocked), and the web-search budget ran out before Tailscale/Apple auto-login/Screen Sharing could be checked. Claims from those sources come from search-result summaries and are marked **[unverified here]**. Check them before relying on them.

---

## TL;DR

- **No Anthropic product will create accounts, solve CAPTCHAs, or make purchases for you.** Claude in Chrome is explicitly prohibited from "Creating accounts", "Making purchases or financial transactions", "Handling sensitive credit card or ID data" ([permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide)) and from "Bypassing captchas" ([safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)). Account sign-up, payment, CAPTCHA and phone/ID verification stay human. What agents *can* take over is everything **after** a human has created the account and signed in once.
- **Claude in Chrome** (now GA on every paid plan) is the best tool for web dashboards. It uses your real, already-signed-in Chrome, so it avoids most of Google's bot detection.
- **Computer use cannot type into browsers.** Browsers are "view only" for desktop computer use ([desktop docs](https://code.claude.com/docs/en/desktop)). Use it for native Mac apps only.
- **Video uploads should go through the YouTube Data API, not the browser.** Claude Code's Chrome integration caps a single file upload at **10 MB** ([Chrome docs](https://code.claude.com/docs/en/chrome)), far too small for video. An API upload from an *unaudited* Google Cloud project is locked to **private**, so apply for the YouTube API audit on day one.
- **Recommended stack:** an always-on Mac Mini running Claude Desktop (Max plan) plus Claude in Chrome in a dedicated "Studio" Chrome profile, with 1Password for Claude, Desktop local scheduled tasks, and Remote Control so you can send it work from your phone. Video uploads go through a small YouTube Data API script that Claude Code writes and runs.

---

## 1. Claude in Chrome (browser extension agent)

| Aspect | Finding | Source |
|---|---|---|
| What it is | A Chrome extension that can "read, click, and navigate sites with you". You can start tasks from the side panel, from Cowork, or from Claude Code. | [Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) |
| Availability | GA as of Aug 26 2026: "out of beta on every paid plan". Claude can now take actions on its own "instead of needing approval for each one". | [Changelog](https://claude.com/changelog/claude-in-chrome-generally-available) |
| Plans | Pro, Max, Ultra, Team, Enterprise. On Enterprise an owner must enable it. | [Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) |
| Scheduled tasks | Recurring browser tasks (daily, weekly, monthly, annually) via the clock icon in the extension panel. Claude keeps working when you switch tabs "as long as Chrome is open". | [Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) |
| Uses your logins | Claude Code + Chrome "shares your browser's login state, so it can access any site you're already signed into". | [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome) |
| Permission modes | Manually approve; Automatically approve (a safety check reviews each action; the default in the Cowork side panel); Skip all approvals. | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) |
| Always needs approval | Modifying permission settings, **granting authorizations** (e.g. OAuth "Allow" screens), **inputting potentially sensitive information**, permanent deletions. | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) |
| Never allowed | Purchases/financial transactions, **creating accounts**, handling card/ID data, bypassing captchas/"bot authorizations". | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide), [Safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely) |
| Login pages / CAPTCHA | "When Claude encounters a login page or CAPTCHA, it pauses and asks you to handle it manually." | [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome) |
| Blocked by default | Financial services, banking, investment, crypto exchanges, adult content, pirated content. | [Troubleshooting](https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting) |
| Password handling | With 1Password for Claude (beta, macOS), you approve with biometrics and "Claude never sees your password or one-time code". | [Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) |
| File uploads | Claude Code can attach local files to web upload fields, but "a single upload can include up to 10 MB of files in total". Too small for video. | [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome) |
| Long sessions | The extension's service worker can go idle and drop the connection; reconnect with `/chrome`. | [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome) |
| Auth caveat | Chrome integration needs a `/login` (claude.ai) sign-in. With an API key or `claude setup-token` token, "Claude Code keeps Chrome integration off". | [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome) |
| Safety | Still "risky". Recommends "a separate browser profile without access to sensitive accounts" and starting with trusted sites. Prompt injection is "the biggest risk". | [Safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely) |
| Known issue | A user reported recurring scheduled tasks that use Chrome tools failing in automation while working in the UI (unverified bug report). | [GitHub issue #40669](https://github.com/anthropics/claude-code/issues/40669) |
| Cost | Included in the plan: Pro $20/mo monthly, Max $100/mo, Ultra $200/mo. | [Pricing](https://claude.com/pricing) |

**Verdict:** this is the main tool for "enter settings in web dashboards", "connect a new SaaS tool once I'm signed in", and "check analytics". It cannot do sign-ups, CAPTCHAs, payments or large uploads.

## 2. Computer use via the Claude desktop app / Cowork (macOS)

| Aspect | Finding | Source |
|---|---|---|
| Plans | Pro, Max, Ultra: available in Cowork and Claude Code in the desktop app. Team/Enterprise: beta, an owner must turn it on, and tasks started with the "Cowork" option don't support it. | [Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) |
| Platforms | Desktop: macOS and Windows. CLI: macOS only (macOS 14+). | [CLI computer use](https://code.claude.com/docs/en/computer-use), [Desktop docs](https://code.claude.com/docs/en/desktop) |
| macOS permissions | **Accessibility** (click, type, scroll) and **Screen Recording** (see the screen). Enable at Settings > Capabilities > Enable computer use. | [Desktop docs](https://code.claude.com/docs/en/desktop), [CLI computer use](https://code.claude.com/docs/en/computer-use) |
| Per-app approval | Claude asks before using each app. Approval lasts until the session ends "after 2 hours without use, or after 24 hours at most". | [Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) |
| App tiers | **Browsers and trading apps: view only.** Terminals/IDEs: click only. Most other apps: full access. The tiers are fixed. | [Desktop docs](https://code.claude.com/docs/en/desktop) |
| Background mode | On macOS 15+ it works in background windows by default. "Full control" is optional. | [Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) |
| While you're away | Can keep working while you step away, but "the computer must be awake and the Claude Desktop app must be open". On a locked Mac in Background mode it can see apps until the display sleeps, but "can't click or type". | [Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) |
| Headless CLI | Not available with `claude -p` (non-interactive). One session at a time holds the computer-use lock. | [CLI computer use](https://code.claude.com/docs/en/computer-use) |
| Safety | "No sandbox between Claude and your applications". Not recommended for banking/healthcare/government apps. Trained to avoid entering passwords or card numbers. | [Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork) |
| Dispatch | "Dispatch is being retired and isn't available to new users." | [Desktop docs](https://code.claude.com/docs/en/desktop) |

**Verdict:** useful for native Mac apps such as DaVinci Resolve, Finder chores, or desktop uploaders. It is **not** a way to drive web dashboards, because browsers are view-only. Unattended use requires the Mac to be logged in, unlocked and awake.

## 3. Scheduling on the Mac Mini

| Option | How it works | Unattended? | Key limits | Source |
|---|---|---|---|---|
| **Cowork scheduled tasks** | Hourly/daily/weekly/weekdays/manual. All paid plans. | Most run in the **cloud** "even when your computer is asleep". If you choose a folder, **Require this computer** turns on and the task "runs only while your computer is awake and Claude Desktop is open". | Connectors set to "Always ask" may block runs. | [Cowork scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) |
| **Claude Code Desktop local scheduled tasks** | Code tab > Scheduled > New task > "Only on this computer". Presets or cron (min 1 h in forms, 1 min if Claude sets it). Per-task permission mode. | Yes, if the app is open and the Mac is awake. Turn on **Keep computer awake**. A missed run gets one catch-up run on wake. | Runs stall on permission prompts. Use "Run now" once and click "always allow". Needs Desktop 1.1.5368+. | [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks) |
| **Cloud scheduled tasks (formerly routines)** | Run on Anthropic cloud on a schedule, API call or GitHub event. Pro and up. | Yes, machine can be off. | No local files or Chrome. 100 scheduled runs/hour/account. Draws subscription usage. | [Routines](https://code.claude.com/docs/en/routines) |
| **`/loop` and cron tools** | Session-scoped repeating prompt. | Only while that Claude Code session stays open. Recurring tasks expire after 30 days. | Not durable. | [/loop docs](https://code.claude.com/docs/en/scheduled-tasks) |
| **`claude -p` from launchd/cron** | Non-interactive runs. `--permission-mode auto --permission-prompts none` for unattended runs. | Yes. | **No computer use in `-p`.** Chrome needs a `/login` session; a `setup-token` long-lived token (1 year) disables Chrome and Remote Control. `--bare` needs an API key. | [Headless](https://code.claude.com/docs/en/headless), [Auth](https://code.claude.com/docs/en/authentication), [Chrome](https://code.claude.com/docs/en/chrome) |
| **Remote Control** | `claude remote-control` (server mode, `--chrome` flag) or Desktop setting. Drive Mac sessions from phone/claude.ai. Pro and up; API keys not supported. | Yes while the `claude` process runs. Outbound HTTPS only, no inbound ports. | Login expiry disconnects it, so renew with `/login` (check with `claude auth status --text`). | [Remote Control](https://code.claude.com/docs/en/remote-control), [Auth](https://code.claude.com/docs/en/authentication) |
| **Cloud session using a Mac folder** | Desktop > Settings > Claude Code > Remote Control: "Let your phone and claude.ai start sessions here", "Let cloud sessions run commands here in auto mode", add folders. Pro/Max/Ultra, Desktop v5.11492.5+. | The cloud session reaches the Mac only while Desktop is open. | Claude "can reach files outside" the folder. Use deny rules and the sandbox. | [Cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web) |

**Verdict:** use **Desktop local scheduled tasks** for recurring jobs that need the Mac, its files or its Chrome (for example a nightly "upload any finished video" job or a weekly analytics pull). Use **cloud scheduled tasks** for pure-connector work. Turn on **Remote Control** so you can assign ad-hoc tasks from your phone.

## 4. Anthropic API computer-use tool in a self-hosted loop

| Aspect | Finding | Source |
|---|---|---|
| Current tool | `computer_toolset_20260801` (no beta header). Exposes 17 member tools. Older `computer_20251124` needs a beta header. | [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Browser-only variant | `browser_toolset_20260801` (27 tools, runs against a browser your app hosts). About 6,600 tokens of overhead. | [Browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| macOS | The reference implementation is a **Linux Docker** container (Xvfb, Firefox). On a Mac you write your own executor. Retina screenshots must be downscaled 2x or coordinates halved. | [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Security | Use a dedicated VM/container, keep login data away from the model, allowlist domains, and have a human confirm ToS acceptance and financial actions. | [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Limits | Slow; coordinate mistakes; "ability to create accounts ... across social media websites and platforms is limited". | [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Token overhead | About 4,500 input tokens per request for the toolset. Each screenshot is about 1,000–1,800 input tokens. | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Prices | Sonnet 5.5 $2 in / $10 out per MTok (cache hit $0.10). Opus 5.5 $4 / $20 (cache hit $0.20). Haiku 5.5 $0.10 / $0.50 (≤100k prompt). No free tier; $5 minimum credit purchase. | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) |

**Cost-per-hour estimate (my calculation, not an Anthropic figure).** Assumptions: about 300 actions per hour of continuous operation (one action every ~12 s); average request context about 40k tokens (toolset, history and the recent screenshots); about 2.5k new tokens per step; about 250 output tokens per step.

| Model | With prompt caching | Without caching |
|---|---|---|
| Sonnet 5.5 | ≈ $3.50–$4/hr (0.75M cache-write tokens × $2.50 + 11M cache reads × $0.10 + 75k output × $10) | ≈ $25/hr (12M input × $2 + output) |
| Opus 5.5 | ≈ $7–$8/hr | ≈ $50/hr |
| Haiku 5.5 | well under $1/hr | ≈ $1.50/hr |

Real cost is much lower than these figures because an agent is rarely acting continuously. **Verdict:** this only makes sense if you want a fully custom, sandboxed agent. For a small studio it means building something the Claude apps already provide in your subscription.

## 5. Playwright / browser automation with a persistent profile, driven by Claude Code

| Aspect | Finding | Source |
|---|---|---|
| Persistent profile | Playwright MCP's default mode keeps cookies and storage in a dedicated user-data dir (`--user-data-dir`). | [Playwright MCP options](https://playwright.dev/mcp/configuration/options) |
| Attach to real Chrome | `--extension` mode plus the "Playwright MCP Bridge" extension reuses your logged-in tabs and cookies. | [Playwright MCP extension](https://playwright.dev/mcp/configuration/browser-extension) |
| Google sign-in | Google blocks sign-in from browsers that "provide automation features" and shows "This browser or app may not be secure". The usual workaround is to sign in manually once in a normal browser and reuse that session. Re-challenges can still happen. **[unverified here]** | [Google: supported browsers](https://support.google.com/accounts/answer/7675428), [Google dev blog 2020](https://developers.googleblog.com/2020/08/guidance-for-our-effort-to-block-less-secure-browser-and-apps.html) |
| Unattended | Works fine with `claude -p --mcp-config ...` under launchd, since no Chrome-extension auth is needed. | [Headless](https://code.claude.com/docs/en/headless) |
| Profile conflict | Don't point two Chrome processes at the same live profile. | [Playwright MCP user profiles guide](https://www.mintlify.com/microsoft/playwright-mcp/guides/user-profiles) |

**Verdict:** a solid fallback for deterministic, repeatable flows such as uploading via YouTube Studio's web uploader (no 10 MB cap) or exporting reports from a dashboard. It is more brittle than Claude in Chrome for one-off settings work, and Google sign-in inside an automation-launched browser is unreliable. Keep it as plan B.

## 6. Direct APIs instead of UI: YouTube

| Topic | Finding | Source |
|---|---|---|
| Upload endpoint | `videos.insert`. Set `status.privacyStatus=private` plus `status.publishAt` to schedule a publish time. | [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert) **[unverified here]** |
| **Private lock** | "All videos uploaded via the videos.insert endpoint from **unverified API projects created after 28 July 2020** will be restricted to private viewing mode." Lifting it requires passing a compliance audit. | [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), [Quota & compliance audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits) **[unverified here]** |
| Quota | **Changed recently, and sources conflict.** Long-standing rule: 10,000 units/day default and `videos.insert` = **1,600 units** (≈6 uploads/day). Current Google pages (per search snippets) describe a default of "100 search.list calls, **100 videos.insert calls**, and 10,000 units per day combined for all other endpoints", i.e. uploads now have their own bucket. One secondary source dates the change to Dec 2025 and Jun 2026. Check the quota page in your Cloud console. | [Quota & compliance audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits), [Quota calculator](https://developers.google.com/youtube/v3/determine_quota_cost), [OutlierKit summary](https://outlierkit.com/resources/youtube-api-quota/) **[unverified here]** |
| How to get audited | Submit the **YouTube API Services – Audit and Quota Extension Form**. "A member of YouTube's API Services team will contact you as soon as possible" (no stated SLA). You must comply with the YouTube API Services Terms. Appeals use a separate form. | [Audit form](https://support.google.com/youtube/contact/yt_api_form), [Appeals form](https://support.google.com/youtube/contact/yt_api_appeals) **[unverified here]** |
| OAuth consent | With the consent screen in "Testing", "authorizations by a test user will expire seven days from the time of consent", including refresh tokens. Move it to "In production" (Google verification may be required for sensitive scopes). | [Google Cloud help](https://support.google.com/cloud/answer/10311615) **[unverified here]** |
| Channel verification | Videos over 15 minutes (and, per third-party guides, custom thumbnails) need a one-time phone verification of the channel. | [YouTube feature access](https://support.google.com/youtube/answer/9890437) **[unverified here]** |
| Scheduling in Studio | Upload as private, then pick a date/time to go public ("Schedule"). | [Schedule video publish time](https://support.google.com/youtube/answer/1270709) **[unverified here]** |
| Bridge while waiting for audit | Already-audited third-party schedulers (e.g. Metricool, SocialPilot, upload-post) can publish publicly through their own verified apps. | [Metricool](https://metricool.com/schedule-youtube-video/), [SocialPilot](https://www.socialpilot.co/blog/how-to-schedule-youtube-videos), [upload-post](https://www.upload-post.com/youtube-api/) |

**Verdict:** the YouTube Data API is the right long-term upload path: no browser, no 10 MB cap, schedulable, and something Claude Code can script. Start the audit immediately. Until it passes, upload by hand in Studio (about 2 minutes), have Playwright do it, or use an audited third-party scheduler.

## 7. Password managers, passkeys and an always-on headless Mac

**1Password for Claude (beta, July 2026)**
- Paid Claude plans on **macOS via Claude Desktop**. Requires Claude in Chrome, the 1Password desktop app and the 1Password browser extension. Team/Enterprise owners must enable it. ([Claude help](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude), [changelog](https://claude.com/changelog/1password-for-claude))
- Approval is **per request**, confirmed with biometrics: "You approve credential use per task, so Claude never has standing access to your vault." Fills logins **and TOTP codes**; credit cards and identities aren't supported. Unattended use is not documented, so assume a human must approve each login. ([Claude help](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude))

**Bitwarden**
- Has an MCP server (local-first) and an "Agent Access SDK" for just-in-time, human-in-the-loop credential access. There is no Claude-in-Chrome-style autofill integration documented. ([Bitwarden MCP blog](https://bitwarden.com/blog/bitwarden-mcp-server/), [Bitwarden agentic AI blog](https://bitwarden.com/blog/how-bitwarden-helps-secure-agentic-ai-access-to-your-credentials.md))

**Passkeys**
- No Anthropic doc covers agents using passkeys. Passkeys need a device or biometric gesture, so treat them as human-only. If an agent must sign in unattended, prefer the "sign in once, stay signed in" model in the Studio Chrome profile.

**Mac settings for always-on use**
- **Prevent sleep:** System Settings > Energy > "Prevent automatic sleeping when the display is off". ([Apple](https://support.apple.com/guide/mac-help/prevent-your-mac-from-sleeping-mchle41a6ccd/mac) **[unverified here]**) Also turn on Claude Desktop's **Keep computer awake** (Settings > Desktop app / This computer > System). ([Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks))
- **Restart after a power cut:** Energy > "Start up when power is connected: Always" on 2024+ Mac minis with macOS Tahoe 26.5+. Older systems use "Start up automatically after a power failure". ([Apple 125517](https://support.apple.com/125517) **[unverified here]**)
- **Auto-login:** Users & Groups > "Automatically log in as". Apple doesn't allow this while FileVault is on. ([Apple](https://support.apple.com/guide/mac-help/log-in-automatically-mh15106/mac) **[unverified here; page not reachable]**) Tradeoff: auto-login plus FileVault off means anyone with physical access gets a logged-in Mac. Keep the Mac somewhere physically secure.
- **Why the session matters:** computer use cannot click or type on a locked Mac ([Cowork computer use](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork)), and Desktop/Chrome must be running ([Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks)). If you only use Chrome tasks and the API, a locked screen is less of a problem, but the app must still be open after a reboot (add Claude and Chrome to Login Items).
- **Remote access:** macOS Screen Sharing (System Settings > General > Sharing) and Tailscale for access from anywhere without opening ports. ([Apple Screen Sharing](https://support.apple.com/guide/mac-help/turn-screen-sharing-on-or-off-mh11848/mac), [Tailscale macOS](https://tailscale.com/kb/1016/install-mac) **[both unverified here]**) Claude's own Remote Control needs no inbound ports ([Remote Control](https://code.claude.com/docs/en/remote-control)).
- **Credential storage note:** Claude Code stores logins in the macOS Keychain, and falls back to `~/.claude/.credentials.json` when the Keychain is locked (e.g. over SSH). claude.ai logins have an end date, so run `claude auth status --text` and renew with `/login` before it lapses, especially for Remote Control. ([Auth](https://code.claude.com/docs/en/authentication))

---

## Recommendation: one stack

**"Signed-in Studio Mac":** a Mac Mini (always on, logged in, awake) running:

1. **Claude Max plan** ($100/mo; Pro at $20 works but will hit limits sooner with heavy agent use) ([Pricing](https://claude.com/pricing))
2. **Claude Desktop**, used for local scheduled tasks, Remote Control (phone/claude.ai can start sessions on the Mac), and optional computer use for native apps
3. **Google Chrome with a dedicated "Studio" profile** signed into the studio Google/YouTube account and every SaaS tool, with **Claude in Chrome** installed in that profile
4. **1Password for Claude**, so Claude can re-sign-in without seeing passwords (you approve each one)
5. **YouTube Data API v3 upload script** (written and run by Claude Code in a `~/Studio` folder) using an OAuth client in a Google Cloud project you own, with the **compliance audit submitted on day one**. Until it's approved, upload in Studio yourself or use an audited scheduler.
6. **Screen Sharing + Tailscale** so you can step in remotely for CAPTCHAs, 2FA and approvals

### (a) Human-only steps this removes
- Filling in settings in web dashboards (YouTube Studio settings, Descript/Canva/Notion/analytics tools, etc.) once you're signed in. Claude in Chrome does it in your session.
- Connecting a new SaaS tool to another **after** you've created both accounts: navigating integrations pages, copying API keys into config, setting webhooks. Only the OAuth "Allow" click still needs your approval.
- Writing titles, descriptions, tags, playlists, end-screen and visibility settings, and scheduled publish times through the API or Studio.
- Recurring dashboard chores on a schedule (weekly analytics pulls, comment triage, checking that uploads processed).
- Re-signing into sites when sessions expire: 1Password fills credentials and TOTP; you only tap approve.
- Uploading videos and setting publish times, once the API audit passes.

### (b) Steps that still need the human
| Step | Why | Source |
|---|---|---|
| **Creating accounts** | Claude in Chrome is prohibited from creating accounts | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) |
| **Payments, subscriptions, card entry** | Prohibited ("purchases or financial transactions", card/ID data); banking sites blocked by default | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide), [Troubleshooting](https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting) |
| **CAPTCHAs** | "Bypassing captchas" is prohibited; Claude pauses at CAPTCHAs | [Safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely), [Chrome docs](https://code.claude.com/docs/en/chrome) |
| **Passwords** | Claude pauses at login pages. With 1Password you approve each use by biometrics | [Chrome docs](https://code.claude.com/docs/en/chrome), [1Password for Claude](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude) |
| **2FA / verification codes** | TOTP stored in 1Password can be autofilled (still approved per task). SMS codes, phone prompts, security keys and passkeys need you | [1Password for Claude](https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude) |
| **Granting authorizations (OAuth "Allow")** | Always requires explicit approval | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) |
| **Identity verification / KYC** (payout accounts, AdSense, etc.) | Card/ID data handling is prohibited | [Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide) |
| **YouTube phone verification** | One-time phone code to the channel owner | [YouTube feature access](https://support.google.com/youtube/answer/9890437) **[unverified here]** |
| **Google sign-in on a new device / security challenges** | Google blocks automated sign-in; re-challenges happen | [Google](https://support.google.com/accounts/answer/7675428) **[unverified here]** |
| **Legal acceptance (ToS, contracts)** | Anthropic advises a human confirm ToS and other consequential decisions | [Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| **YouTube API audit form + OAuth consent publishing** | You attest to compliance as the developer | [Audit form](https://support.google.com/youtube/contact/yt_api_form) **[unverified here]** |
| **macOS permission grants** (Accessibility, Screen Recording) and first "always allow" approvals for scheduled tasks | One-time setup | [Desktop docs](https://code.claude.com/docs/en/desktop), [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks) |

### (c) Setup checklist for a non-engineer (about 2 hours)

Do this at the Mac Mini with a keyboard, mouse and monitor attached the first time.

| # | Time | Step |
|---|---|---|
| 1 | 10 min | **Update macOS** (System Settings > General > Software Update). Make sure it's a recent macOS so the Energy options below exist. |
| 2 | 10 min | **Keep it awake and on:** System Settings > Energy: turn on *Prevent automatic sleeping when the display is off*; set *Start up when power is connected* to **Always** (or tick *Start up automatically after a power failure* on older systems). Lock Screen: set "Turn display off" as you like, but don't require a password after sleep if you want computer use to work while you're away. |
| 3 | 5 min | **Auto-login (optional, security tradeoff):** System Settings > Users & Groups > *Automatically log in as* your studio user. This requires FileVault off, so only do it if the Mac is physically secure. |
| 4 | 10 min | **Remote access:** System Settings > General > Sharing > turn on **Screen Sharing**. Install **Tailscale** from tailscale.com, sign in, and install Tailscale on your laptop/phone too. You can now reach the Mac from anywhere to clear CAPTCHAs/2FA. |
| 5 | 15 min | **Chrome Studio profile:** install Google Chrome. Create a new profile named "Studio". Sign in to the studio Google account (do the 2FA yourself), then sign in to YouTube Studio and every SaaS tool the studio uses. Do the **YouTube phone verification** now (YouTube Studio > Settings > Channel > Feature eligibility). Tick "stay signed in" everywhere. |
| 6 | 10 min | **1Password:** install the 1Password Mac app and its Chrome extension in the Studio profile. Save every studio login and its 2FA code. |
| 7 | 10 min | **Claude Desktop:** download from claude.com, sign in with the studio's Claude account (**Max plan** recommended). In Settings turn on **Keep computer awake**. Add Claude Desktop and Chrome to System Settings > General > **Login Items** so they reopen after a reboot. |
| 8 | 10 min | **Claude in Chrome:** in the Studio profile, install the Claude extension from the Chrome Web Store and sign in with the **same** Claude account. Choose **Automatically approve** mode. Turn on the 1Password for Claude integration when prompted. Test: "Open YouTube Studio and tell me my last video's views." |
| 9 | 10 min | **Computer use (optional, for native apps):** Claude Desktop > Settings > Capabilities > *Enable computer use*. Grant **Accessibility** and **Screen Recording** in System Settings > Privacy & Security when asked, then restart Claude Desktop. |
| 10 | 10 min | **Remote Control from your phone:** Claude Desktop > Settings > Claude Code > Remote Control group: turn on *Let your phone and claude.ai start sessions here* and *Let cloud sessions run commands here in auto mode*. Click **Add folder** and add a folder such as `Documents/Studio`. Install the Claude app on your phone and check that the Mac shows up under Code. |
| 11 | 25 min | **YouTube upload API (with Claude's help):** in Claude Desktop's Code tab, open the Studio folder and ask: *"Walk me through creating a Google Cloud project with the YouTube Data API v3 enabled, an OAuth consent screen set to In production, and a Desktop OAuth client, then write an upload script that uploads a video as private with a scheduled publish time."* Do the Google Cloud clicks yourself in Chrome when it tells you to, and click "Allow" on the consent screen. Upload one test video. |
| 12 | 10 min | **Submit the YouTube API audit:** fill in the *YouTube API Services – Audit and Quota Extension Form* (support.google.com/youtube/contact/yt_api_form) describing your internal upload tool. Until it's approved, API uploads stay private, so keep uploading final videos by hand in Studio or via an audited scheduler. |
| 13 | 15 min | **First scheduled task:** Claude Desktop > Code > **Scheduled** > New task. Turn on *Only on this computer*, choose the Studio folder and a schedule (e.g. weekdays 9:13 am), and set the permission mode (Auto or Accept edits). Example prompt: *"Check the Studio/ready folder; for each finished video, upload it with the metadata in its .json file and schedule it; then report what you did."* Click **Run now** once and choose **always allow** for each prompt so future runs don't stall. |
| | **≈ 2h 30m max, ~2h typical** | Steps 3, 9 and 12 can be skipped or deferred if you're short on time. |

**Ongoing human duties (a few minutes a week):** approve 1Password sign-ins when pinged; clear CAPTCHAs/2FA via Screen Sharing; create new accounts and enter payment details yourself, then hand the signed-in tool to Claude; renew the Claude login when warned (`Your login expires in 3 days`) ([Auth](https://code.claude.com/docs/en/authentication)).

---

## Open questions / not verified in this session
- The exact current YouTube `videos.insert` quota (1,600 units in the shared pool vs. a separate 100-uploads/day bucket). Check the Google Cloud console quota page.
- Whether videos uploaded privately from an unaudited project can later be made public by hand in Studio. Google's wording says "restricted to private viewing mode". Assume no until audited.
- Whether Claude in Chrome tools work reliably inside Desktop *scheduled* runs (see [issue #40669](https://github.com/anthropics/claude-code/issues/40669)). Test with "Run now" and watch the first few runs.
- How 1Password biometric approval works on a Mac Mini without built-in Touch ID. Check 1Password's docs ([1Password + Claude](https://support.1password.com/1password-claude/)).
- Apple and Tailscale setup paths above came from search snippets or general knowledge; the pages were not reachable from this environment.
