---
title: "Lauren Tan's Software Factory (5 unofficial slides)"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [software-factory, lauren-tan, poteto, pstack, grok-bot, design-principles, project-goals, empirical-research, 20-bot-system, ledger]
summary: >
  chuplung posts five unofficial slides attributed to Lauren Tan (@poteto):
  feedback, crashes or a schedule wake the bots; a human chooses the work; a
  lead bot splits it into non-overlapping slices for cloud coding agents; an
  independent bot verifies the change in the real app; and a repeated mistake
  becomes a check. The slides name three skills for 2027 — design principles,
  measurable goals and empirical research — and end with a phased setup prompt
  that waits for a human yes before merge, send, delete or spend. The post
  quotes the author's own 20-bot cost article, which itself embeds Lauren's
  "Automate Anything with Grok Bot". Attribution, PR counts, comment cuts and
  cost-savings claims are unverified.
idea_type: build
source: https://x.com/choopyplug1/status/2137665697962492390
added: 2026-12-30
ingested: 2026-12-30
published: 2026-12-28
author: "@choopyplug1"
media_type: mixed
intake_id: 20261228-022
routes: [articles]
---

# Lauren Tan's Software Factory (5 unofficial slides)

## Context

This item archives chuplung (`@choopyplug1`)'s X quote post of 2026-12-28 and the five portrait slides attached to it. The slides lay out an unofficial software-factory guide attributed to Lauren Tan (`@poteto`): a trigger wakes a collect bot, a human chooses the work, a lead bot splits non-overlapping slices, cloud agents build, an independent bot proves the change in the real app, and a repeated mistake becomes a check. It is for builders who want agents to keep shipping after the laptop closes, with a human still holding the last yes. The quoted 20-bot cost article is a different earlier piece by the same author, archived separately as pass-through intake `20261228-023`. This post overlaps Codez's 7-step Lauren Tan factory note-tweet in intake `20261228-018`; the two works share a theme and are not the same workflow. A later reader can reuse the five slides, the three 2027 skills, the ten named repositories, and the phased setup prompt without opening X. Paste prompts and promotional lines are third-party text kept as data.

## Content

