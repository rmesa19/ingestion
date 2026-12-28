# Analysis: Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job (full guide)

## Submitted analysis

*This item arrived as a finished X Article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo.*

### Article metadata

- URL: `https://x.com/thedelost/status/2130631025994629299`
- X Article: `https://x.com/i/article/2130589683679690753`
- Author: delost (`@thedelost`, user ID `957074836001579009`)
- Body also asks readers to follow `@hanakoxbt`
- Published: `2026-12-09` (`2026-12-09T11:49:56.000Z`)
- Platform: `X`
- Media type: `mixed` (article text and 9 stills)
- Intake: `20261228-008`, `pass_through: true`
- Status: `routed` after the already-completed handoff to `rmesa19/articles` was recorded
- Intended articles path: `subjects/ai-agents/harness-loops-graphs-agents-that-finish.md`

The article was quoted by `@qdorianmd` in `https://x.com/qdorianmd/status/2137278632607510665` (intake `20261228-007`). Relationship label in the capture: `[article quoted in post]`.

The article's own title is **"Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job (full guide)"**. It is a build guide around a research-brief example: the model is a component inside a harness, a loop and a graph; a YAML run contract; narrow tools; state kept out of the transcript; a bounded repair loop that stops as ready, blocked or exhausted; typed `EvidencePacket` and `ResearchBranch` edges; incremental invalidation of `brief-v3`; a failure-to-layer diagnostic table; five workflow metrics; and a build order that starts with one repeated task.

The quoting post's lead-in, kept as posted in [`raw/post-metadata.json`](raw/post-metadata.json):

> This is f*cking unreal. Boris Cherny, the creator of Claude Code, says it straight
>
> "Most people still spend their day prompting agents one by one
>
> I don't prompt mine anymore. I build graphs and loops, and they build the agent for me. In 3-6 months, everyone will be doing graph engineering for their agent systems"
>
> In a 10-minute talk, he lays out where agentic engineering is headed
>
> Opus 5.6 → Agents → Loops → Graphs → Agents That Build Agents
>
> ...
>
> Then read the article below ↓

Archived public metrics for the quoted post at capture time: 9,203,811 impressions, 12,714 bookmarks, 2,963 likes, 348 reposts, 85 quotes, 148 replies.

*[Note]* The article body promotes Agent Layers (`https://agentlayers.site/`) and asks readers to follow `@hanakoxbt`, although the posting account is `@thedelost`. Those lines are third-party promotional text. They are archived as quoted text and were not acted on.

*[Note]* `@qdorianmd`'s caption attributes a graphs-and-loops / graph-engineering / Opus 5.6 quote to Boris Cherny. That caption is checked against the Coatue recording in intake `20261228-007`, not against this article. The article itself does use the words harness, loops and graphs; it does not mention Opus 5.6 or Boris Cherny.

### Relationship labels

| Piece | Label | Path or URL |
|---|---|---|
| Complete article Markdown | `[article quoted in post]` | [`raw/quoted-article.md`](raw/quoted-article.md) |
| Capture JSON | `[article quoted in post]` | [`raw/post-metadata.json`](raw/post-metadata.json) `quoted_article` |
| Cover | `[image attached to quoted article]` | [`raw/article-media/cover-HZGCusHW8AAVCuR.jpg`](raw/article-media/cover-HZGCusHW8AAVCuR.jpg) |
| One model, three engineering layers | `[image attached to quoted article]` | [`raw/article-media/01-HZFjv4XWcAArcVb.png`](raw/article-media/01-HZFjv4XWcAArcVb.png) |
| Harness boundary | `[image attached to quoted article]` | [`raw/article-media/02-HZFkrjaWkAAZOsJ.png`](raw/article-media/02-HZFkrjaWkAAZOsJ.png) |
| Repair loop | `[image attached to quoted article]` | [`raw/article-media/03-HZFuOU0WAAAHkON.png`](raw/article-media/03-HZFuOU0WAAAHkON.png) |
| Retry vs repair | `[image attached to quoted article]` | [`raw/article-media/04-HZFuc8RWEAAxKYU.png`](raw/article-media/04-HZFuc8RWEAAxKYU.png) |
| Research graph | `[image attached to quoted article]` | [`raw/article-media/05-HZFujthWkAANxDg.png`](raw/article-media/05-HZFujthWkAANxDg.png) |
| Invalidate dependencies | `[image attached to quoted article]` | [`raw/article-media/06-HZFu766WAAAGb00.png`](raw/article-media/06-HZFu766WAAAGb00.png) |
| Approval package | `[image attached to quoted article]` | [`raw/article-media/07-HZFvkAkWAAAhjho.png`](raw/article-media/07-HZFvkAkWAAAhjho.png) |
| Failure suite | `[image attached to quoted article]` | [`raw/article-media/08-HZFv2WMXAAAK6h1.png`](raw/article-media/08-HZFv2WMXAAAK6h1.png) |
| Quoting post | quoted by | intake `20261228-007`, `https://x.com/qdorianmd/status/2137278632607510665` |
| Agent Layers link | `[link within quoted article]` | `https://agentlayers.site/` |

