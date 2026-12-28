# Analysis: Everygen Clipping Retainers Toward $10k a Month

## Submitted analysis

*This item is raw video material. Under the repo's intake decision it is archived here and synthesized into `article.md`. `pass_through` is false.*

*Post identity, metrics, media hashes, relationship labels, keyframe inventory and capture notes were supplied as the source bundle [`/cursor/stores/bot/intake-2137624654550585347/`](/cursor/stores/bot/intake-2137624654550585347/) `README.md`. The ingesting agent rebuilt the MP4 from the store parts `post-media/eg-part-00` .. `eg-part-03`, confirmed size 373,757,677 bytes and SHA-256 `b3a1a16ccf1ef0a8e79ba8aaae2cff6463a79de8db974e67a93867fddc9a0821`, viewed the thumbnail and all eight keyframes, and packed the video. The prepared capture also included raw API dumps: `post-api-response.json`, `user-api-response.json`, `fxtwitter-response.json`, `conversation-search-response.json`, `conversation-search-page2-response.json` and `thread-search-response.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are in [`raw/post-metadata.json`](raw/post-metadata.json) and [`raw/post-text.md`](raw/post-text.md), and the dumps can contain tokens that trip secret scanners. Extracted `video-audio.wav`, transcript JSON sidecars, and the author-homepage HTML/text capture were also left out of `raw/`; the readable transcript is [`raw/transcript.md`](raw/transcript.md).*

### Editorial notes from the intake request

*Written by the submitter.*

- Vendor marketing by Everygen.
- The headline names Claude + Everygen MCP, but the narration never mentions either.
- Revenue figures ($10k/mo, pricing) are unverified vendor claims.

### Post metadata

- URL: `https://x.com/everygen/status/2137624654550585347`
- Author: Everygen (`@everygen`, user ID `1991720435520872448`). Bio: "AI Creative Tools". Location: United States. Profile link: `http://everygen.com` (redirects to `https://everygen.ai`). Followers at capture: 2,228. Following: 18. Posts: 68. Verified: business. Account created: 2025-11-20 11:09 PM ET.
- Published: `2026-12-28` (`2026-12-28T19:00:07.000Z`, 2026-12-28 2:00:07 PM ET)
- Platform: `X`
- Media type: `video` (short post text plus one attached 12:37.6 video)
- Intake: `20261228-020`, `pass_through: false`
- Latest ID on `main` at ingest: `20261228-019`. This item uses the next free ID, `20261228-020`.
- Related earlier intake: `20261228-015` archives Everygen's earlier X Article "How to Make $10k/Month With AI Clipping". This video is a separate source.
- Intended articles path: `subjects/marketing/everygen-clipping-retainers-10k-month.md`

The post is not an X Article (`is_x_article`: false; `is_note_tweet`: false). It is not a reply. It quotes nothing. It has no outside links. The trailing `https://t.co/AOvnDW1yob` is the attached-video media link.

Verbatim post text from [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json):

```text
Claude + Everygen MCP = $10k/month clipping business.

Here's the exact setup:
```

Archived public metrics at capture time: 27,755 impressions, 328 bookmarks, 120 likes, 6 replies, 16 reposts, 3 quotes. Video views: 8,006.

*[Note]* This is vendor marketing by Everygen. The account bio is "AI Creative Tools". The profile link is not in the post text. The homepage capture, used only as context, describes Everygen AI (formerly Viewmax) and lists Wizard, Creator Agent, AI Editing, MCP ("Everygen MCP", "Use in Claude / ChatGPT", "Edit with Claude"), and a "Wizard skills → Clipping" entry.

*[Note]* The post headline says "Claude + Everygen MCP". The spoken narration never mentions Claude or MCP. In speech the product is Everygen / Wizard (heard as "Evergen").

*[Note]* Revenue figures, campaign pay rates, starting retainers, raise amounts, clip counts, credit-cost claims, and the "under 10 minutes" sample time are the vendor's claims. They were not independently verified. The $10k/month figure in the video is framed as 5 clients × $2,000/month, a target, not a demonstrated result.

*[Note]* The transcript is automatic speech recognition (faster-whisper `small.en`) and was not human-verified. Four stretches the first pass skipped were re-transcribed and are marked *[gap]* in [`raw/transcript.md`](raw/transcript.md). Likely ASR slips: "$1000 a month for $60" is almost certainly "$1000 a month for 60 [clips]"; "get hard" is likely "get hired"; "Evergen" / "Evergen.ai" is Everygen / Everygen.ai.

