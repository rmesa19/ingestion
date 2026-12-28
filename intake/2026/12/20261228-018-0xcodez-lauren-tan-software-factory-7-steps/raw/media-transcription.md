# Media transcription — @0xCodez post 2137619388945604997

Two media groups:

1. **Post video** attached to `@0xCodez`'s post: `post-media/video-13_2137619256682348544.mp4` plus its thumbnail.
2. **Quoted X Article media** from `@0xMovez`'s article "How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )": the cover plus 16 inline images in `article-media/`, described below in reading order.

## Post video

- **File**: [post-media/video-13_2137619256682348544.mp4](post-media/video-13_2137619256682348544.mp4) — 28.08 s, 1920x1200, 60 fps, 9,802,853 bytes, H.264 video + AAC audio
- **Thumbnail**: [post-media/video-13_2137619256682348544-thumb.jpg](post-media/video-13_2137619256682348544-thumb.jpg) — 1200x750. Dark "Lauren Tan Software Factory" (@poteto) concept UI on the "Build loop" Kanban: columns Planned / Building / Proving / Needs you / Merged (338), left sidebar with Goal "Every PR comes with a video proof", Memory checklist, and a "Working here" agent list (Lead, Explorer, Builder 1–3, App tester, Reviewer, Recorder, Gatekeeper). Bottom strip shows four computers: Grok Bot app, message-list.tsx code, proof.mp4 before/after clip, and a "Merged by month" bar chart (Jun–Oct). Footer: "Unofficial concept. Bot jobs, tasks and counts on screen are examples".

Verified watchVideo description:

- **Audio**: Upbeat, fast-paced electronic music throughout (0:00–0:28), gentle notification chime at 0:26 when the "Merged" pop-up appears. No spoken dialogue or voiceover.
- **0:00–0:01 Main Dashboard ("Factory map")**: dark-themed "Lauren Tan Software Factory" concept UI; top-left stats "10,926 PRs merged in October", "13x more than in June", "~0.5% rolled back"; Lauren Tan profile "Say yes to 5 changes?"; factory cards ("Daifuku" listening to users, "Crumb" pulling weeds, "Matcha", "Gyoza", "Katsu"); clicks "Build loop" ("7 working • 3 need a yes").
- **0:02–0:08 "Build loop" Kanban**: Planned / Building / Proving / Needs you / Merged; sidebar agents (Lead, Builder 1–4, Reviewer, App tester, Recorder); bottom screens (terminal, app tester, video recorder, "Merged by month" chart); cards ("Sidebar flickers", "Delete old theme API") move across; clicks "Approve all".
- **0:09–0:14 "New factory"**: types `/poteto-mode I'm going to bed. I want everything merged by morning` (rendered in video as `/poteto-mode` / `/potato-mode`); modal "Building your factory": Goal "Wake up to fixed bugs, not bug reports", Rules "7 agents, each with one job", Workflow "Found -> Fixing -> Proving -> Needs you -> Merged", "Runs on Grok Bot with Lauren's own skills"; clicks "Start the factory".
- **0:15–0:22 "Night shift" Kanban**: bugs ("Draft lost on reload", "Link opens twice", "Blurry avatars on 4K") move to "Needs you"; terminal shows "My goal, in my own words: a draft survives a reload"; clicks "Approve all".
- **0:23–0:28 Main Dashboard**: "Night shift" card added; clicks "5 wait for a yes" -> turns green "All approved"; profile updates to "Everything has a yes ✅"; merged PR pop-up + chime. Footer notes "Unofficial concept. Bot jobs, tasks and counts on screen are examples".

## Quoted article media (cover + 16 inline images, reading order)

Most inline figures are light-background diagrams signed "@0xMovez" with a small four-color bar; several are screenshots of Agent37's website or of an Agent37 instance.

### Cover — [article-media/cover-HZvxlnzX0AACsMZ.jpg](article-media/cover-HZvxlnzX0AACsMZ.jpg) (3000x1200)

