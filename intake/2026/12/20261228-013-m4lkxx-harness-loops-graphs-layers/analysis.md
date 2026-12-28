# Analysis: Harness, Loops, Graphs: What Each Layer Fixes and What It Breaks

## Submitted analysis

*This item arrived as a finished X Article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo.*

*Post identity, metrics, media hashes and external-link notes were supplied as [`raw/post-metadata.json`](raw/post-metadata.json). The API plain text was supplied as [`raw/article-plain-text.txt`](raw/article-plain-text.txt) (10,861 characters). The reconstructed article, with all 13 code blocks and 6 slide markers restored, was supplied as [`raw/article-reconstructed.md`](raw/article-reconstructed.md). Slide transcriptions and the 13 code blocks were supplied as [`raw/media-transcription.md`](raw/media-transcription.md). The prepared capture also included X API files `post-api-response.json` and `thread-search-response.json`. Those two files are not stored in this intake's `raw/` folder. Their useful fields are already in `post-metadata.json`, `article-plain-text.txt`, `article-reconstructed.md` and `media-transcription.md`, and the thread-search dump contains pagination tokens that can trip secret scanners. The ingesting agent re-checked every archived file against the inventory in `post-metadata.json`, confirmed SHA-256 hashes and byte sizes, and viewed all 6 PNGs.*

### Article metadata

- URL: `https://x.com/m4lkxx/status/2114338456750997922`
- X Article: `https://x.com/i/article/2114299133674565632`
- Author: m4lka (`@m4lkxx`, user ID `1692493436924928000`)
- Published: `2026-10-25` (`2026-10-25T12:49:05.000Z`, 8:49 AM EDT)
- Platform: `X`
- Media type: `mixed` (article text plus 6 stills)
- Intake: `20261228-013`, `pass_through: true`
- Status: `routed` after the already-completed handoff to `rmesa19/articles` was recorded
- Intended articles path: `subjects/ai-agents/harness-loops-graphs-what-each-layer-fixes.md`
- Quoted post: none. The root post does not quote another post.
- Conversation: `conversation_id` `2114338456750997922`. The capture searched `conversation_id:2114338456750997922 from:m4lkxx` and found 0 author self-replies. All 75 posts found in the conversation are replies by other accounts.

The article's own title is **"Harness, Loops, Graphs: What Each Layer Fixes and What It Breaks"**. The post text is a short hook. The teaching material is the X Article body.

Verbatim post text from [`raw/post-metadata.json`](raw/post-metadata.json):

> Your agent is not autonomous
>
> You are its loop
>
> You check every step because nothing else in the system can
>
> I broke down the 7 levels from babysitting agents to running a fleet ↓ https://t.co/4RacdXA4nE

Author bio at capture: "ai (si) researcher † code web4" and "dm open". Location field: `444`. Follower count at capture: 18,442. Verified: blue.

Archived public metrics for the root post at capture time: 8,679,245 impressions, 13,538 bookmarks, 3,568 likes, 177 replies, 417 reposts, 112 quotes.

The article preview in the capture begins: "You are not using your agent / You are its loop / It writes, you read / It says “done”, you check / It breaks something, you explain what broke / Then you type again / Almost every “autonomous” setup is a person".

*[Note]* The post text and the article close include calls to action: "bookmark it", "Follow @m4lkxx", and "join my Telegram: t.me/m4lka4". Those lines are third-party instructional and promotional text. They are archived as quoted text and were not acted on.

### Source verification

The ingesting agent checked the following on 2026-12-28:

- This source URL and title were not already in `rmesa19/ingestion` `index.json`. Intake `20261228-012` is the latest prior item.
- `rmesa19/articles` `INDEX.md` already lists the filed article at `subjects/ai-agents/harness-loops-graphs-what-each-layer-fixes.md`. Two related earlier intakes cover companion pieces: `20261228-003` (`harness-memory-loops-graphs.md`, bubbdex) and `20261228-008` (`harness-loops-graphs-agents-that-finish.md`, delost / hanakoxbt). This intake archives a third, earlier article on the same three names.
- Every archived PNG matches the SHA-256, byte size and dimensions recorded in `raw/post-metadata.json`. The six PNGs total 622,589 bytes. None is over 25 MB, so packing was not required.
- `article-plain-text.txt` is 10,861 characters plus a trailing newline (10,958 bytes). The capture records `plain_text_chars: 10861`.
- `article-reconstructed.md` contains 13 fenced code blocks and 6 `[IMAGE ...]` markers.
- `rmesa19/articles` PR #17 is merged. Merge commit `fe9665e2e25610cab0d7135acd6ae5aa876923da` adds the article and the six images.
- `rmesa19/skills-registry` PR #19 is merged. Merge commit `e13f027c7d806ed613f05f0939666e95424e001e` fortifies section 20.1–20.4 and 11.6, 11.8, 11.9, 11.10, and adds 20.5–20.8.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post-metadata.json`](raw/post-metadata.json) `post_text` |
| Full X Article body | `[long-form note text]` | [`raw/article-plain-text.txt`](raw/article-plain-text.txt) and [`raw/article-reconstructed.md`](raw/article-reconstructed.md) |
| Capture JSON | `[post text]` plus inventory | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Slide transcriptions and code blocks | `[analysis of attached image]` | [`raw/media-transcription.md`](raw/media-transcription.md) |
| Cover | `[image attached to post]` | [`raw/cover-00-HVegcI_W0AAQV7H.png`](raw/cover-00-HVegcI_W0AAQV7H.png) |
| Five article diagrams | `[image attached to post]` | [`raw/img-04-HVegoNWXYAAC7Lm.png`](raw/img-04-HVegoNWXYAAC7Lm.png), [`raw/img-01-HVeD8HkXMAAPs_b.png`](raw/img-01-HVeD8HkXMAAPs_b.png), [`raw/img-03-HVeEaPmXMAAP-av.png`](raw/img-03-HVeEaPmXMAAP-av.png), [`raw/img-02-HVehtA8X0AAPYv4.png`](raw/img-02-HVehtA8X0AAPYv4.png), [`raw/img-05-HVeh6vKXUAAog6e.png`](raw/img-05-HVeh6vKXUAAog6e.png) |
| Short link in post text | `[link within post]` | `https://t.co/4RacdXA4nE` expanding to `https://x.com/i/article/2114299133674565632` |
| X Article URL | `[article quoted in post]` | `https://x.com/i/article/2114299133674565632` (the article is the item itself) |
| Telegram close | `[link within post]` | `https://t.me/m4lka4` |

The capture notes that the post-text short link returned HTTP 404 when unwound. The expanded destination is still recorded as the X Article URL.

### Thread context

No self-reply thread. Nearby self-replies by `@m4lkxx` on 2026-10-25 to 2026-10-27 belong to other conversations (motion-design posts) and are unrelated. They are not archived here.

### External links

| Label | URL | Capture note |
|---|---|---|
| X Article itself | `https://x.com/i/article/2114299133674565632` | Central. Linked from the post text via `https://t.co/4RacdXA4nE`. |
| Author Telegram | `https://t.me/m4lka4` | Closing line of the article. Promotional. Not source material for the teaching body. |

## Transcript or text

Complete plain-text capture of the X Article: [`raw/article-plain-text.txt`](raw/article-plain-text.txt) (10,861 characters, 10,958 bytes). The API plain text drops the article's 13 code blocks and 6 images and leaves blank lines in their place. The reconstructed body, with those blocks and slide markers put back, is [`raw/article-reconstructed.md`](raw/article-reconstructed.md). Placement of each block and image is inferred from surrounding sentences, because the API gives no offsets. The 13 code blocks, verbatim from `article.entities.code`, are also in [`raw/media-transcription.md`](raw/media-transcription.md).

The full article body is **not** duplicated in this `analysis.md`. Processing happens in `rmesa19/articles` from the files in `raw/`.

### Article structure

The article opens with the "you are its loop" diagnosis, names harness, loop and graph as a ladder, and runs one example through every level: a bug report comes in, and an agent has to fix it and open a PR. Then:

1. The 30-second map
2. The ladder (Level 0 through Level 7)
3. Level 0: Chat
4. Level 1: Harness - give it hands
5. Level 2: Harness - memory and walls
6. Level 3: Loop - a check that can fail
7. Level 4: Loop - feedback that converges
8. Level 5: Graph - the shape of the work
9. Level 6: Graph - gates and return paths
10. Level 7: The system learns, on every layer
11. Which level are you on?
12. How to climb
13. The short version
14. Bookmark / follow / Telegram close

