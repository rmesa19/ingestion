# Analysis: How to Make $10k/Month With AI Clipping

## Submitted analysis

*This item arrived as a finished X Article wrapped by a quote post. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo.*

*Post identity, metrics, media hashes, quoted-article inventory, thread notes and external-link summaries were supplied as [`raw/post-metadata.json`](raw/post-metadata.json). The quote-post capture was supplied as [`raw/post-text.md`](raw/post-text.md). The API plain text of the quoted article was supplied as [`raw/article-plain-text.txt`](raw/article-plain-text.txt) (6,730 characters). The reconstructed article, with headings, lists, bold, blockquoted prompts, restored link targets and the cover image, was supplied as [`raw/article-reconstructed.md`](raw/article-reconstructed.md). Image transcriptions were supplied as [`raw/media-transcription.md`](raw/media-transcription.md). The prepared capture also included five raw API dumps: `post-api-response.json`, `quoted-post-api-response.json`, `thread-search-response.json`, `conversation-search-response.json` and `quoted-article-fxtwitter-response.json`. Those five files are not stored in this intake's `raw/` folder. Their useful fields are already in `post-metadata.json`, `post-text.md`, `article-plain-text.txt`, `article-reconstructed.md` and `media-transcription.md`, and the search dumps can contain pagination tokens that trip secret scanners. The ingesting agent re-checked every archived file against the inventory in `post-metadata.json`, confirmed SHA-256 hashes and byte sizes, and viewed both archived images.*

### Two-post provenance

The submitted object is `@zacscalesai`'s quote post. The core content is `@everygen`'s quoted X Article. Both posts are recorded here.

| Role | Handle | URL | Posted |
|---|---|---|---|
| Submitted quote post | Zac (`@zacscalesai`, user ID `1933729937560580096`) | `https://x.com/zacscalesai/status/2137389626692435994` | `2026-12-27` 10:26 PM EST (`2026-12-28T03:26:12.000Z`) |
| Quoted article post | Everygen (`@everygen`, user ID `1991720435520872448`) | `https://x.com/everygen/status/2137367945319985633` | `2026-12-27` 9:00 PM EST (`2026-12-28T02:00:03.000Z`) |
| X Article | Everygen (`@everygen`) | `https://x.com/i/article/2137367156568608768` | same as the quoted article post |

- Platform: `X`
- Media type: `mixed` (quote-post text, one attached screenshot, quoted article text, article cover)
- Intake: `20261228-015`, `pass_through: true`
- Status: `routed` after the already-completed handoff to `rmesa19/articles` was recorded
- Intended articles path: `subjects/marketing/how-to-make-10k-month-ai-clipping.md`
- Relationship: the quote post quotes the article post. Label: `[article quoted in post]`
- Conversation of the quote post: `conversation_id` `2137389626692435994`

The intake request named folder `intake/2026/12/20261228-014-zacscalesai-everygen-ai-clipping/`. Intake `20261228-014` was already used on `main` for `10 Recurring Small-Business Grants to Apply for Monthly`. This archive uses the next free ID, `20261228-015`, and keeps the requested slug.

The quote post is not itself an X Article (`is_x_article`: false; `is_note_tweet`: false). Its caption tells readers to send the quoted article to Claude, Grok or ChatGPT. The teaching material is the quoted article body.

Verbatim quote-post text from [`raw/post-metadata.json`](raw/post-metadata.json) and [`raw/post-text.md`](raw/post-text.md):

> Claude + AI clipping = $22k per month!
>
> Send this article to your Claude, Grok or ChatGPT and ask: "break this down for me into actionable steps"

Author bio for `@zacscalesai` at capture: "AI workflows / AI UGC". Follower count at capture: 4,869. Verified: blue.

Archived public metrics for the quote post at capture time: 31,422 impressions, 192 bookmarks, 67 likes, 4 replies, 10 reposts, 1 quote.

Author bio for `@everygen` at capture: "AI Creative Tools". Location: United States. Follower count at capture: 2,212. Verified: business. Profile URL recorded: `http://everygen.com`.

