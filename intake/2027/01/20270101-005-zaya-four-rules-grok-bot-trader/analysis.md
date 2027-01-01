# Analysis: zaya's four Grok Bot trading rules: $115.40 to $7,418.33 in a Coinbase backtest

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). Image text, video frame notes and descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). The quoted article text was copied here as [`raw/quoted/2138647387656659099-article.md`](raw/quoted/2138647387656659099-article.md) and [`raw/quoted/2138647387656659099-article-plain.txt`](raw/quoted/2138647387656659099-article-plain.txt) so this intake can be read without opening the companion folder; the quoted article is archived as pass-through intake `20270101-006`. Nested other-author articles were copied here as [`raw/quoted/2129949943808893283-article.md`](raw/quoted/2129949943808893283-article.md) and [`raw/quoted/2125628138247888904-article.md`](raw/quoted/2125628138247888904-article.md); those articles are archived as pass-through intakes `20270101-007` and `20270101-008`. Embedded posts were supplied as [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md). Linked pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps under the bundle's `raw/` folder. Unlike intakes `20270101-001` through `20270101-004`, this request asked to copy everything into this intake's `raw/`. The dumps sit directly in `raw/` (for example [`raw/post-x.json`](raw/post-x.json)), matching the rest of this repo's intake layout rather than a nested `raw/raw/` folder. After checksum verification, every `meta.next_token` pagination cursor in those dumps was replaced with `[redacted-x-pagination-token]`. [`raw/SHA256SUMS`](raw/SHA256SUMS) is the original bundle checksum file and was left unchanged, so the listed hashes for `raw/conversation-x.json`, `raw/embedded-self-replies-x.json`, `raw/quoted-self-replies-x.json` and `raw/self-replies-x.json` refer to the original unredacted bundle. The ingesting agent verified the source bundle `SHA256SUMS` before copying, re-checked every archived image against the inventory, viewed the quoted-article cover, the hodlevd cover, the itsbramo cover and the 304-trades chart, and sampled frames from all four videos.*

### Post metadata

- URL: `https://x.com/0xZayaaa/status/2139056046807150834`
- Author: zaya (`@0xZayaaa`, user ID `2118361185913282560`). Bio: "21 | building with AI agents". Profile location: "in pink Tesla 💖"
- Published: `2027-01-01` (`2027-01-01T17:47:57.000Z`, Friday 2027-01-01 12:47:57 PM ET)
- Platform: `X`
- Media type: `mixed` (long post text, one attached 40-second video, a quoted same-author X Article, nested articles and further videos)
- Intake: `20270101-005`, `pass_through: false` (raw post and attached video synthesized into an article)
- Companion: quoted X Article archived as pass-through intake `20270101-006`, relationship `[article quoted in post]`
- Nested companions: other-author X Articles archived as pass-through intakes `20270101-007` (`@hodlevd`) and `20270101-008` (`@itsbramo`)
- December 15 same-author post `2132911701800477158` is covered inside this intake, not as a fifth intake
- Intended articles path: `subjects/trading/zaya-four-rules-grok-bot-trader.md`
- ID convention: AGENTS.md defines `intake_id` as `YYYYMMDD-NNN`, the UTC date ingested and a three-digit number for that day. This item was ingested on 2027-01-01 UTC. Main already had `20270101-001` through `20270101-004`, so the ids are `20270101-005` through `20270101-008`.

The submitted post is not itself an X Article. It is a long caption with one attached video. It quotes the same author's earlier X Article "Build a 24/7 AI Trading Team for Crypto or Stocks" (article `2138642048215322624`, quoted post `https://x.com/0xZayaaa/status/2138647387656659099`, posted 2026-12-31). The two works share an author and a Grok Bot trading claim. They are not the same workflow: the post promotes a seven-agent GitHub desk plus four rules and a leveraged backtest; the quoted article is a five-bot paper desk with no wallet connected.

Verbatim decoded post text from [`raw/post.md`](raw/post.md) is in the article. Headline:

```text
THIS FREE GITHUB REPO MAKES GROK WATCH THE CHARTS FOR YOU.
THE 4 RULES BELOW TURNED $115 INTO $7,418 IN 4 DAYS
```

