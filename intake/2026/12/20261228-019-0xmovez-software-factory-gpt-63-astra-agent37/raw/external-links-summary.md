# External links summary — @0xCodez post 2137619388945604997

15 fetched pages in `external/` (kept in the working folder, not copied into the store bundle). Seven are GitHub repos linked from `@0xCodez`'s note tweet (`[link within post]`). The other eight are linked from, or embedded in, `@0xMovez`'s quoted X Article.

## Linked from @0xCodez's post

### 1. poteto/noodle — http://github.com/poteto/noodle

File: `external/github.com_poteto_noodle.html`. "Noodle — Skill-based agent orchestration. Built in Go." The README is short: install by giving an agent the instructions at `https://raw.githubusercontent.com/poteto/noodle/main/INSTALL.md`, or follow the getting-started guide; full docs at noodle-run.github.io/noodle. MIT license. About 1.2k stars, 134 forks. In the post it is the terminal alternative for STEP 2, "DRAW YOUR MAP".

### 2. cursor/plugins · pstack — http://github.com/cursor/plugins/tree/main/pstack

File: `external/github.com_cursor_plugins_tree_main_pstack.html`. pstack is Lauren Tan's ("poteto") Cursor plugin of the skills she uses daily at Cursor. She describes herself as having worked on large codebases at Meta, Netflix and Cursor and as being on the React core team. Goal: less code, higher quality, and "fearless parallelism" through verifiable work; any model can be used.

- Install: `/add-plugin pstack` in Cursor; in Claude Code `/plugin marketplace add cursor/plugins` then `/plugin install pstack@cursor-plugins` (commands get the `pstack:` prefix there).
- Start: run `/setup-pstack` (pick reasoning budget and models), then use `/poteto-mode` for rigorous work. `/poteto-help` helps newcomers.
- `/poteto-mode` matches a task to one of twenty-two playbooks (investigation, bug fix, perf, hillclimb, runtime/trace forensics, feature, refactoring, prototype, visual parity, authoring a skill, eval, babysit, shipping, autonomous run, autopilot-full, autopilot-stack, session pickup, pause safely, multi-phase plan, worktree cleanup, opening a pr) and calls the other skills as needed.
- Overnight example in the README, the same prompt the post quotes: `/poteto-mode i'm going to bed. land the stack even if ci flakes. i want everything merged by morning.`
- Defaults: code, prose and judgment go to Opus 5.5 at xhigh; default review panel is Fable 5.2 / Opus 5.5 / Gemini 4 Neon.
- The skills table lists about 37 slash skills, including `/make-bot-ui` ("a page or dashboard whose buttons wake a Grok Bot over a webhook, including the sender-key handoff and Tailscale"), `/how`, `/setup-pstack`, `/in-your-own-words`, `/automate-me` (drafts your own `<name>-mode` skill from your transcripts). The post says "all 60 of her skills"; the README table itself lists fewer slash skills.
- Also ships a dormant "benny" automation pack (Slack issue triage, reproduce and fix with UI evidence), Cursor-only. MIT license.

### 3. poteto/how — http://github.com/poteto/how

File: `external/github.com_poteto_how.html`. "How — a Cursor skill for explaining codebases." A Cursor plugin adding `/how`: explain a subsystem, feature or flow at the level of a senior engineer onboarding. Two modes: Explain (Overview, Key Concepts, How It Works, Where Things Live, Gotchas) and Critique (explain, then independent critics across models look for architectural problems). Complex questions fan out to 2–4 parallel explorer subagents, then a synthesis agent reconciles them. MIT. About 1.3k stars, 80 forks.

### 4. poteto/verification-skill-example — http://github.com/poteto/verification-skill-example

File: `external/github.com_poteto_verification-skill-example.html`. "Private reference. Heavily fictionalized example of a project-local verification skill + behavior-level feature map for a large desktop app." Nothing is a real product ("Atlas" / "Harbor Labs" are made up). Layout: `.cursor/skills/verify-atlas/SKILL.md` (launch, doctor, drive, prove, clean up) and `references/features/` with a README index and about 30 feature files. Argues a skill + feature map beats a wiki for agents because it is scoped, actionable, sweepable and maintained as code. The agent matches a change to feature files, runs doctor, drives entry points and paths, and captures evidence (screenshot, DOM assertion, clipboard, network, reload). Driver scripts are intentionally omitted. About 373 stars, 47 forks.

### 5. microsoft/playwright — http://github.com/microsoft/playwright

File: `external/github.com_microsoft_playwright.html`. Playwright is Microsoft's framework for web testing and automation across Chromium, Firefox and WebKit with one API, on Linux, macOS and Windows, headless or headed. Also available for Python, .NET and Java. Includes a test runner, CodeGen recording, Trace Viewer, a VS Code extension, an MCP server and a CLI for coding agents. Apache-2.0. About 103.7k stars, 7.4k forks. In the post: "let an agent click through it and record a video".

### 6. antithesishq/bombadil — http://github.com/antithesishq/bombadil

File: `external/github.com_antithesishq_bombadil.html`. "Bombadil — Property-based testing for web and terminal UIs, autonomously exploring and validating correctness properties, finding harder bugs earlier." Runs locally, in CI, and inside Antithesis. Links to the Bombadil Manual, installation and examples. MIT. About 4.4k stars, 148 forks. In the post: "let another one try to break it".

### 7. poteto/brainmaxxing — http://github.com/poteto/brainmaxxing

