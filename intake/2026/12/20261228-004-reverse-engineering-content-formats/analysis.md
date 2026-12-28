# Analysis: Reverse Engineering Content Formats from Public Evidence

## Submitted analysis

*Written by another model when the material was sent in, then saved unchanged as [`raw/image-analysis.md`](raw/image-analysis.md). The ingesting agent re-checked every archived page image and `raw/post-metadata.json` against that transcription.*

### Post metadata

- URL: `https://x.com/Tristanrhee3/status/2137393234909233548`
- Author: Tristan Rhee (`@Tristanrhee3`, user ID `1791507963456221184`), CEO `@launchpoint`. Profile text in the capture: "I just want to be great." Affiliation: Launchpoint. Followers at capture: 7,473.
- Published: `2026-12-28` (`2026-12-28T03:40:32.000Z`)
- Platform: `X`
- Media type: `mixed` (post text plus four working-paper page images)
- Intake: `20261228-004`, `pass_through: false` (raw page images synthesized into an article)
- Paper attribution on the pages: Launchpoint, New York, NY (`hello@launchpointhq.com`). Working paper, December 2026. Not peer reviewed.
- Intended articles path: `subjects/marketing/reverse-engineering-content-formats.md`

Verbatim post text from the archived JSON:

> how to reverse engineer any content format:
>
> every format that CAN be reverse engineered WILL be reverse engineered.
>
> break each post into hook, promise, sequence, proof, turn, and response.
>
> compare 10 high performers with 10 average posts from the same accounts to find real differences (only about one in 1,200 posts reaches 1M views).
>
> rebuild promising patterns with original content and test one variable at a time across creators before scaling.

Archived public metrics at capture time: 18,256 impressions, 403 bookmarks, 193 likes, 25 replies, 17 reposts, 7 quotes.

*[Note]* The submitted analysis does not print a bookmark rate. From the archived counts, 403 / 18,256 is about 2.21%, and 403 / 193 is about 2.09 bookmarks per like. Those ratios are derived here. They are not printed on the working-paper pages. The post's "about one in 1,200" is a rounded restatement of Figure 1's approximate ratio, 1 in 1,170.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | `raw/post-metadata.json` `text` |
| Four working-paper pages | `[image attached to post]` | `raw/01-HamIX9iWYAEdn5v.png` through `raw/04-HamIY9AXsAACLpL.jpg` |
| Page-by-page transcription | `[analysis of attached image]` | `raw/image-analysis.md` |
| Isenberg post cited as [2] | `[link within paper]` | https://x.com/gregisenberg/status/2136204093592920465 |
| Geddes 1990 cited as [1] | `[link within paper]` | https://doi.org/10.1093/pan/2.1.131 |
| REA repository cited as [4] | `[link within paper]` | https://github.com/morluto/rea |

The Isenberg post, the Geddes paper, and the REA repository are cited on the pages. Their full texts are not in this capture. *[Note]* Do not treat those citations as archived sources beyond the sentences the working paper prints.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived pages.*

- The post text is a five-paragraph method summary. The working paper is four attached page images. Pages 01–03 are PNG. Page 04 is JPEG. All four files are under 25 MB, so they stay unpacked in `raw/`.
- Pixel sizes differ slightly: page 01 is 1082×1408, page 02 is 1078×1404, page 03 is 1090×1394, and page 04 is 1082×1414. Shared chrome: running header `Reverse Engineering Content Formats` / `Launchpoint Working Paper`, and a centered footer page number.
- The paper says it contributes a six-layer model (Section 3), a comparison and testing procedure (Section 4), and a worked teardown of one public post (Section 5). It also says the case study has no comparison group and the 12-post test has not been run, so it makes no claim that the method improves performance.
- Figure 1 is company-reported, all-time as of November 18, 2026, across TikTok, Instagram and other platforms. The caption says each group includes those to its right and that the ratios are approximate.
- Table 2 is labeled a made-up comparison. Table 3 says both videos and both apps are made up. Equation (2) is the paper's own chance calculation for a weak test.
- Appendix A prompts and Appendix B's five-day plan are text inside the paper. They are archived as quoted material.

### Where the submitted transcription and the pages differ

The full submitted transcription is archived unchanged at [`raw/image-analysis.md`](raw/image-analysis.md). The ingesting agent's reading matches it on the abstract, keywords, section text, table cells, equations, limitations, references, and both appendices. Two caption placements differ:

- The submitted Figure 1 blurb includes "Mean: 5,916 views per post." On the page, that mean is the last sentence of section 2.3. The Figure 1 caption itself stops at "Ratios are approximate."
- The submitted Table 5 title adds "(47,415 views)." On the page, 47,415 views is in the paragraph above the table ("Counts were read about seven hours after publishing, at 47,415 views (Table 5)."). The table caption is "Public counts on the case-study post, about seven hours after publishing."

### Page-by-page coverage (submitted)

1. Title, byline, abstract, keywords, section 1, Figure 1, sections 2.1–2.3, and the start of section 3.
2. The rest of section 3, Table 1, SEEN / INFERRED labels, sections 4.1–4.5 through decision rule 2, Tables 2–4, and Equation (1).
3. Decision rule 3, Equation (2), section 5 with Tables 5–6, the resulting specification, section 6, section 7, the disclosure, and references [1]–[2].
4. References [3]–[4], Appendix A prompts A.1–A.4, and Appendix B's five-day plan.

## Transcript or text

Full post JSON, including author metadata, public metrics, and media URLs: [`raw/post-metadata.json`](raw/post-metadata.json).

Verbatim `text` field from the post JSON:

```text
how to reverse engineer any content format:

every format that CAN be reverse engineered WILL be reverse engineered.

break each post into hook, promise, sequence, proof, turn, and response.

compare 10 high performers with 10 average posts from the same accounts to find real differences (only about one in 1,200 posts reaches 1M views).

rebuild promising patterns with original content and test one variable at a time across creators before scaling.
```

Media inventory from the post JSON, with sizes and SHA-256 measured on the archived files:

| File | media_key | Original URL | Size | Dimensions | SHA-256 |
|---|---|---|---|---|---|
| [`raw/01-HamIX9iWYAEdn5v.png`](raw/01-HamIX9iWYAEdn5v.png) | `3_2137389443401015297` | https://pbs.twimg.com/media/HamIX9iWYAEdn5v.png | 124,994 bytes | 1082×1408 PNG | `4e5d93ea02117e1767b7386b53c54963d720d58846c8cd9473cc9f48e9f70b71` |
| [`raw/02-HamIYPKX0AAc45Q.png`](raw/02-HamIYPKX0AAc45Q.png) | `3_2137389448132284416` | https://pbs.twimg.com/media/HamIYPKX0AAc45Q.png | 141,448 bytes | 1078×1404 PNG | `cea2e279073e25503696ad177c7bb08d8137ca89d1f08a300d8456ed36c14174` |
| [`raw/03-HamIYlVXMAAHLO_.png`](raw/03-HamIYlVXMAAHLO_.png) | `3_2137389454083960832` | https://pbs.twimg.com/media/HamIYlVXMAAHLO_.png | 143,789 bytes | 1090×1394 PNG | `b29e5dfe3f3e6a320f3526cc609e3e4b68c0133de303821e6d9fa6a10d022351` |
| [`raw/04-HamIY9AXsAACLpL.jpg`](raw/04-HamIY9AXsAACLpL.jpg) | `3_2137389460438364160` | https://pbs.twimg.com/media/HamIY9AXsAACLpL.jpg | 139,947 bytes | 1082×1414 JPEG | `3dd130be37cafc652896b18e24faa0fa49fd7326019fc939bd0bbb8fed78ae6a` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | — | capture JSON | 1,979 bytes | — | `4ff7f7d44648e927720c2760a4701fb9a28cd4fdf2283b493c04d39196dfd92f` |
| [`raw/image-analysis.md`](raw/image-analysis.md) | — | submitted analysis | 14,197 bytes | — | `d6cbb813b8051c7f681400c6c38322020be8fa4790a4f3e7eef539bb4dc07bc6` |

All four images are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These are still page images, not video frames. Notes below were written by the ingesting agent after viewing each archived page.*

### Page 1 (`01-HamIX9iWYAEdn5v.png`)

Running header: `Reverse Engineering Content Formats` and `Launchpoint Working Paper`. Centered title: **Reverse Engineering Content Formats from Public Evidence**. Byline: Launchpoint, New York, NY, `hello@launchpointhq.com`. Status line: `Working paper, December 2026. Not peer reviewed.` Abstract and keywords sit under the byline. The left column is section 1 (Introduction) and section 2.1 (Reverse engineering with agents). The right column opens with Figure 1, a log-scale bar chart whose vertical axis is labeled `Posts (log scale)` with ticks at 10², 10⁴ and 10⁶. Four bars: All 851,000+; 10K+ 26,500+ (1 in 32); 100K+ 6,212 (1 in 137); 1M+ 726 (1 in 1,170). Below the figure are sections 2.2 and 2.3, then the start of section 3, which breaks mid-word at "record some-". Footer: `1`.

