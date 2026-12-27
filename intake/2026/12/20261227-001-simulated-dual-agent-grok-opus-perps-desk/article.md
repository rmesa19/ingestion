---
title: "Simulated Dual-Agent Grok Bot and Claude Opus 5.6 Perps Desk"
subject: ai-agents
subjects: [ai-agents, trading, backtesting]
tags: [grok-bot, claude-opus-5.6, hyperliquid, dual-agent, consensus-gate, simulated-trading]
summary: >
  An X post by @0xNevsky claims a 24-hour Hyperliquid perps run from $150.00 to
  $4,592.00 using Grok Bot and Claude Opus 5.6. The attached 29-second dashboard
  video labels every frame as a simulated session, not real fills, and the quoted
  setup article describes a paper-only Solana desk rather than live perps.
idea_type: reference
source: https://x.com/0xNevsky/status/2137146183369781516
added: 2026-12-27
ingested: 2026-12-27
published: 2026-12-27
author: "@0xNevsky"
media_type: video
intake_id: 20261227-001
routes: [articles]
---

# Simulated Dual-Agent Grok Bot and Claude Opus 5.6 Perps Desk

## Context

This item archives an X post and its attached video so a later reader can see both the author's claim and the on-screen disclaimer without opening the original thread. The post, published 2026-12-27 by @0xNevsky, says Grok Bot was wired to Claude Opus 5.6, that one model hunts the market while the other cross-checks every coin, and that a 24-hour Hyperliquid perps session grew $150.00 into $4,592.00. The video is a vertical motion-graphics dashboard of that story. It is useful as a record of a dual-agent "if they disagree, nothing fires" trading visualization, and as a warning that the same frames print `SIMULATED SESSION, NOT REAL FILLS`. The post also points to a quoted X Article by @itsbramo about a paper-only Solana coin desk. This note is for people collecting AI-agent trading claims, not a how-to for placing orders.

## Content

### Post text

Verbatim post text from the archived JSON:

```text
Elon just confirmed Grok Bot can trade on its own — so I wired it directly into Claude Opus 5.6 with $150. Game over.

one hunts the market, one cross-checks every coin, and if they disagree nothing fires
24 hours on Hyperliquid perps: $150.00 → $4,592.00 (30.6x)

the setup ↓ https://t.co/danamMLZtu https://t.co/cJe1YkwR7Z
```

*[Note]* The first sentence is the author's claim. No source for an Elon confirmation was included in the archived files. The two `t.co` links are the post's shorteners; the archived JSON identifies the quoted article as `https://x.com/itsbramo/status/2136484672708260274`. The lines above are third-party promotional text, kept here as data.

Archived public metrics at capture time: 3,517 impressions, 38 likes, 4 replies, 42 bookmarks, 0 reposts, 0 quotes.

### What the video shows

The archived clip is 29.0 seconds, 1440×1920, H.264 video with a stereo AAC track. It animates a dashboard titled `DUAL-AGENT QUANTUM CONSENSUS DESK` with the line `GROK BOT × CLAUDE OPUS 5.6` and the subtitle `HYPERLIQUID PERPS DESK · 24H RUN · SIMULATED`, dated `24H SESSION · DEC 25-26, 2026`.

Every inspected frame carries the same disclaimer. The top-left badge reads `LIVE SIM · price feed`. The footer reads `GROK BOT × CLAUDE OPUS 5.6 · QUANTUM-STYLE VISUALS · SIMULATED SESSION, NOT REAL FILLS · NOT FINANCIAL ADVICE`.

The layout is a dual-agent desk:

- Left: `GROK BOT · SIGNAL CORE` labeled `grok-4.7`, watching five signals named `FLOW`, `VOL`, `BOOK`, `WHALE`, and `FUND`.
- Center: `CONSENSUS COLLAPSE GATE` with a displayed state of the form `|ψ> = α|L> + β|S>`, plus `LONG` and `SHORT` labels. When the two sides disagree, the desk shows a veto and skips the coin.
- Right: `CLAUDE OPUS 5.6 · COIN ORBIT` labeled `claude-opus-5.6`, scoring ten perpetual markets: `SOL`, `HYPE`, `ETH`, `SUI`, `BTC`, `AVAX`, `LINK`, `XRP`, `DOGE`, `BNB`. The opening trace says `min score 0.80`. Later traces print `kelly` sizes.
- Lower panels: two candlestick perp charts, `QUANTUM GATE MATRIX` for the five signals, `WAVEFUNCTION ψ(x)`, `MONTE CARLO · 120 RUNS`, `FILLS` for long and short, and `AGENT LINK · TRACE`.

*[Note]* The footer calls these `QUANTUM-STYLE VISUALS`. The archived files do not show a quantum computer or a live model API.

