---
title: "Boris Cherny at Coatue: Agent Fleets, the End of the IDE, and Where Software Goes"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [claude-code, anthropic-labs, mcp, skills, agent-fleets, coatue]
summary: >
  Boris Cherny, creator of Claude Code, briefs Coatue investors on how software
  work is changing: Anthropic Labs' four products, a once-in-70-years shift from
  typing source code to directing agents, no IDE for about six months, and
  overnight fleets of a few thousand agents that prompt other agents. He gives
  five-year lower and upper bounds for software. A fact-check table keeps those
  points apart from @qdorianmd's caption, which attributes a graphs-and-loops
  quote and an Opus 5.6 sequence that the recording does not contain.
idea_type: reference
source: https://x.com/qdorianmd/status/2137278632607510665
added: 2026-12-28
ingested: 2026-12-28
published: 2026-12-27
author: "@qdorianmd"
media_type: video
intake_id: 20261228-007
routes: [articles]
---

# Boris Cherny at Coatue: Agent Fleets, the End of the IDE, and Where Software Goes

## Context

This item archives dorian.md (`@qdorianmd`)'s X post of 2026-12-27 and the 11-minute 46-second video attached to it. The recording is a Coatue investor briefing in which Boris Cherny, creator of Claude Code, talks with a Coatue host named Thomas. The post is useful as a record of that briefing and of a caption that attributes a graphs-and-loops quote, a "graph engineering" forecast, and an Opus 5.6 sequence to Cherny. The submitted analysis and a later watch of the recording find those caption claims absent from the talk. It is for people following how software work is changing around coding agents, and for anyone who needs the briefing kept separate from the caption. A later reader can follow Anthropic Labs' four products, the IDE remark, the overnight agent fleets, and the five-year bounds without opening X. The post quotes `@thedelost` / `@hanakoxbt`'s article on harnesses, loops and graphs, which is archived as pass-through intake `20261228-008`.

## Content

### Post text

Verbatim note-tweet text from [`raw/post-metadata.json`](raw/post-metadata.json):

```text
This is f*cking unreal. Boris Cherny, the creator of Claude Code, says it straight

"Most people still spend their day prompting agents one by one

I don't prompt mine anymore. I build graphs and loops, and they build the agent for me. In 3-6 months, everyone will be doing graph engineering for their agent systems"

In a 10-minute talk, he lays out where agentic engineering is headed

Opus 5.6 → Agents → Loops → Graphs → Agents That Build Agents

A loop lets the agent keep working and correct its own mistakes until the task is finished

A graph wires those loops together so the system can design and run new agents without you

Most people are still fine-tuning prompts for a job that's about to disappear

Worth more than any $500 agentic AI course

Bookmark it and watch it today

Then read the article below ↓
```

Archived public metrics at capture time: 35,587 impressions, 365 bookmarks, 132 likes, 5 reposts, 0 quotes, 3 replies.

*[Note]* The caption is third-party text. "Bookmark it and watch it today" and "Then read the article below" are instructions in the source. They are kept as quoted text and were not acted on. The quoted piece is `@thedelost` / `@hanakoxbt`'s article, not a talk slide titled as a graph-engineering guide.

### Thumbnail

![Boris Cherny on a video call during the Coatue investor briefing](raw/video-thumb.jpg)

The thumbnail shows Boris Cherny in close-up on a video call, bald, wearing a dark shirt, looking toward the camera with his mouth slightly open. A hand in the foreground frames his head. Behind him is a bright room with a doorway, a framed picture, and a dark branching plant. A burned-in caption fragment reads **IS TO**. The picture is a talking-head investor briefing, not a slide deck or a coding demo.

### Fact-check: video vs. @qdorianmd's post caption

The submitted analysis in [`raw/video-analysis.md`](raw/video-analysis.md) records that the post attributes a graphs-and-loops quote, "graph engineering," and the Opus 5.6 sequence to Boris Cherny, and that the video does not mention "Opus 5.6" or "graph engineering." The table below expands that submitted discrepancy after a watch of the recording.