Illustrated banner. Left: large title "Software factory on" above a lavender pill with the OpenAI logo and "Astra 6.3"; subtitle "ships 8 PRs while you sleep · 22:30 → 07:30"; footer "on Agent37 sandboxes · Full-course". Right: an isometric factory with a smoking chimney, a clock tower, and a sign "GPT-6.3 Astra · persistent mode". Callouts: "Foreman · GPT-6.3 Astra — persistent · briefs · best-of-3"; "6 sandboxes — one ticket each" with tags PR #412, WINNER, PARKED; "Cron 22:30 — wakes the floor · 12 tickets"; "8 PRs ready · 4 parked with notes — 07:30 · verify via exec · diff ≤ 1,500". Floor labels read "NIGHT SHIFT 22:30" and "07:30". Small robots work a conveyor of boxes.

### Article image 1 — [article-media/01-HZvhnu6WoAAyzJo.jpg](article-media/01-HZvhnu6WoAAyzJo.jpg) (1200x864)

Placed under "How the factory works". Diagram "The night shift on one sheet", subtitle "ONE MODEL · ONE FOREMAN · A FRESH SANDBOX PER TICKET · GATES IN CODE · REPORT AT 07:30".

- (1) "You · evening — write 5–8 tickets" → "night/queue.md — outcome · verify · budget". "Cron 22:30 Mon–Fri — wakes the foreman" (2) points into the "Agent37 workspace".
- Inside: "Foreman · agent37-codex — GPT-6.3 Astra · Persistent — briefs · best-of-3 · report", with "night.js · plain code, no model — parallel 6 · tries 3 · ticketMinutes 90 · diffLines 1500 · nightUsd 80 · stopAt 06:30" → "ledger.jsonl — one line per event, written by code" → "Cron 07:00 · report — fresh session reads the ledger".
- (3) Foreman → "Worker sandboxes · night-worker@N" (4): "T-14 · billing → strict TS" (Astra medium, branch night/T-14), "T-17 · delete dead exports", "T-21 · hard ticket · best-of-3 (forks)" with A1 own fork obvious, A2 own fork variant, A3 own fork variant; "+ up to 6 workers at once — deleted after the PR is open".
- (5) → "Gates in code": "verify · exec — exit_code must be 0" → "diff budget — ≤ 1,500 lines · no fenced files" → "Reviewer · fork — Astra low · PASS / FAIL" → (7) "Pull request — night/T-14 → main"; (6) side exit "Parked + NOTES.md — time · tries · rounds · 06:30".
- (8) the 07:00 report loops back to "Your phone · 07:30 — report + PR links".
- Sources line: "OpenAI GPT-6.3 Astra launch + Persistent mode docs · Agent37 docs (Codex, crons, fork, exec, snapshot)".

### Article image 2 — [article-media/02-HZviAMQXcAA9TAQ.jpg](article-media/02-HZviAMQXcAA9TAQ.jpg) (2400x1536)

Placed in "01. Pick the right work for the night". Quadrant chart "What belongs on the night shift", axes "X: HOW LONG THE JOB RUNS · Y: HOW CLEAR THE FINISH LINE IS" (vertical axis: "finish line → open idea · a command exits 0"; horizontal: "job length → minutes · 1 h · hours").

- Top-left, "DO IT NOW, YOURSELF — clear and short · faster than a ticket": rename a prop; fix one failing test; bump one dependency.
- Top-right, "NIGHT QUEUE — clear finish line · runs for hours": JS → strict TypeScript migration; delete dead code behind a green suite; test backfill to a coverage number; bug queue, every bug with a repro; doc gardening against docs/style.md. "Claire Vo · 12 h · ~250K lines" sits at the top edge.
- Bottom-left, "THINK FIRST — turn it into a ticket tomorrow": new feature idea; pricing change.
- Bottom-right, "BURNS MONEY IN THE DARK — long and open-ended · no stop condition": "improve the onboarding"; "make the app faster"; "Armin · 35 h, one prompt ✗", with an upward dashed arrow "add outcome + verify + budget" toward the night queue.
- Sources: "Examples from OpenAI's Persistent mode guidance, Claire Vo (12 h, 250K lines removed) and Armin Ronacher's 35 h run (lucumr.pocoo.org)".

