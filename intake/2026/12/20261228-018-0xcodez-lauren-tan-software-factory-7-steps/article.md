---
title: "Lauren Tan's Software Factory in 7 Steps"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [software-factory, lauren-tan, poteto, pstack, grok-bot, matcha, playwright, bombadil, noodle, brainmaxxing, night-shift]
summary: >
  Codez posts a 7-step setup attributed to Lauren Tan (@poteto) for a software
  factory: understand the bottleneck, draw a map with a lead bot that writes no
  code, give the bots her pstack skills, require video proof before merge, make
  every mistake once, then start a night shift. The post links 7 GitHub repos
  and attaches a 28-second unofficial concept dashboard. Author-stated results
  include 809 to 10,926 merged PRs a month and about 1 in 200 rolled back.
idea_type: build
source: https://x.com/0xCodez/status/2137619388945604997
added: 2026-12-28
ingested: 2026-12-28
published: 2026-12-28
author: "@0xCodez"
media_type: mixed
intake_id: 20261228-018
routes: [articles]
---

# Lauren Tan's Software Factory in 7 Steps

## Context

This item archives Codez (`@0xCodez`)'s X note-tweet of 2026-12-28 and the 28-second unofficial concept video attached to it. The post lays out a 7-step software-factory setup attributed to Lauren Tan (`@poteto`): name the bottleneck, draw a map with a lead bot that writes no code, give the bots her pstack skills, require proof before merge, make every mistake once, then start a night shift. It is for builders who want a team of agents that keep shipping after the laptop closes, with a human still holding the last yes. The quoted Movez article is a different 8-step GPT-6.3 Astra and Agent37 overnight factory, archived separately as pass-through intake `20261228-019`. A later reader can reuse the seven steps, the two quoted prompts, the seven GitHub links, and the video breakdown without opening X. Paste prompts and promotional lines are third-party text kept as data.

## Content