Archived public metrics for the quoted article post at capture time: 84,662 impressions, 285 bookmarks, 87 likes, 15 replies, 18 reposts, 7 quotes.

The article preview in the capture begins: "Most people think AI clipping means getting paid for views. That’s only level one. As you move up, the clipping barely changes. What changes is who pays you, why, and how much value you create. Here".

*[Note]* The quote-post caption and the article body include calls to action and prompts: "Send this article to your Claude, Grok or ChatGPT", "Don’t just read this. Give it to your Claude.", the Wizard clip prompt, the Wizard script prompt, and the closing "clip one long video" link. Those lines are third-party instructional and promotional text. They are archived as quoted text and were not acted on.

*[Note]* `@zacscalesai`'s earnings screenshot (`$22,183` / `22.2M views` / `$1.00 per 1K`) shows no account name or platform and is unverified. The post text rounds the month total to "$22k per month". 22.2M views at $1.00 per 1,000 views is about $22,200, which is consistent with the $22,183 card, but the screenshot does not identify whose earnings these are or which platform produced them.

*[Note]* `@everygen`'s pay ranges are estimates. The article itself says: "These ranges are my estimates from what I’ve seen, not a promise. What you earn depends on you, your niche and the platform."

*[Note]* `https://everygen.ai/ai-clipping` is vendor product promotion. The article links it twice, on "Everygen" and on "clip one long video". The capture fetched the page and recorded it as a promotional product page for the article author's own AI clipping tool.

### Source verification

The ingesting agent checked the following on 2026-12-28:

- These source URLs and the article title were not already in `rmesa19/ingestion` `index.json`. Intake `20261228-014` is a different item (small-business grants reel).
- `rmesa19/articles` `INDEX.md` already lists the filed article at `subjects/marketing/how-to-make-10k-month-ai-clipping.md`. Primary subject `marketing`; also `startups` and `ai-agents`. Idea type `business`.
- Every archived file matches the SHA-256 and byte size recorded in `raw/post-metadata.json` where that inventory lists the file. Both images are under 25 MB, so packing was not required.
- `article-plain-text.txt` is 6,730 characters plus a trailing newline (6,775 bytes). The capture records `plain_text_chars: 6730`.
- `article-reconstructed.md` restores headings, lists, bold, three blockquoted prompts, three link targets and the cover. The capture records `code_block_count: 0` and `inline_media_count: 0`.
- `rmesa19/articles` PR #18 is merged. Merge commit `4136696cc2608a060e29bc49fa6a5fa56b21dccb` adds the article and the two images.
- `rmesa19/skills-registry` PR #20 is merged. Merge commit `9a527972ced8396aad32a751510bf4e398909897` fortifies `13.3`, `13.6` and `19.1`, adds notes on `5.1`, `7.1`, `7.5` and `10.4`, and adds Section 27 (`27.1`–`27.4`).

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Quote-post body | `[post text]` | [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json) `post_text` |
| Capture JSON | `[post text]` plus inventory | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Earnings screenshot | `[image attached to post]` | [`raw/01-post-HamIFNlbAAAZdM5.png`](raw/01-post-HamIFNlbAAAZdM5.png) |
| Image transcriptions | `[analysis of attached image]` | [`raw/media-transcription.md`](raw/media-transcription.md) |
| Quoted X Article | `[article quoted in post]` | [`raw/article-reconstructed.md`](raw/article-reconstructed.md) and [`raw/article-plain-text.txt`](raw/article-plain-text.txt) |
| Article cover | `[image attached to quoted article]` | [`raw/article-media/cover-Hal0zfNbgAACw6j.jpg`](raw/article-media/cover-Hal0zfNbgAACw6j.jpg) |
| Photo short link in quote post | `[link within post]` | `https://t.co/2C4akGUINk` expanding to `https://x.com/zacscalesai/status/2137389626692435994/photo/1` |
| Quoted-post short link | `[link within post]` | `https://t.co/lH0vDrq9Sc` expanding to `https://twitter.com/everygen/status/2137367945319985633` |
| Quoted article post | `[article quoted in post]` | `https://x.com/everygen/status/2137367945319985633` |
| X Article URL | `[article quoted in post]` | `https://x.com/i/article/2137367156568608768` |
| Content Rewards | `[link within quoted article]` | `https://contentrewards.com/` |
| Everygen clipping page | `[link within quoted article]` | `https://everygen.ai/ai-clipping` (linked twice) |
| Replies by other accounts | `[reply in thread]` | five replies listed below; none by `@zacscalesai` |

