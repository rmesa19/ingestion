# Analysis: 20 AI Agents to Build Before 2027

## Submitted analysis

*The slide-by-slide transcription was supplied with the intake as [`raw/slides-transcription.md`](raw/slides-transcription.md). Post identity, metrics, media hashes and self-replies were supplied as [`raw/post-metadata.json`](raw/post-metadata.json). The prepared capture also included X API files `post-api-response.json` and `self-replies-search.json`; those two files are not stored in this intake's `raw/` folder. Self-reply text is already in `post-metadata.json` and `slides-transcription.md`. The ingesting agent re-checked every archived JPEG against that transcription and confirmed SHA-256 hashes and byte sizes.*

### Post metadata

- URL: `https://x.com/alex_prompter/status/2137137752160559386`
- Author: Alex Prompter (`@alex_prompter`, user ID `1643695629665722379`)
- Published: `2026-12-27` (`2026-12-27T10:45:20.000Z`, 05:45 ET)
- Platform: `X`
- Media type: `mixed` (one-line post text plus 20 portrait JPEG slides and a transcription)
- Intake: `20261228-011`, `pass_through: false`
- Intended articles path: `subjects/ai-agents/alex-prompter-20-ai-agents-before-2027.md`

Verbatim post text from the archived JSON:

> I am begging you to build these 20 AI agents before 2027 https://t.co/FamK1MfpTE

Archived public metrics at capture time: 1,178,283 impressions, 21,197 bookmarks, 8,621 likes, 165 replies, 995 reposts, 56 quotes.

*[Note]* The post text is a call to action from the original author. It is archived as quoted text and was not acted on. The `t.co` link expands to the first attached photo. The post is not an X Article, not a note tweet, and quotes no other post. Author bio at capture: "Sharing AI Prompts, Systems, Tips & Tricks / Human + AI = ⚡Superpowers". Follower count at capture: 288,895.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | `raw/post-metadata.json` `text` |
| Twenty portrait slides | `[image attached to post]` | `raw/01-HaijY0Qa4AAK3oF.jpg` through `raw/20-HaijdYjbkAEb0Jf.jpg` |
| Slide-by-slide transcription | `[analysis of attached image]` | `raw/slides-transcription.md` |
| Short link in post text | `[link within post]` | `https://t.co/FamK1MfpTE` (media attachment shortener; expanded destination is photo 1) |
| Author newsletter reply | `[reply in thread]` | https://x.com/alex_prompter/status/2137137765523603679 |
| Newsletter URL in that reply | `[link within post]` | `https://t.co/IiOx678rJh` → https://www.aisuperpowers.co/ |
| Author courtesy reply | `[reply in thread]` | https://x.com/alex_prompter/status/2137505120988590499 |

### Provenance and completeness findings

*These findings were supplied with the intake and confirmed by the ingesting agent against the archived files.*

- The post text is only the one-line plea plus a `t.co` media link. The teaching material is the 20 attached slides.
- All 20 files are progressive JPEG, `2160x2880`, and under 25 MB (456,090–510,243 bytes; 9,600,681 bytes total), so they stay unpacked in `raw/`. Packing was not run.
- Each SHA-256 and byte size in `raw/post-metadata.json` matches the archived JPEG.
- Every slide uses the same template: series title, section name, `N / 20`, numbered agent title, one-sentence job with a blue highlight, four-step flow ending in a dark **You** box, a worked example, **The full prompt**, and a footer with Runs / Connect / Asks you first. Bottom corners read `@alex_prompter` and `aisuperpowers.co`.
- Slide 14 is the only slide whose paste line reads "Paste it into Claude Code or Codex". The other 19 read "Paste it into Grok Bot, Claude or ChatGPT".
- Twelve prompts include a `<schedule>` tag. Eight do not: Process Writer, Research Analyst, Red Team, Decision Journal, Content Studio, App Builder, Contract Reader, Quality Controller.
- Worked examples use invented sample names and figures (Halden Foods, Northwick Dental, Arden Hotels, and similar). Those examples are illustrative, not live records.
- The two author self-replies add no further agent content.

### Five-category breakdown

| Section | Slides | Agents |
|---|---|---|
| Run your work | 1–4 | Chief of Staff, Meeting Strategist, Promise Keeper, Process Writer |
| Grow a business | 5–8 | Competitor Watcher, Customer Listener, Lead Researcher, Deal Coach |
| Think better | 9–12 | Research Analyst, Red Team, Decision Journal, Private Tutor |
| Make things | 13–16 | Content Studio, App Builder, Agent Coach, Data Analyst |
| Protect yourself | 17–20 | Finance Chief, Contract Reader, Career Agent, Quality Controller |

