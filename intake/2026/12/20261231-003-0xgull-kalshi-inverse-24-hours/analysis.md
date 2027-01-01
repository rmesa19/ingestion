# Analysis: Gull's Grok Bot Kalshi inverse: $100 to $12,334.34 in 24 hours

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). Image text, video frame notes and descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). The quoted article text was copied here as [`raw/quoted/2119612227397272009-article.md`](raw/quoted/2119612227397272009-article.md) and [`raw/quoted/2119612227397272009-article-plain.txt`](raw/quoted/2119612227397272009-article-plain.txt) so this intake can be read without opening the companion folder; the quoted article is archived as pass-through intake `20261231-004`. Linked and supplementary pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps: `raw/post-x.json`, `raw/quoted-x.json`, `raw/quoted-metadata-x.json`, `raw/self-replies-x.json`, `raw/self-replies-page2-x.json`, `raw/quoted-self-replies-x.json`, `raw/fx-post.json`, `raw/fx-quoted.json` and `raw/supplementary-elonmusk-x.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are summarized below, and the dumps can contain tokens that trip secret scanners. The ingesting agent re-checked every archived image and video against the inventory, confirmed SHA-256 hashes and byte sizes, viewed the quoted-article cover and the 13 article images, and sampled frames from all three videos.*

### Post metadata

- URL: `https://x.com/0xGull/status/2138717932788068424`
- Author: Gull (`@0xGull`, user ID `384046345`). Bio: "Crypto since 2017 | AI since 2022. Making money with AI agents. Showing everything". Profile website: `https://github.com/0xGull`
- Published: `2026-12-31` (`2026-12-31T19:24:25.000Z`, Thursday 2026-12-31 2:24:25 PM ET)
- Platform: `X`
- Media type: `mixed` (long-form post text, one attached 30-second video, and a quoted X Article that itself contains images and two videos)
- Intake: `20261231-003`, `pass_through: false` (raw post and attached video synthesized into an article)
- Companion: quoted X Article archived as pass-through intake `20261231-004`, relationship `[article quoted in post]`
- Intended articles path: `subjects/trading/gull-kalshi-inverse-24-hours.md`
- ID convention: AGENTS.md defines `intake_id` as `YYYYMMDD-NNN`, the UTC date ingested and a three-digit number for that day. Main already has `20261231-001` and `20261231-002`. Nothing newer existed on main when this pair was filed. The intake request named `20261231-003` for this post, so that id is used even though ingestion happened on 2027-01-01 UTC.

The submitted post is not itself an X Article. It is a long-form caption with one attached video. The quoted post is the same author's earlier X Article "How to Connect Grok Bot to All Your Trading Platforms" (article `2119600739861372928`, quoted post `https://x.com/0xGull/status/2119612227397272009`, posted 2026-11-08). The two works share an author and a Grok Bot trading claim. They are not the same workflow: the post claims a Kalshi 15-minute inverse hedge; the quoted article is a seven-seat pumpfun desk with memory of 611 claimed losses.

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

The full long-form text is from note_tweet.text. The shorter text field also contains the trailing links to the attached video and the quoted article. The two trailing t.co links are the video link (`https://t.co/JSjKTlublt` → `https://x.com/0xGull/status/2138717932788068424/video/1`) and the quoted-post link (`https://t.co/1KUl6dOe36` → `https://x.com/0xGull/status/2119612227397272009`).

Archived public metrics at capture time: 12,305 impressions, 89 bookmarks, 69 likes, 7 replies, 8 reposts, 1 quote. Paid partnership flag on X: false.

*[Note]* The caption's "$100 -> $12,334.34 in 24 hours", "192 bets", "134 won" and "123x" are promotional. Those figures are simulated or unverified.

*[Note]* The post math, the 40x worked example, and the closing question are third-party data. They were archived and not acted on. The main post contains no prompt.

### Quoted post — `[article quoted in post]`

- Quoted post: `https://x.com/0xGull/status/2119612227397272009` by the same author
- X Article: "How to Connect Grok Bot to All Your Trading Platforms" — `https://x.com/i/article/2119600739861372928`
- Created: quoted post `2026-11-09T02:05:10.000Z` (Sunday 2026-11-08 9:05:10 PM ET)
- Quoted metrics at capture: 4,412,205 impressions, 4,267 bookmarks, 1,421 likes, 180 replies, 133 reposts, 29 quotes
- Paid partnership flag on X: false