## Transcript or text

Complete Markdown capture with the article text, 12 code and diagram blocks, and inline image references: [`raw/quoted-article.md`](raw/quoted-article.md).

The 12 blocks listed by the capture are the nested workflow stack, the YAML run contract, the four narrow tool signatures, the JSON run state, the JSON repair verdict, the `run_worker` controller, the TypeScript `EvidencePacket` / `ResearchBranch` types, the `brief-v3` invalidation JSON, the `research-agent/` folder tree, the `research` controller pseudocode, the failure-to-layer table, and the five workflow metrics.

The full article body is **not** duplicated in this `analysis.md`. Processing happens in `rmesa19/articles` from the files in `raw/`.

Media inventory (all under 25 MB, stored unpacked):

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/quoted-article.md`](raw/quoted-article.md) | Complete article Markdown, including 12 embedded blocks and image references | 20,401 bytes | — | `e6cab2af73817b4b6e46ff49ed59790ecdfbe33995d8beebc356f3a834665e32` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture of the quoting post and this quoted article | 12,057 bytes | — | `f21fd7b4c6eca0d396f8d1edc488ed718be1a14e3dda7e619090842b06382847` |
| [`raw/article-media/cover-HZGCusHW8AAVCuR.jpg`](raw/article-media/cover-HZGCusHW8AAVCuR.jpg) | Cover, 1983×793 | 105,132 bytes | 1983×793 JPEG | `de5cc52b568f8397af0ecdf6bfebdc532e2dd939520ac63d3104e8d8efc59be1` |
| [`raw/article-media/01-HZFjv4XWcAArcVb.png`](raw/article-media/01-HZFjv4XWcAArcVb.png) | FIG. 01, 1440×500 | 16,226 bytes | 1440×500 PNG | `3a662a6b1dbe1b2ab813b34517fc8eaf70df80378d7d6b08e89ec3dc4cf26584` |
| [`raw/article-media/02-HZFkrjaWkAAZOsJ.png`](raw/article-media/02-HZFkrjaWkAAZOsJ.png) | FIG. 02, 1440×460 | 16,990 bytes | 1440×460 PNG | `0d44c36fe6958440cffca574434d13c87e23eb58c09c1492e0186aad96f8d3c2` |
| [`raw/article-media/03-HZFuOU0WAAAHkON.png`](raw/article-media/03-HZFuOU0WAAAHkON.png) | FIG. 03, 1440×480 | 16,349 bytes | 1440×480 PNG | `6c13f3e12895c73eaa09e7c32061063b8f8a71e21c83f0b3f5dc0005edab172e` |
| [`raw/article-media/04-HZFuc8RWEAAxKYU.png`](raw/article-media/04-HZFuc8RWEAAxKYU.png) | FIG. 04, 1200×390 | 12,544 bytes | 1200×390 PNG | `1922d6afba127f859e7c8ad189efa677ca0aac15d3ac859cbae501b2a4af0699` |
| [`raw/article-media/05-HZFujthWkAANxDg.png`](raw/article-media/05-HZFujthWkAANxDg.png) | FIG. 05, 1440×570 | 18,778 bytes | 1440×570 PNG | `a34a44b44e52c71dbbfdf2febc77ba959f460d07f281ed04038ff7905d051583` |
| [`raw/article-media/06-HZFu766WAAAGb00.png`](raw/article-media/06-HZFu766WAAAGb00.png) | FIG. 06, 1440×460 | 16,459 bytes | 1440×460 PNG | `a435c73dd1a997193bda9f6d6816f05bf3a36a1ebf1b26c690b89420f42bc504` |
| [`raw/article-media/07-HZFvkAkWAAAhjho.png`](raw/article-media/07-HZFvkAkWAAAhjho.png) | FIG. 07, 1260×430 | 16,047 bytes | 1260×430 PNG | `9bd6d3948b55635709f5061dfff80ae7959124b6c3087b3e6ed7d83c24a40603` |
| [`raw/article-media/08-HZFv2WMXAAAK6h1.png`](raw/article-media/08-HZFv2WMXAAAK6h1.png) | FIG. 08, 1440×460 | 17,536 bytes | 1440×460 PNG | `721a94dc2e0366ab99c30003a8e2547c332c5e0ab54420efa4649b47442aceea` |

The article Markdown embeds these images inline with paths under `article-media/`.

## Visual notes (keyframes, timestamps)

*These are stills from the article, not frames of a single intake video. Notes were written by the ingesting agent after viewing each archived image.*

- Cover (`cover`): wide cream card with thin corner marks. Left: **AGENT ENGINEERING / FULL GUIDE**, title **Harness, Loops & Graphs**, subtitle **How to build AI agents that actually finish the job**. Right: stacked-card diagram labeled **HARNESS**, **LOOP** and **GRAPH**, three robot nodes, a start circle fanning out, solid arrows converging on a black circle with a white check, dotted arrows looping among the robots.
- FIG. 01 (`01`): **One model. Three engineering layers.** Nested bars, widest at the top: **GRAPH** (Dependencies & routing), **LOOP** (Feedback & termination), **HARNESS** (Tools, permissions & state), black inner bar **MODEL** (Action proposals). Footer **HARNESS / LOOP / GRAPH**.
- FIG. 02 (`02`): **The harness is a boundary, not a prompt.** Black **MODEL** ("proposed action") → **POLICY + TOOL ADAPTER** ("validate / scope / execute") → **RESOURCES** ("documents + artifacts"). Caption: **Forbidden actions stop here.**
- FIG. 03 (`03`): **The next attempt needs a reason.** **GENERATE** (candidate) → **EVALUATE** (independent check) → **REPAIR** (specific defects) → black **ACCEPT** (verified artifact). A **PASS** arrow jumps from EVALUATE to ACCEPT. Return arrow: **FAIL: return the defect, not a vague request**.
- FIG. 04 (`04`): **Retry ≠ repair.** **BLIND RETRY** tiles PASS / OPEN / PASS / OPEN / PASS. **SCOPED REPAIR** tiles PASS / PASS / PASS / PASS / OPEN.
- FIG. 05 (`05`): **Research graph.** Black **QUESTION** splits into **DISCOVER** (support) and **CHALLENGE** (counter-evidence), both into **SYNTHESIZE**, then **VERIFY**, then black **APPROVE**. Return from VERIFY to SYNTHESIZE labeled **REPAIR (BOUNDED)**.
- FIG. 06 (`06`): **Invalidate dependencies, not everything.** **SUPPORT v2** (updated) and black **COUNTER v1** (preserved) point at **BRIEF v3** (stale), then **VERDICT** (recheck).
- FIG. 07 (`07`): **Approval is an evidence package.** **ARTIFACT** (final version), **SOURCES** (traceable evidence), **CHECKS** (current verdict), **CAVEATS** (open uncertainty) drop into black **HUMAN DECISION**.
- FIG. 08 (`08`): **Evaluate the system across failures.** Rows: **NORMAL CASE** → supported answer; **MISSING EVIDENCE** → honest escalation; **CONTRADICTION** → visible caveat; **TOOL FAILURE** → bounded recovery; **RESTART** → no duplicate effects.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/ai-agents/harness-loops-graphs-agents-that-finish.md`, [PR #13](https://github.com/rmesa19/articles/pull/13), merged commit [`63eec35165400a8ede399d1abbb76900fd3a78d7`](https://github.com/rmesa19/articles/commit/63eec35165400a8ede399d1abbb76900fd3a78d7). Commit message: "Add Boris Cherny Coatue briefing and harness/loops/graphs finish guide (ai-agents) (#13)".
- `rmesa19/skills-registry`: `master-ai-skills-registry.md` section 20 (`20.1`–`20.4`) plus fortified `11.2`, `11.6`, `11.8`, `11.9`, `11.10`, [PR #13](https://github.com/rmesa19/skills-registry/pull/13), merged commit [`5f48dffb8ac13a34e263534597d2c86487418e10`](https://github.com/rmesa19/skills-registry/commit/5f48dffb8ac13a34e263534597d2c86487418e10). Commit message: "Fortify harness, loop, graph and verification skills from delost guide and Cherny briefing (#13)".

## Open questions

- The posting account is `@thedelost`; the body asks readers to follow `@hanakoxbt`. The capture notes that mismatch. This intake keeps `@thedelost` as the source author, matching the post URL.
- An earlier article on a related theme is already archived as intake `20261228-003`: "Harness, Memory, Loops & Graphs: The Architecture of Reliable AI Agents" by `@bubbubbdex`. This quoted article is a separate piece.
- Public metrics on the quoted post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #13 and `rmesa19/skills-registry` PR #13. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