### Article image 3 — [article-media/03-HZviPeMWQAAtdP6.jpg](article-media/03-HZviPeMWQAAtdP6.jpg) (2400x1440)

Placed in section 01 under "The night is when the agents do the work." Gantt chart "One night, 22:30 → 07:30", subtitle "EXAMPLE SCHEDULE · 12 TICKETS · 6 PARALLEL WORKERS · FOREMAN IN PERSISTENT MODE". Rows:

- Cron: "22:30 shift cron"; at the end "07:00 report".
- Foreman: one bar "GPT-6.3 Astra · Persistent · briefs, dispatch, best-of-3 pick, watch the ledger" running 22:30 to about 06:45.
- W1: T-14 ✓, T-18 ✓, "T-23 · review FAIL ×2 → parked", T-24 ✓.
- W2: T-15 ✓, T-17 ✓, "T-19 · 3 tries → parked".
- W3: T-16 ✓, T-20 ✓, "T-22 · diff +2,900 → parked".
- W4: "T-21 · A1"; later "T-25 · cut at 06:30 → parked".
- W5: "T-21 · A2 · winner ✓", then "review + PR".
- W6: "T-21 · A3 ×".

Dashed markers "06:30 stop dispatch" and "07:30 phone". Legend: green = work + verify, PR; purple = best-of-3 attempt; red = parked with NOTES.md; "result: 8 PRs, 4 parked". Footnote: "Illustrative schedule for this guide's CAPS (parallel 6, 90 min per attempt, stop 06:30). Agent37 crons fire at 22:30 and 07:00."

### Article image 4 — [article-media/04-HZviXhrXgAAiBiD.jpg](article-media/04-HZviXhrXgAAiBiD.jpg) (1281x632)

Placed in "02. Set up the factory on Agent37". Screenshot of the Agent37 homepage: "Backed by Y Combinator", headline "The Cheapest Sandbox for Agents.", "94% lower cost than most sandbox providers.", buttons "Start Free →" and "Talk to the team", "$5 free credit". Tabs: AGENT HARNESSES (selected), BACKGROUND JOBS, DESKTOP AND BROWSER, DOCKER CONTAINERS. Panel "Host your agent harness. Choose a ready-made harness or bring your own. Keep each customer's tools, files, and credentials in a separate sandbox." Logos: Hermes, OpenClaw, Claude Code, Codex, OpenCode, Grok, Pi, Your harness.

### Article image 5 — [article-media/05-HZvij2hWsAAne6s.png](article-media/05-HZvij2hWsAAne6s.png) (766x766)

Placed right after image 4 in section 02. Dark screenshot of Agent37's "System catalog": "The agent37- prefix is reserved for system templates. The available templates are:" Table (Template / What it runs):

- agent37-base — A plain Linux sandbox. Node, Python, git, build tools, and a terminal. No agent. The default.
- agent37-hermes — Hermes, the general agent: chat, browsing, code, files.
- agent37-openclaw — OpenClaw, the general agent: chat, headless browsing, code, files.
- agent37-claude-code — Claude Code, Anthropic's coding agent, on your own Anthropic account: chat, code, files, shell. No browser or desktop.
- agent37-codex — Codex, OpenAI's coding agent, on your own OpenAI account: chat, code, files, shell. No browser or desktop.
- agent37-grok — Grok, xAI's coding agent, on your own xAI API key: chat, code, files, shell. No browser or desktop.
- agent37-opencode — OpenCode, SST's open-source coding agent, on the managed model out of the box: chat, code, files, shell. No browser or desktop.
- agent37-pi — Pi, the minimal open-source agent harness, on the managed model out of the box: chat, code, files, shell. No browser or desktop.
- agent37-n8n — n8n, the workflow automation tool, on its own always-on instance: visual editor, webhooks, app integrations, with the managed model ready for its AI nodes. Not an agent harness.
- agent37-ubuntu — Ubuntu with Docker, Compose, and buildx on a real kernel: containers, Compose stacks, Kubernetes, databases, and Android emulators, plus a desktop in the browser. Not an agent harness, and only runs as a VM instance.
- agent37-android — An Android phone: the Android 14 emulator, ADB, and a live screen in the browser. Not an agent harness, and only runs as a VM instance.

