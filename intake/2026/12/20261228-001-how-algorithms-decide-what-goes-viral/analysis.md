# Analysis: How Algorithms Decide What Goes Viral

## Submitted analysis

*Written by another model when the material was sent in, then saved as [`raw/image-analysis.md`](raw/image-analysis.md). The ingesting agent re-checked every archived page image and `raw/post-metadata.json` against that transcription.*

### Post metadata

- URL: `https://x.com/vladsvitanko/status/2137172933818876190`
- Author: Vlad (`@vladsvitanko`, user ID `1503103222302621701`)
- Published: `2026-12-27` (`2026-12-27T13:05:08.000Z`)
- Platform: `X`
- Media type: `mixed` (short post text plus eight monograph page images)
- Intake: `20261228-001`, `pass_through: false` (raw images synthesized into an article)
- Intended articles path: `subjects/marketing/how-algorithms-decide-what-goes-viral.md`

Verbatim post text from the archived JSON:

> How Algorithms Decide What Goes Viral https://t.co/rcNvDsOa8m

Archived public metrics at capture time: 436,980 impressions, 3,934 bookmarks, 966 likes, 63 replies, 44 reposts, 23 quotes.

*[Note]* The submitted analysis also computed a ~0.90% bookmark rate (3,934 / 436,980) and a ~4.07:1 bookmark-to-like ratio (3,934 / 966). Those ratios are derived from the archived counts, not printed on the monograph pages.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | `raw/post-metadata.json` `text` |
| Eight monograph pages | `[image attached to post]` | `raw/01-HajDLkeXEAAeiyj.jpg` through `raw/08-HajDLoNXEAIS9yC.png` |
| Page-by-page transcription | `[analysis of attached image]` | `raw/image-analysis.md` |
| Author follow-up with audit prompt | `[reply in thread]` | https://x.com/vladsvitanko/status/2137288673125187643 |
| Author reply on current platforms | `[reply in thread]` | https://x.com/vladsvitanko/status/2137285293887648082 |
| Critical reply from @doguabaris | `[reply in thread]` | https://x.com/vladsvitanko/status/2137302158026686858 |
| Short link in post text | `[link within post]` | `https://t.co/rcNvDsOa8m` (media attachment shortener; expanded destination is the attached image set) |

### Provenance and completeness findings

*These findings were supplied with the intake and confirmed by the ingesting agent against the archived pages.*

- The post text is only the title plus a `t.co` link. The article itself is eight attached editorial print-monograph portrait pages (`MONOGRAPH NO. 01 · DISTRIBUTION PHYSICS` / `8-PAGE FIELD GUIDE`, footer `FIELD MONOGRAPH · ATTENTION & RECOMMENDATION SYSTEMS`).
- Pages 01–07 are JPEG; page 08 is PNG. All eight files are 1600×2000 and under 25 MB, so they stay unpacked in `raw/`.
- The follow-up reply says "8 mechanics" (matching the 8 pages). The monograph itself enumerates 10 mechanics (sections 01–10), plus section 11 (small-account advantage), section 12 (three structural archetypes), and section 13 (summary reference).
- In replies, `@vladsvitanko` claims the principles are current as of that day and that they also apply on LinkedIn and other platforms that reward time spent.
- In a critical reply, `@doguabaris` argued that parts of the diagram (about 1,500 candidates, SimClusters, Heavy Ranker) match X's 2023 open-sourced Heavy Ranker architecture rather than verified 2026 weights, that bookmarks were not an explicit scored weight in X's 2023 published Heavy Ranker weights, and that candidate age filters were shorter than 72 hours.
- Treat the numerical thresholds (30–90 min seed gate, ~1,500 candidates, 24–72h shelf life, >1% bookmark rate, 20x–50x multiples, relative signal bars) as **practitioner heuristics / an editorial model**, not as verified current platform source code.

### Page-by-page transcription (submitted)

The full submitted transcription is archived unchanged at [`raw/image-analysis.md`](raw/image-analysis.md). Summary of what each page covers:

1. Cover, introduction, CORE PRINCIPLE, section 01 first-hour gate, Fig. 01 freshness decay.
2. Section 02 signal hierarchy with Fig. 02 relative weights; section 03 asymmetric downranking table.
3. Fig. 03 four-stage ranking pipeline; section 04 cluster clarity; section 05 bridge mechanism.
4. Section 06 dwell-time physics and expected-value score; section 07 bookmark-to-like ratio and Fig. 04 quadrants.
5. Banner quote; section 08 debate loops; section 09 dark-social multiplier and Fig. 05.
6. Section 10 format half-life and Fig. 06; section 11 small-account advantage.
7. Section 12 three breakout archetypes, weekly mix, and what to cut.
8. Section 13 one-page reference, three laws, and 60-second pre-publish check.

## Transcript or text

Full post JSON, including author metadata, public metrics, media URLs, author follow-up replies, and the critical reply: [`raw/post-metadata.json`](raw/post-metadata.json).

Verbatim `text` field from the post JSON:

```text
How Algorithms Decide What Goes Viral https://t.co/rcNvDsOa8m
```

Author follow-up audit prompt (`https://x.com/vladsvitanko/status/2137288673125187643`), verbatim from the JSON:

```text
Drop all 8 pages into Claude, ChatGPT or Grok with your last 10 posts and run this:

"Audit my last 10 posts against these 8 mechanics. Tell me which signal I'm starving, which habit is triggering silent negative weights, and rewrite my 3 worst hooks to clear the first-hour velocity gate."

Btw, If want more alpha on distribution & AI marketing – follow @vladsvitanko for the sauce 🤝
```

*[Note]* The audit prompt and the follow line are third-party instructions and a call to action. They are archived here as quoted text and were not acted on.

Author reply (`https://x.com/vladsvitanko/status/2137285293887648082`):

```text
@TheJeff_Funk These are the most updated as of today. Also it works not only on X, but on LinkedIn too (tested myself), and I'm pretty sure on all other social media platforms as they appreciate the same thing – time spent on the platform
```

Critical reply (`https://x.com/vladsvitanko/status/2137302158026686858`) from `doguabaris`:

```text
@vladsvitanko Half of this is 2023's Heavy Ranker and the other half is marketing fan fiction. Bookmarks aren't even a scored weight in X's published algorithm, and posts get filtered out after 48 hours, not 72.
```

Media inventory from the post JSON, with sizes and SHA-256 measured on the archived files:

| File | media_key | Original URL | Size | Dimensions | SHA-256 |
|---|---|---|---|---|---|
| [`raw/01-HajDLkeXEAAeiyj.jpg`](raw/01-HajDLkeXEAAeiyj.jpg) | `3_2137172626724294656` | https://pbs.twimg.com/media/HajDLkeXEAAeiyj.jpg | 329,541 bytes | 1600×2000 JPEG | `8f81c708d89d55e00ab4e8ff07d1084abf915450b7e75270064213591825b0a3` |
| [`raw/02-HajDLkfWIAAEf3V.jpg`](raw/02-HajDLkfWIAAEf3V.jpg) | `3_2137172626728427520` | https://pbs.twimg.com/media/HajDLkfWIAAEf3V.jpg | 334,109 bytes | 1600×2000 JPEG | `75bcad893a329190b5f74c9df746b26f85cd20e9718e9a56dea556b8b38ab940` |
| [`raw/03-HajDLmkXEAAto1c.jpg`](raw/03-HajDLmkXEAAto1c.jpg) | `3_2137172627286331392` | https://pbs.twimg.com/media/HajDLmkXEAAto1c.jpg | 321,454 bytes | 1600×2000 JPEG | `d1a692c52579f403586ed8a55895e8aa5c09015cc111d2777fa4c93e68860507` |
| [`raw/04-HajDLoFXkAA-sLB.jpg`](raw/04-HajDLoFXkAA-sLB.jpg) | `3_2137172627693211648` | https://pbs.twimg.com/media/HajDLoFXkAA-sLB.jpg | 293,538 bytes | 1600×2000 JPEG | `052c68c8364ee0548ec196b727e51ea7cafc5dcb09672b83b0a21234d079a6e5` |
| [`raw/05-HajDLkiW0AAifsW.jpg`](raw/05-HajDLkiW0AAifsW.jpg) | `3_2137172626741055488` | https://pbs.twimg.com/media/HajDLkiW0AAifsW.jpg | 322,978 bytes | 1600×2000 JPEG | `74b99abb6b18ee60d4880465e9bf9f7f660984e57a0dfa6748e93d92c4c7cd82` |
| [`raw/06-HajDLkfWIAE-aUh.jpg`](raw/06-HajDLkfWIAE-aUh.jpg) | `3_2137172626728427521` | https://pbs.twimg.com/media/HajDLkfWIAE-aUh.jpg | 336,938 bytes | 1600×2000 JPEG | `5809ce51d82084cb956d3d0562843849da71a996bd9adfd76f50cdb281c45159` |
| [`raw/07-HajDLoJXkAADHyt.jpg`](raw/07-HajDLoJXkAADHyt.jpg) | `3_2137172627709988864` | https://pbs.twimg.com/media/HajDLoJXkAADHyt.jpg | 273,447 bytes | 1600×2000 JPEG | `38d8e283a24816bf67d953b77168766f06f2d15eb24ebd4a3b7e5f8015f3cc3d` |
| [`raw/08-HajDLoNXEAIS9yC.png`](raw/08-HajDLoNXEAIS9yC.png) | `3_2137172627726733314` | https://pbs.twimg.com/media/HajDLoNXEAIS9yC.png | 230,640 bytes | 1600×2000 PNG | `e33c19a864ff0d0378c04d1a8448f51235d9e904ad77d1205255bbe62a9dfb40` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | — | capture JSON | 3,082 bytes | — | `6eb46467db3c5cab205b89313fa8e61e27c4762ca45e413124bdfb2e63382393` |
| [`raw/image-analysis.md`](raw/image-analysis.md) | — | submitted analysis | 21,506 bytes | — | `55c2ebb9d32d0622772ee8a67eb07e4522ca861491fb87e456910bfb58c55a14` |

All eight images are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These are still images, not video frames. Notes below were written by the ingesting agent after viewing each archived page. Shared chrome: cream paper background, black serif titles, running header on pages 02–08 `HOW ALGORITHMS DECIDE WHAT GOES VIRAL` and `PAGE NN / 08`, footer `FIELD MONOGRAPH · ATTENTION & RECOMMENDATION SYSTEMS` and `NN / 08`.*

### Page 01 / 08 (`01-HajDLkeXEAAeiyj.jpg`)

Header: `MONOGRAPH NO. 01 · DISTRIBUTION PHYSICS` and `8-PAGE FIELD GUIDE`. Title: **How Algorithms Decide *What Goes Viral***. Subtitle names ten structural mechanics. Left column is the introduction with a drop-cap M and a CORE PRINCIPLE box. Right column is section 01, THE FIRST-HOUR GATE. Fig. 01 is a line chart of impressions per hour from 0h to 24h+, with a shaded SEED GATE from 0h to 1–2h, a solid breakout curve labeled "Clears threshold → out-of-network", and a dashed typical-post curve that stalls in-network.

### Page 02 / 08 (`02-HajDLkfWIAAEf3V.jpg`)

Left: section 02, THE SIGNAL HIERARCHY. Fig. 02 is a horizontal bar chart: Reply + author thread VERY HIGH, Bookmark / Save HIGH, DM / Off-platform share HIGH, Repost / Quote MED-HIGH, Dwell + media swipe MEDIUM, Passive Like BASELINE, Mute / Report / Hide SEVERE NEGATIVE PENALTY in red. Right: section 03, ASYMMETRIC DOWNRANKING, with a Signal Type / Model Read / Impact table (BOOST, DECAY, THROTTLE), a DESIGN RULE box, and a diagnostic check.

### Page 03 / 08 (`03-HajDLmkXEAAto1c.jpg`)