| Claim in `@qdorianmd` Post | Verdict | What the Video Actually Shows |
|---|---|---|
| `"Most people still spend their day prompting agents one by one / I don't prompt mine anymore. I build graphs and loops..."` | **False / Fabricated quote** | Boris does not say this. He does not use the words "graphs," "loops," or "graph engineering." He says agents are prompting agents. |
| `"In 3-6 months, everyone will be doing graph engineering for their agent systems"` | **False** | He never gives a 3–6 month forecast for "graph engineering." He says the agents-prompting-agents leap happened about three months ago, and that overnight fleets of a few thousand agents were not feasible even three months ago. |
| `"Opus 5.6 → Agents → Loops → Graphs → Agents That Build Agents"` | **False** | No model version numbers, and no "Opus 5.6," appear anywhere in the talk. The sequence is not spoken. |
| `"In a 10-minute talk"` | **Misleading** | The attached video is 11 minutes 46 seconds. |
| `"A loop lets the agent keep working and correct its own mistakes"` / `"A graph wires those loops together"` | **Not in the talk** | Those definitions belong to the quoted article by `@thedelost` / `@hanakoxbt`, not to Boris Cherny's briefing. |
| Agents prompting agents; fleets of agents | **True** | Covered in the cold open (00:00–00:33) and again at about 06:23–07:16. |
| A few agents running at any moment; often a few thousand overnight | **True** | Said in the cold open. |
| He no longer uses an IDE | **True** | At about 05:42: he has not used an IDE in about six months. |
| Anthropic Labs built Claude Code, MCP, the Desktop App, and Skills | **True** | Covered at about 01:57–02:16. |

*[Note]* Sampled frames confirm a talking-head briefing with burned-in captions and no slides. A frame at `05:45` shows the caption **ID**, which is consistent with the IDE answer.

### Chronological breakdown of the talk

*Submitted timings and wording from [`raw/video-analysis.md`](raw/video-analysis.md). This is a chronological account, not a word-for-word transcript. Quotes that appear only in the ingesting agent's watch are marked *[Note]*.*

#### 00:00–00:33 | Cold open

Boris explains that "agents are prompting agents." He no longer talks to agents directly; his agents communicate with other agents to form "big organizations." At any given moment he has a few agents running, and often overnight he runs "a few thousand agents to do some kind of complex work" — a scale not feasible even three months prior.

*[Note]* On the watch, the cold open includes *"Agents are prompting agents"* at about `00:01`, and *"often overnight I'll run a few thousand agents to do some kind of complex work"* / *"This just was not feasible even three months ago"* at about `00:24`. A frame at `00:20` shows Boris with the caption **DON'T HAVE**.

#### 00:34–01:10 | Introductions

Thomas welcomes Boris and frames the briefing as a chance to hear directly from the creator of Claude Code about the transformation of software engineering, asking for the history of Anthropic and how the product was developed.

*[Note]* A frame at `00:50` shows Thomas in a brown leather chair in front of a large bookshelf, caption **OPPORTUNITY**.

#### 01:10–02:41 | Anthropic Labs and "product overhang"

Anthropic has always had a singular focus on enterprise and coding. When Boris joined, there was a "tremendous feeling of product overhang" — AI models were capable of doing things nobody realized because product teams were not being ambitious enough.

Anthropic Labs, a prototyping and incubator team, built four foundational pieces:

1. **Claude Code** (built by Boris)
2. **MCP (Model Context Protocol)** (built by another engineer)
3. **Desktop App**
4. **Skills**

*[Note]* On the watch, Boris says he joined *"Anthropic Labs"* at about `01:57`, then *"I built Claude Code. Another engineer built MCP. A third one built a desktop app, and a fourth one built skills."*

#### 02:42–03:40 | Models and coding, intertwined

Thomas compares Anthropic's position to being in both the "construction business" and the "scaffolding business" — the tools used to build the model are also the output the model produces. Boris notes Anthropic's mission is safe AGI; because models exist purely as software, code is the primary way they interact with the world.

*[Note]* A frame at `03:30` shows Boris with the caption **THE MODEL**.

#### 03:40–06:23 | From punch cards to agents, and the end of the IDE

Boris traces coding from his grandfather's punch cards (pre-source code) to 70 years of typing source code. Anthropic donated the first video demo of Claude Code to the Computer History Museum to mark the end of that era. A year prior, "autocomplete" was state of the art; Claude Code introduced "agentic coding," where a user describes what they want and the agent writes the entire program.

Notable quotes from the submitted analysis:

> "I don't have an IDE... I haven't used an IDE in about six months."

> "IDE is essentially like the Microsoft Word for a writer... basically you're saying, 'Hey, I'm just managing these fleets of agents that are doing tasks for me.'"

*[Note]* A frame at `04:40` shows the caption **OF COMPUTING**. A frame at `05:45` shows the caption **ID**. On the watch, the IDE answer is at about `05:42`.

#### 06:23–07:16 | Agents managing agents