The post and the cover say "7 levels". The ladder slide says "eight levels" because it counts Level 0 through Level 7. Both counts are kept as they appear.

### Key frameworks

These are the author's named methods, kept as a map of the archived text.

- **Three jobs, three names.** Harness = what the agent can do (environment). Loop = what is actually true (evidence). Graph = what happens next (authority).
- **Harness definition.** Remove the model from the architecture diagram. Everything still on the page is the harness. Ten narrow, documented tools beat forty overlapping ones.
- **Memory and walls.** `PROGRESS.md` with goal / tried / known / next / never. Context window is RAM; the harness is the disk. A wall is a permission the agent does not have, not an instruction.
- **Evidence ladder.** Deterministic, then observable (the trace), then independent reviewer, then self-report. A check is only as strong as the weakest proof it accepts.
- **GREEN check for bug #482.** A new test reproduces the bug and fails on current code; the same test passes after the fix; the full suite is green; the diff touches only `auth/`.
- **Feedback packet.** `FAILED`, `EXPECTED`, `SAW`, `FENCE`, `DEAD ENDS`. Exit on green, the same `SAW` twice, or budget spent.
- **Graph pieces.** Node, edge, state. Early-start test: if B can start before A finishes, the arrow is a habit. Cut where things fail separately. Give every worker its own room. Same-answer steps are code.
- **Undo-price gates.** One-click undo ships on green. Cleanup undo needs green + trace + second opinion. No undo needs a person to sign. The model labels the change; code decides what the label unlocks.
- **Failure-to-layer lessons.** Missing tools become harness. Dead approaches become a never-list. Missing reproducing tests become a required check. Overlapping audits become a split rule. Store constraints, not transcripts.
- **Symptom-to-level diagnostic.** Read from the top. Stop at the first symptom. That is the next level.
- **Climb rules.** You cannot skip levels. Design from the Level 3 check. Most tasks are done at Level 4.

### Thirteen reconstructed code blocks

The API lists these in a different order from the article. Article order, as restored in [`raw/article-reconstructed.md`](raw/article-reconstructed.md):

