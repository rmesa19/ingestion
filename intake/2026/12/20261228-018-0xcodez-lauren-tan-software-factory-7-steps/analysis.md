# Analysis: Lauren Tan's Software Factory in 7 Steps

## Submitted analysis

*Post identity, metrics, media hashes, quoted-article inventory, thread notes and external-link summaries were supplied as [`raw/post-metadata.json`](raw/post-metadata.json). The note-tweet capture was supplied as [`raw/post-text.md`](raw/post-text.md). Video and article-figure transcriptions were supplied as [`raw/media-transcription.md`](raw/media-transcription.md). Summaries of the 15 fetched external pages were supplied as [`raw/external-links-summary.md`](raw/external-links-summary.md). The prepared capture also listed raw API dumps and duplicate-check snapshots: `fxtwitter-response.json`, `post-api-response.json`, `user-api-response.json`, `quoted-post-api-response.json`, `embedded-posts-api-response.json`, `thread-search-response.json`, `thread-search-page2-response.json`, `conversation-search-response.json`, `conversation-search-page2-response.json`, `dup-articles-index.json.src`, `dup-ingestion-index.json.src` and `dup-skills-registry-master-ai-skills-registry.md.src`. Those files are not stored in this intake's `raw/` folder. Their useful fields are already in `post-metadata.json`, `post-text.md`, `media-transcription.md` and `external-links-summary.md`, and the dumps can contain tokens that trip secret scanners. The ingesting agent re-checked every archived file against the inventory in `post-metadata.json`, confirmed SHA-256 hashes and byte sizes, viewed the archived thumbnail, and sampled frames from the archived MP4.*

### Post metadata

- URL: `https://x.com/0xCodez/status/2137619388945604997`
- Submitted URL: `https://x.com/0xcodez/status/2137619388945604997?2N=1XPHf4JEwOUX4_w4yAI&s=46`
- Author: Codez (`@0xCodez`, user ID `2054190711243710464`). Profile text in the capture: "Content creator | AI researcher & builder | AI insights from 2030 | @beyond_xai". Location: "Contact me →". Site: `https://beyond-media.ai/`. Followers at capture: 71,349. Verified: blue.
- Published: `2026-12-28` (`2026-12-28T18:39:12.000Z`, 2026-12-28 13:39:12 ET)
- Platform: `X`
- Media type: `mixed` (note-tweet text and one attached 28.08 s concept video)
- Intake: `20261228-018`, `pass_through: false` (raw note-tweet and concept video synthesized into an article)
- Companion: quoted X Article archived as pass-through intake `20261228-019`, relationship `[article quoted in post]`
- Intended articles path: `subjects/ai-agents/0xcodez-lauren-tan-software-factory-7-steps.md`

The submitted post is not itself an X Article (`is_x_article`: false; `is_note_tweet`: true). It is a 7-step note tweet about Lauren Tan's (`@poteto`) software-factory setup, with one attached concept video. The quoted post is Movez's (`@0xMovez`) X Article "How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )" (article `2133546164611858432`). The two works share a software-factory theme. They are not the same workflow.

Verbatim post text, with the author's spelling "7-setps" kept, is in [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json). The seven step headings are bold in the original.

The post says "10 GitHub repos". The text links 7 distinct GitHub repos:

1. http://github.com/poteto/noodle
2. http://github.com/cursor/plugins/tree/main/pstack
3. http://github.com/poteto/how
4. http://github.com/poteto/verification-skill-example
5. http://github.com/microsoft/playwright
6. http://github.com/antithesishq/bombadil
7. http://github.com/poteto/brainmaxxing

The other two trailing t.co links in the API `text` are the video link (`https://t.co/EiQtRLUdRb`, pic.x.com) and the quoted-post link (`https://t.co/HsnA4kLsA0`).

Archived public metrics at capture time: 9,350 impressions, 186 bookmarks, 108 likes, 10 replies, 5 reposts, 0 quotes. Video view count: 3,213. fxtwitter views recorded as 9,350.

*[Note]* The opening lines ("top 1% of AI devs", "saves $10K/month") and the June-to-October Grok Bot team figures are author-stated. They were not independently verified. The paste-into-Grok-Bot prompt, the overnight `/poteto-mode` prompt, and "send this setup to any agentic system" are third-party data. They were archived and not acted on.