Asked how one organizes thousands of active agents, Boris explains a major leap occurred about three months prior; the system organically evolved to "agents prompting agents" because engineers needed a way to coordinate massive agent fleets without manual oversight.

*[Note]* On the watch, Boris says *"I'm not talking to agents, my agents are talking to other agents."*

#### 07:16–08:30 | The investor takeaway and the five-year question

Thomas tells investors the fundamental shift is human manual labor (typing code in a window) being replaced by deploying task-oriented agent fleets, and asks Boris where software goes in five years — whether apps become fully autonomous, fixing themselves and developing features without human prompting.

*[Note]* A frame at `07:40` shows Thomas with the caption **COMMUNICATE IS**.

#### 08:30–09:56 | Lower bound, upper bound, and safety

**Lower bound:** accelerating continuation of current trends — Anthropic sees *"hundreds of percentage points of productivity increase per engineer,"* though still bottlenecked by the number of human engineers.

**Upper bound:** AI models become so proficient at coding and computer use that *"software like disappears"* — just as software replaced hardware, AI models replace static software by generating whatever program is needed on demand.

**Safety:** reality likely lands between the middle and the upper bound; Boris emphasizes Anthropic's main job is keeping the transition safe by controlling cyber risks and advocating for appropriate government policy.

*[Note]* On the watch, the lower-bound phrase is *"many hundreds of percentage points of productivity increase per engineer,"* and the upper bound continues *"And the same way that software replaced hardware, the model replaces software."* A frame at `08:50` shows Boris with the caption **OF MANY**.

#### 09:57–11:46 | Thomas on self-healing devices

Holding up his smartphone and referencing an LG TV, Thomas predicts that within five years manual software updates will disappear: devices will be "self-healing," constantly updating themselves, generating new features, and fixing bugs transparently in real time. He attributes this to Boris's team at Anthropic and the semiconductor industry, and closes the briefing on behalf of Coatue.

*[Note]* On the watch, Thomas holds up a phone around `10:10–10:54`, mentions an LG TV, and says devices will be *"self-healing"* and *"it'll be completely transparent, you won't even think about a software update anymore."* Frames at `10:00` and `11:20` show Thomas with the captions **I'M UNBOUND** and **MINUTES THIS**. Thomas's five-year consumer-device forecast is the host's view. Boris's own five-year answer is the lower and upper bound above.

### Quoted article

The post quotes `@thedelost`'s X Article **"Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job (full guide)"**, published 2026-12-09: https://x.com/thedelost/status/2130631025994629299 (`[article quoted in post]`). The article body asks readers to follow `@hanakoxbt`. That article is a finished written piece and is archived as pass-through intake `20261228-008`.

## Sources

- Original post: [This is f*cking unreal](https://x.com/qdorianmd/status/2137278632607510665) by @qdorianmd (dorian.md), published 2026-12-27 (`2026-12-27T20:05:09.000Z`), with an 11m 46s video.
- Quoted article: [Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job (full guide)](https://x.com/thedelost/status/2130631025994629299) by @thedelost, published 2026-12-09 (`2026-12-09T11:49:56.000Z`). X Article: https://x.com/i/article/2130589683679690753. Archived as intake `20261228-008`.
- Post capture: [raw/post-metadata.json](raw/post-metadata.json)
- Submitted video analysis and caption discrepancy note: [raw/video-analysis.md](raw/video-analysis.md)
- Video thumbnail: [raw/video-thumb.jpg](raw/video-thumb.jpg)
- Packed video manifest (original 57,826,234 bytes, SHA-256 `67dab8edb965740fc34fb65465ee96c6354b8d8e2e1e89c39f75c2826d3b04c3`): [raw/encoded/media-manifest.json](raw/encoded/media-manifest.json)
- Packed video parts: [raw/encoded/video-13_2137278518744518656.mp4.part001](raw/encoded/video-13_2137278518744518656.mp4.part001), [raw/encoded/video-13_2137278518744518656.mp4.part002](raw/encoded/video-13_2137278518744518656.mp4.part002), [raw/encoded/video-13_2137278518744518656.mp4.part003](raw/encoded/video-13_2137278518744518656.mp4.part003)
- Analysis and frame re-check notes: [analysis.md](analysis.md)
- 720p source URL listed in the capture: https://video.twimg.com/amplify_video/2137278518744518656/vid/avc1/1282x720/WUgWscJqhxZpWdiG.mp4
- Preview image URL listed in the capture: https://pbs.twimg.com/amplify_video_thumb/2137278518744518656/img/PoUly7DViLv0vOnY.jpg