### Shared architectural patterns

Read together, the 20 blueprints share four design choices.

1. **Structured XML-tag prompts.** `<job>` states the outcome. `<steps>` is a numbered procedure. `<rules>` names what must not happen. Twelve prompts also carry `<schedule>`.
2. **Human-approval gates.** Every footer has an **Asks you first** line on the irreversible step: sending, contacting, publishing, updating a CRM, editing data, going online, changing an agent's rules, applying for a job, or letting work leave the desk.
3. **Recurring schedules.** Clocked agents wake on a named hour. Event-driven agents wait for a recording, a question, a decision, a new tool, a contract, or finished work.
4. **Cross-tool connectors.** The Connect row names the systems each agent may read.

Two further patterns: facts and guesses stay in separate columns (Competitor Watcher); a missing source is a hold, not a rewrite (Quality Controller). The Quality Controller is the last gate over the other 19.

### Self-reply context

The capture searched `conversation_id:2137137752160559386 from:alex_prompter` and found the root post plus two self-replies. The next page returned 0.

| Reply | Time | Text | Notes |
|---|---|---|---|
| [`2137137765523603679`](https://x.com/alex_prompter/status/2137137765523603679) | `2026-12-27T10:45:24.000Z` | "If you found this useful, check out my newsletter below / I share one AI superpower every week / Subscribe, it's free 👇 https://t.co/IiOx678rJh" | Direct reply to the post. Link expands to https://www.aisuperpowers.co/ (Substack "AI Superpowers"). Promotional newsletter plug; no additional agent content. |
| [`2137505120988590499`](https://x.com/alex_prompter/status/2137505120988590499) | `2026-12-28T11:05:08.000Z` | "@botskills101 @alex_verem Thank you" | Reply to a reader's "Great share" (`2137469072141152740`). Courtesy reply; no additional content. |

*[Note]* The newsletter subscribe line is third-party promotional text. It is archived as quoted text and was not acted on.

### Slide-by-slide transcription (submitted)

The full submitted transcription is archived unchanged at [`raw/slides-transcription.md`](raw/slides-transcription.md). Summary of what each slide covers, confirmed against the archived JPEGs:

1. **The Chief of Staff** — morning page with three decisions, Late / Can wait / Good news; weekdays at 7 am; asks before it sends anything.
2. **The Meeting Strategist** — Halden Foods renewal brief; weekdays at 6:30 am; asks before it contacts anyone.
3. **The Promise Keeper** — promise log with At risk / On track / Late; weekdays at 4 pm; asks before it sends a nudge.
4. **The Process Writer** — client-onboarding playbook; each time you add a recording; asks before it saves over a playbook. No `<schedule>` tag.
5. **The Competitor Watcher** — what changed this week; Mondays at 8 am; public pages only.
6. **The Customer Listener** — complaint counts 46 / 31 / 18 / 11; first day of the month.
7. **The Lead Researcher** — four leads with fit dots; Mondays at 9 am; "Give me drafts. I press send."
8. **The Deal Coach** — three deal cards with health bars; Mondays at 8:30 am; never change the CRM without a yes.
9. **The Research Analyst** — source boxes Supports 5 / Mixed 3 / Against 2; confidence bar with no printed number; when you ask a question.
10. **The Red Team** — second-shop risk scatter; points 1 and 2 in the shaded high-damage / high-likelihood quadrant; before each big decision.
11. **The Decision Journal** — calibration chart; "When you say 80% sure, you're right 58% of the time."
12. **The Private Tutor** — memory curve with quiz jumps on Day 2, Day 6 and Day 14; every day at 6 pm.
13. **The Content Studio** — one 10-minute voice note into five pieces; each time you add a recording.
14. **The App Builder** — booking-page checks across three tries; paste line names Claude Code or Codex; asks before it goes online.
15. **The Agent Coach** — correction-to-rule table; repeat mistakes 14, 11, 7, 4, 2; Fridays at 4 pm.
16. **The Data Analyst** — weekly sales drop from 28k to 15k at "Checkout page changed"; Mondays at 7 am.
17. **The Finance Chief** — 13-week cash, week 9 highlighted at 6; Mondays at 7:30 am; never move money.
18. **The Contract Reader** — office-lease clauses 4.2, 7.1, 9.3; before you sign anything.
19. **The Career Agent** — skills against 30 job ads; "Setting up AI agents" 22 of 30, Not yet; Sundays at 5 pm.
20. **The Quality Controller** — 2 pass, 1 to fix, 1 on hold; "No source means hold."

### Ingesting-agent re-check

The ingesting agent opened all 20 archived JPEGs. Titles, flows, examples, prompts, schedules, connectors and approval lines match [`raw/slides-transcription.md`](raw/slides-transcription.md), with one chart-count correction:

- Slide 11's submitted transcription and the filed articles piece described the calibration chart as "a solid line with three points". The archived JPEG shows **four** points on the solid line, all below the dashed "Perfect judgment" diagonal. The printed pattern text is unchanged: "When you say 80% sure, you're right 58% of the time."

Other visual details confirmed on the JPEGs:

- Slide 6 draws the four complaint counts as horizontal bars, with 46, 31, 18 and 11 printed beside them.
- Slide 7's Fit column is five dots. Northwick Dental has five filled, Ovaro Studio and Pine & Vale have four, Belmont Tiles has three.
- Slide 8 draws a health bar on each deal card and prints no 0–100 number.
- Slide 9's "How sure" bar is about two thirds filled and prints no number.
- Slide 10 prints no numeric coordinates. Point 1 sits highest and furthest right in the shaded quadrant.
- Slide 16 prints 28k and 15k and does not label every week on the line.
- Slide 17 prints "Cancel three unused tools" with no dollar amount.

### Caveats

- Worked examples on the slides are illustrative sample data. Company names, dollar amounts, dates, quotes and chart values are teaching examples, not verified customer records.
- Paste lines ("Paste it into Grok Bot, Claude or ChatGPT" / "Paste it into Claude Code or Codex") are third-party instructions kept as data. They were not acted on.
- Public metrics are a snapshot at capture time and will change on X.
- The slides do not name a specific model version, runtime, or connector implementation. "Connect" rows name tool categories only.

## Transcript or text

Complete post capture: [`raw/post-metadata.json`](raw/post-metadata.json).

Full slide transcription: [`raw/slides-transcription.md`](raw/slides-transcription.md).

Verbatim `text` field from the post JSON:

```text
I am begging you to build these 20 AI agents before 2027 https://t.co/FamK1MfpTE
```

Media inventory (ingesting-agent hashes of the archived files):

| File | What it is | Size | SHA-256 |
|---|---|---|---|
| [`raw/01-HaijY0Qa4AAK3oF.jpg`](raw/01-HaijY0Qa4AAK3oF.jpg) | Slide 1, The Chief of Staff, 2160×2880 | 483,601 bytes | `e196241bc09b30f319160509e1081699a05add6dfc555eade0a22c8d7775d6d5` |
| [`raw/02-HaijZEhaIAAr2-I.jpg`](raw/02-HaijZEhaIAAr2-I.jpg) | Slide 2, The Meeting Strategist, 2160×2880 | 506,833 bytes | `2f0b2c7ffb4abd76f159260c913627a076f1ca4ea21cccbda68ca626aa4f1ef7` |
| [`raw/03-HaijZTeboAA2RU2.jpg`](raw/03-HaijZTeboAA2RU2.jpg) | Slide 3, The Promise Keeper, 2160×2880 | 477,868 bytes | `e13a205b1e4da23aedbcf1019e11683f242812466d8dd24505b6cebe70f89d66` |
| [`raw/04-HaijZh9bUAAmKi0.jpg`](raw/04-HaijZh9bUAAmKi0.jpg) | Slide 4, The Process Writer, 2160×2880 | 486,623 bytes | `f4584c39c660d997c74fba8325e537a555107a29447180190b6dc4b5c7ab984f` |
| [`raw/05-HaijZx5aAAETfjc.jpg`](raw/05-HaijZx5aAAETfjc.jpg) | Slide 5, The Competitor Watcher, 2160×2880 | 494,608 bytes | `cacaf0cc91ee0c7c8aceb90674f4c63363bde82683859476d57821c4350b69c9` |
| [`raw/06-HaijaA3bEAATn_U.jpg`](raw/06-HaijaA3bEAATn_U.jpg) | Slide 6, The Customer Listener, 2160×2880 | 481,211 bytes | `43b79031891de0693ec72b07bb22fda3a26539875f074d70bfb7beb848e0d1e8` |
| [`raw/07-HaijaPna4AAOD7v.jpg`](raw/07-HaijaPna4AAOD7v.jpg) | Slide 7, The Lead Researcher, 2160×2880 | 468,058 bytes | `0e6f9d77911f4d7c9e1ec8eab203b52e693efc5091084930ce4c17f5fda191d9` |
| [`raw/08-HaijaekbIAAY_Bn.jpg`](raw/08-HaijaekbIAAY_Bn.jpg) | Slide 8, The Deal Coach, 2160×2880 | 482,131 bytes | `0c2e4399947bf7f2da94919c384cc631a087ea8b2fc90bd150319a233a7d1b6b` |
| [`raw/09-HaijauhagAA07iM.jpg`](raw/09-HaijauhagAA07iM.jpg) | Slide 9, The Research Analyst, 2160×2880 | 481,371 bytes | `7c56b2a63e3a5a9fd5c41a9c9735135ca4b0d287c6be1a09098b75b47c528ba0` |
| [`raw/10-Haija9gbAAA7D8Y.jpg`](raw/10-Haija9gbAAA7D8Y.jpg) | Slide 10, The Red Team, 2160×2880 | 467,527 bytes | `a34c623cf8f2e86b0b7a8c6f934733910dcf2b7650ed451b9b76fe4fde70bb4e` |
| [`raw/11-HaijbL3bIAAKo5p.jpg`](raw/11-HaijbL3bIAAKo5p.jpg) | Slide 11, The Decision Journal, 2160×2880 | 459,358 bytes | `9b2f8ae1fe5503f4ced13190eb26559a43e1579f1c991855822dcd981178b77f` |
| [`raw/12-HaijbcHb0AEQ1tO.jpg`](raw/12-HaijbcHb0AEQ1tO.jpg) | Slide 12, The Private Tutor, 2160×2880 | 456,090 bytes | `e1c7e1ff81c16ea127f523429d71585d19aff1010cff6938ee6b115e6687d389` |
| [`raw/13-HaijbrsboAAD0zU.jpg`](raw/13-HaijbrsboAAD0zU.jpg) | Slide 13, The Content Studio, 2160×2880 | 496,198 bytes | `ff9529b79d1c32b141b9833033a6e8b2a3497bf4fc5ef4947151b70de6f524c7` |
| [`raw/14-Haijb6UboAEmw46.jpg`](raw/14-Haijb6UboAEmw46.jpg) | Slide 14, The App Builder, 2160×2880 | 469,577 bytes | `9faaf779c4b288208023b7ac70324c97fade7c2ba8b78a5ef80f75faaad84500` |
| [`raw/15-HaijcKKb0AAZBIm.jpg`](raw/15-HaijcKKb0AAZBIm.jpg) | Slide 15, The Agent Coach, 2160×2880 | 467,893 bytes | `1ab5128fc526f3da24e2563809c07ce035db47bd0c0b97074bf1b2fdc78a8ad4` |
| [`raw/16-HaijcZuacAAGpg_.jpg`](raw/16-HaijcZuacAAGpg_.jpg) | Slide 16, The Data Analyst, 2160×2880 | 459,761 bytes | `5fcb13458c455bbd550e98f99c72031a55f0f7f9f907481f1174e7d561bf4841` |
| [`raw/17-HaijcpBbYAAuV8W.jpg`](raw/17-HaijcpBbYAAuV8W.jpg) | Slide 17, The Finance Chief, 2160×2880 | 488,016 bytes | `f67abd7e82990888386101327aaec2542dcda72acadd69682f55b637abc212f0` |
| [`raw/18-Haijc42bUAE-xNZ.jpg`](raw/18-Haijc42bUAE-xNZ.jpg) | Slide 18, The Contract Reader, 2160×2880 | 486,041 bytes | `ffcc0a8498c6eba819348dee14a5f47f5250fb9b9644c537f4f515792c14d08b` |
| [`raw/19-HaijdJdaQAEegkF.jpg`](raw/19-HaijdJdaQAEegkF.jpg) | Slide 19, The Career Agent, 2160×2880 | 510,243 bytes | `e938521c3674cb3bd25aedf06add079fb16fae8fa7b3912a6509f83958d362e2` |
| [`raw/20-HaijdYjbkAEb0Jf.jpg`](raw/20-HaijdYjbkAEb0Jf.jpg) | Slide 20, The Quality Controller, 2160×2880 | 477,673 bytes | `7f27bd560fcd658863a21b2de552d8d139b429e394578bbaa8e4e4d9ef260191` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Post, metrics, slide hashes, self-replies | 13,228 bytes | `fd936ccc62e2a911caac305b7f38bb23f9b82e5ace38e0c3b5dd8cce0b3f634a` |
| [`raw/slides-transcription.md`](raw/slides-transcription.md) | Full slide transcription | 31,235 bytes | `9cbf74f57dd4cdde68d02df26c31574e21a5ecba4551f02eabc581ecbac071a8` |

The 20 JPEGs total 9,600,681 bytes. Every file is under 25 MB, so packing was not run.

## Visual notes (keyframes, timestamps)

*No timestamped keyframe set applies: the attachments are still slides. Notes below were written by the ingesting agent after viewing each archived JPEG.*

Shared layout on every slide: white portrait card; header `20 AI Agents to Build Before 2027` / section name / `N / 20`; large numbered serif title; one-sentence job with a light-blue highlight on the key phrase; four connected boxes ending in a dark **You** box; an Example card; **The full prompt** in a pale blue panel with XML-style tags; footer columns Runs, Connect, Asks you first; `@alex_prompter` at lower left and `aisuperpowers.co` at lower right.

| Slide | What the archived JPEG shows |
|---|---|
| 1 | Morning page: three "Needs you today" rows with blue Draft ready chips; Late, Can wait, Good news. Prompt includes `<schedule>Weekdays at 7 am</schedule>`. |
| 2 | Renewal call with Halden Foods. Table of Ines, Tom, Priya. Opening question highlighted. |
| 3 | Promise log. First row highlighted At risk. Status chips: At risk, On track, Late, On track. |
| 4 | Playbook: onboard a new client. Four steps; "An agent could run: Steps 1, 2 and 4." No schedule tag. |
| 5 | What changed this week. Pricing $49 → $39; job ads 1 → 4; reviews wording change; home page freelancers → agencies. |
| 6 | Horizontal bars 46 / 31 / 18 / 11. Quotes about setup and "work on day one." |
| 7 | Four lead rows. Fit shown as dots, not the words "of 5". |
| 8 | Three deal cards: Arden Hotels Strong, Lumen Clinics Unsure, Tarn Logistics Going quiet. Health bars, no 0–100 numbers. |
| 9 | Supports 5 blue boxes, Mixed 3, Against 2. Confidence bar about two thirds filled, no number. |
| 10 | Scatter: 3 upper-left, 2 and 1 in the shaded upper-right, 4 lower-right. Callout: test number 1 first. |
| 11 | Dashed Perfect judgment diagonal; solid line with four points below it. Pattern, hiring/deadlines, add 50% rule. |
| 12 | Solid memory line jumps at Day 2, Day 6, Day 14; dashed "Without the quizzes" decays. |
| 13 | Voice note, 10 minutes, branches to five pieces with timestamps 02:10 through 09:01. |
| 14 | Booking-page test table. Try 3 all Pass / Ready to use Yes. Paste line: Claude Code or Codex. |
| 15 | Three correction-to-rule rows. Bars W1–W5: 14, 11, 7, 4, 2. |
| 16 | Line around 25k drops at "Checkout page changed" to about 15k. Printed figures 28k and 15k. |
| 17 | Bars for weeks 1–13: 42, 38, 40, 33, 29, 31, 22, 14, 6, 11, 19, 26, 30. Week 9 highlighted. |
| 18 | Lease clauses 4.2, 7.1, 9.3. Row 7.1 highlighted. |
| 19 | Skills table. "Setting up AI agents" 22 of 30, Not yet, highlighted. Next project highlighted. |
| 20 | Report check. Pass, Fix, Pass, Hold. Last row highlighted. No schedule tag. |

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/ai-agents/alex-prompter-20-ai-agents-before-2027.md`, [PR #15](https://github.com/rmesa19/articles/pull/15), merged commit [`ed1c0c8f155674bee1763c1985b4f980f42dc937`](https://github.com/rmesa19/articles/commit/ed1c0c8f155674bee1763c1985b4f980f42dc937). Commit message: "Add 20 AI Agents to Build Before 2027 (ai-agents) (#15)".
- `rmesa19/skills-registry`: fortified 33 existing skills (direct matches: Research Analyst → `18.2`, App Builder → `20.1` / `20.3`, Quality Controller → `20.4`, plus 30 catalog / Section 11 / later skills) and added Section 25 (Operator Agent Blueprints, `25.1`–`25.17`), [PR #16](https://github.com/rmesa19/skills-registry/pull/16), merged commit [`46cd85ccb949382dafe586bf34dfd0098834a5c9`](https://github.com/rmesa19/skills-registry/commit/46cd85ccb949382dafe586bf34dfd0098834a5c9). Commit message: "Fortify research, build and verification skills and add operator-agent blueprints (section 25) (#16)".

## Open questions

- Public metrics are a snapshot at capture time and will change on X.
- Slide 11's calibration chart has four points on the archived JPEG; the submitted transcription said three. The printed 80% / 58% pattern is the same either way.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #15 and `rmesa19/skills-registry` PR #16. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
