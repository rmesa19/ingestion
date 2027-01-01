---
title: "Gull's Grok Bot Kalshi inverse: $100 to $12,334.34 in 24 hours"
subject: trading
subjects: [trading, finance, ai-agents, backtesting]
tags: [grok-bot, kalshi, prediction-markets, hyperliquid, leverage, inverse-hedge, compounding, 15-minute-markets, 0xgull, simulation]
summary: >
  Gull claims he gave Grok Bot $100 and Kalshi access and that the bot turned
  it into $12,334.34 in 24 hours by pairing 15-minute Up or Down bets with
  opposite leveraged crypto trades, then compounding. The post has no prompt.
  The attached 30-second video is labeled SIMULATION, starts at $60, ends at
  $4,004.27 on Hyperliquid prices, and says the strongest moves were known in
  advance. All profit figures are treated as simulated or unverified. The
  quoted X Article about connecting Grok Bot to trading platforms is archived
  separately as pass-through intake 20261231-004.
idea_type: technique
source: https://x.com/0xGull/status/2138717932788068424
added: 2027-01-01
ingested: 2027-01-01
published: 2026-12-31
author: "@0xGull"
media_type: mixed
intake_id: 20261231-003
routes: [articles]
---

# Gull's Grok Bot Kalshi inverse: $100 to $12,334.34 in 24 hours

## Context

This item archives Gull (`@0xGull`)'s X post of 2026-12-31 and the 30-second video attached to it. The post claims a Grok Bot turned $100 into $12,334.34 in 24 hours by pairing Kalshi 15-minute Up or Down bets with opposite leveraged crypto trades, then compounding. It is for readers who want the claimed method, the worked 40x example and the attached dashboard without treating the author's profit figures as live results. The quoted X Article by the same author is a different earlier piece about connecting Grok Bot to trading platforms, archived separately as pass-through intake `20261231-004`. A later reader can reuse the post text, the video labels and the caveats without opening X. Paste math, prompts and promotional lines are third-party text kept as data. All three videos are labeled SIMULATION or "numbers simulated". The post video runs $60 to $4,004.27, says "Strongest moves known in advance" and "Not a live account", while the text claims real profits, so all figures are simulated or unverified. Risk includes leverage, liquidation, Kalshi eligibility, and giving agents trading keys.

## Content

