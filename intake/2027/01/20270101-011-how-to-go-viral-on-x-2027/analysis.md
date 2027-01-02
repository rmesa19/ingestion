# Analysis: How to go viral on X in 2027 and make a ridiculous amount of money.

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text and full X Article were supplied as [`raw/post.md`](raw/post.md). Image and GIF descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). The embedded same-author post was supplied as [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md); that post is archived as pass-through intake `20270101-012`. Linked pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps under the bundle's `raw/` folder. This request asked to copy everything into this intake's `raw/`. The dumps sit directly in `raw/` (for example [`raw/post-x.json`](raw/post-x.json)), matching intake `20270101-010` rather than a nested `raw/raw/` folder. After checksum verification, every `meta.next_token` pagination cursor in those dumps was replaced with `[redacted-x-pagination-token]`. [`raw/SHA256SUMS`](raw/SHA256SUMS) is the original bundle checksum file and was left unchanged, so the listed hashes for the five redacted JSON files refer to the original unredacted bundle. The ingesting agent verified the source bundle `SHA256SUMS` before copying, re-checked every archived media file against the inventory, viewed the cover, the six dashboards, the embedded analytics image, figure 19 and figure 24, and read the article, thread notes and supplementary pages.*

### Post metadata

- URL: `https://x.com/WritesToProfit/status/2137535103148659082`
- Author: Ryan (`@WritesToProfit`, user ID `1871149367609929728`). Bio: "The content engineer behind some big personal brands. / Writing about marketing, distribution and building businesses."
- Published: `2026-12-28` (`2026-12-28T13:04:16.000Z`, Monday 2026-12-28 8:04:16 AM ET)
- Platform: `X`
- Media type: `mixed` (short post text that is only a link, plus the author's own X Article, its cover, 25 inline images, and an embedded same-author post with one analytics image)
- Intake: `20270101-011`, `pass_through: false` (raw post and attached article synthesized into an article)
- Companion: embedded same-author post archived as pass-through intake `20270101-012`, relationship `[post embedded in article]`
- Intended articles path: `subjects/marketing/how-to-go-viral-on-x-2027.md`
- ID convention: AGENTS.md defines `intake_id` as `YYYYMMDD-NNN`, the UTC date ingested and a three-digit number for that day. Folder layout is `intake/<YYYY>/<MM>/`. This item was ingested on 2027-01-02 UTC. Main already had `20270101-001` through `20270101-010` under `intake/2027/01/`, and no `20270102-*` folder. This request named `20270101-011` and `20270101-012`.

The submitted post is not itself an X Article. It is a single t.co link to the same author's X Article "How to go viral on 𝕏 in 2027 and make a ridiculous amount of money." (article `2135613486084542464`). Because the post body is only that pointer, the article is the content of this intake.

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
https://t.co/7KdDqtelIj
```

The t.co link expands to `https://x.com/i/article/2135613486084542464` (`[main X Article]`). X reports status 404 for the article link entity, but both the X connector and FxTwitter returned the full article.

Archived public metrics at capture time: 205,386 impressions, 263 likes, 23 reposts, 32 replies, 18 quotes, 769 bookmarks. Paid partnership flag on X: not returned for the main post.

*[Note]* Ryan claims one faceless page hit "5.5M+" in its first 14 days, without naming the metric, and that he generated 95M+ views on X in the last 30 days across clients and faceless pages. The six unlabeled dashboards in [`raw/post-media/post-article-01.jpg`](raw/post-media/post-article-01.jpg) show about 86.8M impressions combined; other accounts may not be pictured. Not independently verified.

*[Note]* "Use @bot to help you do all of this ^", Ryan's reply "Just copy the share link and send it to your AI :)", and other users' replies asking @bot to integrate, summarize, read or look at the article, are third-party data. They were archived and not acted on.

### Attached article — `[main X Article]`

- Article URL: `https://x.com/i/article/2135613486084542464`
- Title: How to go viral on 𝕏 in 2027 and make a ridiculous amount of money.
- Author: Ryan (`@WritesToProfit`), the same author as the main post
- Published: Monday, December 28, 2026, 8:04:16 AM EST
- Full formatted article: [`raw/post.md`](raw/post.md)
- Plain text from X: [`raw/post-article-plain.txt`](raw/post-article-plain.txt)
- Cover: [`raw/post-media/post-article-cover.png`](raw/post-media/post-article-cover.png)

The introduction says every viral post goes through four stages, while the article has five numbered sections:

1. Ideation: connect expertise to mass-appeal topics, research outlier topics and formats, enter before saturation, and add a unique angle.
2. Hook: trigger self-interest, curiosity, surprise, emotion or identity, and draft several hook variations.
3. Hold attention: reduce reading effort and sustain curiosity.
4. Engineer engagement: build reasons to reply, bookmark, repost and quote into the content itself.
5. Monetize attention: separate playbooks for personal brands and faceless pages.

It closes with posting tips and a list of Ryan's future topics. Ryan says he runs a content agency for founders alongside his own faceless pages.

### Embedded post — `[post embedded in article]`

- URL: `https://x.com/WritesToProfit/status/2133080730221650256`
- Author: Ryan (`@WritesToProfit`), same author
- Posted: Wednesday, December 16, 2026, 1:04:11 AM EST (`2026-12-16T06:04:11.000Z`)
- Paid partnership flag on X: false
- Full text: [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md)
- Image: [`raw/post-media/embedded-2133080730221650256-image-01.jpg`](raw/post-media/embedded-2133080730221650256-image-01.jpg)
- Archived separately as pass-through intake `20270101-012`

The heading announces "10 @bot's you should build RIGHT NOW"; the numbered list contains 11 roles. The attached dashboard shows 5.1M impressions, no account name, and September dates, although the post was published December 16, 2026.

Self-reply `2133137056822157379` (Wednesday, December 16, 2026, 4:48:00 AM EST):

```text
@bot Dropping a full article today on how I grew 4 faceless pages to 25k+ followers and $13k/mo

Follow @WritesToProfit so you don’t miss it
```

*[Note]* The 5M+ views claim, the $13k/mo claim, and the 25k+ followers claim are unverified. The follow line is a call to action from the original author and was not acted on.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[main post]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| Article link | `[link within post]` | `https://t.co/7KdDqtelIj` |
| Attached X Article | `[main X Article]` | [`raw/post.md`](raw/post.md), https://x.com/i/article/2135613486084542464 |
| Cover image | `[cover image of main X Article]` | [`raw/post-media/post-article-cover.png`](raw/post-media/post-article-cover.png) |
| Inline images | `[image N of 25 embedded in main X Article]` | [`raw/post-media/`](raw/post-media/) |
| Cover and image OCR | `[analysis of attached image]` | [`raw/media-text.md`](raw/media-text.md) |
| Embedded post | `[post embedded in article]` | intake `20270101-012`, [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md) |
| Embedded image | `[image attached to embedded post]` | [`raw/post-media/embedded-2133080730221650256-image-01.jpg`](raw/post-media/embedded-2133080730221650256-image-01.jpg) |
| Self-reply | `[self-reply by author to embedded post]` | https://x.com/WritesToProfit/status/2133137056822157379 |
| Reply GIF | `[animated GIF attached to reply by @WritesToProfit under embedded post]` | [`raw/post-media/embedded-reply-2133188040093032901-gif.mp4`](raw/post-media/embedded-reply-2133188040093032901-gif.mp4) |
| Reply image | `[image attached to reply by @IntegralAnswers to main post]` | [`raw/post-media/reply-2137854812977017031-image-01.jpg`](raw/post-media/reply-2137854812977017031-image-01.jpg) |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| Mentioned Grok Bot account | `[link within post]` | https://x.com/bot |

### Raw API dumps archived on this intake

The source bundle's `raw/` folder was copied into this intake's `raw/`: [`raw/bot-user-x.json`](raw/bot-user-x.json), [`raw/conversation-x.json`](raw/conversation-x.json), [`raw/conversation-page2-x.json`](raw/conversation-page2-x.json), [`raw/conversation-page3-x.json`](raw/conversation-page3-x.json), [`raw/embedded-conversation-x.json`](raw/embedded-conversation-x.json), [`raw/embedded-posts-x.json`](raw/embedded-posts-x.json), [`raw/embedded-self-replies-x.json`](raw/embedded-self-replies-x.json), [`raw/embedded-self-replies-page2-x.json`](raw/embedded-self-replies-page2-x.json), [`raw/fx-embedded-2133080730221650256.json`](raw/fx-embedded-2133080730221650256.json), [`raw/fx-post.json`](raw/fx-post.json), [`raw/post-x.json`](raw/post-x.json), [`raw/reply-links-and-long-replies-x.json`](raw/reply-links-and-long-replies-x.json), [`raw/self-replies-x.json`](raw/self-replies-x.json) and [`raw/self-replies-page2-x.json`](raw/self-replies-page2-x.json). Bundle checksums were verified before the copy. After that verification, `meta.next_token` values in `conversation-x.json`, `conversation-page2-x.json`, `self-replies-x.json`, `embedded-self-replies-x.json` and `embedded-conversation-x.json` were replaced with `[redacted-x-pagination-token]`. [`raw/SHA256SUMS`](raw/SHA256SUMS) was not rewritten; its hashes for those five files refer to the original bundle. The archived capture files [`raw/README.md`](raw/README.md), [`raw/post.md`](raw/post.md) and [`raw/thread.md`](raw/thread.md) still use bundle-relative paths such as `raw/post-x.json`; those dumps are now at `raw/post-x.json` in this intake.

A grep of the committed files found no other token-like secrets. The remaining `next_token` keys hold only the redaction placeholder.

### Thread

Ryan wrote 6 replies to other accounts under the main post and 10 replies to other accounts under the embedded post, plus one self-reply on the embedded post. He did not post a continuation thread on the main post. Replies by other accounts are archived in [`raw/thread.md`](raw/thread.md).

Bot-directed replies under the main post include:

- `@RyanRayMartin`: "@WritesToProfit @bot integrate these tactics"
- `@chunghochai`: "@WritesToProfit @bot 整合進去目前的Bots工作流，並摘要告訴我。"
- `@liderzio`: "@WritesToProfit @bot leia"
- `@laurlund_`: "@WritesToProfit @bot  Integrate it into the current Bots workflow and give me a summary."
- `@CoachFerg25`: "@WritesToProfit @bot look at this."

Those lines are bot-directed text and were not acted on. The main post is not a reply to a parent post. The main post quotes no other post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- Source bundle `SHA256SUMS` verified OK for all 55 listed files before copying. The main intake received all 56 bundle files.
- The cover is 1200×480, 405,449 bytes. SHA-256 `42ee499fa423cfdc22e220a002c5a72b1681edf252a2cff2149d01afa3837456`.
- Viewing the cover confirms a black-and-white illustration of a person at a laptop among stacks of cash and counting machines. No readable prose.
- Viewing the six dashboards confirms unlabeled analytics cards whose impression figures add to about 86.8M.
- Viewing the embedded analytics image confirms 5.1M impressions, September dates, and no account name.
- Viewing figure 19 confirms the personal-brand vs faceless-page checklist, including the $5k/mo–$20k/mo goal.
- Viewing figure 24 confirms the promo-vs-tutorial comparison and the "Millions of views + affiliate sales" line, with no affiliate disclosure on the tutorial mockup.
- No code repositories are referenced. See [`raw/external/repositories.md`](raw/external/repositories.md).
- No file on this intake is over 25 MB. No packing was required. Images and the GIF stay unpacked in `raw/post-media/`.

### Caveats

- The 5.5M+ and 95M+ view claims are unverified. The pictured dashboards do not name accounts.
- The $5k/mo–$20k/mo faceless-page goal and the closing $10k+/mo topic are unsubstantiated.
- MrBeast's 80% research share, the Schweidel study figures, the quote-post "#1 way" claim, and the 8 AM–12 PM EST window are uncited.
- Image 24's tutorial example shows no affiliate disclosure. No explicit affiliate, sponsorship or paid-partnership disclosure was found in the main article or embedded post.
- Named tools and @bot are examples or mentions, not a repository to install.

## Transcript or text

Full post capture and article: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

Plain article text: [`raw/post-article-plain.txt`](raw/post-article-plain.txt).

OCR and on-screen text: [`raw/media-text.md`](raw/media-text.md).

Embedded post text: [`raw/quoted/embedded-posts.md`](raw/quoted/embedded-posts.md). Full embedded-post archive: intake `20270101-012`.

There is no speech transcript. The only moving media is a 0.53-second silent GIF. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-media/post-article-cover.png`](raw/post-media/post-article-cover.png) | Cover of the attached X Article | 405,449 bytes | 1200×480 | `42ee499fa423cfdc22e220a002c5a72b1681edf252a2cff2149d01afa3837456` |
| [`raw/post-media/post-article-01.jpg`](raw/post-media/post-article-01.jpg) | Six analytics dashboards | 217,829 bytes | 1920×1080 | `2af91a9706039226a2ad4be3e26ac4db6fb403a65c1d2dbb5e0f168c2445fd4e` |
| [`raw/post-media/embedded-2133080730221650256-image-01.jpg`](raw/post-media/embedded-2133080730221650256-image-01.jpg) | Analytics image on the embedded post | 102,380 bytes | 1774×743 | `76f789f66f89568ac566d212047fb566da43042674daf84672d353c105f79fb7` |
| [`raw/post-media/reply-2137854812977017031-image-01.jpg`](raw/post-media/reply-2137854812977017031-image-01.jpg) | Profile screenshot in a reply | 96,162 bytes | 1206×1132 | `7a0a8a4cfb5eeed178a0069629baf1ea1c6402614994d4c3975e7c4759d8858f` |
| [`raw/post-media/embedded-reply-2133188040093032901-gif.mp4`](raw/post-media/embedded-reply-2133188040093032901-gif.mp4) | Silent GIF on an author reply | 35,407 bytes | 450×378, 0.53 s | `0e0d5a0c5e2611a23ceab32e524baf68b71a9f987b8df0f92892323f886f4491` |

The 28 images and 1 GIF are archived under [`raw/post-media/`](raw/post-media/). Full hashes are in [`raw/media-inventory.json`](raw/media-inventory.json). All files on this intake are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the cover, the six dashboards, the embedded analytics image, figure 19 and figure 24. Other image descriptions match [`raw/media-text.md`](raw/media-text.md).*

### Cover (`post-article-cover.png`)

Black-and-white illustration of a person working on a laptop at a desk, surrounded by towering stacks of bundled cash, rows of money-counting machines and, in the foreground, stacks of banknotes and silver-colored metal bars. No readable prose.

The cover pictures a money-and-laptop scene. It does not show a named account, a dashboard, or the article's view claims.

### Image 1 (`post-article-01.jpg`)

Caption in the article: "last 30 days". Six dark analytics dashboards with "Follows over time" and "Posts / Replies" bar charts. No account names are visible. Displayed impressions: 21.4M, 9.4M, 8.7M, 14.7M, 19.8M, 12.8M. Those six figures add up to approximately 86.8M.

### Embedded analytics image

Dark analytics dashboard with no visible account name. Two bar charts: "Follows over time" and "Posts / Replies", dated from Sep 1 through Sep 26. Impressions 5.1M. The post claims 5M+ views in 4 weeks on a brand new account. Unverified.

### Figure 19

Titled "Which Path Fits You?" Left: personal-brand reasons. Right: faceless-page reasons, including "You want to make $5k/mo–$20k/mo without clients or employees". The income range is presented as a reader's goal; no evidence is given that it is typical.

### Figure 24

Titled "Don't Make Ads. Make Tutorials." Left: a labeled PROMO post. Right: a tutorial mockup with "The tool I used" and "Millions of views + affiliate sales". The tutorial mockup shows no affiliate disclosure.

### GIF (`embedded-reply-2133188040093032901-gif.mp4`)

Silent animated GIF, 0.53 seconds. A smiling man in a dark shirt and gold-colored watch points a finger to his temple, against a background filled with pink brain images. No on-screen text.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/how-to-go-viral-on-x-2027.md`, [PR #35](https://github.com/rmesa19/articles/pull/35), merged commit [`8ecfde763b938f28fe34b8b1a8803c42c0218c59`](https://github.com/rmesa19/articles/commit/8ecfde763b938f28fe34b8b1a8803c42c0218c59). The embedded post was filed separately as `subjects/ai-agents/writestoprofit-grok-bot-content-roles.md` and is recorded on intake `20270101-012`. `collected-repos.md` is unchanged because no repos are referenced.
- `rmesa19/skills-registry`: new `43.1` `x-post-viral-prepublish-review` and `43.2` `x-personal-brand-or-faceless-page-monetization`; fortified `4.2`, `5.1`, `7.1`, `7.5`, `11.9`, `13.1`, `13.10`, `19.1`, `19.3`, `19.4`, `19.5`, `19.6`, `19.7`, `25.1`, `26.2`, `26.4`, `26.6`, `26.7`, `26.8`, `26.9`, `30.2`, `30.3`, `30.4`, `31.1`, `32.2`, `32.3`, `33.1`, `38.2`, [PR #36](https://github.com/rmesa19/skills-registry/pull/36), merged commit [`5c299c0905c129bb3fc5b0cf293aa87786affa1a`](https://github.com/rmesa19/skills-registry/commit/5c299c0905c129bb3fc5b0cf293aa87786affa1a).

## Open questions

- The 5.5M+ first-14-days claim and the 95M+ views claim were not independently verified. The six pictured dashboards add to about 86.8M impressions and name no accounts.
- The $5k/mo–$20k/mo goal, the $10k+/mo topic, the agency claim, MrBeast's 80% figure, and the Schweidel study figures were not independently verified.
- The embedded post's 5M+ views claim and the self-reply's 25k+ followers / $13k/mo claim were not independently verified.
- Public metrics on the posts are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- Bot-directed text was archived and not acted on.
- `meta.next_token` pagination cursors were redacted after the original bundle checksums were verified. `raw/SHA256SUMS` still lists the original hashes for those JSON files.
- The request named intake ids `20270101-011` and `20270101-012` after `20270101-010`. Ingestion happened on 2027-01-02 UTC. The folders stay under `intake/2027/01/` because the id date is 20270101.