### Thread context

No self-reply thread by `@zacscalesai` in this conversation. The capture searched `conversation_id:2137389626692435994 from:zacscalesai` and found only the primary post. The whole conversation returned 6 posts: the primary post plus 5 replies, none by `@zacscalesai`.

| Reply | Author | Posted | Text |
|---|---|---|---|
| `2137391325192638891` | `@xanderscalesai` | `2026-12-28T03:32:57.000Z` | `@zacscalesai ts is insane` |
| `2137392139055378880` | `@samgrowthai` | `2026-12-28T03:36:11.000Z` | `@zacscalesai ai clipping is THE next big wave` |
| `2137417541114875970` | `@Lbabbit03` | `2026-12-28T05:17:07.000Z` | `@zacscalesai Is this legit? @grok` |
| `2137417669917749395` | `@grok` | `2026-12-28T05:17:38.000Z` | reply to `@Lbabbit03`; capture notes the API truncated the text. Not source content. |
| `2137425594753462279` | `@toniscalesai` | `2026-12-28T05:49:07.000Z` | `@zacscalesai wild frrrr` |

`@zacscalesai` did reply once under the quoted Everygen article itself (post `2137369842818879608`, "@everygen sauceeeee" plus a link/image). That reply is not in this post's conversation, was not fetched in full, and is not a self-reply thread. It is not archived here.

The capture also records 0 author self-replies in the quoted article conversation.

### External links

| Label | URL | Capture summary |
|---|---|---|
| Content Rewards | `https://contentrewards.com/` | Named in the quoted article as the Level-1 campaign platform. Public page describes a marketplace where businesses launch clipping/UGC campaigns and creators are paid by CPM, retainer, per post or prize pool, with bot-checked views. Context only. |
| Everygen AI clipping | `https://everygen.ai/ai-clipping` | Product page for the article author's own AI clipping tool. Promotional: paste a podcast/stream/long-video link, up to 16 clips of 15-90 seconds scored for hook, flow and value, 9:16 with captions, 12 credits per 30 minutes searched. Vendor product promotion. |

## Transcript or text

Complete plain-text capture of the X Article: [`raw/article-plain-text.txt`](raw/article-plain-text.txt) (6,730 characters, 6,775 bytes). The API plain text flattens structure. The reconstructed body, with headings, lists, bold, blockquotes, link targets and the cover restored from the public article content blocks, is [`raw/article-reconstructed.md`](raw/article-reconstructed.md). The quote-post capture is [`raw/post-text.md`](raw/post-text.md).

The full article body is **not** duplicated in this `analysis.md`. Processing happens in `rmesa19/articles` from the files in `raw/`.

### Article structure

The article opens with the three-level pay ladder, the author's estimate disclaimer, and a Claude prompt. Then:

1. What AI changed
2. Level 1: Get paid for views
3. Level 2: Build a monthly clipping service
4. Level 3: Sell strategy, not clips
5. Where to start

### Key frameworks

These are the author's named methods, kept as a map of the archived text. Numbers are author-stated estimates.

- **Three levels.** Level 1: get paid for views, $1 to $3 per 1,000 views. Level 2: monthly clipping service, $500 to $3,000 a month per client. Level 3: sell strategy, $5,000 to $10,000 a month per client.
- **Campaign pick.** A creator people already recognize; hours of footage that could go viral; easy requirements. Read the rules. The brand approves each clip. Many campaigns cap how much one clip can earn.
- **Hook rule.** Start on the strongest sentence, not the sentence before it.
- **Level-1 volume math as stated.** At $2 per 1,000 views, $2,000 a month takes a million views a month. If clips average 5,000 views, that is 200 clips.
- **Level-2 proof.** Use campaign views as proof, then sell a monthly fee for 30 to 60 clips. Outreach, a free sample clip, or a small fan page.
- **Level-2 math as stated.** Five clients at $2,000 each is $10,000 a month.
- **Level-3 strategy.** Start from the business questions, write the script with AI, check every claim before anyone records it.
- **Where to start.** Zero proof: paid campaigns. Got proof: monthly service. Got happy clients: strategy. Do not skip the skills each level needs.

