# Analysis: Build a 24/7 AI Trading Team for Crypto or Stocks

## Submitted analysis

*This item arrived as a finished X Article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo. Quoted-article convention: a post quoting a separate X article is recorded as its own pass-through intake with the next id, matching `20270101-001`/`002`/`003`. `rmesa19/articles` filed this quoted article as its own path.*

*Article identity, reconstruction notes, media hashes and the capture inventory were supplied in [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json), [`raw/quoted/2138647387656659099-article.md`](raw/quoted/2138647387656659099-article.md) and [`raw/quoted/2138647387656659099-article-plain.txt`](raw/quoted/2138647387656659099-article-plain.txt). OCR and visual notes were supplied as [`raw/media-text.md`](raw/media-text.md). Embedded posts were supplied as [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md). Nested other-author articles were copied here so this intake can be read without opening the companion folders; those articles are archived as pass-through intakes `20270101-007` and `20270101-008`. Linked pages were supplied under [`raw/external/`](raw/external/). Raw API dumps are stored on the quoting-post intake `20270101-005` under `raw/`, not here. After checksum verification, `meta.next_token` values on that intake were replaced with `[redacted-x-pagination-token]`. The ingesting agent re-checked archived files against the inventory, confirmed SHA-256 hashes, viewed the cover and the 304-trades chart, and sampled frames from the December 15 demo video.*

### Article metadata

- Quoted post URL: `https://x.com/0xZayaaa/status/2138647387656659099`
- X Article: `https://x.com/i/article/2138642048215322624`
- Article ID: `2138642048215322624`
- Author: zaya (`@0xZayaaa`, user ID `2118361185913282560`)
- Published: `2026-12-31` (`2026-12-31T14:44:06.000Z`, Thursday 2026-12-31 9:44:06 AM ET)
- Platform: `X`
- Media type: `mixed` (article text, cover, 8 inline images, a December 15 embed with video, and nested articles)
- Intake: `20270101-006`, `pass_through: true`
- Relationship: `[article quoted in post]` by `https://x.com/0xZayaaa/status/2139056046807150834` (intake `20270101-005`)
- Nested relationships: hodlevd article archived as intake `20270101-007`; itsbramo article archived as intake `20270101-008`
- Intended articles path: `subjects/trading/zaya-24-7-ai-trading-team-crypto-or-stocks.md`

The article's own title is **"Build a 24/7 AI Trading Team for Crypto or Stocks"**. It describes a five-bot paper-trading team: SCOUT, DOUBT, SIZE, EXIT and DIARY. All five share a market card, with ready-made cards for Solana memecoins, crypto perpetual futures and US stocks. The article contains 15 code blocks with prompts, rules, market cards, schedules and a test prompt.

Paid partnership flag on X: false.

The later quote post that submitted this article is intake `20270101-005`. That post is a four-rules caption plus a Coinbase backtest video. The two works share an author and a Grok Bot trading claim. They are not the same workflow.

*[Note]* The setup prompts, house rules, market cards, schedules, missing-data test, "Remember this as your job" lines and Telegram invitation are third-party instructions. They are archived as quoted text and were not acted on.

*[Note]* The article's tests are unverified. Images label the desk chat as an example, the settings screen as redrawn, and one trade chart as "real 1h candles, rules run as plain code, no real order". The 304-trade futures replay lost money slightly even at 1% risk: $10,000 became $9,605. The $150 → $9,304 run used 20x the account although the futures card allows 3x. The author notes survivorship bias in the stock test and says the six memecoins that passed screening were not tested for profit. The article says the futures replay ran the funding rules as plain code; the chart footer says funding was not included.

*[Note]* The December 15 embed claims $42 → $6,151. Its video is labeled demo. That post is covered on intake `20270101-005`.

### Cover and inline media

[`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg): 282,323 bytes, 2500×1000, SHA-256 `c08a46fc40eda819abc732702bb14e80f545ea3c230aa72c4d367d0958d5cf09`. Dark illustrated cover. **24/7 TRADING TEAM**, **GROK + ASTRA + OPUS**, **FULL GUIDE 2027**. Seats labeled SCOUT, DOUBT, SIZE, EXIT, DIARY.

The 8 inline images are archived under [`raw/post-media/`](raw/post-media/). The December 15 video was 26,882,514 bytes and was packed into [`raw/encoded/`](raw/encoded/). `python3 scripts/unpack_media.py … --verify-only` printed OK.

## Transcript or text

Article body: [`raw/quoted/2138647387656659099-article.md`](raw/quoted/2138647387656659099-article.md). Plain text from X: [`raw/quoted/2138647387656659099-article-plain.txt`](raw/quoted/2138647387656659099-article-plain.txt).

Embedded posts: [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md).

There is no speech transcript. The videos have audio tracks with no real speech. See [`raw/transcript.md`](raw/transcript.md). On-screen text is in [`raw/media-text.md`](raw/media-text.md).

## Visual notes (keyframes, timestamps)

*From [`raw/media-text.md`](raw/media-text.md) and the archived media, confirmed by viewing the cover, the 304-trades chart, and sampled December 15 frames.* The cover is a five-bot title card. Image 6 is the 304-trades sizing chart: $9,605 at 1% risk, $2,666 at 5% risk, $0.32 at 10x every trade; footer says funding was not included. The December 15 video is labeled **start 42.18 USDT · demo**.

## Downstream routing

`rmesa19/articles` PR #32 merged as `8fa90881d6e314339aa9b5d59083d785b85e35c7` filed this quoted article as `subjects/trading/zaya-24-7-ai-trading-team-crypto-or-stocks.md`, filed the quoting post separately as `subjects/trading/zaya-four-rules-grok-bot-trader.md`, and filed the nested other-author articles as `subjects/trading/hodlevd-everything-you-need-to-trade-with-grok.md` and `subjects/trading/itsbramo-stop-paying-for-trading-bot-courses.md`. That change also added `roan-maverick/Grok-Bot-Trader` to `collected-repos.md`. `rmesa19/skills-registry` PR #33 merged as `cc00568e0715afaa087743e55d81ddd725c7e11e` added 40.1 `same-length-window-census` and 40.2 `shared-market-card`, and fortified 11.2, 11.4, 11.5, 11.6, 11.9, 15.1–15.11, 20.4, 22.1, 22.2, 22.4–22.6, 25.1, 28.1–28.4, 32.2, 38.1–38.4. `routing.json` defines only the articles route, so the skills-registry handoff is recorded in notes. Skills extracted from the quoting post and this article are also recorded on intake `20270101-005`.

## Open questions

- The article's tests, including 304 futures trades and the $150 to $9,304 run, were not independently verified. Paper results are not live results.
- The December 15 $6,151 demo was not independently verified.
- No synthesized `article.md` is written in this repo because the incoming item was already an article.
- Raw API dumps were archived on intake `20270101-005`, not here. `meta.next_token` values on that intake were redacted after checksum verification.