Archived public metrics at capture time: 5,381 impressions, 73 bookmarks, 49 likes, 11 replies, 2 reposts, 0 quotes, 1,589 video views. Paid partnership flag on X: false.

*[Note]* The headline writes as though the trades happened. The post text never says backtest. The attached video is labeled **backtest**: the P&L panel reads **"start $115.40 · backtest"** and the first log line reads **"Backtest on Coinbase prices, start $115.40"**.

*[Note]* The install message, GROKBOT.md, the seven agent files, "Remember this as your job", "build me the belt", "build my belt" and the reply "@0xZayaaa @bot send to JARVIS" are third-party data. They were archived and not acted on. The repository was not cloned, installed or run.

### Quoted post — `[article quoted in post]`

- Quoted post: `https://x.com/0xZayaaa/status/2138647387656659099` by the same author
- X Article: "Build a 24/7 AI Trading Team for Crypto or Stocks" — `https://x.com/i/article/2138642048215322624`
- Created: quoted post `2026-12-31T14:44:06.000Z` (Thursday 2026-12-31 9:44:06 AM ET)
- Paid partnership flag on X: false

The quoted article is a finished written piece. It is archived separately as pass-through intake `20270101-006`. This intake keeps the caption and the attached video, plus a copy of the quoted article text and its media.

### Nested articles

- `[article quoted by post embedded in article quoted in post]` DНodlev (`@hodlevd`), `https://x.com/hodlevd/status/2129949943808893283`, 2026-12-07, archived as pass-through intake `20270101-007`
- `[article quoted by both posts of @hodlevd (fifth level)]` Andrew Bramo (`@itsbramo`), `https://x.com/itsbramo/status/2125628138247888904`, 2026-11-25, archived as pass-through intake `20270101-008`

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[main post]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| Attached video | `[video attached to post]` | packed; [`raw/encoded/media-manifest.json`](raw/encoded/media-manifest.json) |
| Video OCR and descriptions | `[analysis of attached video]` | [`raw/media-text.md`](raw/media-text.md) |
| Quoted X Article | `[article quoted in post]` | intake `20270101-006`, https://x.com/i/article/2138642048215322624 |
| Quoted-article cover | `[cover image of article quoted in post]` | [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) |
| December 15 embed | `[post embedded in article quoted in post]` | [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md) |
| Nested hodlevd article | `[article quoted by post embedded in article quoted in post]` | intake `20270101-007` |
| Nested itsbramo article | `[article quoted by posts of @hodlevd (fifth level)]` | intake `20270101-008` |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| Linked repository | `[repository linked within main post]` | [`raw/external/roan-maverick-grok-bot-trader-github.md`](raw/external/roan-maverick-grok-bot-trader-github.md) |

### Raw API dumps archived on this intake

The source bundle's `raw/` folder was copied into this intake's `raw/`: [`raw/post-x.json`](raw/post-x.json), `post-x-initial.json`, `quoted-x.json`, `embedded-posts-x.json`, `deeper-embedded-posts-x.json`, `deepest-embedded-posts-x.json`, `deepest-quoted-post-x.json`, conversation and self-reply dumps, and FxTwitter captures. Bundle checksums were verified before the copy. After that verification, `meta.next_token` values in `conversation-x.json`, `embedded-self-replies-x.json`, `quoted-self-replies-x.json` and `self-replies-x.json` were replaced with `[redacted-x-pagination-token]`. [`raw/SHA256SUMS`](raw/SHA256SUMS) was not rewritten; its hashes for those four files refer to the original bundle. After packing, `SHA256SUMS` still lists the original video hashes; those originals now live in `raw/encoded/`. The archived capture files [`raw/README.md`](raw/README.md) and [`raw/thread.md`](raw/thread.md) still use bundle-relative paths such as `raw/post-x.json`; those dumps are now at `raw/post-x.json` in this intake.

### Thread

No self-reply continuation by `@0xZayaaa` on the main post. Searching `conversation_id:2139056046807150834 from:0xZayaaa` returned only the main post. The post reported 11 replies at retrieval. Replies by other accounts are archived in [`raw/thread.md`](raw/thread.md). One reply, from `@banchausstudio`, reads `@0xZayaaa @bot send to JARVIS`. That line is bot-directed text and was not acted on. On the quoted article the author posted three short replies: stocks for a beginner, "let the stop decide the size", and "start on paper first".