The three blockquoted prompts, kept as posted in [`raw/article-reconstructed.md`](raw/article-reconstructed.md):

> Read this article and tell me which level I should start at, based on my skills, my free time and any proof I already have. Then give me one thing to do today.

> Clip the most viral moments from this podcast episode: [paste the podcast link]

> Script a reel for this business: [paste their website or channel link]. The goal is to get them more [customers, members or bookings].

### Media inventory

Both images are under 25 MB, so they stay unpacked in `raw/`. Packing was not required. Each SHA-256 and byte size below matches the archived file. The two image hashes also match `raw/post-metadata.json`. No video.

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-text.md`](raw/post-text.md) | Quote-post capture, quoted-article pointer and thread note | 1,805 bytes | — | `99cd779464b8793fad00554e4fe234ef53a920bf9d35f3a08b0d3a3fc3e0372f` |
| [`raw/article-plain-text.txt`](raw/article-plain-text.txt) | Full X Article plain text, 6,730 characters | 6,775 bytes | — | `d66c4b27ae83a7c16a94952ce75b47abc198020a1b7a21ffd1de10e0d3c4e237` |
| [`raw/article-reconstructed.md`](raw/article-reconstructed.md) | Article with structure, prompts, links and cover restored | 7,565 bytes | — | `ff527dcddb48f534428424a64f540f06bca00c052ff2241106a89f2b6bcfc61c` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture of both posts, metrics, media inventory, thread notes and external links | 12,398 bytes | — | `ef9fc8caf17e67ebf785b2de7a43d6b365da15d4f3ecbb9321c6b759c55dee94` |
| [`raw/media-transcription.md`](raw/media-transcription.md) | Transcription of both images and the three prompts | 3,271 bytes | — | `9ac4bceb4f9850d89d70e10feff4b787f505c818ba83eccc6f90d174f4ca35b3` |
| [`raw/01-post-HamIFNlbAAAZdM5.png`](raw/01-post-HamIFNlbAAAZdM5.png) | Earnings screenshot attached to the quote post | 32,879 bytes | 1304×952 PNG | `2c02c02bd051b39950a5785f2ea45b07bff1224073877103b5baba2f836ae9cd` |
| [`raw/article-media/cover-Hal0zfNbgAACw6j.jpg`](raw/article-media/cover-Hal0zfNbgAACw6j.jpg) | Quoted-article cover | 112,971 bytes | 2560×1024 JPEG | `7ec887be23dec7d130656551e16c7b65c614261713bd3131901c70ab861c33a4` |

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing both archived images. They match [`raw/media-transcription.md`](raw/media-transcription.md). There are no video timestamps.*

![Earnings dashboard screenshot attached to Zac's quote post: $22,183 earned, 22.2M views, $1.00 per 1,000 views](raw/01-post-HamIFNlbAAAZdM5.png)

A light-gray dashboard screenshot with three white rounded stat cards across the top and one large white chart card below. The cards read **Earned this month $22,183**, **Views this month 22.2M**, and **Earned per 1,000 views $1.00**. The chart is titled **Earnings per day**. The Y axis marks $0, $1K, $2K, $3K, $4K and $5K. The X axis marks Nov 1, Nov 5, Nov 9, Nov 13, Nov 17, Nov 21, Nov 25 and Nov 29. A blue line with a pale blue fill sits mostly on a low baseline around a few hundred dollars, with four sharp spikes: about $2.4K near Nov 5, about $1.7K near Nov 12, about $4.0K near Nov 20, and about $2.3K near Nov 27. Each spike drops back within about a day. The line ends near Nov 30 at roughly $500. Spike heights are read approximately from the axis; they are not labeled on the chart. No account name, platform logo, date-range label or watermark is visible.

What it adds: it is the visual `@zacscalesai` attached to the "$22k per month" caption. The screenshot shows no account name or platform and is unverified.

![Cover: ai clipping, with the Claude icon plus a video-clip icon](raw/article-media/cover-Hal0zfNbgAACw6j.jpg)

A wide banner on a near-black background. Top center title: **ai clipping**. "ai" is in bold white lowercase letters; "clipping" is in bold black lowercase letters inside a yellow rounded rectangle. Below, three elements in a row: the Claude app icon (a terracotta rounded square with a white radial starburst), a large white plus sign, and a white rounded-square icon containing a blue outlined rounded square with a blue play triangle and a blue vertical bar to its right. No other text.

What it adds: it is the article's title card. It pairs Claude with a clipping tool, matching the quote post's "Claude + AI clipping" framing. The article itself names Everygen and its assistant Wizard as the clipping tool.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes, as done in intakes `20261228-012` and `20261228-013`.*

- `rmesa19/articles`: `subjects/marketing/how-to-make-10k-month-ai-clipping.md`, [PR #18](https://github.com/rmesa19/articles/pull/18), merged commit [`4136696cc2608a060e29bc49fa6a5fa56b21dccb`](https://github.com/rmesa19/articles/commit/4136696cc2608a060e29bc49fa6a5fa56b21dccb). Primary subject `marketing`; also `startups` and `ai-agents`. Idea type `business`. The filed article keeps the quote-post caption, both images with written descriptions, the three-level ladder, the three prompts, and notes that the earnings screenshot is unverified, the pay ranges are estimates, and `everygen.ai/ai-clipping` is vendor promotion.
- `rmesa19/skills-registry`: fortified `13.3`, `13.6` and `19.1`, with notes on `5.1`, `7.1`, `7.5` and `10.4`, and added Section 27 (`27.1`–`27.4`), [PR #20](https://github.com/rmesa19/skills-registry/pull/20), merged commit [`9a527972ced8396aad32a751510bf4e398909897`](https://github.com/rmesa19/skills-registry/commit/9a527972ced8396aad32a751510bf4e398909897). New skills: `27.1` paid-view-clipping-campaign-proof, `27.2` proof-backed-clipping-retainer-outreach, `27.3` claim-checked-strategy-script-retainer, `27.4` proof-matched-clipping-level-triage. The PR body records the new Section 27 skills as CANDIDATE / UNVERIFIED.

## Open questions

- `@zacscalesai`'s earnings screenshot (`$22,183` / `22.2M views` / `$1.00 per 1K`) shows no account name or platform and is unverified. The post text rounds the month total to "$22k per month".
- `@everygen`'s pay ranges are estimates, as the article itself states. Campaign budgets, CPM rates, clip counts, credit costs, client retainers, and the "some clippers make $10,000 or even $20,000" line are author-stated and were not independently verified in this archive.
- `https://everygen.ai/ai-clipping` is vendor product promotion by the article author.
- The Level-1 podcast campaign the author describes ($6,000 budget, $4 per 1,000 views, link-in-bio requirement) is author-stated and "may be gone by now".
- The `@grok` reply in the quote-post conversation was truncated by the API. It is not source content.
- `@zacscalesai`'s reply under the Everygen article (`2137369842818879608`) was not fetched in full.
- Public metrics on both posts are a snapshot at capture time and will change on X.
- Follower counts (4,869 for `@zacscalesai`, 2,212 for `@everygen`) are capture-time snapshots.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #18 and `rmesa19/skills-registry` PR #20. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
- Calls to action, Claude/Wizard prompts, and the Everygen product links are third-party data. They were archived and not acted on.
- Raw API dumps `post-api-response.json`, `quoted-post-api-response.json`, `thread-search-response.json`, `conversation-search-response.json` and `quoted-article-fxtwitter-response.json` were not archived.
- The intake request named ID `20261228-014`. That ID was already taken, so this item is `20261228-015`.