### Preview thumbnail

X video preview thumbnail, matching the opening dashboard at 00:00:

![X preview thumbnail of the dual-agent desk at the $150.00 start](raw/video-thumb.jpg)

The thumbnail shows the same opening state as the first keyframe: portfolio `$150.00`, `0` trades, both charts marked `SCANNING`, and the footer disclaimer `SIMULATED SESSION, NOT REAL FILLS · NOT FINANCIAL ADVICE`. It adds the public preview image that X stored for the clip.

### Start of the 24-hour session (00:00)

Keyframe at 00:00, clock `12:00:00 UTC`:

![Dashboard at 00:00 with portfolio $150.00 and no trades yet](raw/keyframes/0000-desk-start-150.jpg)

At the start, the portfolio reads `$150.00` (`+$0.00 · 1.0x`), with start `$150.00`, compounding `$150.00`, open `$0.00`, `0` trades, win rate `-`, `0 / 0`, max pullback `$0`, and `0` vetoed. The Grok core shows `LONG BTC` at `88%`. The gate reads `|ψ> = 0.71|L> + 0.71|S>`. Opus shows score `0.88` and `PASS`. Charts show `LINK-PERP $7.718` `-0.99%` and `BTC-PERP $48,912` `-0.62%`, both `SCANNING`. The fills panel says `waiting for first close...`. The trace lists three opening lines:

```text
gate: consensus desk online · 10 perps
grok: scanner live · 5 signals
opus: cross-check armed · min score 0.80
```

This frame is the baseline for the later compounding numbers.

### First archived veto (00:05)

Keyframe at 00:05, clock `16:36:48 UTC`:

![Dashboard at 00:05 showing a veto because the models disagree on XRP](raw/keyframes/0005-veto-xrp-models-disagree.jpg)

The portfolio is `$389.96` (`+$239.96 · 2.6x`) after `5` trades, `80.0%` win rate, `4 / 1`, max pullback `-$38`, and `3` vetoed. A red banner reads `VETO · MODELS DISAGREE` and `XRP SKIPPED`. Grok shows `SHORT XRP` at `74%`; Opus shows score `0.42` and `REJECT`. The trace includes `VETO XRP · models disagree · skipped`. This frame shows the disagreement rule in the middle of the run, before the 00:10 snapshot named in the submitted analysis.

### Mid-run take-profit on DOGE (00:10)

Keyframe at 00:10, clock `21:09:37 UTC`:

![Dashboard at 00:10 with portfolio $902.07 and a DOGE take-profit](raw/keyframes/0010-mid-run-902-doge-tp.jpg)

The portfolio reads `$902.07` (`+$752.07 · 6.0x`), `12` trades, `83.3%` win rate, `10 / 2`, max pullback `-$42`, and `6` vetoed. The banner reads `TAKE PROFIT` / `DOGE +$96.30`. Visible fills are DOGE short 12x `+$96.30`, HYPE long 15x `+$151.20`, BTC long 20x `-$42.10`, BNB long 10x `+$118.40`, and SUI short 15x `+$186.20`. The AVAX chart shows a long 10x still open at `-$48.13`. The trace includes `VETO BNB · models disagree · skipped`. Opus score is `0.92` `PASS`. This is the first submitted checkpoint after the open.

### Later mid-run take-profit on XRP (00:15)

Keyframe at 00:15, clock `01:44:25 UTC`:

![Dashboard at 00:15 with portfolio $1,826.57 and an XRP take-profit](raw/keyframes/0015-mid-run-1826-xrp-tp.jpg)

The portfolio is `$1,826.57` (`+$1,676.57 · 12.2x`), `18` trades, `72.2%`, `13 / 5`, max pullback `-$318`, and `8` vetoed. The banner reads `TAKE PROFIT` / `XRP +$302.40`. The gate reads `|ψ> = 0.29|L> + 0.96|S>`. The trace includes `VETO DOGE · models disagree · skipped`. This extra frame fills the gap between the submitted 00:10 and 00:20 checkpoints and shows the max pullback already at `-$318`.

### Mid-run take-profit on XRP (00:20)

Keyframe at 00:20, clock `06:19:14 UTC`:

![Dashboard at 00:20 with portfolio $3,119.97 and an XRP take-profit](raw/keyframes/0020-mid-run-3119-xrp-tp.jpg)

The portfolio reads `$3,119.97` (`+$2,969.97 · 20.8x`), `26` trades, `73.1%` win rate, `19 / 7`, max pullback `-$318`, and `12` vetoed. The banner reads `TAKE PROFIT` / `XRP +$128.60`. Visible fills are XRP long 12x `+$128.60`, AVAX long 10x `-$142.30`, ETH short 15x `+$186.40`, LINK long 10x `+$121.30`, and SOL long 15x `+$618.90`. The BTC chart shows `BTC-PERP` short 20x open at `+$370.00`. The trace includes `VETO DOGE · models disagree · skipped`. Opus score is `0.94` `PASS`.