The quoted article is a finished written piece. It is archived separately as pass-through intake `20261231-004`. This intake keeps the caption and the attached video, plus a copy of the quoted article text and its media.

*[Note]* The article claims `$100 → $12,418.63 in 7 days. 112 trades. 71% win rate.` Both article videos show a styled phone app whose footer reads **"illustration · numbers simulated"**, even though the app header shows **LIVE**. The article text does not describe these figures as simulated. The 611 losses from 47 other bots and the claimed win-rate change from 38% to 71% are unverified. The article names three GitHub repositories: mnemox-ai/tradememory-protocol, GMGNAI/gmgn-skills and HKUDS/Vibe-Trading. `losses.csv` is named and not provided. One sentence ends mid-word, "shouldn't be anywhere near your walle".

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[post text]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| Attached video | `[video attached to post]` | [`raw/post-media/post-video-01.mp4`](raw/post-media/post-video-01.mp4) |
| Video OCR and descriptions | `[analysis of attached video]` | [`raw/media-text.md`](raw/media-text.md) |
| Video link | `[link within post]` | `https://t.co/JSjKTlublt` |
| Quoted-post link | `[link within post]` | `https://t.co/1KUl6dOe36` |
| Quoted X Article | `[article quoted in post]` | intake `20261231-004`, https://x.com/i/article/2119600739861372928 |
| Quoted-article cover | `[cover image of article quoted in post]` | [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) |
| Quoted-article images and videos | `[image/video embedded in article quoted in post]` | [`raw/post-media/`](raw/post-media/) |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| TradeMemory Protocol | `[repository referenced in article quoted in post]` | [`raw/external/tradememory-protocol-github.md`](raw/external/tradememory-protocol-github.md) |
| GMGN Agent Skills | `[repository referenced in article quoted in post]` | [`raw/external/gmgn-skills-github.md`](raw/external/gmgn-skills-github.md) |
| Vibe-Trading | `[repository referenced in article quoted in post]` | [`raw/external/vibe-trading-github.md`](raw/external/vibe-trading-github.md) |
| Elon Musk finances post | `[supplementary; located by search]` | [`raw/external/elon-musk-grok-bot-finances.md`](raw/external/elon-musk-grok-bot-finances.md) |
| Kalshi 15-minute markets | `[supplementary; located by search]` | [`raw/external/kalshi-fifteen-minute-markets.md`](raw/external/kalshi-fifteen-minute-markets.md) |
| Hyperliquid liquidations | `[supplementary; located by search]` | [`raw/external/hyperliquid-liquidations.md`](raw/external/hyperliquid-liquidations.md) |

### Raw API dumps not archived

- `raw/post-x.json` (35,005 bytes): X API response for the main post.
- `raw/quoted-x.json` (48,212 bytes): X API response for the quoted post and article.
- `raw/quoted-metadata-x.json` (43,683 bytes): second X response with quoted-post metadata.
- `raw/self-replies-x.json` (49,672 bytes): conversation search. Searching `conversation_id:2138717932788068424` returned the main post and 11 replies.
- `raw/self-replies-page2-x.json` (42 bytes): empty second page.
- `raw/quoted-self-replies-x.json` (42 bytes): empty search of the quoted article conversation for the author.
- `raw/fx-post.json` (53,150 bytes): FxTwitter capture of the main post.
- `raw/fx-quoted.json` (44,355 bytes): FxTwitter capture of the quoted article.
- `raw/supplementary-elonmusk-x.json` (2,688 bytes): X API response for the supplementary Elon Musk post.

### Thread

No self-reply continuation by `@0xGull`. The author answered four replies from other accounts. There are 11 replies in total. The replies are archived in [`raw/thread.md`](raw/thread.md). The author's replies keep describing the hedge as if the result were real:

- To `@Dredd0x`: "the cushion is the whole reason it survived the first 30"
- To `@xbtnoah`: "2027 doesn't care when you begin"
- To `@0xAlbus`: "still a loss, but one you barely feel"
- To `@0xzeiv`: "without the hedge, the first 30 bets would've ended it"

Other replies include comments treating the hedge as a cushion, an unrelated networking message, a request to run six unrelated trading algorithms, and an image-only reply whose photo was not downloaded.