| # | Where it sits | First line |
|---|---|---|
| 1 | The 30-second map | `HARNESS  =  what the agent CAN do` |
| 2 | The ladder | `LEVEL 0   chat                 you are everything` |
| 3 | Level 0 | `HARNESS   you      your hands run the code` |
| 4 | Level 2 | `PROGRESS.md` |
| 5 | Level 3 | `STRONGEST   deterministic   tests exit 0, schema validates, build compiles` |
| 6 | Level 3 | `GREEN when` |
| 7 | Level 4 | `FAILED      test_expired_session_redirect` |
| 8 | Level 4 | `EXIT when` |
| 9 | Level 5 | `NODE    one bounded job: one input in, one output out` |
| 10 | Level 5 | `-> FIX auth/refresh.py ------\` |
| 11 | Level 6 | `ONE-CLICK UNDO   revert a commit` |
| 12 | Level 7 | `FAILURE                                      LESSON BECOMES               LAYER` |
| 13 | Which level are you on? | `SYMPTOM                                              MISSING LEVEL` |

API order in `media-transcription.md` is: ticket graph, FAILED packet, evidence ranking, PROGRESS.md, GREEN when, failure-to-layer table, EXIT when, undo-price table, Level 0 who-does-what, harness/loop/graph map, symptom table, NODE/EDGE/STATE, LEVEL 0–7 ladder.

### Media inventory and reading order

All 6 images are under 25 MB (622,589 bytes total), so they stay unpacked in `raw/`. Each SHA-256 and byte size below matches `raw/post-metadata.json` and the archived file. No video.

The X API lists the body images in `article.media_entities` order, which is **not** reading order. Reading order follows the slide numbers printed on the images (HLG / 02 through HLG / 06) and the article headings that introduce them. The cover has no slide number.

| Reading order | File | Role | Slide label | Size | Dimensions | SHA-256 |
|---|---|---|---|---|---|---|
| 0 | [`raw/cover-00-HVegcI_W0AAQV7H.png`](raw/cover-00-HVegcI_W0AAQV7H.png) | cover | FIELD NOTE / AGENT SYSTEMS | 70,130 bytes | 2000×800 PNG | `8a907c32146b57a6ef490d82962c1edf83be1d7ddbcb8f679436a47f55da969a` |
| 1 | [`raw/img-04-HVegoNWXYAAC7Lm.png`](raw/img-04-HVegoNWXYAAC7Lm.png) | body, "The 30-second map" | HLG / 02 / THE MAP | 116,732 bytes | 2000×960 PNG | `36350847e6e61d97ae25a117ca6d530c7750e63d0a4deb7d93d66e811b7b3330` |
| 2 | [`raw/img-01-HVeD8HkXMAAPs_b.png`](raw/img-01-HVeD8HkXMAAPs_b.png) | body, "And the ladder you climb with them" | HLG / 03 / THE LADDER | 111,768 bytes | 2000×960 PNG | `e9cb81131f1139a76984eb2f4a6806660de7ac08e8aea654f2866801e2477df7` |
| 3 | [`raw/img-03-HVeEaPmXMAAP-av.png`](raw/img-03-HVeEaPmXMAAP-av.png) | body, Level 3 evidence ranking | HLG / 04 / THE CHECK | 104,168 bytes | 2000×960 PNG | `5dfa28d9389c02711c8507ce7b5779103d543acb123c5f72007613ff42001418` |
| 4 | [`raw/img-02-HVehtA8X0AAPYv4.png`](raw/img-02-HVehtA8X0AAPYv4.png) | body, Level 6 price of undo | HLG / 05 / THE GATES | 100,502 bytes | 2000×960 PNG | `dd65905f0c9cc7acbe2b1e871dcc6621d6c5e0517103791d46938c67619498f3` |
| 5 | [`raw/img-05-HVeh6vKXUAAog6e.png`](raw/img-05-HVeh6vKXUAAog6e.png) | body, "Which level are you on?" | HLG / 06 / DIAGNOSTIC | 119,289 bytes | 2000×960 PNG | `27188fd242cb00dcacee37b4732778b777581255c9eafcae9ad4757cf7e1e54e` |

API `media_entities` order for the five body images, as recorded in `post-metadata.json`: `img-01`, `img-02`, `img-03`, `img-04`, `img-05`. That is filename order, not reading order.

Other archived text files:

| File | What it is | Size | SHA-256 |
|---|---|---|---|
| [`raw/article-plain-text.txt`](raw/article-plain-text.txt) | Full X Article plain text, 10,861 characters | 10,958 bytes | `2283cc100113020eb764dcfdd3d0e3e43e8e9ed1620372c6fd7895d69c3e2b9d` |
| [`raw/article-reconstructed.md`](raw/article-reconstructed.md) | Article with 13 code blocks and 6 slide markers restored | 15,472 bytes | `dd792ad4396d93e9950f213580e51fd15d67de090bf197dd629ba8e0001933be` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture of post identity, metrics, media inventory and external links | 8,312 bytes | `3c97756ed39d8b64ac1fae2396c2a2f5bc0d28980f690394184b26249bec352f` |
| [`raw/media-transcription.md`](raw/media-transcription.md) | Transcription of all 6 slides and all 13 code blocks | 9,899 bytes | `52ba6b84d8189ad47217bc4e0487c856ee42929347333d4aeea217793a1f20b0` |

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing all 6 archived PNGs. They match [`raw/media-transcription.md`](raw/media-transcription.md). There are no video timestamps.*

![Cover: Harness, Loops, Graphs — the 7 levels from babysitting to fleet](raw/cover-00-HVegcI_W0AAQV7H.png)

The cover is a wide dark charcoal card with thin white line art. Top left: **FIELD NOTE / AGENT SYSTEMS**. Top right: **ENVIRONMENT / EVIDENCE / AUTHORITY**. Title: **HARNESS, LOOPS, GRAPHS**. Subtitle: **THE 7 LEVELS FROM BABYSITTING TO FLEET**. Below, a staircase of eight outlined blocks rises left to right, numbered along the baseline: **0** labeled **YOU**, **1** and **2** labeled **HARNESS**, **3** and **4** labeled **LOOPS**, **5** and **6** labeled **GRAPHS**, and **7**, the tallest block, labeled **LEARN**. Footer: **WHAT IT CAN DO | WHAT IS TRUE | WHAT HAPPENS NEXT | WHAT NEVER REPEATS**.

What it adds: the article's title card. It shows the climb from you doing every job to a system that does not repeat the same mistake. It does not add the bug-#482 example or the diagnostic table.

![HLG / 02 / THE MAP: right pieces, each piece right](raw/img-04-HVegoNWXYAAC7Lm.png)

Dark slide labeled **HLG / 02 / THE MAP**, signed **@M4LKXX**. Title: **RIGHT PIECES, EACH PIECE RIGHT**. Subtitle: **THE GRAPH PICKS THE PIECES. EACH LOOP CHECKS ONE. THE HARNESS HOLDS BOTH**. Nested frames: outer solid **01 / HARNESS / ENVIRONMENT** with **TOOLS · STATE · WALLS · TRACES** along the bottom; inner dashed **02 / GRAPH / AUTHORITY**. Inside, **SCOPE** fans out to **FIX**, **AUDIT BILLING**, **AUDIT ADMIN** and **DOCS**, each with a small circular-arrow loop icon. Above those icons: **03 / LOOP / EVIDENCE**. The four nodes converge into **MERGE**, labeled **code node**, then **MERGE → GATE → PR**. A dashed return arrow from **GATE** is labeled **RERUN ONLY WHAT FAILED**. Footer: **HARNESS = CAN | LOOP = TRUE | GRAPH = NEXT**.

What it adds: the 30-second map. The harness is the room, the graph chooses the pieces and the return path, and each loop checks one piece.

![HLG / 03 / THE LADDER: every fix creates the next failure](raw/img-01-HVeD8HkXMAAPs_b.png)

Dark slide labeled **HLG / 03 / THE LADDER**, signed **@M4LKXX**. Title: **EVERY FIX CREATES THE NEXT FAILURE**. Subtitle: **EIGHT LEVELS. EACH ONE EXISTS BECAUSE THE ONE BELOW BREAKS**. Eight rising boxes: L0 CHAT / YOU / you are the bottleneck; L1 HARNESS / HANDS / no memory, no walls; L2 HARNESS / MEMORY / confidently wrong; L3 LOOP / THE CHECK / repeats the mistake; L4 LOOP / FEEDBACK / right steps, wrong shape; L5 GRAPH / SHAPE / retries destroy good work; L6 GRAPH / GATES / never gets smarter; L7 LEARN / LESSONS / same mistake never costs twice. Footer: **CLIMB IN ORDER. DESIGN FROM THE CHECK**.

What it adds: the failure that pushes you onto the next level. The subtitle counts eight levels because it includes Level 0.

![HLG / 04 / THE CHECK: the evidence ladder](raw/img-03-HVeEaPmXMAAP-av.png)

Dark slide labeled **HLG / 04 / THE CHECK**, signed **@M4LKXX**. Title: **THE EVIDENCE LADDER**. Subtitle: **A CHECK IS ONLY AS STRONG AS THE WEAKEST PROOF IT ACCEPTS**. Left axis: **HARD TO FAKE** at the top, **EASY TO FAKE** at the bottom. Rows: 01 DETERMINISTIC / tests exit 0 · schema validates · build compiles / PROOF; 02 OBSERVABLE / the trace: did it run the test, or just say so / PROOF; 03 INDEPENDENT / a reviewer in a separate context and prompt / SIGNAL; 04 SELF-REPORT (dashed border) / "I'm confident" · "looks good" · "no errors" / NOT A CHECK. Footer: **LOOP ON EVIDENCE, NOT ON CONFIDENCE**.

What it adds: the ranking of proof. Deterministic and observable checks are proof, an independent reviewer is a signal, and the model's own confidence is not a check.

![HLG / 05 / THE GATES: gate on the price of undo](raw/img-02-HVehtA8X0AAPYv4.png)

Dark slide labeled **HLG / 05 / THE GATES**, signed **@M4LKXX**. Title: **GATE ON THE PRICE OF UNDO**. Subtitle: **NOT ON HOW SURE THE MODEL IS**. Three cards: **REVERT A COMMIT** / **ONE-CLICK UNDO** / docs · tests / one function / → **SHIPS ON GREEN**; **FIX WHAT IT TOUCHED** / **CLEANUP UNDO** / shared helpers · schemas / auth flow / → **GREEN + TRACE + REVIEW**; **IT ALREADY HAPPENED** (dashed border) / **NO UNDO** / migrations · deletes / sent emails · money / × **A PERSON SIGNS**. Footer: **THE MODEL LABELS THE CHANGE. CODE DECIDES WHAT THE LABEL UNLOCKS**.

What it adds: the undo-price gate. Cheap-to-revert work ships on green, cleanup-cost work needs a trace and a review, and work that cannot be taken back waits for a person. The last card has no score on it.

![HLG / 06 / DIAGNOSTIC: which level are you on?](raw/img-05-HVeh6vKXUAAog6e.png)

Dark slide labeled **HLG / 06 / DIAGNOSTIC**, signed **@M4LKXX**. Title: **WHICH LEVEL ARE YOU ON?** Subtitle: **READ FROM THE TOP. STOP AT YOUR FIRST SYMPTOM**. Columns: **SYMPTOM** | **MISSING LEVEL**. Rows: copy-paste between chat and terminal → L1 HARNESS: HANDS; retries what it already tried → L2 HARNESS: MEMORY; "Done" means nothing until you check → L3 LOOP: THE CHECK; retries burn budget on the same error → L4 LOOP: FEEDBACK; every step is right, the whole is slow → L5 GRAPH: SHAPE; one failure means rework, all needs you → L6 GRAPH: GATES; the same mistake shows up every week → L7 LEARNING. Footer: **THAT IS YOUR NEXT LEVEL. NOT THE ONE AFTER IT**.

What it adds: the symptom-to-level diagnostic. Start at the top, stop at the first match, and climb that one level.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes, as done in intake `20261228-012`.*

- `rmesa19/articles`: `subjects/ai-agents/harness-loops-graphs-what-each-layer-fixes.md`, [PR #17](https://github.com/rmesa19/articles/pull/17), merged commit [`fe9665e2e25610cab0d7135acd6ae5aa876923da`](https://github.com/rmesa19/articles/commit/fe9665e2e25610cab0d7135acd6ae5aa876923da). Primary subject `ai-agents`; also `software-engineering`. Idea type `technique`. The filed article restores all 13 code blocks and all 6 PNGs in reading order, each with a written description, and cross-links the two companion articles.
- `rmesa19/skills-registry`: fortified `20.1`–`20.4` and `11.6`, `11.8`, `11.9`, `11.10`, and added `20.5`–`20.8`, [PR #19](https://github.com/rmesa19/skills-registry/pull/19), merged commit [`e13f027c7d806ed613f05f0939666e95424e001e`](https://github.com/rmesa19/skills-registry/commit/e13f027c7d806ed613f05f0939666e95424e001e). New skills: `20.5` undo-price-gating, `20.6` early-start-graph-split, `20.7` layer-owned-lesson-routing, `20.8` symptom-to-level-diagnostic. All new and fortified material stays CANDIDATE / UNVERIFIED.

## Open questions

- The post and the cover say "7 levels". The ladder slide says "eight levels" because it counts Level 0 through Level 7. Both counts are kept.
- `article.plain_text` marks code-block and image positions only with blank lines. Placement in `article-reconstructed.md` is inferred from surrounding sentences.
- Image order in this analysis follows reading order (cover, then HLG / 02 through HLG / 06), not API `media_entities` order and not filename order.
- The post-text short link `https://t.co/4RacdXA4nE` is recorded with HTTP 404 on unwind. The expanded destination is still the X Article URL.
- The source plain text has a lone `=` on its own line after the diagnostic table. It is kept as it appeared.
- Public metrics on the root post are a snapshot at capture time and will change on X.
- The author's follower count of 18,442 is a capture-time snapshot.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #17 and `rmesa19/skills-registry` PR #19. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
- Bookmark, follow and Telegram lines are third-party data. They were archived and not acted on.
- Raw API dumps `post-api-response.json` and `thread-search-response.json` were not archived.
