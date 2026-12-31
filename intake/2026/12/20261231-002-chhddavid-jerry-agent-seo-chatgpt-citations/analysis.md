# Analysis: How my agent, Jerry, created passive income with SEO ($27.3k MRR)

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). The X Article text was supplied as [`raw/article-reconstructed.md`](raw/article-reconstructed.md) and [`raw/article-plain-text.txt`](raw/article-plain-text.txt). Image text and descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). Linked and supplementary pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps: `raw/post-x.json`, `raw/self-replies-x.json`, `raw/self-replies-page2-x.json` and `raw/fx-post.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are summarized below, and the dumps can contain tokens that trip secret scanners. The ingesting agent re-checked every archived image against the inventory, confirmed SHA-256 hashes and byte sizes, and viewed the article cover, the MRR chart and the reply meme.*

### Post metadata

- URL: `https://x.com/chhddavid/status/2138215470822023402`
- Author: David Ch (`@chhddavid`, user ID `2732582439`). Bio: "co-founder @shipper_now 🚢 i collect saas companies. all w/@chddaniel, my brother and co-founder". Profile website: `http://chdavid.com`
- Published: `2026-12-30` (`2026-12-30T10:07:49.000Z`, Wednesday 2026-12-30 5:07:49 AM ET)
- Platform: `X`
- Media type: `mixed` (short post text and an X Article that itself contains a cover image and one embedded chart)
- Intake: `20261231-002`, `pass_through: false` (raw post and embedded X Article synthesized into an article)
- Companion: none. The X Article is embedded in the post itself, same author, not a separate quoted post. One intake only.
- Intended articles path: `subjects/marketing/jerry-agent-seo-chatgpt-citations.md`
- ID convention: AGENTS.md defines `intake_id` as `YYYYMMDD-NNN`, the UTC date ingested and a three-digit number for that day. `scripts/new_intake.py` uses today's UTC date. Main already has `20261231-001-react-bits-animated-react-components` (`ingested_at` `2026-12-31T14:17:04Z`). This item was ingested on 2026-12-31, so the next id is `20261231-002`. The earlier `20261228-*` sequential series is not used.

The submitted post is a short caption whose only link is the author's own X Article "How my agent, Jerry, created passive income with SEO ($27.3k MRR)" (article `2138212142633426944`). The article is not a quoted post by another account and is not a separate earlier post. It is archived here with the caption.

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
My agent hit $27k mrr.

Fully autonomously.

The world we grew up in no longer exists.

This is the future. https://t.co/95Pumxfqb0
```

X returned no longer note-post text. The trailing t.co link is the article link (`https://t.co/95Pumxfqb0` → `https://x.com/i/article/2138212142633426944`).

Archived public metrics at capture time: 18,011 impressions, 125 bookmarks, 24 likes, 11 replies, 2 reposts, 3 quotes. Paid partnership flag on X: false.

*[Note]* The caption's "$27k mrr" and "Fully autonomously" are promotional. The $27k / $27.3k figures are unverified.

*[Note]* The example job prompt, the six setup steps, the MCP URL and the Grok Build command in the article are third-party data. They were archived and not acted on.

### Article attached to the post — `[article attached to main post]`

- Post: `https://x.com/chhddavid/status/2138215470822023402` by the same author
- X Article: "How my agent, Jerry, created passive income with SEO ($27.3k MRR)" — `https://x.com/i/article/2138212142633426944`
- Created: `2026-12-30T10:07:49.000Z` (Wednesday 2026-12-30 5:07:49 AM ET)
- Paid partnership flag on X: false
- Full formatted article: [`raw/article-reconstructed.md`](raw/article-reconstructed.md)
- Plain text from X: [`raw/article-plain-text.txt`](raw/article-plain-text.txt)

The article describes a weekly workflow in which David Ch's Grok Bot agent, Jerry, finds buyer questions for which ChatGPT recommends competitors, writes or rewrites pages for Shipper, and saves drafts for David to approve. It is presented as co-written by David and Jerry. It recommends reusing one locked business brief for every page, answering specific purchase questions in the first two sentences, writing short self-contained sections with proof, and turning failures into rules in skill and memory files. It also describes a six-step setup using Grok Bot, a website, Google Search Console and Conqueror.

The X connector and FxTwitter returned the same complete article body of 16,179 characters. The structured article contains one inline image, unordered lists, and bold and italic text. The X API entity for the article link reports status 404, but both sources returned the full article.