Top: Fig. 03, a four-stage pipeline from ~1,500 candidates through Heavy Ranker, heuristics and filters, and cluster expansion, with a dashed real-time re-score loop. Left: section 04 cluster clarity and CLUSTER LAW. Right: section 05 bridge mechanism, topic-framing table, and BRIDGE RULE.

### Page 04 / 08 (`04-HajDLoFXkAA-sLB.jpg`)

Left: section 06 dwell-time physics, a black formula box `Score = w₁·P(dwell) + w₂·P(save) + w₃·P(reply) + w₄·P(share) − w₅·P(mute/hide)`, and ATTENTION RULE. Right: section 07 bookmark-to-like ratio. Fig. 04 is a 2×2 of QUIET ARCHIVE, OUTLIER ZONE, FEED NOISE, and FAST BURN.

### Page 05 / 08 (`05-HajDLkiW0AAifsW.jpg`)

Black banner quote labeled SECTION 08–09 · SOCIAL PHYSICS. Left: section 08 debate loops, debate-type table, DEBATE LAW. Right: section 09 dark-social multiplier. Fig. 05 ranks private-share motives UTILITY, IDENTITY, ALPHA, and a tiny self-promotion bar. Closes with the group-chat test.

### Page 06 / 08 (`06-HajDLkfWIAE-aUh.jpg`)

Left: section 10 format fatigue. Fig. 06 is a 4-stage lifecycle (Origin, Breakout / BEST WINDOW, Saturation, Fatigue). Right: section 11 small-account advantage, account-state table (4K / 40K / 400K), and OUTLIER LAW.

### Page 07 / 08 (`07-HajDLoJXkAADHyt.jpg`)

Section 12 three archetypes: A Reference Monograph, B Live Debate Stance, C Insider Receipt, each with metric bars. PORTFOLIO PRINCIPLE box. Bottom: WEEKLY MIX THAT COMPOUNDS and WHAT TO CUT IMMEDIATELY.

### Page 08 / 08 (`08-HajDLoNXEAIS9yC.png`)

Section 13 complete field reference table for mechanics 01–10. Three law cards. Black 60-SECOND PRE-PUBLISH CHECK bar with BOOKMARK FOR LATER.

The ingesting agent's reading of the pages matches the submitted transcription on titles, section numbers, table cells, figure captions, and the three laws. No page is missing from the eight-image set.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/how-algorithms-decide-what-goes-viral.md`, [PR #9](https://github.com/rmesa19/articles/pull/9), merged commit [`ac17b22a09f40b37870256b1623aad097b268ee9`](https://github.com/rmesa19/articles/commit/ac17b22a09f40b37870256b1623aad097b268ee9).
- `rmesa19/skills-registry`: `master-ai-skills-registry.md` section 19 (`19.1`–`19.7`) plus fortified `7.1`, `7.5`, `13.1`, `13.2`, `13.3`, `13.7`, [PR #9](https://github.com/rmesa19/skills-registry/pull/9), merged commit [`fb197fb5ccdecc9908ebf0ff65d9d03d4d037fb4`](https://github.com/rmesa19/skills-registry/commit/fb197fb5ccdecc9908ebf0ff65d9d03d4d037fb4).

## Open questions

- The monograph presents ranking stages, signal weights, time windows, and numeric thresholds as current platform mechanics. The archived files do not include X, TikTok, LinkedIn, or YouTube source code or a 2026 weight dump. Treat those numbers as the author's editorial model.
- Fig. 02 shows relative bars, not numeric weights. The caption attributes the hierarchy to "open-sourced feed rankers (X Heavy Ranker and short-form video systems)."
- The follow-up prompt says "8 mechanics"; the monograph lists 10 numbered mechanics plus sections 11–13.
- Public metrics are a snapshot at capture time and will change on X.
- The `t.co` short link in the post text is the media attachment shortener. The archived JSON does not include a separate expanded landing page beyond the eight image URLs.
- `@TheJeff_Funk`'s parent post, which Vlad replied to, was not included in the capture. Only Vlad's reply text is archived.