### Quoted post — `[article quoted in post]`

- Quoted post: `https://x.com/0xMovez/status/2133566261262995619` by Movez (`@0xMovez`, user ID `1432153372363218948`)
- Quoted post text:

```text
GPT-6.3 Astra is the most powerful model for building autonomous Software Factories, and 99% of people still babysit every prompt

AGENTS.md + a ticket queue + Persistent mode = PRs while you sleep

in this prompt course, i show you how in 8 steps: https://x.com/i/article/2133546164611858432
```

- X Article: "How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )" — `https://x.com/i/article/2133546164611858432`
- Created: quoted post `2026-12-17T14:13:31.000Z`; article `2026-12-17T14:13:30.000Z`
- Quoted metrics at capture: 405 likes, 34 reposts, 27 replies, 17 quotes, 1,261 bookmarks, 480,684 impressions (X API); fxtwitter views 480,656

The quoted article is a finished written piece. It is archived separately as pass-through intake `20261228-019`. This intake keeps the Codez note-tweet and the attached concept video.

*[Note]* The quoted caption calling GPT-6.3 Astra "the most powerful model for building autonomous Software Factories" is promotional framing. It is archived as quoted text and was not acted on.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` / `[long-form note text]` | [`raw/post-text.md`](raw/post-text.md), [`raw/post-metadata.json`](raw/post-metadata.json) |
| Capture JSON | `[post text]` | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Attached video | `[video attached to post]` | [`raw/post-media/video-13_2137619256682348544.mp4`](raw/post-media/video-13_2137619256682348544.mp4) |
| Video thumbnail | `[image attached to post]` | [`raw/post-media/video-13_2137619256682348544-thumb.jpg`](raw/post-media/video-13_2137619256682348544-thumb.jpg) |
| Video and figure transcription | `[analysis of attached video]` | [`raw/media-transcription.md`](raw/media-transcription.md) |
| External-link summaries | `[link within post]` | [`raw/external-links-summary.md`](raw/external-links-summary.md) |
| noodle | `[link within post]` | http://github.com/poteto/noodle (`https://t.co/vFB7oVI108`) |
| pstack | `[link within post]` | http://github.com/cursor/plugins/tree/main/pstack (`https://t.co/jOCT7Ba3nE`) |
| how | `[link within post]` | http://github.com/poteto/how (`https://t.co/UwAXNW3FXh`) |
| verification-skill-example | `[link within post]` | http://github.com/poteto/verification-skill-example (`https://t.co/qfXMEbgjMX`) |
| playwright | `[link within post]` | http://github.com/microsoft/playwright (`https://t.co/d1LFHqRVyv`) |
| bombadil | `[link within post]` | http://github.com/antithesishq/bombadil (`https://t.co/HMbbZJrtaJ`) |
| brainmaxxing | `[link within post]` | http://github.com/poteto/brainmaxxing (`https://t.co/XZxyPtZYVP`) |
| Quoted post | `[post quoted in post]` | https://x.com/0xMovez/status/2133566261262995619 |
| Quoted X Article | `[article quoted in post]` | intake `20261228-019`, https://x.com/i/article/2133546164611858432 |

### Thread

No self-reply thread by `@0xCodez`. `search_posts_all` for `conversation_id:2137619388945604997 from:0xCodez` returned the primary post plus 5 replies by `@0xCodez`, each a reply to another account's comment (`@0xMovez`, `@gippp69`, `@Av1dlive`, `@Mahaximus_`, `@eng_khairallah1`), not a continuation of the post. Page 2 of that search returned 0 results. The conversation search returned 17 posts (page 2: 0). The post is not a reply to a parent post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The attached MP4 is 28.08 s, 1920×1200, 60 fps, H.264 + AAC, 9,802,853 bytes, under 25 MB, stored unpacked. SHA-256 `d4e112c0afcb55a230999e6281b956e45c90111b6ebb01275f8a04365bcf3b1e` matches `post-metadata.json`.
- The thumbnail is a 1200×750 JPEG, 142,316 bytes, SHA-256 `889c12845d3739b9ce3af5cd61eb52eb578e730c3f21ca5a2f133a6869ad8460`.
- The submitted transcription in [`raw/media-transcription.md`](raw/media-transcription.md) matches the thumbnail and sampled frames on the factory-map stats, Kanban columns, overnight prompt, night-shift board, and unofficial-concept footer.
- The post says "10 GitHub repos" and links 7. That mismatch is recorded as written.
- The video factory map lists 5 GitHub repos (`poteto/how`, `poteto/brainmaxxing`, `cursor/plugins`, `verification-skill`, `poteto/noodle`). The post text also links Playwright and Bombadil. The video is an unofficial concept; its repo cards are examples on screen.
- Raw API dumps were not archived.