File: `external/github.com_poteto_brainmaxxing.html`. "Stupid simple persistent memory for Claude Code." A markdown vault (also an Obsidian vault) the agent reads at session start and writes to when it learns something. Starter content: 16 engineering principles. Six skills: `/reflect`, `/ruminate`, `/meditate` (learning loop), plus `/plan` and `/review`; two hooks inject and rebuild the brain index. "/reflect alone gets you most of the value." MIT. About 605 stars, 41 forks. In the post: "for lessons that don't fit in a rule".

## Linked from or embedded in the quoted @0xMovez article

### 8. Agent37 home — https://www.agent37.com/

File: `external/www.agent37.com_.html`. "The Cheapest Sandbox for Agents. 94% lower cost than most sandbox providers." Backed by Y Combinator, "$5 free credit". Hosts agent harnesses (Hermes, OpenClaw, Claude Code, Codex, OpenCode, Grok, Pi, or your own Docker image). Unit rates shown: $0.0011 per vCPU-hour, $0.00096 per GB-hour memory, $0.00011 per GB-hour disk, metered by the minute. Compares monthly cost against Hetzner, AWS EC2, Daytona, E2B, Cloudflare, Modal and Vercel. Features: networking, lifecycle/auto-sleep, persistent storage with backups, observability, Composio app connections, scheduled runs.

### 9. Agent37 Codex hosting — https://www.agent37.com/solutions/codex-hosting

File: `external/www.agent37.com_solutions_codex-hosting.html`. "Codex hosting that remembers where it left off." Runs OpenAI's Codex on a persistent, always-on instance "from $4.72/mo" (2 vCPU / 4 GB; disk $0.08 per GB-month), provisioned with `POST /v1/instances` from the `agent37-codex` template. Each instance gets `https://{id}.agent37.app`; `POST /v1/responses` streams turns over SSE. Standard instances run in gVisor with a hard disk quota; VMs run their own kernel. You bring your own OpenAI account. Linked twice in the article (the "factory floor on Agent37" bullet and section 02).

### 10. Agent37 docs: Host Codex — https://www.agent37.com/docs/agents-api/codex.md

File: `external/www.agent37.com_docs_agents-api_codex.md.html`. How to run Codex on its own always-on instance signed in to your own OpenAI account. Create with `POST https://api.agent37.com/v1/instances` and template `agent37-codex`. Gateway on port 3737, terminal on 7681, file browser on 8080. Connect OpenAI either by a device login (`codex login --device-auth` via a signed URL for port 7681) or by passing `OPENAI_API_KEY`; a device login logs out an API-key login, so use one per instance. Covers models, bringing your own model, connecting apps, custom images, image source and troubleshooting (`auth_error`, unhealthy until an account is connected). Linked from the article's "Agent37 - the floor" bullet.

### 11. Agent37 docs: Crons — https://www.agent37.com/docs/agents-api/crons.md

File: `external/www.agent37.com_docs_agents-api_crons.md.html`. A cron is a prompt plus a five-field schedule on one instance. Each firing wakes the instance if asleep, runs on a fresh session, and lets it sleep again. A stopped instance stays stopped (firing recorded `skipped` / `instance_stopped`); missed windows are skipped, never backfilled. The `agent37 cron` CLI inside agent images lets the agent schedule itself with the instance's own credential. Crons cost nothing to hold; you pay the compute minutes and services the turn uses. Linked in the article conclusion.

### 12. OpenAI: Introducing GPT-6.3 Astra — https://openai.com/index/introducing-gpt-6-3-astra/

File: `external/openai.com_index_introducing-gpt-6-3-astra_.html`. OpenAI's launch page: "GPT-6.3 Astra, our new flagship model for your hardest work." Sections include software and hardware engineering, visual and audio intelligence, professional work, Persistent mode, safety and alignment, pricing and availability. Claims a new frontier across coding, visual design and professional work; on Terminal-Bench 4.1 it scores higher than Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable's cost per task. Benchmark table compares GPT-6.3 Astra, Claude Opus 5.5, Claude Fable 5.2 and Gemini 4 Neon. This is the link in the embedded @OpenAI launch post.

### 13. ChatGPT Learn: Long-running work (Persistent mode) — https://learn.chatgpt.com/docs/long-running-work

File: `external/learn.chatgpt.com_docs_long-running-work.html`. "Keep multi-step work focused with clear outcomes and completion criteria." Persistent mode lets Codex keep working toward a goal over time and keep iterating without another prompt; it can use substantially more tokens. Off by default; enable in Settings > General, pick GPT-6.3 Astra, and select the infinity button. Reasoning effort is fixed while Persistent mode is active. "/persistent vs /goal": the old /goal workflow relied on reminders between turns; on supported models both `/persistent` and `/goal` turn on Persistent mode. Linked from the embedded @pvncher post.

### 14. OpenAI API docs: Using GPT-6.3 (prompting best practices) — https://developers.openai.com/api/docs/guides/latest-model

File: `external/developers.openai.com_api_docs_guides_latest-model.html`. Model guide. The "Prompting best practices" section says to start from your existing prompt and remove broad formatting/style instructions one at a time while keeping required conventions. It quotes Codex system-prompt excerpts: independent judgment (on pushback, defend sound reasoning, investigate if unsure, correct mistakes), task completion (for unsupervised tasks define verification and keep going past blockers within scope), and progress updates (brief commentary roughly every 60 seconds). Linked from the embedded @ericlim post.

### 15. 0xMovez Substack — https://substack.com/@0xmovez

File: `external/substack.com_@0xmovez.html`. Profile page "0xMovez AI" (@0xmovez), "3.2K+ subscribers", 3 publications listed under recommendations. No post text was captured beyond the profile header. Linked in the article's blockquote "Before the alpha, follow my Substack for more".