### Article image 6 — [article-media/06-HZvjFXrXoAAZTfp.jpg](article-media/06-HZvjFXrXoAAZTfp.jpg) (2400x1344)

Placed in section 02 under "Box 2 · the worker template". Diagram "Build the floor once, start every worker warm", subtitle "DOCKERFILE → WORKSPACE TEMPLATE → ONE WARM INSTANCE → SNAPSHOT → ONE SANDBOX PER TICKET".

- "Foreman · agent37-codex — always on · lives for weeks — queue · night.js · ledger".
- "Why a custom image: agent37-codex can't be snapshotted → build your own image FROM codex-base, which still ships Codex and the gateway on port 3737".
- Flow: (1) "Dockerfile.worker — FROM codex-base · clone · npm ci" → (2) "Workspace template — from your image · pinned by digest" → (3) "Warm instance — first install + tests · cache on disk" → (4) "Snapshot — night-worker@N · POST …/snapshot" → (5) "Tonight's workers": T-14, T-15, T-16, T-17, T-18, T-21 ×3.
- "What goes into the snapshot": clone the repo, install deps, run tests once; copy AGENTS.md and night/ rules; sign nothing in: keys come as env per worker; snapshot again when main moves a lot; old revisions stay pinnable: night-worker@3.
- "What it costs to keep": 2 vCPU / 4 GB worker = $0.006 per hour; snapshot storage $0.08 per GB-month; workers deleted after the PR is open; foreman auto-sleeps between shifts; network: github · openai · agent37 only.
- Sources: "Agent37 docs: Build a custom image · Snapshot an instance ($0.08/GB-month) · Host Codex".

### Article image 7 — [article-media/07-HZvjJzhWcAEmQFS.jpg](article-media/07-HZvjJzhWcAEmQFS.jpg) (1165x799)

Placed in section 02 under "Limit the network". Screenshot of Agent37's security section: label "SECURITY", headline "Every workload is treated as untrusted", "We do not collect your prompts, files, or terminal sessions, and your data is never used to train AI models. SOC 2 Type II compliant, report on request." AICPA SOC badge, "SOC 2 TYPE II", button "View Trust Center ↗". Four columns:

- "Every sandbox isolated" — Every standard sandbox runs under gVisor, with its own filesystem and a hard disk quota. A full VM runs its own Linux kernel. Tenants can never see each other.
- "One door in" — Hosts have no public hostname. Every request enters through Cloudflare's edge over TLS and needs your API key, unless you've explicitly made a port public.
- "Outbound to the internet only" — Egress is firewalled per sandbox: the public internet and nothing else. Not the host, not private networks.
- "Encrypted at rest" — Your sandbox's disk, backups, and metadata are encrypted at rest, and every connection is encrypted in transit.

### Article image 8 — [article-media/08-HZvjbWkWYAEW718.jpg](article-media/08-HZvjbWkWYAEW718.jpg) (1600x988)

Placed in "03. Write the tickets and AGENTS.md" after the ticket example. Browser mock of the foreman's file browser at `f7k2m9qx3a-8080.agent37.app · foreman · files`. Left tree: app/ (night/: FOREMAN.md, queue.md [selected], REPORT.md, ledger.jsonl, questions.md, briefs/), night.js, AGENTS.md, docs/, src/. Editor header "app / night / queue.md · edited 21:58", Save button. Contents:

```
# Night queue · Sun 13 Dec · 12 tickets

## T-14 · Migrate billing/ to strict TypeScript   [single]
outcome:      every file in src/billing is .ts, "strict": true passes
constraints:  no `any`, no `@ts-ignore`, don't touch src/api, migrations/
verify:       npm run typecheck && npm test -- billing
budget:       90 min · 1 attempt · diff ≤ 1,500 lines

## T-15 · Backfill tests for src/invoices to 80%   [single]
outcome:      line coverage of src/invoices ≥ 80%
constraints:  tests only, no changes under src/
verify:       npm test -- --coverage invoices --threshold 80
budget:       60 min · 1 attempt · diff ≤ 1,200 lines

## T-17 · Delete dead exports flagged by knip   [single]
outcome:      `npx knip` reports 0 unused exports
constraints:  no public API in src/sdk changes
verify:       npx knip && npm test
budget:       45 min · 1 attempt · diff ≤ 800 lines

## T-21 · Cut /reports p95 under 300 ms   [best-of-3]
outcome:      bench/reports.js p95 < 300 ms on the seed dataset
constraints:  no schema change without a migration; no new services
verify:       npm test && node bench/reports.js --p95 300
budget:       120 min · 3 attempts · diff ≤ 1,500 lines
```

### Article image 9 — [article-media/09-HZvkOUBXQAA98Qb.jpg](article-media/09-HZvkOUBXQAA98Qb.jpg) (1600x785)

Placed in "04. Start the foreman with Persistent mode", Option A. Terminal mock at `f7k2m9qx3a-7681.agent37.app · foreman · terminal`:

```
user@foreman:~/app$ tmux new -s night
user@foreman:~/app$ codex
╭──────────────────────────────────────────────╮
│ >_ OpenAI Codex                              │
│ model: gpt-6.3-astra  ∞ persistent           │
│ directory: ~/app · sandbox: agent37 instance f7k2m9qx3a │
╰──────────────────────────────────────────────╯
› /persistent Start tonight's shift. Read night/FOREMAN.md and follow it until 06:30.
• Read night/FOREMAN.md, night/queue.md (12 tickets, all 4 fields present)
• Wrote 12 briefs to night/briefs/ (T-14 … T-25)
• Ran node night.js start T-14
  └ POST /v1/instances template=night-worker → 201 ab12cd34ef
  └ POST ab12cd34ef.agent37.app/v1/responses gpt-6.3-astra · medium → session 7f3e0b6c
• Ran node night.js start T-15 → c9d1e2f3a4 · session 1a2b3c4d
• Ran node night.js bestof3 T-21 → 3 forks of e5f6a7b8c9 · running
◷ Resting. Next check 22:41 · no tokens used while waiting
  workers 5/6 · verify green 0 · parked 0 · stop at 06:30 · nightUsd 0.00/80
› Steer with Enter · queue with Tab
[night] 0:codex*                                   "foreman" 22:31 13-Dec-26
```

### Article image 10 — [article-media/10-HZvkjKmXIAAYTB8.jpg](article-media/10-HZvkjKmXIAAYTB8.jpg) (1165x632)

Placed in section 04, Option B, after the 22:30 cron code. Screenshot of an Agent37 marketing section "Runs whatever you build with." AGENTS: Hermes, OpenClaw, Claude Code, Codex, OpenCode, Grok, Pi, "Plus your own Docker image." MODELS: Claude, OpenAI, Gemini, Grok, "Managed models, or bring your own key." APPS: Gmail, Slack, Notion, GitHub, Google Calendar, "1,000+ app connections via Composio." PAID TOOLS: Web scraping, Social data, People & companies, Image & video, Email & calls, "Bought one call at a time, about a cent each, through Perflo. No vendor accounts, no keys." "Custom skills & plugins — Preinstall your own skills, prompts, and tools with a custom template." "Scheduled runs — Give an agent a cron schedule; it runs unattended and you read the results."

### Article image 11 — [article-media/11-HZvl8mMX0AAgiQN.jpg](article-media/11-HZvl8mMX0AAgiQN.jpg) (2400x1632)

Placed in "05. Give every ticket its own sandbox". Flow diagram "One ticket's path through night.js", subtitle "THE MODEL DECIDES WHAT TO DISPATCH · CODE DOES THE DISPATCHING AND THE COUNTING".