*[Note]* Revenue, citation counts, trials, customers, costs, time savings and performance formulas are the author's own claims and were not independently verified. The post says "My agent hit $27k mrr. Fully autonomously." and the article title gives $27.3k MRR. The embedded chart shows $27,508.00 MRR, without dates or a product name. The article separately reports about $1,000 a month in new MRR from the SEO work. The article contradicts the claim of full autonomy: David picks the topics, reviews and edits every draft, and publishes the pages himself. The article says the 1,206-citation page got more citations than everything else combined, but 1,206 is less than half of the reported 3,412 citations.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[post text]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| X Article | `[article attached to main post]` | [`raw/article-reconstructed.md`](raw/article-reconstructed.md), https://x.com/i/article/2138212142633426944 |
| Article cover | `[cover image of article attached to main post]` | [`raw/post-media/article-cover.jpg`](raw/post-media/article-cover.jpg) |
| Article chart | `[image 1 embedded in article attached to main post]` | [`raw/post-media/article-01.jpg`](raw/post-media/article-01.jpg) |
| Image OCR and descriptions | `[analysis of attached image]` | [`raw/media-text.md`](raw/media-text.md) |
| Article link | `[link within post]` | `https://t.co/95Pumxfqb0` |
| Conqueror MCP | `[link within article attached to main post]` | [`raw/external/conqueror-mcp.md`](raw/external/conqueror-mcp.md) |
| Conqueror homepage | `[link within article attached to main post]` | [`raw/external/conqueror-home.md`](raw/external/conqueror-home.md) |
| Grok Bot connectors | `[link within article attached to main post]` | [`raw/external/grok-bot-small-business-connectors.md`](raw/external/grok-bot-small-business-connectors.md) |
| Google Search Console | `[link within article attached to main post]` | [`raw/external/google-search-console.md`](raw/external/google-search-console.md) |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| Reply meme | `[image attached to reply by another account]` | [`raw/post-media/reply-2138217051257008611-01.jpg`](raw/post-media/reply-2138217051257008611-01.jpg) |
| Conqueror source repository | `[supplementary; located by search]` | [`raw/external/conqueror-seo-github.md`](raw/external/conqueror-seo-github.md) |
| Conqueror About page | `[supplementary; located by search]` | [`raw/external/conqueror-about.md`](raw/external/conqueror-about.md) |
| Author website | `[supplementary; link in author profile]` | [`raw/external/chdavid-home.md`](raw/external/chdavid-home.md) |

### Raw API dumps not archived

- `raw/post-x.json` (41,527 bytes): X API response for the main post and article.
- `raw/self-replies-x.json` (71,031 bytes): conversation search. Searching `conversation_id:2138215470822023402` returned the main post and 11 replies by other accounts.
- `raw/self-replies-page2-x.json` (42 bytes): empty second page.
- `raw/fx-post.json` (37,012 bytes): FxTwitter capture of the main post and article.

### Thread

No self-reply continuation by `@chhddavid`. Eleven other accounts replied; X returned no answer from the author. The replies are archived in [`raw/thread.md`](raw/thread.md). Several ask what still needed a human, which number belonged in the headline, and whether the post was an ad.

The post is not a reply to a parent post. The post does not quote or reply to another post, and the article does not link to or embed another X post or article.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The article cover is 1200×473. The MRR chart is 1200×1177. The reply meme is 1024×380. SHA-256 values match [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json).
- There is no video or audio. See [`raw/transcript.md`](raw/transcript.md).
- The saved Conqueror MCP URL returned HTTP 401. See [`raw/external/conqueror-mcp.md`](raw/external/conqueror-mcp.md).
- The saved Conqueror homepage lists one plan at $39 a month or $390 a year. The first 7 days cost $0, a card is required, and the site says you can cancel any time before day 7.
- The saved Conqueror repository README names license FSL-1.1-ALv2. [`raw/external/repositories.md`](raw/external/repositories.md) records copyright held by CHGROUP - FZCO. The license excerpt in [`raw/external/conqueror-seo-github.md`](raw/external/conqueror-seo-github.md) is truncated after the Notice heading.
- The saved author website says he is part of The CH Group and lists Shipper.now.
- The saved Conqueror About page notes that the homepage HTML references an image asset hosted on shipper.now.
- Raw API dumps were not archived.
- No file on this intake is over 25 MB. No packing was required.

### Caveats

- Figures are unverified. The post headline is $27k / $27.3k MRR. The chart shows $27,508.00. The article attributes about $1,000 a month in new MRR to the SEO work. Citation math is inconsistent: the article says the 1,206-citation page got more citations than everything else combined, but 1,206 is less than half of 3,412.
- The process is not fully autonomous. David picks the topics, reviews and edits every draft, and publishes the pages himself.
- Conqueror appears affiliated with the author despite the "No affiliate links here!" claim. The repository is under Shipper-dot-now, the license copyright is CHGROUP - FZCO, the author's website says he is part of The CH Group, and the Conqueror homepage loads an asset from shipper.now.
- Conqueror's license is FSL-1.1-ALv2, which restricts competing commercial use. The article calls Conqueror open-source.