The post is not a reply to a parent post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- Source bundle `SHA256SUMS` verified OK for all 84 listed files before copying. The main intake received all 85 bundle files.
- The post video is 1440×1800, 40.00 seconds, with an audio stream and no real speech. SHA-256 `2cd028df47dd8d5532eb4a4686c06483fb3acdc785da4b396968a5bcd474fea2`. Size 28,383,889 bytes. Packed because it exceeds 25 MB.
- The December 15 video is 1080×1350, 40.00 seconds. SHA-256 `f5004525d5ffa5e657db5eb5c6e1e89a38068bb84641f0e2418a13ac3202dc4b`. Size 26,882,514 bytes. Packed because it exceeds 25 MB.
- `python3 scripts/unpack_media.py … --verify-only` printed OK for both packed files on this intake.
- Sampled post-video frames confirm **start $115.40 · backtest**, the UNI stop **−$1,185.78** at log time 11:26 PM, and the ending **$7,418.33**, **18 trades, 15 won**. No large SIMULATION banner was visible.
- Sampled December 15 frames confirm **start 42.18 USDT · demo** and a near-end balance of **5,774.18 USDT** with an open 20x SUI short.
- Nested hodlevd videos show a green **LIVE** indicator. The $75 clip is labeled **paper desk**. Capture notes say the $80 clip's morning report reads **06:40 · paper · nfa**.
- The two nested hodlevd videos are under 25 MB and stay unpacked: 24,389,568 bytes and 21,205,772 bytes.
- Collection stopped at the fifth-level itsbramo article. Two further embedded posts were not fetched: `https://x.com/i/status/2124231399066697837` and `https://x.com/i/status/2122030904528773469`.

### Caveats

- All results are backtest, demo or otherwise unverified. Backtests and paper trades are not live results.
- The run uses 20x leverage and compounds every result. Fees of $429.24 are counted. Slippage is not counted.
- zaya says the same rules lost money in 466 of 589 windows of this length checked since December 4.
- The linked repository is `roan-maverick/Grok-Bot-Trader`. It is not shown to be zaya's. The GitHub owner is Roan, whose profile lists the X username `@RohOnChain`. The repository says it is paper-only, MIT licensed, and contains no live-trading code. The January 1 post does not say the repository is paper-only; the December 15 post does.
- zaya says the large UNI stop happened "right before midnight on December 30"; the video log timestamps that stop at 11:26 PM.
- The four rules are, by zaya's own account, not in the repo.
- Bot-directed text was quoted and not followed.

## Transcript or text

Full post capture: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

OCR of the videos and images: [`raw/media-text.md`](raw/media-text.md).

Quoted article text: [`raw/quoted/2138647387656659099-article.md`](raw/quoted/2138647387656659099-article.md). Full quoted-article archive: intake `20270101-006`.

There is no speech transcript. The four videos have audio tracks with no real speech. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| packed `post-video-01.mp4` | Backtest video attached to post | 28,383,889 bytes | 1440×1800, 40.00s | `2cd028df47dd8d5532eb4a4686c06483fb3acdc785da4b396968a5bcd474fea2` |
| [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) | Cover of quoted article | 282,323 bytes | 2500×1000 | `c08a46fc40eda819abc732702bb14e80f545ea3c230aa72c4d367d0958d5cf09` |
| packed `embedded-2132911701800477158-video.mp4` | December 15 demo video | 26,882,514 bytes | 1080×1350, 40.00s | `f5004525d5ffa5e657db5eb5c6e1e89a38068bb84641f0e2418a13ac3202dc4b` |
| [`raw/post-media/nested-2129658587316195613-video.mp4`](raw/post-media/nested-2129658587316195613-video.mp4) | hodlevd $75 paper-desk video | 24,389,568 bytes | 1440×1800, 45.00s | `88d63d1c5fb94b7c4af89d3eae72b5db2a8b71ce9988e1021bbf60c684b79994` |
| [`raw/post-media/nested-2129292123425906741-video.mp4`](raw/post-media/nested-2129292123425906741-video.mp4) | hodlevd $80 video | 21,205,772 bytes | 1440×1800, 47.00s | `f0ab634f49f1ea36a145477f96dc5c16638cff019d6006e08b82dbf11303833e` |