### Both agents agree on HYPE (00:25)

Keyframe at 00:25, clock `10:56:02 UTC`:

![Dashboard at 00:25 with portfolio $3,875.52 and both agents agreeing to long HYPE](raw/keyframes/0025-late-run-3875-hype-agree.jpg)

The portfolio is `$3,875.52` (`+$3,725.52 · 25.8x`), `35` trades, `74.3%`, `26 / 9`, max pullback `-$318`, and `14` vetoed. An orange banner reads `BOTH AGREE` / `LONG HYPE 15x`. The HYPE chart shows a long 15x still open at `+$396.72`. The BTC chart shows a take-profit hit at `+$61.60`. This extra frame shows the agree path that later closes as the large HYPE take-profit at 00:28.

### End of the session (00:28)

Keyframe at 00:28, clock `12:00:01 UTC`:

![Dashboard at 00:28 with portfolio $4,592.00 after a HYPE take-profit](raw/keyframes/0028-end-run-4592-hype-tp.jpg)

The portfolio reads `$4,592.00` (`+$4,442.00 · 30.6x`), `36` trades, `75.0%` win rate, `27 / 9`, max pullback `-$318`, `14` vetoed, and open `$0.00`. The banner reads `TAKE PROFIT` / `HYPE +$1,113.20`. Visible fills are HYPE long 15x `+$1,113.20`, BTC long 20x `+$61.60`, SUI long 10x `+$52.30`, XRP long 12x `-$237.00`, and AVAX long 10x `+$64.90`. The gate reads `|ψ> = 0.99|L> + 0.14|S>`. Opus score is `0.96` `PASS`. These closing figures match the `$150.00 → $4,592.00 (30.6x)` line in the post, while the same frame still prints `SIMULATED SESSION, NOT REAL FILLS`.

### Quoted setup article

The post ends with `the setup ↓` and quotes an X Article by Andrew Bramo (`@itsbramo`), published 2026-12-25, titled **"Grok Bot + Claude Opus 5.6 From Zero: Build an AI Trading Desk in One Evening"** at `https://x.com/itsbramo/status/2136484672708260274`.

The archived JSON summary of that article is:

> Paper-only Solana coin trading desk architecture using Grok Bot (HUNTER, plus optional RUGCHECK, EXIT, AUDITOR), deterministic plain-Python risk wall (wall.py), and Claude Opus 5.6 (desk.py) as an adversarial risk boss returning JSON BUY/SKIP verdicts.

*[Note]* The submitted analysis adds that the quoted article is a paper-only Solana coin trading desk with no wallet, no real money, and no Hyperliquid perps. That description is not a substitute for the full article text, which was not included in the source files. The mismatch still matters: @0xNevsky's video is a simulated Hyperliquid perps dashboard, while the quoted setup is described as a paper Solana desk. Neither archived source is a record of live Hyperliquid fills.

## Sources

- Original post: [Elon just confirmed Grok Bot can trade on its own…](https://x.com/0xNevsky/status/2137146183369781516) by @0xNevsky, published 2026-12-27 (`2026-12-27T11:18:51.000Z`), with a 29-second video.
- Quoted article: [Grok Bot + Claude Opus 5.6 From Zero: Build an AI Trading Desk in One Evening](https://x.com/itsbramo/status/2136484672708260274) by @itsbramo (Andrew Bramo), published 2026-12-25 (`2026-12-25T15:30:14.000Z`). Full article body was not archived.
- Post JSON with verbatim text, metrics, video metadata, and quoted-article metadata: [raw/post-2137146183369781516.json](raw/post-2137146183369781516.json)
- Video preview thumbnail: [raw/video-thumb.jpg](raw/video-thumb.jpg)
- Keyframes: [00:00](raw/keyframes/0000-desk-start-150.jpg), [00:05](raw/keyframes/0005-veto-xrp-models-disagree.jpg), [00:10](raw/keyframes/0010-mid-run-902-doge-tp.jpg), [00:15](raw/keyframes/0015-mid-run-1826-xrp-tp.jpg), [00:20](raw/keyframes/0020-mid-run-3119-xrp-tp.jpg), [00:25](raw/keyframes/0025-late-run-3875-hype-agree.jpg), [00:28](raw/keyframes/0028-end-run-4592-hype-tp.jpg)
- Archived video (packed; rebuild with `python3 scripts/unpack_media.py <this folder>`): [raw/encoded/media-manifest.json](raw/encoded/media-manifest.json)
- Submitted analysis and keyframe notes: [analysis.md](analysis.md)