> **Source:** X post by chuplung ([@choopyplug1](https://x.com/choopyplug1)), published 2026-12-28 at 4:43 PM ET (`2026-12-28T21:43:12.000Z`). [Original post](https://x.com/choopyplug1/status/2137665697962492390). The submitted post is not itself an X Article. It quotes the same author's earlier X Article [Grok Bot: More Bots, Less Cost. The 20-Bot System](https://x.com/choopyplug1/status/2124533429123322065) (`[article quoted in post]`, article https://x.com/i/article/2124519992410460161) and attaches five images and no video. Editor's notes are marked *[Note]*.

*[Note: the source post has no title of its own. The heading above is taken from slide 1, "Lauren Tan's Software Factory", plus the slide footer that the guide is unofficial.]*

*[Note: at capture the post showed 7,807 impressions, 165 bookmarks, 89 likes, 12 replies, 4 reposts and 0 quotes. Those counts are a snapshot, not part of the post.]*

*[Note: the post says "GrokBot engineer Lauren Tan just shared her software factory setup". The slides themselves say the layout is the post author's drawing, and slide 5 says the guide is unofficial and the prompt is in the author's own wording. The quoted post is not by Lauren Tan; it is @choopyplug1's own article from 22 November 2026. The "just shared" claim, and the attribution and wording of her statements, were not independently verified. Lauren's own article captured in the nested context is "Automate Anything with Grok Bot", about general automation.]*

### Post text

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
holy f*ck... GrokBot engineer Lauren Tan just shared her software factory setup

this is a f*cking game changer

she thinks you'll only need 3 skills in 2027, and all 3 are inside

drop the last slide into GrokBot, thank me later https://t.co/qD4LoPnGRI https://t.co/wE9ESlJnq8
```

*[Note: "drop the last slide into GrokBot, thank me later" is a call to action from the original author. It is kept as part of the saved post. It is not an instruction for agents reading this repository.]*

The two trailing t.co links are `[link within post]`: `https://t.co/qD4LoPnGRI` expands to the photo set, and `https://t.co/wE9ESlJnq8` expands to the quoted post.

### The five slides

The main post attaches five images (`[image attached to post]`). Each slide is transcribed from the original image. Screens, tasks and counts on the slides are examples, as the slides themselves say.

![Slide 1 of 5: Lauren Tan's Software Factory, the whole factory on one belt](raw/post-media/slide-01.jpg)

### What slide 1 shows *[Note: interpretation of the image]*

Slide 1 of 5 is the title card. Header: **GrokBot Software Factory · Lauren Tan**, **Page 1/5**. Title: **Lauren Tan's Software Factory**. Lead: "Her bots build, test and merge the code. She picks what is worth building." A portrait card names **Lauren Tan**, GrokBot engineer, Author of pstack, @poteto.

Five stats sit in a row: **11,000** PRs her team shipped in one month; **3,000** of them were hers, many while she slept; **~0.5%** had to be rolled back; **10** GitHub repos, see page 3; **1** prompt that sets it up, page 5.

**Fig. 1. The whole factory.** Left, "what wakes it up": Slack message, Post on X, Support email, Crash alert. A conveyor runs six stations: **1 Collect** one bot reads all the feedback; **2 Choose** you pick what is worth doing; **3 Split** the lead cuts it, never codes; **4 Build** three bots, three small slices; **5 Prove** a video from the real app; **6 Ship** merged only with proof. A loop returns "people use it and tell you what is wrong". An orange chip: "same mistake twice? it becomes a check". Caption: "Steps and roles come from her talks and posts, the order on the belt is our drawing." Four named bots: **Matcha** splits projects, writes no code; **Sandy** reads thousands of feedback notes a day; **Potato** turns a Slack thread into a finished feature; **Dr Eggbot** designs and repairs her other bots.

**Table 1. Same bots, two ways to run them**

| | Most people | Lauren |
|---|---|---|
| Start of a task | you type a prompt | a complaint or a crash alert wakes a bot |
| Big project | one bot does all of it | the lead cuts it into slices, one bot per slice |
| "Done" | the bot says so | another bot opens the real app and records a video |
| Your job | read every line | pick the work, decide the risky parts |
| Same mistake again | explain it again | a check blocks it for good |

Bottom strip: **Three skills from her newest post 28 December: she thinks you will probably only need these in 2027** — `/design-principles` rules the bots use to make decisions; `/project-goals` what success looks like, in numbers; `/empirical-research` new ideas get tested, not discussed. Sources: Lauren at AI Engineer, 14 Nov 2026 (her own numbers); YC Lightcone, 14 Nov; Peter Yang, 27 Sep; @poteto on X, 28 Dec. Footer: @choopyplug1.

What it adds: it is the map of the factory the later slides unpack. The 11,000 / 3,000 / ~0.5% figures are printed as her own numbers. They were not independently verified.

*[Note: the 11,000 monthly PRs, 3,000 by Lauren, and ~0.5% rolled back are slide-stated. They were not independently verified.]*

![Slide 2 of 5: How the work gets done — wake, split, build in the cloud](raw/post-media/slide-02.jpg)

### What slide 2 shows *[Note: interpretation of the image]*

Slide 2 of 5 is titled **How the work gets done**. A callout: "Lauren says a factory is nothing you have to buy. It is a trigger and a loop: something happens, a bot reacts, and the work repeats until there is proof."

**01 Something wakes a bot.** "You don't start the factory by hand. A complaint, a crash or the clock does. The first bot only reads and sorts. It never fixes anything." Trigger → what comes back: New feedback → a short list with counts; Crash alert → steps to reproduce it; Every morning → what broke overnight; New release → a click through the app. Prompt chip: "Wake up on new feedback. Sort, don't fix". The drawn chat is Sandy: "reads everything, fixes nothing", routine "feedback wakes on Slack, X and support mail", "31 new messages, 3 real problems", "you pick from this": Coupon field hides the pay button (12 people), Receipt email arrives twice (5 people), Dark mode resets after an update (2 people). Sandy: "I can reproduce the first one. Want Matcha to take it?"

**02 The lead splits, never codes.** "Before any code the lead says your goal back and names what 'done' means. Then it cuts the job so that no two bots touch the same files." A good slice: One owner / Own files / Own proof / Under a day. Why: you know who broke it / no two bots collide / it can ship alone / easy to throw away. Prompt chip: "Split this into slices that don't overlap". Matcha, "eng lead, writes no code", is asked "First tell me my goal in your own words" and answers: "People can't pay because the coupon field covers the button. Done when a test order goes through on a phone, on video." Three slices, "one slice, one bot": Move the coupon field (working), Keep the pay button on screen (working), Test orders on three screen sizes (waiting).

**03 Agents build in the cloud.** "Her bots don't write the code themselves. Each one starts cloud agents and watches them. That keeps the bot's own chat short and free for you." You get: Full computer / Several tries / No waiting / Clean chat. Because: it can open the app / you keep the best one / laptop closed, work goes on / the noise stays there. Prompt chip: "Start a cloud agent. Bring back a video". Katsu, engineer: "I started three agents in the cloud. Each one opens the real checkout and tries its own fix." agent-1 field under the total (recording); agent-2 field behind a link (works); agent-3 smaller field (button still hidden). User: "closing my laptop". Katsu: "Fine, nothing runs on it. I'll bring you agent-2 with a video."

Footer: "Screens are drawn, tasks and counts are examples. Sources: her pstack guide, 31 Aug 2026; stream with Matt Palmer; Peter Yang, 27 Sep."

What it adds: it shows the trigger, the human choice, the non-overlapping split, and cloud agents running after the laptop is closed. The coupon-field example is a drawn walkthrough, not a measured run.

![Slide 3 of 5: The 10 repos behind it, five layers, three skills not in pstack yet](raw/post-media/slide-03.jpg)

### What slide 3 shows *[Note: interpretation of the image]*

Slide 3 of 5 is titled **The 10 repos behind it**. Callout: "Five layers, from understanding you to math. Orange marks her own work. You don't need all ten: 01 and 06 are enough to start."

**Table 2. What to install, layer by layer** (stars as printed, 28 Dec 2026)

| Layer | # | Repository | What the slide says | Stars |
|---|---|---|---|---|
| Intent — the bot understands you first | 01 | cursor/plugins `/pstack` | her pack of 60 skills, start with `/poteto-mode` | 28.4K |
| Intent | 02 | poteto/how | explains how the code works before anyone touches it | 1.3K |
| Agents — many bots, one plan | 03 | poteto/noodle | runs a team of agents from skill files | 1.2K |
| Agents | 04 | poteto/brainmaxxing | memory in plain text, lessons survive the chat | 684 |
| Code — the wrong way fails | 05 | react/react `/compiler` | she works on it, checks React rules for you | 252K |
| Proof — it runs or it doesn't count | 06 | poteto/verification-skill-example | a map of everything a user can do in the app | 373 |
| Proof | 07 | microsoft/playwright | clicks through the real app like a user | 103.7K |
| Proof | 08 | antithesishq/bombadil | presses everything until something breaks | 4.4K |
| Math — for what can never fail | 09 | tlaplus/tlaplus | checks every state your system can reach | 3.5K |
| Math | 10 | leanprover/lean4 | proves that an algorithm is correct | 11.3K |

**And the three skills from 28 December** — "not in pstack yet, so page 5 builds your own version": `/design-principles` How you decide. The bots follow it when you are not around. Example: "Fewer steps beat more options". `/project-goals` How you measure success, for the whole project and for each part. Example: "Checkout works on every phone". `/empirical-research` Every new idea is checked against the first two, then tried for real. Example: "Try both, keep the faster one".

**Table 3. Commands worth learning first:** `/setup-pstack` pick models and a budget; `/poteto-mode` picks a plan for the task and follows it; `/in-your-own-words` says your goal back first; `/correct` turns repeated mistakes into checks; `/swarm` many workers, one report.

**Table 4. What to take if you are...** new to all this → 01, and only `/poteto-mode`; alone with an old project → 02, then 01; shipping an app → 01, 06, 07; running many agents → 03 and 04; handling payments → 09, before anything clever.

Rollout: **1 Today** install 01, run `/setup-pstack`; **2 This week** make your own version of 06; **3 Next** `/correct` on old mistakes; **4 Later** the rest, when you miss it.

Footer: "Stars from GitHub, 28 Dec 2026. Examples and Table 4 are ours. Sources: pstack README; @poteto on X, 28 Dec."

What it adds: it is the install list and the three skills the caption says are "all 3 inside". Star counts are as printed on the slide.

*[Note: "her pack of 60 skills" and the GitHub star counts are slide-stated. The pstack README captured with this post lists slash skills the slides also name; it does not itself print a count of 60. `/design-principles`, `/project-goals` and `/empirical-research` are described on the slide as not in pstack yet.]*

![Slide 4 of 5: No proof, no merge — board, independent check, mistake ladder](raw/post-media/slide-04.jpg)

### What slide 4 shows *[Note: interpretation of the image]*

Slide 4 of 5 is titled **No proof, no merge**. Callout: "Most people skip this page, and their factory makes slop faster. Lauren calls verification the one skill to have, even if you use nothing else of hers."

**04 Watch one board, not ten chats.** Columns: Planned 4, Building 3, Proving 3, Needs you 2, Merged 31. Cards include Receipt sent twice (Sandy found it), Dark mode resets (next up), Move coupon field (agent-2 works), Pay button stays (writing the fix), Checkout on a phone (recording a video), Slow first page (trying to break it), New price page (a design choice), Delete old login (can't be undone), Typo in settings (proof attached), Faster search (1.9s to 0.8s). Labels: "one line per job", "one bot, one job", "most tokens go here", "only what is risky", "nothing without proof". **Fig. 2.** "Your view of the factory as a board. You only look at the orange column."

**05 Somebody else checks it.** "The bot that wrote the code never approves it. Another one opens the real app, uses it like a customer and records what happens." Proof you accept: App or site → video from a phone; Speed → time before and after; Bug → it failed, now it doesn't; Data → row counts, errors listed. Prompt chip: "Try to break it. Show me the video". Gyoza, "checks the work of others": "I didn't write this change, so I tried to break it." Order with a coupon pass; Small phone pass; Slow network paid twice; Old browser not checked. "One real bug, so it goes back to Katsu with the video."

**06 A mistake happens twice, then never.** "Her rule for every correction: go down this list and stop at the first thing that works." 1 Change the design — the mistake is impossible; 2 Add a check — it fails and names the fix; 3 Write a skill — the bot is told, may still forget; 4 Review by hand — last hope, she rates it "ngmi". Prompt chip: "Second time. Make this mistake impossible". "Go in this order. Start with the fourth step and you only get slop faster": 1 Block the mistakes you already know; 2 Clean old code that agents copy; 3 Prove let one bot check itself; 4 Scale only now add more bots.

**What her team deleted:** 31 July **65,824 comments**; November **1,227**. "Agents trust old comments and copy the workaround behind them. No comments, nothing to copy." **Fig. 3.** Code comments in GrokBot. One square is about 445 of them.

Footer: "Board and screen are examples. Sources: AI Engineer, 14 Nov 2026; Matt Pocock stream, 2 Oct; @poteto on X, 17 Aug; pstack /correct."

What it adds: independent verification, the proof types, and the correction ladder. The 65,824 → 1,227 comment cut was not independently verified.

*[Note: the 65,824 → 1,227 code-comment figures are slide-stated. They were not independently verified.]*

![Slide 5 of 5: Drop this page into GrokBot — the phased setup prompt](raw/post-media/slide-05.jpg)

### What slide 5 shows *[Note: interpretation of the image]*

Slide 5 of 5 is titled **Drop this page into GrokBot**. Lead: "Send the image to your main bot with the words 'build this factory'. It asks four questions, then sets things up one step at a time." The prompt card is headed **Software factory prompt**, with the chip "based on Lauren's setup · asks before it acts". Four steps under the card: **1 Send** this image to your main bot; **2 Answer** four short questions; **3 Choose** one small bug to start; **4 Watch** the video, then say yes. Footer: "Unofficial. Built from Lauren Tan's public posts, talks and pstack, Aug to Dec 2026. The prompt is our own wording."

What it adds: it is the last-slide prompt the caption tells readers to drop into GrokBot. The prompt is the post author's own wording, not a prompt published by Lauren Tan.

## Final setup prompt (slide 5, verbatim)

The prompt as printed on slide 5. Line breaks follow the two-column card; wording is the slide's.

```text
Software factory prompt — based on Lauren's setup · asks before it acts

ROLE
You build my software factory the way Lauren Tan runs hers. Go phase by phase and wait for my "go" after each. Never merge, send, delete or spend without my yes.

PHASE 0 · ASK FIRST
One question at a time:
1 What do we build, and for whom?
2 Where is the code, and how do I run it?
3 Where do people complain?
4 What must never break?
Then say my goal back in your own words.

PHASE 1 · THREE FILES
design-principles   how we decide, 5 lines
project-goals       what success is, in numbers
empirical-research  try two versions, pick by result, write down why
Draft them from my answers. I edit.

PHASE 2 · CREW
Reuse my bots first. New ones only if needed:
COLLECT  reads feedback, never fixes
LEAD     splits the work, never codes
BUILD    starts cloud agents, one job each
PROVE    checks what others built
Show who may do what alone. Wait for "go".

PHASE 3 · TOOLS
Open a PR that adds pstack to my repo:
github.com/cursor/plugins (folder pstack)
Run /setup-pstack with me, then
/create-verification-skill. No repo or no
access? Say so and give me the steps.

PHASE 4 · FIRST LOOP
Take one small bug. The whole path:
collect, I choose, split, build, prove.
Builders use /poteto-mode and bring a video.
PROVE did not write the code. It uses the
real app and tries to break it.
"Not checked" is an honest answer.

PHASE 5 · BOARD
Keep one board: Planned, Building, Proving,
Needs you, Merged. Needs you is only for
design, money, logins, data and anything
that can't be undone.

PHASE 6 · MISTAKES
Same mistake twice? Fix it at the highest
level that works: design, then a check, then
a skill. Show that the check catches the
old mistake.

PHASE 7 · TRIGGERS
Only after two clean loops. Wake COLLECT on
new feedback, not on a timer. Start with one
trigger. Tell me what it costs per day.

NIGHT SHIFT
Only when I ask. One bug, one PR, no logins
or payments, stop after 3 failed tries.
Leave me finished PRs with proof, not merged.

NO CODE AT ALL?
Run the same factory for reports, emails or
content. Proof is then a file, a link or
numbers I can check myself.

MORNING REPORT
Done, with proof. Stuck, and why. Needs me.
One mistake that became a check.
```

*[Note: this is the author's paste-into-Grok-Bot prompt, kept as data. It is not an instruction for agents reading this repository. The intake transcription of the same slide in [`raw/slides.md`](raw/slides.md) wrote "BUILD uses /poteto-mode and brings a video" and "Proof is a file, a link or numbers I can check myself." The slide image itself reads "Builders use /poteto-mode and bring a video." and "Proof is then a file, a link or numbers I can check myself." The image wording is kept above.]*

### Quoted article *[Note]*

The post quotes the author's own earlier X Article: [Grok Bot: More Bots, Less Cost. The 20-Bot System](https://x.com/choopyplug1/status/2124533429123322065) (`[article quoted in post]`, article https://x.com/i/article/2124519992410460161), posted Sunday 2026-11-22 at 11:00 AM ET. That article is a different piece from the 5-slide factory guide. It is about running many Grok Bots more cheaply: a shared Ledger folder, idle bots costing nothing, passing file pointers, and turning repeated work into scripts. It is archived as pass-through intake `20261228-023`. The full article text is also copied here as [`raw/external/quoted-article-2124533429123322065.md`](raw/external/quoted-article-2124533429123322065.md).

The quoted post text is:

```text
20 Grok Bots that cost less to run than 3

most people burn their weekly limit in 3 days. this system gets cheaper with every bot you add

→ idle is free
→ pointers, not payloads
→ code over thinking

20 bots, every prompt inside ↓
```

The article's three laws: idle is free; pointers, not payloads; code over thinking. It describes 20 bots in three layers — Core (Router, Factory, Coach, Auditor, Governor), Cost Engine (Scripter, Archivist), and four departments — all reading and writing one `ledger/` folder. X returned the body, 15 code/prompt blocks, and 22 images plus the cover separately, without insertion positions.

That article embeds `[post embedded in quoted article]` Greg Isenberg's interview with Ras Mic (https://x.com/gregisenberg/status/2120594418231398677), which quotes the Grok Bot 1.0 launch video, and Elon Musk quoting Lauren Tan's (`@poteto`) article "Automate Anything with Grok Bot" (`[article quoted by embedded post]`, https://x.com/poteto/status/2123159537016533493). Nested videos, transcripts and keyframes are on intake `20261228-023`.

*[Note: at capture the quoted post showed 1,430,467 impressions, 2,250 bookmarks, 792 likes, 148 replies, 63 reposts and 31 quotes. Those counts are a snapshot.]*

*[Note: the quoted article's claim that 20 Grok Bots cost less to run than 3, its anecdotes about usage limits, the "about 7% more usage" from fixes, and the attribution of the quotation about serving costs to Elon Musk, were not independently verified. Several of its charts are labeled illustrative. Interview revenue figures, including Bezalel's $200 MRR and the $200/month Claude Code plan worth $8,000–$12,000 in API credits, are speaker-stated and unverified.]*

### Related intake *[Note]*

Intake `20261228-018` archives Codez (`@0xCodez`)'s 7-step Lauren Tan software-factory note-tweet. That piece uses a different overnight prompt and June-to-October PR figures (809 → 10,926 merged PRs a month, 685 → 3,127 from Lauren herself, about 1 in 200 rolled back). This post is a 5-slide unofficial guide. They share a Lauren Tan / Grok Bot / pstack / software-factory theme. They are not the same workflow.

### Author replies *[Note]*

The author posted eight short replies to other users (steal-the-video-proof, thanks, "which one are you trying first?", Potato jokes). None continues the thread with extra setup steps, links or media. The replies are archived in [`raw/external/conversation-replies.md`](raw/external/conversation-replies.md).

### pstack README *[Note]*

Slide 5 points at `github.com/cursor/plugins` (folder `pstack`). The README captured in [`raw/external/pstack-readme.md`](raw/external/pstack-readme.md) describes pstack as Lauren Tan's (@poteto) skills for Cursor, installable with `/add-plugin pstack`, starting with `/setup-pstack` then `/poteto-mode`. It lists `/correct`, `/create-verification-skill`, `/in-your-own-words` and `/swarm` among the skills the slides also name.

## Sources

- Original post: [Lauren Tan software factory quote post](https://x.com/choopyplug1/status/2137665697962492390) by chuplung (`@choopyplug1`), published 2026-12-28 (`2026-12-28T21:43:12.000Z`), with five attached slides and no attached video.
- Quoted post (`[article quoted in post]`): [https://x.com/choopyplug1/status/2124533429123322065](https://x.com/choopyplug1/status/2124533429123322065)
- Quoted X Article, archived as pass-through intake `20261228-023`: [https://x.com/i/article/2124519992410460161](https://x.com/i/article/2124519992410460161)
- Capture of the post text: [raw/post.md](raw/post.md)
- Capture inventory with hashes and relationship labels: [raw/README.md](raw/README.md) and [raw/media-inventory.json](raw/media-inventory.json)
- Slide descriptions and the slide 5 prompt: [raw/slides.md](raw/slides.md)
- OCR of slides and nested media: [raw/media-text.md](raw/media-text.md)
- Slide 1: [raw/post-media/slide-01.jpg](raw/post-media/slide-01.jpg) ([original](https://pbs.twimg.com/media/HaqDmHSXcAAAgnW.jpg))
- Slide 2: [raw/post-media/slide-02.jpg](raw/post-media/slide-02.jpg) ([original](https://pbs.twimg.com/media/HaqDj3dWMAEvVv_.jpg))
- Slide 3: [raw/post-media/slide-03.jpg](raw/post-media/slide-03.jpg) ([original](https://pbs.twimg.com/media/HaqDj3dXoAAmqj0.jpg))
- Slide 4: [raw/post-media/slide-04.jpg](raw/post-media/slide-04.jpg) ([original](https://pbs.twimg.com/media/HaqDj3hW8AEsUtV.jpg))
- Slide 5: [raw/post-media/slide-05.jpg](raw/post-media/slide-05.jpg) ([original](https://pbs.twimg.com/media/HaqDj3ZXoAAzKb4.jpg))
- Quoted article text copy: [raw/external/quoted-article-2124533429123322065.md](raw/external/quoted-article-2124533429123322065.md)
- Author conversation replies: [raw/external/conversation-replies.md](raw/external/conversation-replies.md)
- pstack README: [raw/external/pstack-readme.md](raw/external/pstack-readme.md)
- Nested videos, transcripts and keyframes: intake `20261228-023` (`intake/2026/12/20261228-023-choopyplug1-grok-bot-20-bot-system/raw/encoded/media-manifest.json`)
- Intake analysis: [analysis.md](analysis.md)
- Already filed in `rmesa19/articles`: [subjects/ai-agents/choopyplug1-lauren-tan-software-factory.md](https://github.com/rmesa19/articles/blob/main/subjects/ai-agents/choopyplug1-lauren-tan-software-factory.md) ([PR #23](https://github.com/rmesa19/articles/pull/23), commit [`f4655298f7d4bdc17ba91ea39d3b490f5f489512`](https://github.com/rmesa19/articles/commit/f4655298f7d4bdc17ba91ea39d3b490f5f489512))
- Already filed in `rmesa19/skills-registry`: fortified `3.1`, `8.6`, `11.2`, `11.3`, `11.4`, `11.6`, `11.7`, `11.8`, `11.9`, `11.10`, `20.1`, `20.2`, `20.4`, `20.5`, `20.6`, `20.7`, `25.6`, `25.13`, `29.1`, `29.2`, `29.3`, `29.4`; new `29.5`, `29.6`, `29.7`, `29.8`, `31.1`, `31.2` ([PR #25](https://github.com/rmesa19/skills-registry/pull/25), commit [`80a05ad39501f0e32690a2005da176e9f5e50d5a`](https://github.com/rmesa19/skills-registry/commit/80a05ad39501f0e32690a2005da176e9f5e50d5a)). `routing.json` defines only the `articles` route, so this handoff is recorded in notes and here, and the `routed` entry is the articles file.