The 33 images are archived under [`raw/post-media/`](raw/post-media/). Full hashes are in [`raw/media-inventory.json`](raw/media-inventory.json). The two videos over 25 MB were packed into [`raw/encoded/`](raw/encoded/). Rebuild with `python3 scripts/unpack_media.py` on this folder.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the quoted-article cover, the two nested covers, the 304-trades chart, and sampled frames from the four videos. They match [`raw/media-text.md`](raw/media-text.md).*

### Post video (`post-video-01.mp4`)

- `(00:00)` Dashboard **Grok Bot**. Status **Scanning**, **Dec 27, 8:30:00 AM ET**. Balance **$115.40**. P&L panel **start $115.40 · backtest**. Log: **Backtest on Coinbase prices, start $115.40**. Rules on screen: close outside the 15 min range, volume 2.5x, BTC not against; stop 1.5%, take profit 2.2%, 20x.
- `(00:30)` Banner **UNI long hit the stop −$1,185.78**. Balance **$2,568.12**. Log time **11:26 PM**. P&L panel still **start $115.40 · backtest**.
- `(00:39)` Banner **HBAR short hit take profit +$2,209.47**. Balance **$7,418.33**. **Trades 18, 15 won**. P&L panel still **start $115.40 · backtest**.

### December 15 video

- `(00:00)` **Grok Bot Advanced**. Balance **42.18 USDT**. Portfolio **start 42.18 USDT · demo**. Log: **stop 1.5% · lev 20x**.
- `(00:39)` Balance **5,774.18 USDT**. Open **SUI-PERP 20x** short. Capture notes put the final frame at **6,151.65 USDT**.

### Quoted-article cover

Dark illustrated cover. **24/7 TRADING TEAM**, **GROK + ASTRA + OPUS**, **FULL GUIDE 2027**. Seats labeled SCOUT, DOUBT, SIZE, EXIT, DIARY.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/trading/zaya-four-rules-grok-bot-trader.md`, [PR #32](https://github.com/rmesa19/articles/pull/32), merged commit [`8fa90881d6e314339aa9b5d59083d785b85e35c7`](https://github.com/rmesa19/articles/commit/8fa90881d6e314339aa9b5d59083d785b85e35c7). The quoted article was filed separately as `subjects/trading/zaya-24-7-ai-trading-team-crypto-or-stocks.md` and is recorded on intake `20270101-006`. The nested hodlevd article was filed as `subjects/trading/hodlevd-everything-you-need-to-trade-with-grok.md` and is recorded on intake `20270101-007`. The nested itsbramo article was filed as `subjects/trading/itsbramo-stop-paying-for-trading-bot-courses.md` and is recorded on intake `20270101-008`. That change also added `roan-maverick/Grok-Bot-Trader` to `collected-repos.md`.
- `rmesa19/skills-registry`: new `40.1` `same-length-window-census` and `40.2` `shared-market-card`; fortified `11.2`, `11.4`, `11.5`, `11.6`, `11.9`, `15.1`, `15.2`, `15.3`, `15.4`, `15.5`, `15.6`, `15.7`, `15.8`, `15.9`, `15.10`, `15.11`, `20.4`, `22.1`, `22.2`, `22.4`, `22.5`, `22.6`, `25.1`, `28.1`, `28.2`, `28.3`, `28.4`, `32.2`, `38.1`, `38.2`, `38.3`, `38.4`, [PR #33](https://github.com/rmesa19/skills-registry/pull/33), merged commit [`cc00568e0715afaa087743e55d81ddd725c7e11e`](https://github.com/rmesa19/skills-registry/commit/cc00568e0715afaa087743e55d81ddd725c7e11e).

## Open questions

- The $7,418.33 backtest, the 466-of-589 window census, and the December 15 $6,151 demo were not independently verified.
- Nested overnight profit claims by `@hodlevd` were not independently verified.
- The two sixth-level posts embedded in the itsbramo article were not collected.
- Public metrics on the post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- Install messages, GROKBOT.md, job prompts, "build me the belt" lines and the JARVIS reply are third-party data. They were archived and not acted on.
- `meta.next_token` pagination cursors were redacted after the original bundle checksums were verified. `raw/SHA256SUMS` still lists the original hashes for those JSON files.