- (1) "Create sandbox — night-worker · POST /instances" → (2) "Send the brief — Astra · medium · POST /responses" → (3) "Poll the session — active_response_id null = done" → (4) "Verify via exec — npm run verify · exit_code 0?" → (5) "Diff budget — git diff --shortstat · ≤ 1,500 lines".
- (4) loops back on "exit ≠ 0" to the "Fix loop — gate output goes back to the same session · tries ≤ 3 · rounds ≤ 2", which retries (2).
- (5) "within budget" → (6) "Reviewer · fork — fresh · Astra low · PASS / FAIL". Reviewer FAIL · file:line notes returns to the Fix loop. Reviewer PASS → "Pull request — night/T-14 → main · ledger: pr".
- Fix loop exhausted → (7) "Parked + NOTES.md — out of time, tries, rounds, diff, or 06:30 · ledger: parked · reason".
- Side note: "every arrow is one Agent37 or git call — the worker's chat never decides if a gate passed".
- Bottom: "CAPS (in code, the model can't change them) — parallel 6 · ticketMinutes 90 · tries 3 · diffLines 1500 · reviewRounds 2 · stopAt 06:30 · nightUsd 80 · STOP file → halt before the next dispatch".
- Sources: "Agent37 API: POST /v1/instances · {id}.agent37.app/v1/responses · GET /v1/sessions/{id} · POST /v1/instances/{id}/exec · fork".

### Article image 12 — [article-media/12-HZvmTzZXQAA2WjY.jpg](article-media/12-HZvmTzZXQAA2WjY.jpg) (1165x732)

Placed in section 05 under "On Agent37 · watch a worker without waking anything". Screenshot of an Agent37 section "We run the infrastructure." / "Connect your apps, keep your files, and see what's happening in every sandbox." Four panels: "Networking — Give your app an authenticated URL. Expose public ports or connect your own domain." (:3000 → demo-3000.agent37.app, KEY REQUIRED; :8080 → app.yourdomain.com, YOUR DOMAIN); "Lifecycle — Start, stop, resize, or restart. Turn on auto-sleep to pause compute charges while idle." (Running → Sleeping → Waking → Running; "No activity → sleep", "New request → wake"); "Storage — Keep files across sessions, sleep, and restarts. Restore from automatic backups when you need to." (~/workspace: memory.json 24 KB preserved, reports/results.csv 128 KB preserved, "Backup complete 02:00 UTC"); "Observability — Track CPU, memory, and disk usage. Read logs to see what ran and what needs attention." (CPU 38%, RAM 1.2 GB; 02:00:01 worker connected; 02:00:04 Job completed). Footnote "Illustrative previews".

### Article image 13 — [article-media/13-HZvmiMYXoAAqO8P.jpg](article-media/13-HZvmiMYXoAAqO8P.jpg) (2400x1440)

Placed in "06. Run hard tickets three ways". Diagram "Best-of-3 for one hard ticket", subtitle "FORK THE WARM WORKER · BRANCH THE DATA · THREE APPROACHES · CODE PICKS THE WINNER".

- "Warm worker — T-21, idle · no active turn" → (1) three forks: "A1 · obvious route — rewrite query layer · fork 1 · own URL"; "A2 · told to avoid A1 — add index + batch · fork 2 · own URL"; "A3 · smallest change — cache at the edge · fork 3 · own URL".
- (2) each fork → its own "Neon branch — copy-on-write".
- (3) → (4) "Ranked by code" table: A2 ✓ +610, 3m58s; A1 ✓ +1,240, 4m12s; A3 ✗ – –. Rules: "1. verify must exit 0 · 2. smaller net diff wins · 3. faster tests break ties".
- → "Reviewer reads A2 only — one review, not three".
- (5) "In the morning — morning report: winner A2 + why · A1 kept as runner-up in branch · A3 notes · losing forks and their Neon branches deleted · keep to 1–2 tickets a night (3x tokens)".
- Footnote: "Agent37 docs: Fork an agent with its data (fork + Neon branch, about 30 s for three). Ranking values are an example."

### Article image 14 — [article-media/14-HZvmyvyWkAAtR0i.jpg](article-media/14-HZvmyvyWkAAtR0i.jpg) (2400x1488)