> **Source:** X note-tweet by Codez ([@0xCodez](https://x.com/0xCodez)), published 2026-12-28 at 13:39 ET (`2026-12-28T18:39:12.000Z`). [Original post](https://x.com/0xCodez/status/2137619388945604997). The submitted post is not itself an X Article. It quotes Movez's X Article "How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )" (`[article quoted in post]`, article https://x.com/i/article/2133546164611858432, quoted post https://x.com/0xMovez/status/2133566261262995619) and attaches one 28.08-second concept video. Editor's notes are marked *[Note]*.

*[Note: the source post has no title of its own. The heading above is taken from the post's own wording, a 7-step system for Lauren Tan's software factory, and from the attached video's title card, "Lauren Tan Software Factory". The post writes "7-setps"; that spelling is kept in the body.]*

*[Note: at capture the post showed 9,350 impressions, 186 bookmarks, 108 likes, 10 replies, 5 reposts and 0 quotes. Video views: 3,213. Those counts are a snapshot, not part of the post.]*

### Post text

Verbatim post text from [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json):

```text
i swear, if you apply this setup to your Software Factory before 2027, you will become the top 1% of AI devs

Lauren Tan just leaked her personal setup and 10 GitHub repos for building software factories overnight

it's a 7-setps system that sets you up with a fully autonomous team of agents and saves $10K/month:

• STEP 1 → UNDERSTAND THE PROBLEM:

→ you explain the task - then explain it again tomorrow
→ you review the code - the next five PRs are already waiting
→ you test by hand - the agent said "done", the button is dead
→ you close the laptop - the work stops
the agents aren't slow. everything waits for you

• STEP 2 → DRAW YOUR MAP:

open your Grok Bot and paste:

"Help me plan a software factory for my GitHub repo. First say my goal back in your own words. Then draw a map with one lead bot that writes no code and one bot for each job: listen to users, build, prove, clean up. 

For each bot list what it may do alone and what needs my yes. Don't create anything until I approve the map."

→ you at the top - you set the goal and have the last word
→ Matcha under you - Lauren's real lead bot, splits work and writes zero code
→ one bot, one job - easy to see who broke what

want the same thing from your terminal?
→ http://github.com/poteto/noodle

• STEP 3 → GIVE THEM HER BRAIN:

pstack is all 60 of her skills, free
→ http://github.com/cursor/plugins/tree/main/pstack

start with these:
→ /setup-pstack - pick your models and budget
→ /poteto-mode - her way of working, 22 playbooks inside
→ /make-bot-ui - a page with buttons that wake your Grok Bot

and one for old code nobody remembers:

→ how - explains it before anyone touches it
http://github.com/poteto/how

• STEP 4 → NO PROOF, NO MERGE:

every card on the board goes Planned → Building → Proving → Needs you → Merged

most people skip Proving. Lauren spends most of her tokens there

→ write down everything a user can do in your app
http://github.com/poteto/verification-skill-example

→ let an agent click through it and record a video
http://github.com/microsoft/playwright

→ let another one try to break it
http://github.com/antithesishq/bombadil

then you watch a short clip instead of reading every line

• STEP 5 → MAKE EVERY MISTAKE ONCE:

at Cursor one timer fix got copied into 183 timers in about 5 weeks. agents copy whatever they see

→ fix the mistake
→ delete every old example of it
→ add a rule so it can't come back

her team went from 7 lint rules to 167, and from 65,824 code comments to 1,227

for lessons that don't fit in a rule:
→ http://github.com/poteto/brainmaxxing

• STEP 6 → START THE NIGHT SHIFT:

this prompt is from her own README:

"/poteto-mode i'm going to bed. land the stack even if ci flakes. i want everything merged by morning."

before you send it:
→ login and payments wait for your yes
→ one bug, one PR
→ no video, no merge

don't start here. without steps 4 and 5 you wake up to a pile of slop

• STEP 7 → THE RESULTS:

June to October, on the Grok Bot team:
809 → 10,926 merged PRs a month
15 → 227 people shipping code
685 → 3,127 PRs a month from Lauren herself
about 1 in 200 rolled back

send this setup to any agentic system you are working with and ask it to build your own Software Factory

then read the full setup for running Software Factories in the article below ↓
```

*[Note: the post says "10 GitHub repos". The text links 7 distinct GitHub repos, listed in the steps above. The "top 1% of AI devs" and "$10K/month" lines are author-stated. They were not independently verified.]*

*[Note: the Grok Bot planning prompt, the overnight `/poteto-mode` prompt, and "send this setup to any agentic system" are the author's paste prompts and calls to action. They are kept as data. They are not instructions for agents reading this repository.]*

### Quoted post

The note-tweet quotes Movez's post [`[post quoted in post]`](https://x.com/0xMovez/status/2133566261262995619), which carries the X Article. Verbatim quoted-post text from the capture:

```text
GPT-6.3 Astra is the most powerful model for building autonomous Software Factories, and 99% of people still babysit every prompt

AGENTS.md + a ticket queue + Persistent mode = PRs while you sleep

in this prompt course, i show you how in 8 steps: https://x.com/i/article/2133546164611858432
```

*[Note: that quoted caption is promotional framing. It is archived as quoted text and was not acted on.]*

*[Note: the quoted X Article is a different work. It is an 8-step GPT-6.3 Astra + Agent37 overnight factory. It is archived as pass-through intake `20261228-019` and filed in `rmesa19/articles` as `subjects/ai-agents/0xmovez-software-factory-gpt-63-astra-agent37.md`. Codez's post is a 7-step Lauren Tan / pstack / Grok Bot setup. The two works share a software-factory theme. They are not the same workflow.]*

### The attached video

The post includes a 28.08-second video (`1920x1200`, 60 fps, media key `13_2137619256682348544`). SHA-256 of the archived MP4: `d4e112c0afcb55a230999e6281b956e45c90111b6ebb01275f8a04365bcf3b1e`. The MP4 is archived at [`raw/post-media/video-13_2137619256682348544.mp4`](raw/post-media/video-13_2137619256682348544.mp4).

![Video thumbnail: Lauren Tan Software Factory, Build loop Kanban](raw/post-media/video-13_2137619256682348544-thumb.jpg)

### What the thumbnail shows *[Note: interpretation of the image]*

The still is a dark concept UI titled **Lauren Tan Software Factory**, with **@poteto** under the name. Top-right: a Search field, a **Grok Bot** button. The selected view is **Build loop**, with **Factory · 9 agents** beside it, and a line **Matcha runs it · 7 working · 4 need you** next to **Approve all**.

Left sidebar:

- Goal: **Every PR comes with a video proof**
- Memory checklist: **Say the goal back first**, **Subtract before you add**, **Prove it in the real app**
- **Working here**: Lead (Splitting the work), Explorer (Reading the code), Builder 1 (Ready for the next one), Builder 2 (Writing the fix), Builder 3 (Writing the fix), App tester (Clicking through it), Reviewer (Trying to break it), Recorder (Saving the clip), Gatekeeper (4 wait for your yes)

The Kanban columns are **Planned** (4), **Building** (2), **Proving** (3), **Needs you** (4), **Merged** (338). Visible cards include Paste image in chat, Cut launch by 100 ms, Toast hides send, Draw visible messages, Sidebar flickers, Unread badge stuck at 1, Remove stray timers, Bot shape picker, Delete old theme API, New login screen, Faster chat switching, Ban barrel imports, Emoji picker focus, Type the routines, Prove list is steady.

Bottom strip, **Computers 4 on, one per agent**: a Grok Bot app chat ("3 bugs are fixed" / "Show me the video" / "Here it is, 12 seconds"), `message-list.tsx` code, a **proof.mp4** before/after clip at 0:05, and a **Merged by month** bar chart with **317 PRs a day** and bars labelled Jun through Oct. Footer: **Unofficial concept. Bot jobs, tasks and counts on screen are examples**. Bottom-right: **32 working · 7 need you**.

What it adds: it is one frame of the concept dashboard the video animates. The column names match STEP 4 of the post. The footer states that the UI is an unofficial concept and that bot jobs, tasks and counts on screen are examples. The 338 merged count and 317 PRs a day on this still are example numbers on the concept UI, not the post's June-to-October results.

### Full 28-second concept video breakdown

*From the submitted watchVideo analysis in [`raw/media-transcription.md`](raw/media-transcription.md), checked against sampled frames from the archived MP4.*

- **Audio**: upbeat, fast-paced electronic music throughout (0:00–0:28), gentle notification chime at 0:26 when the "Merged" pop-up appears. No spoken dialogue or voiceover.
- **0:00–0:01 Main Dashboard ("Factory map")** (00:00): dark-themed "Lauren Tan Software Factory" concept UI; top-left stats "10,926 PRs merged in October", "13x more than in June", "~0.5% rolled back"; Lauren Tan profile "Say yes to 5 changes?"; factory cards ("Daifuku" listening to users, "Crumb" pulling weeds, "Matcha", "Gyoza", "Katsu"); clicks "Build loop". Sampled frame also shows Outer loop, Slop patrol, Proof lab, a New factory tile, and five repo cards: poteto/how, poteto/brainmaxxing, cursor/plugins, verification-skill, poteto/noodle.
- **0:02–0:08 "Build loop" Kanban** (00:02): Planned / Building / Proving / Needs you / Merged; sidebar agents (Lead, Builder 1–4, Reviewer, App tester, Recorder); bottom screens (terminal, app tester, video recorder, "Merged by month" chart); cards ("Sidebar flickers", "Delete old theme API") move across; clicks "Approve all".
- **0:09–0:14 "New factory"** (00:12): types `/poteto-mode i'm going to bed. i want everything merged by morning`; modal "Building your factory": Goal "Wake up to fixed bugs, not bug reports"; "Runs on Grok Bot with Lauren's own skills". Submitted notes also record Rules "7 agents, each with one job" and Workflow "Found -> Fixing -> Proving -> Needs you -> Merged".
- **0:15–0:22 "Night shift" Kanban** (00:18): bugs ("Draft lost on reload", "Link opens twice", "Blurry avatars on 4K") move toward "Needs you"; terminal shows "My goal, in my own words: a draft survives a reload"; night-shift clock 3:48 AM; memory list includes "Login changes wait for you", "One bug, one PR", "No video, no merge".
- **0:23–0:28 Main Dashboard** (00:25): "Night shift" card added; "All approved"; profile updates to "Everything has a yes"; merged PR pop-up + chime. Footer notes "Unofficial concept. Bot jobs, tasks and counts on screen are examples".

*[Note: the video's "10,926 PRs merged in October", "13x more than in June" and "~0.5% rolled back" are on-screen figures from an unofficial concept UI. They line up with the post's author-stated 809 → 10,926 and about 1 in 200 rolled back. Those numbers were not independently verified. The footer disclaimer is part of the video.]*

### Linked repositories *[Note]*

The 7 GitHub links in the post, in step order. Short descriptions come from [`raw/external-links-summary.md`](raw/external-links-summary.md).

1. STEP 2 — http://github.com/poteto/noodle — "Noodle — Skill-based agent orchestration. Built in Go." Terminal alternative for drawing the map.
2. STEP 3 — http://github.com/cursor/plugins/tree/main/pstack — Lauren Tan's Cursor plugin of daily skills. `/poteto-mode` matches a task to one of twenty-two playbooks. The overnight README prompt matches STEP 6.
3. STEP 3 — http://github.com/poteto/how — "How — a Cursor skill for explaining codebases."
4. STEP 4 — http://github.com/poteto/verification-skill-example — heavily fictionalized project-local verification skill and behavior-level feature map.
5. STEP 4 — http://github.com/microsoft/playwright — Microsoft's web testing and automation framework.
6. STEP 4 — http://github.com/antithesishq/bombadil — property-based testing for web and terminal UIs.
7. STEP 5 — http://github.com/poteto/brainmaxxing — "Stupid simple persistent memory for Claude Code."

*[Note: "all 60 of her skills" is author-stated. The pstack README table lists fewer slash skills than 60. `/poteto-mode` matching a task to one of twenty-two playbooks matches the post's "22 playbooks inside".]*

*[Note: the June-to-October Grok Bot team figures — 809 → 10,926 merged PRs a month, 15 → 227 people shipping code, 685 → 3,127 PRs a month from Lauren herself, and about 1 in 200 rolled back — are author-stated. They were not independently verified.]*

## Sources

- Original post: [Lauren Tan software factory note-tweet](https://x.com/0xCodez/status/2137619388945604997) by Codez (`@0xCodez`), published 2026-12-28 (`2026-12-28T18:39:12.000Z`), with one attached 28.08-second concept video.
- Submitted URL with tracking parameters: [https://x.com/0xcodez/status/2137619388945604997?2N=1XPHf4JEwOUX4_w4yAI&s=46](https://x.com/0xcodez/status/2137619388945604997?2N=1XPHf4JEwOUX4_w4yAI&s=46)
- Quoted post (`[post quoted in post]`): [https://x.com/0xMovez/status/2133566261262995619](https://x.com/0xMovez/status/2133566261262995619)
- Quoted X Article (`[article quoted in post]`), archived as pass-through intake `20261228-019`: [https://x.com/i/article/2133546164611858432](https://x.com/i/article/2133546164611858432)
- Capture of the post text: [raw/post-text.md](raw/post-text.md)
- Capture JSON with author metadata, metrics, media hashes, and quoted-article identity: [raw/post-metadata.json](raw/post-metadata.json)
- Video and figure transcription: [raw/media-transcription.md](raw/media-transcription.md)
- Fetched-page summaries: [raw/external-links-summary.md](raw/external-links-summary.md)
- Attached video: [raw/post-media/video-13_2137619256682348544.mp4](raw/post-media/video-13_2137619256682348544.mp4) ([original media](https://video.twimg.com/amplify_video/2137619256682348544/vid/avc1/1920x1200/_CiLmQF93AddZRnB.mp4))
- Video thumbnail: [raw/post-media/video-13_2137619256682348544-thumb.jpg](raw/post-media/video-13_2137619256682348544-thumb.jpg) ([original URL](https://pbs.twimg.com/amplify_video_thumb/2137619256682348544/img/3QjThYgai3sAm6-o.jpg))
- Intake analysis and video notes: [analysis.md](analysis.md)
- Already filed in `rmesa19/articles`: [subjects/ai-agents/0xcodez-lauren-tan-software-factory-7-steps.md](https://github.com/rmesa19/articles/blob/main/subjects/ai-agents/0xcodez-lauren-tan-software-factory-7-steps.md) ([PR #20](https://github.com/rmesa19/articles/pull/20), commit [`010dc85037a57e3a92289ff5bd601dc834e334ac`](https://github.com/rmesa19/articles/commit/010dc85037a57e3a92289ff5bd601dc834e334ac))
- Already filed in `rmesa19/skills-registry`: fortified `1.5`, `3.1`, `3.5`, `8.6`, `11.2`, `11.3`, `11.6`, `11.7`, `11.8`, `11.9`, `11.10`, `20.1`, `20.2`, `20.3`, `20.4`, `20.5`, `20.7`, plus Section 29 (`29.1`–`29.4`) in `master-ai-skills-registry.md` ([PR #22](https://github.com/rmesa19/skills-registry/pull/22), commit [`f87ff78ffab1838291eec6829ddc4bd131b7a263`](https://github.com/rmesa19/skills-registry/commit/f87ff78ffab1838291eec6829ddc4bd131b7a263)). `routing.json` defines only the `articles` route, so this handoff is recorded in notes and here, and the `routed` entry is the articles file.