> **Source:** X post by Gull ([@0xGull](https://x.com/0xGull)), published 2026-12-31 at 2:24 PM ET (`2026-12-31T19:24:25.000Z`). [Original post](https://x.com/0xGull/status/2138717932788068424). The submitted post is not itself an X Article. It quotes the same author's earlier X Article [How to Connect Grok Bot to All Your Trading Platforms](https://x.com/0xGull/status/2119612227397272009) (`[article quoted in post]`, article https://x.com/i/article/2119600739861372928) and attaches one 30-second video. Editor's notes are marked *[Note]*.

*[Note: the source post has no title of its own. The heading above is taken from the author's claim in the caption.]*

*[Note: at capture the post showed 12,305 impressions, 89 bookmarks, 69 likes, 7 replies, 8 reposts and 1 quote. Those counts are a snapshot, not part of the post. X reports paid partnership: false. No affiliate or referral links were found.]*

*[Note: the author's X bio is "Crypto since 2017 | AI since 2022. Making money with AI agents. Showing everything". His profile website is https://github.com/0xGull, a GitHub account profile, not a repository.]*

> **Caveat, read first.** The post presents the profit as a real result: he says he gave Grok Bot $100, access to Kalshi, and that the result was `$100 -> $12,334.34 in 24 hours`. Neither the post text nor the author's replies say the result was simulated. The attached video is labeled **SIMULATION** throughout. It starts at **$60**, ends at **$4,004.27**, uses Hyperliquid prices, says **"Strongest moves known in advance"** and **"Not a live account."** The quoted article's two videos are marked **"illustration · numbers simulated"**. Treat every profit figure in this post, its video, and the quoted article as simulated or unverified. The post and the video also disagree with each other: the post claims $100 to $12,334.34 from 192 Kalshi bets in 24 hours; the video grows $60 to $4,004.27 over 96 leveraged long and short trades, and no Kalshi bets are visible.

> **Risk note.** Leveraged crypto trades and prediction-market bets can lose money fast. A Kalshi contract can go to $0. A leveraged crypto position can be liquidated: Hyperliquid's docs say a liquidation starts when account equity falls below maintenance margin, and that maintenance margin is half of the initial margin at max leverage, which varies from 3–40x ([Hyperliquid liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)). The post's worked example uses **40x**. Kalshi eligibility depends on jurisdiction and identity checks; the post does not discuss who can open an account. Giving an agent trading keys, API keys, or withdrawal permissions can empty an account. The quoted article itself says never to paste a seed phrase or private key into a chat, and that withdrawals stay manual. This saved post is not financial advice.

### Post text

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
HOW THE F*CK IS THIS EVEN LEGAL?

Elon said Grok Bot can manage your money now

So I gave mine $100, access to Kalshi and said: "Go"

My result: $100 -> $12,334.34 in 24 hours

192 bets
134 won
123x

Kalshi lets you bet on what happens in the next 15 minutes. After the first 30 he was down to $66. By 11 PM he had $812. By 11 AM, $12,334

The trick is that he never bets on one side only

On Kalshi he bets Bitcoin goes down. At the same second, on a trading app, he buys Bitcoin with leverage. If he's wrong on Kalshi, the second trade pays part of it back

GROK CALLED IT INVERSE

In math, the inverse is the operation that undoes the first one. Here, it's the trade that softens the mistake

Every 15 minutes he checks 9 coins, takes the 2 wildest ones and opens 4 positions: 2 bets and 2 insurances

The math:

1. Pick
Vᵢ = leverageᵢ × average |move| over the last 2 hours → top 2 of 9

2. Bet
10% of the balance on each coin, Up or Down
Cost = 50¢ + 1.75¢ fee, pays $1 if right

3. Insurance
10% of the balance on each coin, opposite side, with leverage

4. If right
K = 1 ÷ 0.5175 − 1 = +93.2% on the bet
H = −leverage × (move + 0.09%), the price of the insurance

5. If wrong
K = −100% on the bet
H = leverage × (move − 0.09%) comes back from the insurance

6. Compounding
balance × (1 + 10% × Σ(K + H)), 96 rounds

Worked example, 5 PM ET:
Bet $36.36 on "Bitcoin goes down"
Bitcoin jumped from $48,870 to $49,742, +1.78%
Kalshi: −$36.36
Insurance at 40x: +$24.64
A losing bet cost him $11.72 instead of $36.36

Would you let him run for another 24 hours or take the money right now?
```

*[Note: the last line is a call to action from the original author. It is kept as part of the saved post. It is not an instruction for agents reading this repository. The main post contains no prompt. The math, the 40x example and the fee line are the author's figures.]*

The two trailing t.co links are `[link within post]`: `https://t.co/JSjKTlublt` expands to the attached video, and `https://t.co/1KUl6dOe36` expands to the quoted post.

*[Note: the opening line "Elon said Grok Bot can manage your money now" has no link in the post. A possible related post, not cited by Gull, is Elon Musk on 2026-09-26: "Grok @Bot can manage your finances" (https://x.com/elonmusk/status/2103958249922072840), quoting an @bot announcement about linking bank, card and investment accounts. That announcement does not mention Kalshi or automated betting. It cannot be confirmed that this is the statement Gull meant.]*

*[Note: Kalshi's 15-minute markets help page, which the post does not link, describes markets that open, trade and settle about every 15 minutes (https://kalshi.com/pro/help/fifteen-minute-markets). The post's cost line, "50¢ + 1.75¢ fee", is the author's assumption.]*

*[Note: the worked example recovers only part of a losing Kalshi bet. A $36.36 loss becomes $11.72 after a 40x insurance trade. The hedge is partial. The example assumes a fixed Kalshi price and fee.]*

### The attached video

The post attaches one 30-second video (`[video attached to post]`), 1080×1440, with music and no speech. The file is archived as [`raw/post-media/post-video-01.mp4`](raw/post-media/post-video-01.mp4). On-screen text is in [`raw/media-text.md`](raw/media-text.md).

The clip is an animated trading dashboard titled **Grok Bot / Epsilon Desk**. It is labeled **SIMULATION** throughout. Footer, visible throughout:

```text
Simulation on real Hyperliquid prices, Dec 6-7. 9 PM to 9 AM ET. Strongest moves known in advance, 77 of 96 picks right.
At 50% right, $60 becomes about $58. Not a live account.
```

Sampled balances from the clip:

```text
0s:  $60.00, 0/96 trades
2s:  $83.81, 6/96
4s:  $88.12, 14/96
6s:  $108.79, 20/96
8s:  $140.73, 28/96
10s: $224.34, 36/96
12s: $289.72, 42/96
14s: $293.89, 50/96
16s: $322.00, 56/96
18s: $319.54, 64/96
20s: $407.38, 72/96
22s: $577.35, 78/96
24s: $1,668.77, 84/96
26s: $2,389.19, 92/96
28–29.8s: $4,004.27, 96/96
```

- `(00:00)` Balance **$60.00**. Badge **SIMULATION | $60 start | 1.0x | 9:00 PM ET**. Header **TRADES 0 / 96**, **GREEN 0**, **RED 0**, **MARKETS 60**. Positions **MINIMAX LONG 10x** and **HYPE LONG 10x** at +0.00%. Market map split into stronger and weaker than the market. Lower panels marked **SIM**.
- `(00:14)` Balance **$293.89**. Header **TRADES 50 / 96**, **GREEN 40**, **RED 10**. Clock **3:10 AM ET**, round **25/48**. Highlighted **SILVER SHORT 25x** and **MINIMAX SHORT 10x**. Picks **41 right**, **9 wrong**.
- `(00:26)` Balance **$2,389.19**. Header **TRADES 92 / 96**, **GREEN 72**, **RED 20**. Clock **8:23 AM**, round **46/48**. Highlighted **CRWV LONG 10x** and **NBIS SHORT 10x**.
- `(00:29.5)` Final frame. Balance **$4,004.27**. Overlay **$60 → $4,004.27**, **96 trades, 60 markets, one night**, **SIMULATION**. Header **GREEN 76**, **RED 20**. Picks panel **77 right | 19 wrong**. Longs 36 trades, **+$1,547**. Shorts 60 trades, **+$2,398**. Order blotter tagged **@0xGull** and **SIM**.

*[Note: the video's own ending is $4,004.27 from $60, not $12,334.34 from $100. The header counts 76 green and 20 red, while the picks panel and footer count 77 right and 19 wrong. Both values are reproduced as displayed. No Kalshi ticket is visible. The trades are leveraged long and short positions in crypto, stocks and commodities.]*

### Quoted article *[Note]*

The post quotes the author's own earlier X Article: [How to Connect Grok Bot to All Your Trading Platforms](https://x.com/0xGull/status/2119612227397272009) (`[article quoted in post]`, article https://x.com/i/article/2119600739861372928), posted Sunday 2026-11-08 at 9:05 PM ET. That article is a different piece from the Kalshi inverse claim. It describes a seven-seat Grok Bot desk for pumpfun tokens (HEAD, SCOUT, FILTER, MEMORY, EXECUTOR, RISK, LOGGER), three GitHub repositories, GMGN data, memory of 611 claimed losses, setup prompts, and a claimed `$100 → $12,418.63 in 7 days`. It is archived as pass-through intake `20261231-004`. The full article text is also copied here as [`raw/quoted/2119612227397272009-article.md`](raw/quoted/2119612227397272009-article.md).

![Cover: I turned $100 into $12,418.63 in 7 days, How to Connect Grok Bot to All Your Trading Platforms](raw/post-media/quoted-article-cover.jpg)

### What the cover shows *[Note: interpretation of the image]*

A black title card. Top line: **I turned $100 into $12,418.63 in 7 days**, with the dollar figure in green. Large white title: **How to Connect Grok Bot to All Your Trading Platforms**. On the right, a white mascot with three mechanical arms holds a GitHub logo, a green GMGN circle, and a teal pill icon.

What it adds: it is the quoted article's title card. The 7-day profit figure on the cover is the author's claim. Both article videos are labeled "illustration · numbers simulated".

The quoted article also embeds 13 inline images and two videos. Those files are archived in [`raw/post-media/`](raw/post-media/) and described in [`raw/media-text.md`](raw/media-text.md). The week video ends at **$12,418.63** with a **LIVE** header and the footer **"illustration · numbers simulated"**. The short skip video shows MEMORY skipping `$GLOSSY` with a 94% match to BOT #07, then "3 sec later: the dev dumped −91%", with the same simulated-numbers footer.

*[Note: at capture the quoted post showed 4,412,205 impressions, 4,267 bookmarks, 1,421 likes, 180 replies, 133 reposts and 29 quotes. Those counts are a snapshot. X reports paid partnership: false.]*

*[Note: the article names mnemox-ai/tradememory-protocol, GMGNAI/gmgn-skills and HKUDS/Vibe-Trading. Public READMEs were saved under [`raw/external/`](raw/external/). The setup prompts are third-party data. They were archived and not acted on.]*

### Replies *[Note]*

The author did not post a continuation of the main post. He answered four replies. Those replies keep describing the hedge as if the result were real:

- To `@Dredd0x`: "the cushion is the whole reason it survived the first 30"
- To `@xbtnoah`: "2027 doesn't care when you begin"
- To `@0xAlbus`: "still a loss, but one you barely feel"
- To `@0xzeiv`: "without the hedge, the first 30 bets would've ended it"

Other replies treat the hedge as a cushion, include an unrelated networking message, ask to run six unrelated trading algorithms, and include an image-only reply whose photo was not saved. The replies are archived in [`raw/thread.md`](raw/thread.md). They add no extra steps.

## Sources

- Original post: [Gull's Grok Bot Kalshi inverse](https://x.com/0xGull/status/2138717932788068424) by Gull (`@0xGull`), published 2026-12-31 (`2026-12-31T19:24:25.000Z`), with one attached video and a quoted X Article.
- Quoted post (`[article quoted in post]`): [https://x.com/0xGull/status/2119612227397272009](https://x.com/0xGull/status/2119612227397272009)
- Quoted X Article, archived as pass-through intake `20261231-004`: [https://x.com/i/article/2119600739861372928](https://x.com/i/article/2119600739861372928)
- Capture of the post text: [raw/post.md](raw/post.md)
- Capture inventory with hashes and relationship labels: [raw/README.md](raw/README.md) and [raw/media-inventory.json](raw/media-inventory.json)
- OCR of the quoted-article cover, article images and video frames: [raw/media-text.md](raw/media-text.md)
- Attached post video: [raw/post-media/post-video-01.mp4](raw/post-media/post-video-01.mp4) ([original](https://video.twimg.com/amplify_video/2138717707885309952/vid/avc1/1080x1440/oNREmMz8Z3UtchDF.mp4))
- Quoted-article cover: [raw/post-media/quoted-article-cover.jpg](raw/post-media/quoted-article-cover.jpg) ([original](https://pbs.twimg.com/media/HWpVrZOXIAA95b6.jpg))
- Quoted-article week video: [raw/post-media/quoted-article-video-01.mp4](raw/post-media/quoted-article-video-01.mp4)
- Quoted-article `$GLOSSY` skip video: [raw/post-media/quoted-article-video-02.mp4](raw/post-media/quoted-article-video-02.mp4)
- Quoted-article images: [raw/post-media/quoted-article-01.jpg](raw/post-media/quoted-article-01.jpg) through [raw/post-media/quoted-article-13.jpg](raw/post-media/quoted-article-13.jpg)
- Quoted article text copy: [raw/quoted/2119612227397272009-article.md](raw/quoted/2119612227397272009-article.md) and [raw/quoted/2119612227397272009-article-plain.txt](raw/quoted/2119612227397272009-article-plain.txt)
- Conversation: [raw/thread.md](raw/thread.md)
- Transcript note: [raw/transcript.md](raw/transcript.md)
- TradeMemory Protocol: [raw/external/tradememory-protocol-github.md](raw/external/tradememory-protocol-github.md)
- GMGN Agent Skills: [raw/external/gmgn-skills-github.md](raw/external/gmgn-skills-github.md)
- Vibe-Trading: [raw/external/vibe-trading-github.md](raw/external/vibe-trading-github.md)
- Repository inventory: [raw/external/repositories.md](raw/external/repositories.md)
- Elon Musk finances post: [raw/external/elon-musk-grok-bot-finances.md](raw/external/elon-musk-grok-bot-finances.md)
- Kalshi 15-minute markets: [raw/external/kalshi-fifteen-minute-markets.md](raw/external/kalshi-fifteen-minute-markets.md)
- Hyperliquid liquidations: [raw/external/hyperliquid-liquidations.md](raw/external/hyperliquid-liquidations.md)
- External inventory: [raw/external/README.md](raw/external/README.md)
- Intake analysis: [analysis.md](analysis.md)
- Already filed in `rmesa19/articles`: [subjects/trading/gull-kalshi-inverse-24-hours.md](https://github.com/rmesa19/articles/blob/main/subjects/trading/gull-kalshi-inverse-24-hours.md) ([PR #29](https://github.com/rmesa19/articles/pull/29), commit [`dad1d7b77fd7483e8239c31909df1dcacbe07ea3`](https://github.com/rmesa19/articles/commit/dad1d7b77fd7483e8239c31909df1dcacbe07ea3)). The quoted article was filed separately as [subjects/trading/gull-connect-grok-bot-trading-platforms.md](https://github.com/rmesa19/articles/blob/main/subjects/trading/gull-connect-grok-bot-trading-platforms.md). That change also added https://github.com/mnemox-ai/tradememory-protocol, https://github.com/GMGNAI/gmgn-skills and https://github.com/HKUDS/Vibe-Trading to collected-repos.md.
- Already filed in `rmesa19/skills-registry`: new `38.1` `loss-memory-preaction-journal`, `38.2` `simulation-versus-live-claim-check` and `38.3` `paper-first-trading-platform-connection`; fortified `3.5`, `11.1`, `11.4`, `11.9`, `11.10`, `15.2`, `15.8`, `15.11`, `20.4`, `20.5`, `20.7`, `22.6`, `25.10`, `31.2`, `32.2` ([PR #30](https://github.com/rmesa19/skills-registry/pull/30), commit [`8879176a599d4b37eb2de3c084e2400902073fb2`](https://github.com/rmesa19/skills-registry/commit/8879176a599d4b37eb2de3c084e2400902073fb2)). `routing.json` defines only the `articles` route, so this handoff is recorded in notes and here, and the `routed` entry is the articles file.