The post is not a reply to a parent post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The post video is 1080×1440, 30.00 seconds, with an AAC audio track. SHA-256 `e37b541744ad2b3bc456f6fb628c331367b417524722f79bb35bbe0efbb6f0f0`. The quoted-article week video is 1080×2340, 30.00 seconds, no audio. The `$GLOSSY` skip video is 1080×2340, 3.40 seconds, no audio. SHA-256 values match [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json).
- The post video has music and no detected speech. See [`raw/transcript.md`](raw/transcript.md).
- Sampled post-video frames confirm the **SIMULATION** badge, the $60.00 start, the $4,004.27 end, the Hyperliquid footer, "Strongest moves known in advance", and "Not a live account." No Kalshi ticket is visible. The end header shows 76 green and 20 red; the picks panel shows 77 right and 19 wrong.
- Sampled article-video frames confirm the footer **"illustration · numbers simulated"** and the **LIVE** header. The week video ends at $12,418.63 and a withdrawal screen.
- The saved Kalshi 15-minute help page describes markets that open, trade and settle about every 15 minutes. The post does not link that page.
- The saved Hyperliquid liquidations page says liquidation starts when account equity falls below maintenance margin, half of the initial margin at max leverage, which varies from 3–40x.
- The saved Elon Musk post of 2026-09-26 says "Grok @Bot can manage your finances" and quotes an announcement about linking bank, card and investment accounts. Gull did not link that post.
- Raw API dumps were not archived.
- No file on this intake is over 25 MB. No packing was required. Videos stay unpacked in `raw/post-media/`.

### Caveats

- All three videos are labeled **SIMULATION** or **"numbers simulated"**. The post video runs $60 to $4,004.27, says "Strongest moves known in advance" and "Not a live account", while the text claims real profits of $100 to $12,334.34. All figures are simulated or unverified.
- The post and the video disagree: the post claims 192 Kalshi bets in 24 hours; the video grows $60 to $4,004.27 over 96 leveraged long and short trades in 60 markets, including stocks and commodities. No Kalshi bets are visible in the video.
- The quoted article claims $100 to $12,418.63 in 7 days. Both article videos are marked "illustration · numbers simulated".
- Risk: leverage, including the 40x worked example; liquidation of leveraged crypto positions; Kalshi eligibility, which depends on jurisdiction and identity checks; and giving agents trading keys, API keys, wallet access or withdrawal permissions. The quoted article itself says never to paste a seed phrase or private key into a chat, and that withdrawals stay manual.
- The post's attribution to Elon Musk has no link. It is unknown whether Gull meant the 2026-09-26 finances post.

## Transcript or text

Full post capture: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

OCR of the quoted-article cover, article images and video frames: [`raw/media-text.md`](raw/media-text.md).

Quoted article text: [`raw/quoted/2119612227397272009-article.md`](raw/quoted/2119612227397272009-article.md). Full quoted-article archive: intake `20261231-004`.