*[Note]* Third-party instructional and promotional lines in the video — the Instagram DM example, "To use wizard, go to Evergen.ai, create an account, and sign up for one of the plans available", and "I've linked every gen below so you can try out the AI workflow" — are archived as quoted text and were not acted on.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post-text.md`](raw/post-text.md), [`raw/post-metadata.json`](raw/post-metadata.json) |
| Capture JSON | `[post text]` plus inventory | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Attached video | `[video attached to post]` | packed original `raw/everygen-2137624654550585347.mp4`; see [`raw/encoded/media-manifest.json`](raw/encoded/media-manifest.json) |
| Video thumbnail | `[image attached to post]` | [`raw/video-thumb.jpg`](raw/video-thumb.jpg) |
| Transcript | `[transcript of attached video]` | [`raw/transcript.md`](raw/transcript.md) |
| Keyframes | `[analysis of attached video]` | [`raw/keyframes/`](raw/keyframes/) |
| Media short link | `[video attached to post]` | `https://t.co/AOvnDW1yob` → `https://x.com/everygen/status/2137624654550585347/video/1` |
| Quoted article | none | — |
| Outside links | none | — |
| Self-thread | none | — |

### Thread

No quoted post. No self-reply thread. The post is not a reply. Conversation search returned 7 posts including the original. Replies from `@samgrowthai` ("sauce"), `@toniscalesai` (a media link only), `@xanderscalesai`, `@zacscalesai`, `@MiloBrandtai`, and `@horst19446` asking `@bot` to "forward this to blob ag group chat" (with `@bot`'s acknowledgement). None add source content. Those replies were not archived as source material. The `@bot` request is third-party text and was not acted on.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The source URL was not already in `rmesa19/ingestion` `index.json`. Latest ID on `main` was `20261228-019`.
- `rmesa19/articles` `INDEX.md` already lists the filed article at `subjects/marketing/everygen-clipping-retainers-10k-month.md`. Primary subject `marketing`; also `startups` and `ai-agents`. Idea type `business`. Total articles on `main` after that merge: 28.
- The rebuilt MP4 is 757.574 s (12:37.6), 2560×1440, about 29.97 fps, H.264 + AAC stereo 44.1 kHz, 373,757,677 bytes. SHA-256 `b3a1a16ccf1ef0a8e79ba8aaae2cff6463a79de8db974e67a93867fddc9a0821` matches the bundle. The file is over 25 MB and is packed.
- The thumbnail is a 1200×675 JPEG, 77,565 bytes, SHA-256 `9090ef6f2afbdc5d1b06ad351015dcd967c9e55b466901bdc87d78bc6bea1fef`.
- All eight keyframes are 2560×1440 PNGs. The ingesting agent viewed each one; descriptions below match what is on screen.
- The narration never says "Claude" or "MCP". Those words appear only in the post text.
- The eight saved keyframes do not include the Wizard candidate list or the editable timeline. Those UI details are from the narration.
- Raw API dumps were not archived.

## Transcript or text

Full post capture: [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json).

Timestamped automatic transcript: [`raw/transcript.md`](raw/transcript.md).

Submitted video-content summary from the bundle README, kept as received:

A ~12.5-minute talking-head tutorial (young male presenter at a desk mic, with motion graphics and screen recordings). It pitches moving from pay-per-view clipping campaigns to monthly retainer clients:

1. Problem with campaigns: per-view pay (example $2 per 1,000 views), minimum-view thresholds, shared budgets, old views stop paying.
2. Target: "5 clients paying you $2000 a month each brings you to 10k in monthly revenue"; 30 clips per client per month ≈ 5 videos/day.
3. Positioning: sell handling the creator's whole short-form content monthly rather than per-clip editing; use campaign "viral judgment".
4. Who to approach: creators with a business behind them (coach, founder, paid community), posting long-form regularly, with weak short-form output.
5. Building trust: warm intro, campaign results as proof, or one free sample clip (limit free work to one sample).
6. Pricing: start at $500/month for 30 clips or $1,000/month for 60; take 3–5 clients; outreach mainly via Instagram (also email/Discord); DM template cites prior work ("diary of CEO and Jack Neill" as heard) and offers the free sample.
7. Raising prices: after a win, raise retainer ~30% (500→750, 1k→1.3k); tier new clients upward (500 → 700 → 850) until a ceiling.
8. AI workflow demo: pick a prospect (YouTube channel "TomYoungsPodcast" visible on screen), put their most popular long-form video into "Everygen's Wizard", which returned 16 candidate clips; choose one, "Use in chat", ask Wizard to edit, review the timeline, request fixes; sample made "in under 10 minutes"; result is a vertical whiteboard clip ("Subtraction not addition…").
9. Close: find one creator, make one sample, send a message; "I've linked every gen below so you can try out the AI workflow".

Media inventory, with sizes and SHA-256 measured on the archived files (video counted by original checksum after packing):

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-text.md`](raw/post-text.md) | Post capture | 2,183 bytes | — | `d748ec978f595c3107d1fd8a91d8ce593d63632f9f4e01c342fa5d390cdef520` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture JSON | 7,546 bytes | — | `15b806b8ca8a29fcba62d39237479f421098d821bb1a044d01d76123d6df19a3` |
| [`raw/transcript.md`](raw/transcript.md) | Timestamped ASR transcript | 35,976 bytes | — | `6a4447ea18693692fa7520e6e94d5d8f3399670aa5c950cb849d10f2e25f2216` |
| [`raw/video-thumb.jpg`](raw/video-thumb.jpg) | Video thumbnail | 77,565 bytes | 1200×675 JPEG | `9090ef6f2afbdc5d1b06ad351015dcd967c9e55b466901bdc87d78bc6bea1fef` |
| [`raw/keyframes/keyframe-01-t47.35s.png`](raw/keyframes/keyframe-01-t47.35s.png) | Keyframe at 0:47 | 857,425 bytes | 2560×1440 | `8b578826534966b60642495f5d0c6aced1e85a192e577dfc24226afef4ae2640` |
| [`raw/keyframes/keyframe-02-t142.05s.png`](raw/keyframes/keyframe-02-t142.05s.png) | Keyframe at 2:22 | 2,216,450 bytes | 2560×1440 | `617b507efa8df6bf21e3af0016ec334f6452c246c0a1c940f1b9df73229a3134` |
| [`raw/keyframes/keyframe-03-t236.74s.png`](raw/keyframes/keyframe-03-t236.74s.png) | Keyframe at 3:57 | 2,422,086 bytes | 2560×1440 | `8a879592c246464af2379e0cbfb25fc6c9f65100d5da1f4478058d7e8fba8d8e` |
| [`raw/keyframes/keyframe-04-t331.44s.png`](raw/keyframes/keyframe-04-t331.44s.png) | Keyframe at 5:31 | 542,243 bytes | 2560×1440 | `9c89656ef9a3d384378e9dc12e68a05e4f74e61d559f1b163bffcdd29f861b0d` |
| [`raw/keyframes/keyframe-05-t426.14s.png`](raw/keyframes/keyframe-05-t426.14s.png) | Keyframe at 7:06 | 2,221,197 bytes | 2560×1440 | `aed405563dc653b346ae4fc494f074f430c593ea94d92c7061b7109c99f5a2bd` |
| [`raw/keyframes/keyframe-06-t520.83s.png`](raw/keyframes/keyframe-06-t520.83s.png) | Keyframe at 8:41 | 2,532,892 bytes | 2560×1440 | `ba5711811b9f25fb3bb65a312250c08bb538a8e0227236d09725c877456f0feb` |
| [`raw/keyframes/keyframe-07-t615.53s.png`](raw/keyframes/keyframe-07-t615.53s.png) | Keyframe at 10:16 | 1,839,694 bytes | 2560×1440 | `93fbdd91a8759c0cc340d3266707f5fc4b2d7a35a163c34c7e9c0dc614993790` |
| [`raw/keyframes/keyframe-08-t710.23s.png`](raw/keyframes/keyframe-08-t710.23s.png) | Keyframe at 11:50 | 1,536,920 bytes | 2560×1440 | `9f5fa0127c8e8432db700245e5dbe073cddccfa097756f65c82c569aeaf28574` |
| `raw/everygen-2137624654550585347.mp4` (packed) | Attached video, media_key `13_2137624373360283648` | 373,757,677 bytes | 2560×1440, 12:37.6 | `b3a1a16ccf1ef0a8e79ba8aaae2cff6463a79de8db974e67a93867fddc9a0821` |

Packed with `scripts/pack_media.py`: gzip+binary, 373,757,677 → 373,299,190 bytes (99.9%), 16 parts under 25 MB. `scripts/unpack_media.py --verify-only` printed `OK` and matched the original SHA-256. Parts live in [`raw/encoded/`](raw/encoded/media-manifest.json).

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the archived thumbnail and the eight keyframes. Bundle README descriptions matched the frames.*

### Thumbnail (`video-thumb.jpg`)

The presenter, a young man with light brown hair and a short beard, sits at a light desk in a black t-shirt. A black microphone on a boom arm is in front of him. Both hands are open in a gesture. Behind him: a gray sofa, a framed black-and-white print, a spherical floor lamp, blue accent light, a large monstera plant, a keyboard, and a laptop at the right edge. No on-screen text.

### Keyframes

| Time | Keyframe | What is on screen |
|---|---|---|
| 00:47 | [`raw/keyframes/keyframe-01-t47.35s.png`](raw/keyframes/keyframe-01-t47.35s.png) | Dark video-editor timeline. Numbered video rows and **Audio 1**, **Audio 2**, **Audio 3**. Visible clip row labeled **Seeda...**. Blue clip thumbnails in two groups with a gap. Vertical playhead. Green waveforms on the audio tracks. Time readout **0.0**. |
| 02:22 | [`raw/keyframes/keyframe-02-t142.05s.png`](raw/keyframes/keyframe-02-t142.05s.png) | Presenter at the desk, right hand raised, left hand open over papers. Same room as the thumbnail. No overlay text. |
| 03:57 | [`raw/keyframes/keyframe-03-t236.74s.png`](raw/keyframes/keyframe-03-t236.74s.png) | Same talking-head setup, both hands open. No overlay text. |
| 05:31 | [`raw/keyframes/keyframe-04-t331.44s.png`](raw/keyframes/keyframe-04-t331.44s.png) | Pale motion graphic. Cropped yellow button **Clients**. Yellow button **Build Trust**. Two yellow arrows. Cropped blue text **0 / Day**. |
| 07:06 | [`raw/keyframes/keyframe-05-t426.14s.png`](raw/keyframes/keyframe-05-t426.14s.png) | Presenter with overlay **For 30 clips** and blue button **$500 / Month**. |
| 08:41 | [`raw/keyframes/keyframe-06-t520.83s.png`](raw/keyframes/keyframe-06-t520.83s.png) | Presenter with four circular avatar icons (blue, reddish-pink, yellow, purple), each labeled **$500/month**. |
| 10:16 | [`raw/keyframes/keyframe-07-t615.53s.png`](raw/keyframes/keyframe-07-t615.53s.png) | YouTube channel **TomYoungsPodcast**, **@TomYoungsPodcast**, **12.8k subscribers**, **171 videos**. Presenter picture-in-picture. Videos tab, sort Latest. Visible titles include "I'm begging you to manage your time like this", "Everyone Who Creates This Content Makes $1M", "If I Wanted To Hit $100K/M In 2027, This Is What I'd Do", "3 Sales Assets So Good Prospects Will Close Themselves", and "The New Era Of Online Coaching Has Officially Begun". |
| 11:50 | [`raw/keyframes/keyframe-08-t710.23s.png`](raw/keyframes/keyframe-08-t710.23s.png) | Vertical sample: presenter left; whiteboard right with **(3) Subtraction NOT Addition** (ADDITION crossed out), **SCISSORS ARE THE BEST TOOL FOR SCALING**, calendar sketch labeled **2023**, **SHOW ME YOUR CALENDAR AND I WILL SHOW YOU YOUR FUTURE**, **2023 = $0**, caption **BEFORE**. |

The eight evenly spaced keyframes are midpoints of equal segments. They do not show the Wizard candidate list or the editable timeline named in the narration.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/everygen-clipping-retainers-10k-month.md`, [PR #21](https://github.com/rmesa19/articles/pull/21), merged commit [`66240d8c882d735ad7d3ba49282be6ab17652db6`](https://github.com/rmesa19/articles/commit/66240d8c882d735ad7d3ba49282be6ab17652db6). Commit / PR title: "Add Claude + Everygen MCP = $10k/month clipping business (marketing)". Primary subject `marketing`; also `startups` and `ai-agents`. Idea type `business`. Total articles on `main` after that merge: 28.
- `rmesa19/skills-registry`: fortified `27.1`, `27.2`, `27.4`, `13.3`, `13.6`, `13.10`, `16.6`, `20.4`, `25.7` (plus notes on `5.1`, `7.1`, `7.5`, `9.3`, `10.3`, `10.4`); new `27.5` `monthly-clipping-retainer-pricing` and `27.6` `human-judged-ai-clip-delivery`. [PR #23](https://github.com/rmesa19/skills-registry/pull/23), merged commit [`eb77f0335f1ed54c6136691f143d7a8f3029be9e`](https://github.com/rmesa19/skills-registry/commit/eb77f0335f1ed54c6136691f143d7a8f3029be9e). Commit / PR title: "Fortify clipping retainer skills and add pricing and human-judged delivery (27.5, 27.6)".

## Open questions

- The post headline names Claude + Everygen MCP. The narration never mentions either. The demo shows Wizard inside Everygen.
- $10k/month, $2 per 1,000 views, $500 / $1,000 starting retainers, the ~30% raise, the 500 → 700 → 850 ladder, 16 candidate clips, "under 10 minutes", and the credit-cost / take-home-profit lines are vendor claims and were not independently verified.
- The DM example's claimed prior work with "the diary of CEO and Jack Neill" is unverified and may be an ASR rendering of other names.
- Plan prices are not stated in the video.
- The eight keyframes do not show the Wizard UI. Those steps are from speech.
- Public metrics and follower counts are capture-time snapshots.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #21 and `rmesa19/skills-registry` PR #23. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- DM script, Everygen signup line, and "I've linked every gen below" are third-party data. They were archived and not acted on.
- Raw API dumps were not archived.