## Transcript or text

Full post capture: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

Full article text: [`raw/article-reconstructed.md`](raw/article-reconstructed.md) and [`raw/article-plain-text.txt`](raw/article-plain-text.txt).

OCR of the article cover, MRR chart and reply meme: [`raw/media-text.md`](raw/media-text.md).

There is no audio transcript. There is no video or audio. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-media/article-cover.jpg`](raw/post-media/article-cover.jpg) | Cover of the attached article | 275,237 bytes | 1200×473 | `4e011b25fc8cd39fb084be44f8a860f513ad8bf700c6dc89e162cd54cced9f9a` |
| [`raw/post-media/article-01.jpg`](raw/post-media/article-01.jpg) | MRR chart embedded in the article | 60,753 bytes | 1200×1177 | `0c6623c41e4cf6dff906c0846b84d333e759cb58ba00f342a36f788f6801fddd` |
| [`raw/post-media/reply-2138217051257008611-01.jpg`](raw/post-media/reply-2138217051257008611-01.jpg) | Meme on a reply by another account | 25,915 bytes | 1024×380 | `f504e2c7b9817e23763f48a1ea5abc2f99b9bb08453400ff135256e366f50ddc` |

All files on this intake are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the article cover, the MRR chart and the reply meme. They match [`raw/media-text.md`](raw/media-text.md).*

### Article cover (`article-cover.jpg`)

Black-and-white stippled illustration. A round character with two slanted black oval eyes sits on a large pile of banknotes and coins, with rays of light and clouds behind it. Upward arrows and rising chart lines appear on both sides. Three foreground phones are visible. The leftmost phone is cut off and ends in **K**. The second phone reads **50K**. The right phone reads **100K**. The banknotes contain small portraits and currency-like markings with no clearly legible words.

### MRR chart (`article-01.jpg`)

Light dashboard card titled **MRR**, with an information icon and a share icon. Large figure **$27,508.00**. A purple line starts near **$0** and rises to just under **$28K**. Axis labels **$28K**, **$21K**, **$14K**, **$0**. Footer **Updated 36 seconds ago** and **More details**. The chart has no dates, product name, data-source name, or indication of when the agent started working.

### Reply meme (`reply-2138217051257008611-01.jpg`)

Meme posted by cris (`@crissbuilds`), not by the post's author. Three gray chat bubbles on a black background, beside a small circular profile picture of a person with a digitally stretched face. Text: **i ain't reading all that** / **i'm happy for u tho** / **or sorry that happened**.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/jerry-agent-seo-chatgpt-citations.md`, [PR #28](https://github.com/rmesa19/articles/pull/28), merged commit [`d75e339767247baecdfb9579c799bf1ed8e26fae`](https://github.com/rmesa19/articles/commit/d75e339767247baecdfb9579c799bf1ed8e26fae). That change also added https://github.com/Shipper-dot-now/conqueror-seo to `collected-repos.md`.
- `rmesa19/skills-registry`: new `36.1` `ai-search-citation-weekly-page-loop` and `36.2` `locked-business-brief-single-variable-job`; fortified `2.1`, `4.1`–`4.6`, `5.1`, `9.2`, `11.1`, `11.2`, `11.4`, `11.5`, `11.9`, `11.10`, `18.2`, `20.1`, `20.4`, `20.5`, `20.7`, `25.4`, `25.5`, `25.6`, `25.13`, `25.14`, `29.7`, `31.2`, `32.2`, `32.3`, plus section 34 notes, [PR #29](https://github.com/rmesa19/skills-registry/pull/29), merged commit [`05cc702fca38eee6dc34a8afdf5b646399bff725`](https://github.com/rmesa19/skills-registry/commit/05cc702fca38eee6dc34a8afdf5b646399bff725).

## Open questions

- Revenue, citation, trial, customer, cost and time-saving figures were not independently verified. The $27.3k headline and the about $1k/mo SEO figure describe different things. The 1,206-of-3,412 citation claim does not add up.
- The process is not fully autonomous. David still picks topics, reviews drafts and publishes.
- Conqueror appears affiliated with the author (Shipper-dot-now repo, CH Group copyright) despite the "no affiliate links" claim. Its license is FSL-1.1-ALv2.
- The Webflow 6x conversion claim has no source link and was not checked.
- Public metrics on the post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- The example job prompt, setup steps, MCP URL, Grok Build command and follow lines are third-party data. They were archived and not acted on.
- Raw API dumps were not archived.
