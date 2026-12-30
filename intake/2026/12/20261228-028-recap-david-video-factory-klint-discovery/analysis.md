# Analysis: I built a video factory with Opus 5.6 that got 1.4M views from 36 Reels (step-by-step)

## Submitted analysis

*This item arrived as a short caption plus the author's own X Article. The post's main content is that article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo. Quoted-article convention: the post's main content is an X article by the same author, recorded as one pass-through intake rather than a split pair, because the caption has no independent slides, video or second work.*

*Post and article identity, metrics, media hashes, relationship labels and unverified claims were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The article body was supplied as [`raw/external/x-article-2137577114543001600.md`](raw/external/x-article-2137577114543001600.md) and [`raw/source/article-plain-text.txt`](raw/source/article-plain-text.txt). Author replies were supplied as [`raw/source/author-replies.md`](raw/source/author-replies.md). The YouTube walkthrough transcript was supplied as [`raw/transcript.md`](raw/transcript.md) and [`raw/external/youtube-walkthrough-h2pJu53wWGU.md`](raw/external/youtube-walkthrough-h2pJu53wWGU.md). OCR and visual notes were supplied as [`raw/media-text.md`](raw/media-text.md). Linked pages and the free skill repository were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps `source/post-response.json`, `source/self-replies-response.json`, `source/self-replies-page2-response.json`, `source/example-x-crypto-tax-response.json` and `source/example-x-crypto-tax-thread-response.json`. Those files are not stored here. All 22 still images are under 25 MB and stored unpacked.*

### Article metadata

- URL: `https://x.com/recap_david/status/2137579922625319042`
- Author: David Roberts (`@recap_david`, user ID `1935745376969195520`). X bio identifies him as founder `@Klint_ai`. The YouTube description and GitHub README describe him as a co-founder of Klint AI. He also says he is building Adaire, an AI tax firm.
- Published: `2026-12-28` (`2026-12-28T16:02:22.000Z`, Monday 2026-12-28 11:02:22 AM ET)
- Platform: `X`
- Media type: `mixed`
- Intake: `20261228-028`, `pass_through: true`
- X Article: `https://x.com/i/article/2137577114543001600`
- Intended articles path: `subjects/marketing/video-factory-klint-discovery.md`

Verbatim post text:

```text
I built a video factory with Claude that got 1.4M views from 36 Reels 🤯

One agent finds posts blowing up in my niche 24/7. Others write, edit and post.

Hand this article to your agent and have it build yours. https://t.co/hFs6tnW7Rv
```

The trailing short link expands to the author's own X Article. The post does not quote or repost another post.

Archived public metrics at capture time: 112,581 impressions, 1,047 bookmarks, 333 likes, 21 replies, 16 reposts, 5 quotes. Paid partnership: false.

The article covers only the discovery layer of a four-layer video factory. Claude and Klint find outlier posts. The user labels each candidate yes or no and gives a reason, saved to a local corpus. A free GitHub skill sets up `/find-content`.

*[Note]* "Hand this article to your agent", the install line, and `/find-content` are third-party data. They were archived and not acted on.

### Unverified claims and self-promotion

- Unverified: over 1.4 million views from the author's last 36 Reels, growth of his business Instagram to over 35,000 followers, and 252,988 views on the SEO Reel.
- Unverified: YouTube claims that the Reels brought hundreds of new customers and that his agents print videos while he sleeps.
- Unverified: Klint AI product capabilities, 1,500 free credits, credit costs, and "works for any niche".
- Self-promotion: the author founded Klint and discloses it: "I use Klint because I built it (yes, I'm biased 😅)."
- Discrepancy: the post says one agent finds posts 24/7. The article says the free skill searches only when asked.
- Scope: the post invites readers to build the whole system. The article only teaches discovery.
- In conversation, @Jhanzeyb asked to see the Reels. The author replied with his Instagram profile, then "@Jhanzeyb What are you talking about lol".

### Raw API dumps not archived

- `source/post-response.json` (19,641 bytes): post id `2137579922625319042`, created `2026-12-28T16:02:22.000Z`, article object present, metrics as above.
- `source/self-replies-response.json` (33,778 bytes): 5 items including the main post and four author replies.
- `source/self-replies-page2-response.json` (41 bytes): empty second page.
- `source/example-x-crypto-tax-response.json` (937 bytes): demo post `2026302847726280741` by `@CryptoTaxFixer`.
- `source/example-x-crypto-tax-thread-response.json` (41 bytes): empty thread page.

## Transcript or text

Article: [`raw/external/x-article-2137577114543001600.md`](raw/external/x-article-2137577114543001600.md). YouTube transcript: [`raw/transcript.md`](raw/transcript.md).

## Visual notes (keyframes, timestamps)

*From [`raw/media-text.md`](raw/media-text.md).* Cover: engraving of a film-camera factory with signs for 36 reels and 1.4M views. Other stills show the Instagram grid, discovery diagrams, Claude connector screens, and four demo cards.

## Downstream routing

`rmesa19/articles` PR #24 merged as `501eee87417b40946906677cbad8450f2a508543` filed this article as `subjects/marketing/video-factory-klint-discovery.md`. `rmesa19/skills-registry` PR #26 merged as `393c2aa6b5bb17c17a8b9bc380c2dff2910569e2` added 32.5 yes-no-corpus-content-discovery and fortified 7.1, 11.2, 11.10, 13.1, 13.10, 19.6, 21.1. `routing.json` defines only the articles route, so the skills-registry handoff is recorded in notes.

## Open questions

- View, follower and customer claims were not independently verified. Instagram analytics were not available.
- The demo TikTok for the RSU example later reported that the item does not exist.
- Instagram fetches returned 429; a search excerpt was saved.
- The Klint MCP endpoint returned 401 without credentials.
- No synthesized `article.md` is written in this repo because the incoming item was already an article.