### Page 2 (`02-HamIYPKX0AAc45Q.png`)

Same header. The left column resumes section 3 at "thing observable in each (Table 1)." Table 1 lists Hook, Promise, Sequence, Proof, Turn, and Response. Under it, the SEEN / INFERRED definitions and the `"none found"` rule. Section 4 Method follows: 4.1 Sampling and 4.2 Comparison, including Table 2 (a made-up 10-versus-10 comparison with a two-sided Fisher exact `p` and no correction for multiple features). The right column is 4.3 Specification (FIXED, VARIABLE, UNKNOWN), 4.4 Reconstruction with Table 3 (budgeting app versus meal planning app, both made up), and 4.5 Testing with Table 4. Equation (1) defines `s_{c,h}`. Decision rules 1 and 2 are at the bottom; rule 2 breaks at the page edge. Footer: `2`.

### Page 3 (`03-HamIYlVXMAAHLO_.png`)

The left column opens with decision rule 3, then Equation (2) set equal to 1/3, and the line "Repeat before scaling." Section 5 Case study follows: 5.1 Material, Table 5 (Bookmarks 1,526 / 32.2 per 1,000 views; Likes 903 / 19.0; Replies 140 / 3.0; Reposts 98 / 2.1; Quotes 24 / 0.5), 5.2 Observations, Table 6, and the start of 5.3. The right column finishes the FIXED line and lists VARIABLE and UNKNOWN, then section 6 Limitations (five bold lead-ins), section 7 Conclusion, Disclosure, and references [1] and [2]. Footer: `3`.

### Page 4 (`04-HamIY9AXsAACLpL.jpg`)

The left column finishes references [3] and [4], then Appendix A, Prompts, with the instruction to paste transcripts, screenshots and notes and to check every quote against the original. Prompts A.1 Collect and label, A.2 Compare, A.3 Write the spec, and A.4 Attack our draft fill the rest of the column. The right column is Appendix B, A five-day plan, Day 1 through Day 5, ending with "Results come later, once each post has been live for seven days." The lower right of the page is blank. Footer: `4`.

The ingesting agent's reading of the pages matches the submitted transcription on titles, section numbers, table cells, equation structure, references, and both appendices, with the two caption-placement differences noted above. No page is missing from the four-image set.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/reverse-engineering-content-formats.md`, [PR #11](https://github.com/rmesa19/articles/pull/11), merged commit [`de1e413a89c41dd31cab3b243f6aa8ec2e8db583`](https://github.com/rmesa19/articles/commit/de1e413a89c41dd31cab3b243f6aa8ec2e8db583). Commit message: "Add Reverse Engineering Content Formats from Public Evidence (marketing) (#11)".
- `rmesa19/skills-registry`: `master-ai-skills-registry.md` section 21 (`21.1` six-layer-outlier-ordinary-teardown, `21.2` format-spec-clean-room-rebuild, `21.3` balanced-multicreator-layer-test, `21.4` format-draft-attack, `21.5` five-day-format-research-plan) plus fortified `5.1`, `7.1`, `7.5`, `13.1`, `13.2`, `13.6`, `19.2`, `19.4`, `19.6`, [PR #11](https://github.com/rmesa19/skills-registry/pull/11), merged commit [`7e4844f0fd1d5cbf17be204571f4a55bedf1b699`](https://github.com/rmesa19/skills-registry/commit/7e4844f0fd1d5cbf17be204571f4a55bedf1b699). Commit message: "Add content-format recovery skills from Launchpoint paper (section 21) (#11)".

## Open questions

- Figure 1 and the mean of 5,916 views per post are company-reported as of November 18, 2026. The archived files do not include the underlying post-level dataset. The caption says the ratios are approximate and that each group includes those to its right.
- Table 5's counts (47,415 views, read about seven hours after publishing) are the paper's reading of Greg Isenberg's 24 December 2026 post. That post's pages are not in this capture. Only the citation and the paper's teardown are archived.
- Table 2 and Table 3 are explicitly made-up examples. Equation (2) is a probability under the paper's stated assumption that three hooks are equally good. The paper says the 12-post test has not been run.
- The paper says the labels were not checked for agreement between two people, and that public evidence leaves out when viewers left, paid spend, purchases, failed earlier attempts, and how far the audience trusted the author.
- Public metrics on `@Tristanrhee3`'s post are a snapshot at capture time and will change on X.
- `[3]` is "Launchpoint. Platform snapshot, November 18, 2026. Company-reported data." The pages do not give a separate URL for that snapshot.