Placed in "07. Check the work with code". Funnel diagram "Four gates between a ticket and your morning", subtitle "EXAMPLE NIGHT · 12 TICKETS IN · 8 PULL REQUESTS OUT · 4 PARKED WITH NOTES".

- Top: "12 · Tickets dispatched — queue.md · 4 fields each".
- (1) "10 · verify exits 0 — exec · run by code" → parked "T-19, T-25 — 3 tries till red · cut at 06:30".
- (2) "9 · Within diff budget — ≤ 1,500 lines · no fenced files" → parked "T-22 — +2,900 lines".
- (3) "8 · Reviewer PASS — fresh fork · Astra low" → parked "T-23 — FAIL × 2 rounds".
- (4) "8 · Pull requests — night/T-* → main".
- Notes: "verify runs inside the worker's own sandbox, so the gate reads the same disk the worker wrote to"; "parked tickets keep their branch and NOTES.md · they're the first thing you read at 07:30".
- Sources: "Gates run by night.js: exec on the worker's sandbox, git diff, a fresh reviewer fork, CAPS. Counts are the example night in this guide."

### Article image 15 — [article-media/15-HZvnfaJXkAAgpRw.jpg](article-media/15-HZvnfaJXkAAgpRw.jpg) (1600x730)

Placed in "08. Read the morning report". Mock Slack post in workspace "acme-dev", channel "# night-shift" (sidebar: general, deploys, night-shift, reviews). Posted by "night foreman" (APP) at 07:02:

```
Night shift · Sun 13 → Mon 14 Dec · 12 tickets
1 · Decide before tonight
  • T-19 parked after 3 tries: the invoice rounding test expects banker's rounding, the code uses half-up. Which one is right?
  • T-22 parked at +2,900 lines: the ORM upgrade touches 41 files. Split into two tickets, or raise the budget?
2 · PRs ready (8), biggest first
  • #412 T-14 billing → strict TS · +612 −1,880 · review PASS
  • #417 T-21 /reports p95 412 → 238 ms · A2 won (smaller diff than A1, A3 failed verify)
  • #413 T-15 invoice tests to 84% · #414 T-17 dead exports · #415 T-16 · #416 T-18 · #418 T-20 · #419 T-24
3 · Parked (4)
  • T-19 tries · T-22 diff budget · T-23 review FAIL ×2 · T-25 cut at 06:30. Notes in night/briefs
```

Footer counters: "8 PRs", "4 parked", "$78.60 tokens (est.)", "$0.40 Agent37 compute".

### Article image 16 — [article-media/16-HZvnkuoWwAAQBLi.jpg](article-media/16-HZvnkuoWwAAQBLi.jpg) (2400x1128)

Placed in section 08 after "That loop is the factory…". Timeline "06:30 → 07:30, then back to sleep", subtitle "STOP DISPATCH · FINISH OR PARK · REPORT FROM THE LEDGER · DELETE WORKERS · SLEEP UNTIL 22:30", and "you read: parked tickets → big PRs → small green PRs".

- 06:30 (1) "Stop dispatch — night.js stopAt"
- 06:30–06:55 (2) "Finish or park — running tickets end"
- 07:00 (3) "Report cron — reads ledger.jsonl"
- 07:05 (4) "Post to Slack — via Composio"
- 07:10 (5) "Clean the floor — delete workers, forks" → (6) "Foreman sleeps — disk-only billing", which loops back via "22:30 cron wakes it for the next shift".
- Footnote: "Agent37 crons wake a sleeping instance and run on a fresh session; a stopped instance is skipped; auto-sleep bills disk only."

## Source oddities noted while inspecting

- In the article text, block 210 ends with a leftover authoring placeholder, "Insert image: fig-morning.png", appended to the bullet "foreman: turn on auto-sleep so it bills disk only until the 22:30 cron wakes it". It is kept verbatim in the reconstruction. Image 16, the morning timeline, follows two paragraphs later.
- Markdown block 180 (section 07) is a stray duplicate of the section heading and intro rather than a code sample; see article-reconstructed.md.