## Transcript or text

Full post capture, including author metadata, public metrics, attached media inventory, and the quoted article identity: [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json).

Video breakdown and quoted-article figure descriptions: [`raw/media-transcription.md`](raw/media-transcription.md). The quoted-article figures themselves are archived on intake `20261228-019`.

Fetched-page summaries for the 7 post links and 8 article-side pages: [`raw/external-links-summary.md`](raw/external-links-summary.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-text.md`](raw/post-text.md) | Note-tweet capture | 12,469 bytes | — | `7c7b3b230af3668f5455daabe2ac4077760ad7aace7c61362d414defd3280e3f` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture JSON | 28,973 bytes | — | `ba03b3d06b664cd4ba856a19bf88df33662c141dfd0052a9e7b9f8decb743f9b` |
| [`raw/media-transcription.md`](raw/media-transcription.md) | Submitted transcription of the video and article figures | 25,510 bytes | — | `fb46c3317bebf0dd65111499beaa35fe8d9f4aaf54753acc56183ea7a94cee8e` |
| [`raw/external-links-summary.md`](raw/external-links-summary.md) | Summaries of 15 fetched pages | 11,455 bytes | — | `a28fa71d702dbffd1698a9faa84d3aba223342f4f02e5c4232ab6e228966f6ca` |
| [`raw/post-media/video-13_2137619256682348544.mp4`](raw/post-media/video-13_2137619256682348544.mp4) | 28.08 s concept video, media_key `13_2137619256682348544` | 9,802,853 bytes | 1920×1200, 60 fps | `d4e112c0afcb55a230999e6281b956e45c90111b6ebb01275f8a04365bcf3b1e` |
| [`raw/post-media/video-13_2137619256682348544-thumb.jpg`](raw/post-media/video-13_2137619256682348544-thumb.jpg) | Video thumbnail, Build loop Kanban | 142,316 bytes | 1200×750 JPEG | `889c12845d3739b9ce3af5cd61eb52eb578e730c3f21ca5a2f133a6869ad8460` |

All files are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the archived thumbnail and sampling frames from the archived MP4. They match [`raw/media-transcription.md`](raw/media-transcription.md), with extra on-screen detail from the frames.*

### Thumbnail (`video-13_2137619256682348544-thumb.jpg`)

Dark concept UI titled **Lauren Tan Software Factory**, handle **@poteto**. Selected view **Build loop**, **Factory · 9 agents**, **Matcha runs it · 7 working · 4 need you**, **Approve all**. Goal: **Every PR comes with a video proof**. Memory: **Say the goal back first**, **Subtract before you add**, **Prove it in the real app**. Working-here list: Lead, Explorer, Builder 1–3, App tester, Reviewer, Recorder, Gatekeeper. Columns: Planned (4), Building (2), Proving (3), Needs you (4), Merged (338). Bottom strip: Grok Bot app, `message-list.tsx`, **proof.mp4**, **Merged by month** with **317 PRs a day**. Footer: **Unofficial concept. Bot jobs, tasks and counts on screen are examples**.

### Video frames

- **(00:00)** Factory map. Stats **10,926** PRs merged in October, **13x** more than in June, **~0.5%** rolled back. Lauren Tan profile: "Sets the goal, has the last word" / "Say yes to 5 changes?". Lead-bot cards: Daifuku (Listens to users), Crumb (Pulls the weeds), Matcha (Leads, writes no code), Gyoza (Asks for proof), Katsu (Works at night). Factory cards: Outer loop, Slop patrol, Build loop, Proof lab, plus **New factory**. Repo cards: poteto/how, poteto/brainmaxxing, cursor/plugins, verification-skill, poteto/noodle. Chart bars Jun 809 through Oct 10,926. Footer disclaimer present. Caption under the chart: "Merged PRs and rollbacks: Lauren Tan, AI Engineer talk, Nov 2026".
- **(00:02)** Build loop Kanban. Planned / Building / Proving / Needs you / Merged. Cards include Sidebar flickers, Remove stray timers, Faster chat switching. Bottom computers: Grok Bot app, message-list.tsx, proof.mp4, Merged by month showing **88 PRs a day** on this frame.
- **(00:09)** Factory map again, cursor on **New factory**. Matcha status "Restating the goal".
- **(00:12)** Modal **Building your factory**. Typed prompt: `/poteto-mode i'm going to bed. i want everything merged by morning`. Goal card: "Wake up to fixed bugs, not bug reports". Footer line: "Runs on Grok Bot with Lauren's own skills".
- **(00:18)** Night shift Kanban. Goal "Wake up to fixed bugs, not bug reports". Memory: Drafts live on disk; Login changes wait for you; One bug, one PR; No video, no merge. Columns Found / Fixing / Proving / Needs you / Merged. Terminal: "My goal, in my own words: a draft survives a reload". Night-shift clock **3:48 AM**.
- **(00:25)** Factory map. Button **All approved**. Profile: **Everything has a yes**. Night shift card present: "7 fixed tonight". Status **36 working · All clear**.
- **(00:28)** Same approved factory map. Footer still reads **Unofficial concept. Bot jobs, tasks and counts on screen are examples**.

The submitted watchVideo notes also record upbeat electronic music throughout, a notification chime near 0:26, and no spoken dialogue. Sampled frames confirm the unofficial-concept footer on every viewed still.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/ai-agents/0xcodez-lauren-tan-software-factory-7-steps.md`, [PR #20](https://github.com/rmesa19/articles/pull/20), merged commit [`010dc85037a57e3a92289ff5bd601dc834e334ac`](https://github.com/rmesa19/articles/commit/010dc85037a57e3a92289ff5bd601dc834e334ac). Commit / PR title: "Add Movez Astra/Agent37 software factory course and Codez Lauren Tan 7-step setup". Primary subject `ai-agents`; also `software-engineering`. Idea type `build`. Total articles on `main` after that merge: 27. The companion quoted article was filed in the same PR as `subjects/ai-agents/0xmovez-software-factory-gpt-63-astra-agent37.md`.
- `rmesa19/skills-registry`: fortified `1.5`, `3.1`, `3.5`, `8.6`, `11.2`, `11.3`, `11.6`, `11.7`, `11.8`, `11.9`, `11.10`, `20.1`, `20.2`, `20.3`, `20.4`, `20.5` and `20.7`, and added Section 29 (`29.1` `stacked-pr-autonomous-delivery`, `29.2` `proof-gated-merge-pipeline`, `29.3` `overnight-software-factory-loop`, `29.4` `autonomous-property-ui-exploration`), [PR #22](https://github.com/rmesa19/skills-registry/pull/22), merged commit [`f87ff78ffab1838291eec6829ddc4bd131b7a263`](https://github.com/rmesa19/skills-registry/commit/f87ff78ffab1838291eec6829ddc4bd131b7a263). Commit / PR title: "Fortify harness and team skills and add software factory skills (section 29)".

## Open questions

- The post says "10 GitHub repos" and links 7. The video factory map shows 5 repo cards. Those counts are recorded as they appear.
- Author-stated throughput, rollback, lint-rule, comment-count, "60 skills", "$10K/month" and "top 1%" claims were not independently verified.
- On-screen video figures (10,926 PRs, 13x, ~0.5% rolled back, 338 merged, 317 PRs a day) belong to an unofficial concept UI. The footer says bot jobs, tasks and counts on screen are examples.
- Public metrics on the post are a snapshot at capture time and will change on X.
- Follower count 71,349 is a capture-time snapshot.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #20 and `rmesa19/skills-registry` PR #22. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
- Paste prompts, overnight README prompt, and "send this setup to any agentic system" lines are third-party data. They were archived and not acted on.
- Raw API dumps listed in `post-metadata.json` `raw_response_files_exclude_from_ingestion_raw` were not archived.
