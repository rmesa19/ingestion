# Analysis: How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7

## Submitted analysis

*Written by another model when the material was sent in, then saved unchanged as [`raw/paper-analysis.md`](raw/paper-analysis.md). The ingesting agent re-checked the archived PDF pages, the post image, and `raw/post-metadata.json` against that transcription.*

### Post metadata

- URL: `https://x.com/RohOnChain/status/2137220992040829414`
- Author: Roan (`@RohOnChain`, user ID `1970191005510180866`). Profile text in the capture: "building my life around AI agents, LLMs & quant systems for prediction markets + crypto". Followers at capture: 103,062.
- Published: `2026-12-27` (`2026-12-27T16:16:06.000Z`)
- Platform: `X`
- Media type: `mixed` (post text, one attached page image, and a 6-page PDF)
- Intake: `20261228-005`, `pass_through: false` (raw post and PDF synthesized into an article)
- Companion: quoted X article archived as pass-through intake `20261228-006`
- Intended articles path: `subjects/trading/one-person-hedge-fund-opus-56-paper.md`

Verbatim post text from the archived JSON:

> AI trading is probably the fastest way to make MILLIONS in 2027
>
> i wrote a 6-page research paper on exactly how to turn Opus 5.6 into a TRADING BOT that finds profitable strategies 24/7
>
> i am begging you to send this to Claude & it instantly builds AI trading team:

Archived public metrics at capture time: 41,438 impressions, 482 bookmarks, 251 likes, 31 replies, 40 reposts, 1 quote.

*[Note]* The last line of the post is a call to action from the author. It is archived as quoted text and was not acted on. The post's "MILLIONS in 2027" claim is not a figure printed in the paper.

*[Note]* 482 / 41,438 is about 1.16% bookmarks per impression, and 482 / 251 is about 1.92 bookmarks per like. Those ratios are derived here. They are not printed in the paper.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | `raw/post-metadata.json` `primary_post.text` |
| Capture JSON | `[post text]` | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Attached post image | `[image attached to post]` | [`raw/01-post-HaiqgBdbEAABPYs.jpg`](raw/01-post-HaiqgBdbEAABPYs.jpg) |
| Author self-reply with the PDF | `[link in author self-reply]` | https://x.com/RohOnChain/status/2137221303543476455 |
| Short URL in that reply | `[link in author self-reply]` | https://t.co/IPuiXFPTyJ |
| Resolved Drive PDF | `[link in author self-reply]` | https://drive.google.com/file/d/1ajpG66-9BrYvTEqATvNW6B1bqFdjnwxM/view?usp=sharing |
| Archived PDF | `[link in author self-reply]` | [`raw/rohonchain-6page-paper.pdf`](raw/rohonchain-6page-paper.pdf) |
| Rendered PDF pages | `[image of linked PDF]` | [`raw/paper-pages/page-1.png`](raw/paper-pages/page-1.png) through [`page-6.png`](raw/paper-pages/page-6.png) |
| Page-by-page transcription | `[analysis of linked PDF]` | [`raw/paper-analysis.md`](raw/paper-analysis.md) |
| Quoted companion article | `[article quoted in post]` | intake `20261228-006`, https://x.com/RohOnChain/status/2135396213910581658 |

The self-reply's own body text is not in the capture. The JSON records the reply id, the short URL, and the resolved Drive URL. The PDF file itself is archived.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The post attaches one JPEG, 1252×1820, which is a crop of the paper's first page. The PDF is 6 pages, 1,517,791 bytes, SHA-256 `9e07654128182234e126f376fd9e5a909598b568bbba7b40a20e247c59f0a683`. All files are under 25 MB, so they stay unpacked in `raw/`.
- The six rendered pages are PNG, each 1488×2105. They are readable stills of the PDF, not a substitute for it. The PDF remains the original.
- Page 1 of the PDF titles the paper **How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7**. The post image crop and the submitted transcription title omit the word **Claude** ("on Opus 5.6"). The rest of the submitted transcription matches the pages on abstract, index terms, section text, tables, listings, equations, and references.
- Listings 1 and 4 are marked abridged on the pages. Listings 3, 6, 7 and 8 are marked tested. The paper reports simulation, synthetic-market, and latency numbers as its own measurements. Those figures were not re-run here.
- The quoted companion article is a finished X Article. It is archived separately as pass-through intake `20261228-006`. This intake keeps the paper.

### Where the submitted transcription and the pages differ

The full submitted transcription is archived unchanged at [`raw/paper-analysis.md`](raw/paper-analysis.md). Differences found:

- Title: submitted file and post image say "on Opus 5.6". PDF page 1 says "on Claude Opus 5.6".
- The submitted file uses Markdown headings and LaTeX. The pages use IEEE-style two-column layout, a running header `ONE-PERSON HEDGE FUND ON CLAUDE OPUS 5.6` from page 2, and a page number.
- Listing line wrapping on the pages is typographic. The submitted listings keep the same statements.

### Page-by-page coverage (submitted)

1. Title, subtitle, abstract, index terms, Section I, the luck-problem equations, the desk diagram, Table I, and the outline of Sections II–VI.
2. Section II: five members, Table II, the seven-station loop, Listing 1 (`CLAUDE.md`), Listing 2 (deny rules), memorization-safe data, equations (2) and (3), and effort as a budget.
3. Section III: trend and snap-back, equation (4), the Scout, Listing 3, the luck bar, equation (5), Table III, trial accounting, and Listing 4 (Skeptic).
4. Section IV: trade autopsy, Listing 5, promotion gate equation (6), the synthetic-market test, Thompson sampling equation (7), Listing 6, Table IV, skills, and the weekly review.
5. Section V: Table V, hot path equation (8), microprice equation (9), token bucket equation (10), Listing 7, measured latency, grinding, and distance.
6. Section VI: sizing equation (11), brake equation (12), Listing 8, Table VI, the promotion ladder, Section VII, and references [1]–[9].

## Transcript or text

Full post JSON, including author metadata, public metrics, the attached image, the self-reply PDF link, and the quoted article identity: [`raw/post-metadata.json`](raw/post-metadata.json).

Verbatim `text` field from the post JSON:

```text
AI trading is probably the fastest way to make MILLIONS in 2027

i wrote a 6-page research paper on exactly how to turn Opus 5.6 into a TRADING BOT that finds profitable strategies 24/7

i am begging you to send this to Claude & it instantly builds AI trading team:
```

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/01-post-HaiqgBdbEAABPYs.jpg`](raw/01-post-HaiqgBdbEAABPYs.jpg) | Post image, crop of PDF page 1, media_key `3_2137145490311680000` | 471,050 bytes | 1252×1820 JPEG | `6622c102dd9dfe14c45b7cf6425c605d0399d3abefd8d4596ce3eb5a5e1a515e` |
| [`raw/rohonchain-6page-paper.pdf`](raw/rohonchain-6page-paper.pdf) | Original 6-page PDF from the Drive link | 1,517,791 bytes | 6 pages | `9e07654128182234e126f376fd9e5a909598b568bbba7b40a20e247c59f0a683` |
| [`raw/paper-pages/page-1.png`](raw/paper-pages/page-1.png) | Rendered PDF page 1 | 2,141,874 bytes | 1488×2105 PNG | `99122877764796c753a999300878495b7dee72d8279691a012865c63972c3321` |
| [`raw/paper-pages/page-2.png`](raw/paper-pages/page-2.png) | Rendered PDF page 2 | 1,776,396 bytes | 1488×2105 PNG | `d1c1e4f7aab110af739cf2600c87ef3658134664893fe55323ae70919edd9725` |
| [`raw/paper-pages/page-3.png`](raw/paper-pages/page-3.png) | Rendered PDF page 3 | 1,863,910 bytes | 1488×2105 PNG | `c3f29e579f2abd87c1013b01a8c3338f31a4ecf71b21cd8813a7ff3ce0008775` |
| [`raw/paper-pages/page-4.png`](raw/paper-pages/page-4.png) | Rendered PDF page 4 | 1,983,670 bytes | 1488×2105 PNG | `fd9324ce120550d4d2902a3047e9d7977861e0802204bd81e1283751078bee76` |
| [`raw/paper-pages/page-5.png`](raw/paper-pages/page-5.png) | Rendered PDF page 5 | 1,837,288 bytes | 1488×2105 PNG | `73603f202530bb4d069ec4b215c91ab41468e008bfeb428e6dbedb6eb41d9140` |
| [`raw/paper-pages/page-6.png`](raw/paper-pages/page-6.png) | Rendered PDF page 6 | 1,959,874 bytes | 1488×2105 PNG | `aa4ce77739804b649c4bfe4e0778a23e2f5a66b69c7d442b91370cf9d2e65e1f` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture JSON | 2,209 bytes | — | `ce6fcc931b248e3528564a54d5a00655176badbfb80e0fc4269f8e4db2d7814e` |
| [`raw/paper-analysis.md`](raw/paper-analysis.md) | Submitted transcription | 30,210 bytes | — | `070781cf6516f1392590185122e483ae42ba60b5a1ad3ce15596eae69fd9b832` |

All files are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These are still page images, not video frames. Notes below were written by the ingesting agent after viewing each archived image.*

### Post image (`01-post-HaiqgBdbEAABPYs.jpg`)

Tall crop of the paper's first page. Title on this crop: **How to Build a One-Person Hedge Fund on Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7**. Italic subtitle. Left column: Abstract, Index Terms, Section I, and the luck-problem equations. Right column: I-A, the desk diagram (ONE OPERATOR → SCOUT → QUANT → SKEPTIC → RISK GATE → PAPER, with COACH looping "one change per week"), Table I, and I-D. The crop matches page 1 of the PDF except that the PDF title includes **Claude**.

### Page 1 (`paper-pages/page-1.png`)

IEEE-style first page. Title includes **Claude Opus 5.6**. Abstract and index terms. Two columns: Section I and I-A on the left; I-B diagram, Table I, and I-D on the right. No running header yet.

### Page 2 (`paper-pages/page-2.png`)

Running header `ONE-PERSON HEDGE FUND ON CLAUDE OPUS 5.6` and page number `2`. Left: Section II-A through II-C, Table II, equation (1), Listing 1. Right: II-D Listing 2, II-E equations (2) and (3), II-F effort budget.

### Page 3 (`paper-pages/page-3.png`)

Header and page `3`. Left: Section III-A through III-C, equation (4), Listing 3. Right: III-D equation (5) and Table III, III-E trial accounting, III-F Listing 4.

### Page 4 (`paper-pages/page-4.png`)

Header and page `4`. Left: Section IV-A through IV-D, Listing 5, equations (6) and (7). Right: Listing 6, Table IV, IV-E skills, IV-F weekly review.

### Page 5 (`paper-pages/page-5.png`)

Header and page `5`. Left: Section V-A through V-C, Table V, equations (8)–(10). Right: Listing 7, V-D measured latency, V-E grinding, V-F distance.

### Page 6 (`paper-pages/page-6.png`)

Header and page `6`. Left: Section VI-A through VI-C, equations (11) and (12), Listing 8. Right: Table VI, promotion ladder, Section VII, references [1]–[9].

The ingesting agent's reading of the pages matches the submitted transcription on section numbers, table cells, listing statements, equation structure, and references, with the title-word difference noted above. No page is missing from the six-page set.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/trading/one-person-hedge-fund-opus-56-paper.md`, [PR #12](https://github.com/rmesa19/articles/pull/12), merged commit [`bddeaee3c8c3295f4a0e7700f687b1c1ed6a76ad`](https://github.com/rmesa19/articles/commit/bddeaee3c8c3295f4a0e7700f687b1c1ed6a76ad). Commit message: "Add Roan Opus 5.6 hedge-fund paper and autonomous-trader guide (trading) (#12)".
- `rmesa19/skills-registry`: `master-ai-skills-registry.md` section 22 (`22.1` memorization-safe-exam-split, `22.2` luck-bar-trial-accounting, `22.3` thompson-bandit-champion-challenger, `22.4` rust-execution-and-risk-gate, `22.5` scout-reasoned-rule-proposals, `22.6` nightly-trade-autopsy) plus fortified `10.1`, `10.2`, `11.2`, `11.3`, `11.8`, `11.9`, `11.10`, `15.3`, `15.4`, `15.11`, `20.2`, `20.4`, [PR #12](https://github.com/rmesa19/skills-registry/pull/12), merged commit [`d64cca95855b05ec257864e99b1c1bba2bc8b833`](https://github.com/rmesa19/skills-registry/commit/d64cca95855b05ec257864e99b1c1bba2bc8b833). Commit message: "Add one-person quant desk skills from Roan paper and article (section 22) (#12)".

## Open questions

- The self-reply post body at `https://x.com/RohOnChain/status/2137221303543476455` is not in the capture. Only the reply id, short URL, resolved Drive URL, and the downloaded PDF are archived.
- Author-stated figures (CSI 300 / R&D-Agent-Quant 14.2% vs 5.7%, leaked-answer rates 3.3% vs 17.3%, Artificial Analysis scores, October 2026 cutoff, latency under 5 ns, bandit promotions 10.6 vs 7.1) are the paper's claims. They were not independently re-tested here.
- References [1]–[9] are cited on page 6. Their full texts are not in this capture, except for the first-page screenshots of [1], [3] and [9] that appear in the companion article archived as intake `20261228-006`.
- Public metrics on the post are a snapshot at capture time and will change on X.
- The paper says the desk is a process, not a live performance record. No trade log, exam dataset, or compiled binary was attached.