There is no speech transcript. The post video has music and no detected speech. Both article videos have no audio stream. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-media/post-video-01.mp4`](raw/post-media/post-video-01.mp4) | Simulation dashboard attached to post | 15,932,890 bytes | 1080×1440, 30s, music | `e37b541744ad2b3bc456f6fb628c331367b417524722f79bb35bbe0efbb6f0f0` |
| [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) | Cover of quoted article | 132,197 bytes | 1983×793 | `9f651574d9ebde376f3266fbba42d4fdd64f56ad6298396594fc60bb3868745e` |
| [`raw/post-media/quoted-article-video-01.mp4`](raw/post-media/quoted-article-video-01.mp4) | Week demo, numbers simulated | 9,036,059 bytes | 1080×2340, 30s, no audio | `bbb0a5ffbf05eafaa8a040f44fef6b858b7402ca52d4524e6d049f426f962de1` |
| [`raw/post-media/quoted-article-01.jpg`](raw/post-media/quoted-article-01.jpg) | Clone three repos | 107,349 bytes | 1672×941 | `0f5730dbc28a2093672a6779af75fd7a3c13b515c92461f446e18dfc7434b0b8` |
| [`raw/post-media/quoted-article-02.jpg`](raw/post-media/quoted-article-02.jpg) | Seven-seat desk chat | 122,772 bytes | 1672×941 | `c11207b9534ff33a58eb7247c48617735c02d362d93a9197d49ec9545609d570` |
| [`raw/post-media/quoted-article-03.jpg`](raw/post-media/quoted-article-03.jpg) | GMGN launch table, six rows | 129,562 bytes | 1672×941 | `99da4cd79d3228b7024074f5a1f1b51e345b091240d1ab5a59a934120626325b` |
| [`raw/post-media/quoted-article-04.jpg`](raw/post-media/quoted-article-04.jpg) | Memory record L-0412 | 121,306 bytes | 1672×941 | `8ece9388eff36a092d94f829720497126a386781990bdcc2fe62b7e79da0666a` |
| [`raw/post-media/quoted-article-05.jpg`](raw/post-media/quoted-article-05.jpg) | Desk wallet panel | 106,386 bytes | 1672×941 | `fe777ab5f4b99cb0e5866570526d51f888dcf6ef51e225f2261bf6042dfc4701` |
| [`raw/post-media/quoted-article-06.jpg`](raw/post-media/quoted-article-06.jpg) | Desk check, five green rows | 104,488 bytes | 1672×941 | `29937e7e76710d105f7f98fa937828eacd20d692bf97f48aaf8d496a2c8713fb` |
| [`raw/post-media/quoted-article-07.jpg`](raw/post-media/quoted-article-07.jpg) | Seven-day bar chart | 177,673 bytes | 3200×1800 | `cdcf9fa5955431f4093ad9134d641501c31ce199138af66a96e000dbe035e005` |
| [`raw/post-media/quoted-article-08.jpg`](raw/post-media/quoted-article-08.jpg) | Profit banner | 107,112 bytes | 1983×793 | `d545848c037b29d59e5b7c1d1c39cbc661ea09e544c55e9441b34efcb54ae6fa` |
| [`raw/post-media/quoted-article-09.jpg`](raw/post-media/quoted-article-09.jpg) | Repeated bundled-launch losses | 92,701 bytes | 1672×941 | `f3892c75738e5209a6dd650524cda9def0ad348ec44305ec317ce7ec7bb21612` |
| [`raw/post-media/quoted-article-10.jpg`](raw/post-media/quoted-article-10.jpg) | 47-bot loss grid | 326,194 bytes | 3200×1800 | `835a1f58635471749e1cb8b496bd98768f0c647f114630df4a75af2885f6b45c` |
| [`raw/post-media/quoted-article-11.jpg`](raw/post-media/quoted-article-11.jpg) | Nine never-do patterns | 285,616 bytes | 3200×1800 | `0d65b5505421d351449845635c3ee6b7681ad01d9abc1a65f3e2e7f4b2708dfc` |
| [`raw/post-media/quoted-article-video-02.mp4`](raw/post-media/quoted-article-video-02.mp4) | MEMORY skip of $GLOSSY | 1,253,437 bytes | 1080×2340, 3.4s, no audio | `129d33ea2bb06cfd2349a83db448d593eadc2720851296a4be638356c4336852` |
| [`raw/post-media/quoted-article-12.jpg`](raw/post-media/quoted-article-12.jpg) | Sunday memory check | 89,764 bytes | 1672×941 | `86c00efd308c7f96bd44f3b16599c005fe4ff856b5f557fc65ee82ee7ed50b98` |
| [`raw/post-media/quoted-article-13.jpg`](raw/post-media/quoted-article-13.jpg) | Memory CAN / CANNOT | 115,894 bytes | 1672×941 | `4451279326fa1a1b4883a52fcae4c5e2d1b0fcdeb17b7a97e3dad281949cc997` |

All files on this intake are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the quoted-article cover, the 13 article images, and sampled frames from all three videos. They match [`raw/media-text.md`](raw/media-text.md).*

### Post video (`post-video-01.mp4`)

- `(00:00)` Dashboard titled **Grok Bot / Epsilon Desk**. Balance **$60.00**. Badge **SIMULATION | $60 start | 1.0x | 9:00 PM ET**. Header **TRADES 0 / 96**. Footer: **Simulation on real Hyperliquid prices, Dec 6-7. 9 PM to 9 AM ET. Strongest moves known in advance, 77 of 96 picks right. At 50% right, $60 becomes about $58. Not a live account.**
- `(00:14)` Balance **$293.89**. Header **TRADES 50 / 96**, **GREEN 40**, **RED 10**. Clock **3:10 AM ET**. Positions include **SILVER SHORT 25x** and **MINIMAX SHORT 10x**. Picks **41 right**, **9 wrong**. Same simulation footer.
- `(00:26)` Balance **$2,389.19**. Header **TRADES 92 / 96**, **GREEN 72**, **RED 20**. Clock **8:23 AM**. Highlighted **CRWV LONG 10x** and **NBIS SHORT 10x**.
- `(00:29.5)` Balance **$4,004.27**. Overlay **$60 → $4,004.27**, **96 trades, 60 markets, one night**, **SIMULATION**. Header **GREEN 76**, **RED 20**. Picks panel **77 right | 19 wrong**. Footer still says not a live account.

No Kalshi ticket is on screen. The clip is a leveraged long/short simulation across crypto, stocks and commodities.

### Quoted-article cover (`quoted-article-cover.jpg`)

Black title card. **I turned $100 into $12,418.63 in 7 days**. Large title **How to Connect Grok Bot to All Your Trading Platforms**. White mascot holding GitHub, GMGN and a teal pill icon.

### Article images

The 13 inline images are stylized illustrations: clone terminal, seven-seat desk, GMGN table with six rows under a "last 10" heading, memory record L-0412, desk wallet, five-row desk check, seven-day chart, profit banner, repeated bundled losses, 47-bot loss grid, nine never-do patterns, Sunday check, and CAN / CANNOT panels. Full OCR is in [`raw/media-text.md`](raw/media-text.md).

### Quoted-article video 1 (`quoted-article-video-01.mp4`)

- `(00:04)` Phone app **GrokBot / OXGULL DESK**. **MEMORY LOADED**, **47 bots · 611 losing trades**. Footer **illustration · numbers simulated**.
- `(00:24)` Header **LIVE**. Balance **$12,418.63**, **DAY 7**. Footer still **illustration · numbers simulated**.
- `(00:29)` Withdrawal modal **$12,418.63**, **Withdrawn**. Footer still **illustration · numbers simulated**.

### Quoted-article video 2 (`quoted-article-video-02.mp4`)

- `(00:01.8)` Popup **day 1 · MEMORY MATCH 94%**, **$GLOSSY looks clean**, **BOT #07 lost −$148.60 on this exact pattern**, **same dev funding wallet → SKIP**, **3 sec later: dev dumped −91%**. Header **LIVE**. Footer **illustration · numbers simulated**.
- `(00:03.2)` Later frame: **DAY 2**, balance **$253.64**, popup **day 1 · FIRST TRADE / $SOFTMINT · 8% of the stack**. Same simulated-numbers footer.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/trading/gull-kalshi-inverse-24-hours.md`, [PR #29](https://github.com/rmesa19/articles/pull/29), merged commit [`dad1d7b77fd7483e8239c31909df1dcacbe07ea3`](https://github.com/rmesa19/articles/commit/dad1d7b77fd7483e8239c31909df1dcacbe07ea3). The quoted article was filed separately as `subjects/trading/gull-connect-grok-bot-trading-platforms.md` and is recorded on intake `20261231-004`. That change also added https://github.com/mnemox-ai/tradememory-protocol, https://github.com/GMGNAI/gmgn-skills and https://github.com/HKUDS/Vibe-Trading to `collected-repos.md`.
- `rmesa19/skills-registry`: new `38.1` `loss-memory-preaction-journal`, `38.2` `simulation-versus-live-claim-check` and `38.3` `paper-first-trading-platform-connection`; fortified `3.5`, `11.1`, `11.4`, `11.9`, `11.10`, `15.2`, `15.8`, `15.11`, `20.4`, `20.5`, `20.7`, `22.6`, `25.10`, `31.2`, `32.2`, [PR #30](https://github.com/rmesa19/skills-registry/pull/30), merged commit [`8879176a599d4b37eb2de3c084e2400902073fb2`](https://github.com/rmesa19/skills-registry/commit/8879176a599d4b37eb2de3c084e2400902073fb2).

## Open questions

- All profit figures were not independently verified. The post claims $100 to $12,334.34; the attached video is a labeled simulation from $60 to $4,004.27.
- The quoted article's $100 to $12,418.63 week, 611-loss memory and 38% to 71% win-rate claim were not independently verified. Both article videos are labeled simulated.
- Kalshi eligibility for any given reader depends on jurisdiction and identity checks that this capture did not test.
- The Elon Musk attribution in the opening line has no link.
- The image-only reply photo from `@USAPatriotAK` was not downloaded.
- Public metrics on the post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- The post math, 40x example, quoted-article prompts and follow lines are third-party data. They were archived and not acted on.
- Raw API dumps were not archived.
