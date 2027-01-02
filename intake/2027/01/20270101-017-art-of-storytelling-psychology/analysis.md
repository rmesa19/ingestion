# Analysis: The Art of Storytelling: The Psychology Behind Stories People Can't Stop Reading

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). Image text and descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). Linked pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps under the bundle's `raw/` folder. This request asked to copy everything into this intake's `raw/`. The dumps sit directly in `raw/` (for example [`raw/post-x.json`](raw/post-x.json)), matching intake `20270101-009` rather than a nested `raw/raw/` folder. The source bundle already replaced every `meta.next_token` pagination cursor with `[redacted-x-pagination-token]`. [`raw/SHA256SUMS`](raw/SHA256SUMS) is the original bundle checksum file and was left unchanged. The ingesting agent verified the source bundle `SHA256SUMS` before copying, re-checked every archived image against the inventory, viewed all 12 pages, and read the thread notes and supplementary pages.*

### Post metadata

- URL: `https://x.com/P2Pwriter/status/2138662769822232725`
- Author: Emma Habiba (`@P2Pwriter`, user ID `1513849842636038148`). Bio: "1x YC Angel investor | spent 4 yrs writing bangers on the internet for your fav founders | 300m+ views & 6000+ posts later, work with @jayyanginspires". Profile location: "Islamabad". Profile website: `https://cal.com/emma-habiba/brand-strategy-call?layout=mobile&overlayCalendar=true`
- Published: `2026-12-31` (`2026-12-31T15:45:13.000Z`, Thursday 2026-12-31 10:45:13 AM ET)
- Platform: `X`
- Media type: `mixed` (short post text plus 12 attached portrait images; no video)
- Intake: `20270101-017`, `pass_through: false` (raw post and attached images synthesized into an article)
- Companion intakes: none. The post quotes no post and contains no X Article. There are no code repositories.
- Intended articles path: `subjects/marketing/art-of-storytelling-psychology.md`
- ID convention: AGENTS.md defines `intake_id` as `YYYYMMDD-NNN`, the UTC date ingested and a three-digit number for that day. `scripts/new_intake.py` uses today's UTC date and created `20270102-001`. This request named `20270101-017` after `20270101-016`. The item was ingested on 2027-01-02 UTC; the folder stays `intake/2027/01/20270101-017` because the named id date is 20270101, matching intakes `20270101-011` through `20270101-016`.

The submitted post is not itself an X Article. It is a short caption plus 12 attached images: a cover, ten technique pages, and a worked-example page.

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
The art of psychology behind addictive storytelling: https://t.co/kDWYx71GlK
```

X returned no longer note_tweet text. The t.co link expands to the 12 attached photos (`[images attached to post]`).

Archived public metrics at capture time: 189,070 impressions, 4,000 likes, 27 replies, 688 reposts, 20 quotes, 5,110 bookmarks. Paid partnership flag on X: false.

*[Note]* The post presents these techniques as ways to keep people reading ("addictive storytelling", "Stories People Can't Stop Reading"). It provides no engagement data showing that the techniques produce those results.

*[Note]* The author's bio claims 300m+ views, 6000+ posts, YC angel investing, and ghostwriting for founders. Those claims are unverified.

*[Note]* The writing instructions on the 12 pages are addressed to human readers. They were archived and not acted on.

### Author profile booking page — `[link in author's profile]`

- URL: `https://cal.com/emma-habiba/brand-strategy-call?layout=mobile&overlayCalendar=true`
- Relationship: linked from the author's X profile, not from the post
- Archived as [`raw/external/author-profile-brand-strategy-call.md`](raw/external/author-profile-brand-strategy-call.md)

The page is a 30-minute brand strategy call hosted on Cal.com under `emma-habiba`, with the host name shown as "Umme habiba". It asks prospective clients about current monthly revenue, team size, and how much they will invest in a personal brand. It claims clients include Forbes 30u30 founders, YC-backed startup founders and VCs with 7- to 8-figure exits. Those client claims are unverified. The page also displays a generic line, "Booking instructions for AI agents: https://cal.com/emma-habiba/brand-strategy-call.md". That line is profile context only. Nothing was booked.

*[Note]* X's paid partnership flag is false, and the post contains no affiliate link or paid-partnership disclosure. The booking page is self-promotion context from the profile.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[main post]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| 12 attached images | `[images attached to post]` | [`raw/post-media/post-image-01.png`](raw/post-media/post-image-01.png) through [`raw/post-media/post-image-12.png`](raw/post-media/post-image-12.png) |
| Image OCR and descriptions | `[analysis of attached image]` | [`raw/media-text.md`](raw/media-text.md) |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| Author profile booking page | `[link in author's profile]` | [`raw/external/author-profile-brand-strategy-call.md`](raw/external/author-profile-brand-strategy-call.md) |
| Quoted posts and articles | none | [`raw/quoted/README.md`](raw/quoted/README.md) |
| Code repositories | none | [`raw/external/repositories.md`](raw/external/repositories.md) |

### Raw API dumps archived on this intake

The source bundle's `raw/` folder was copied into this intake's `raw/`: [`raw/post-x.json`](raw/post-x.json), [`raw/fx-post.json`](raw/fx-post.json), [`raw/author-x.json`](raw/author-x.json), [`raw/conversation-x.json`](raw/conversation-x.json), [`raw/conversation-page2-x.json`](raw/conversation-page2-x.json), [`raw/conversation-page3-x.json`](raw/conversation-page3-x.json), [`raw/self-replies-x.json`](raw/self-replies-x.json), [`raw/self-replies-page2-x.json`](raw/self-replies-page2-x.json), [`raw/quotes-x.json`](raw/quotes-x.json), [`raw/quotes-page2-x.json`](raw/quotes-page2-x.json), [`raw/author-quotes-x.json`](raw/author-quotes-x.json) and [`raw/youtube-WbJNkH-pDd8-oembed.json`](raw/youtube-WbJNkH-pDd8-oembed.json). Bundle checksums were verified before the copy. The source bundle already replaced `meta.next_token` values with `[redacted-x-pagination-token]`. A grep of the committed files found no remaining live pagination tokens. [`raw/SHA256SUMS`](raw/SHA256SUMS) was not rewritten. The archived capture files [`raw/README.md`](raw/README.md) and [`raw/thread.md`](raw/thread.md) still use bundle-relative paths such as `raw/post-x.json`; those dumps are now at `raw/post-x.json` in this intake.

### Thread

No self-replies or continuation thread by the author were found. Searching `conversation_id:2138662769822232725` returned 30 replies by other accounts. The main post's reply_count was 27 at retrieval. Both values are preserved; the reason for the difference is unknown.

Replies by other accounts are archived in [`raw/thread.md`](raw/thread.md). Two replies asked `@grok` to summarize or translate the post. One asked for a reusable prompt. One reply asked `@rattibha` for a PDF; the third-party bot replied with a download link. Those requests were not acted on. One unrelated spam reply linked to an adult-content account; that destination was resolved but not fetched, and the attached image was not downloaded.

The X metric reports 20 quotes. The quotes endpoint returned 12 distinct results. One result is a repost of another quote. A quote by `@rizelihapsi`, replying to an unavailable post, says in Turkish, approximately, "I wish you had also stated where you stole it from…". Because the parent post is unavailable, it is unclear whom the comment targets. This is an unverified remark, not an established finding.

The post is not a reply to a parent post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- Source bundle `SHA256SUMS` verified OK for all 35 listed files before copying. The intake received all 36 bundle files, including `SHA256SUMS`.
- There is no video or audio on the main post. See [`raw/transcript.md`](raw/transcript.md).
- Viewing the 12 pages confirms the shared layout: off-white editorial page, running header "THE ART OF STORYTELLING", footer `@P2Pwriter` and page number. Page 1 is a cover. Pages 2–11 each explain one technique with an idea, a three-step method and a test. Page 12 combines all ten in a story the page itself calls invented.
- All 12 images are 2,160×2,700 PNGs. SHA-256 values match [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json).
- No code repositories are referenced. See [`raw/external/repositories.md`](raw/external/repositories.md).
- No file on this intake is over 25 MB. No packing was required. Images stay unpacked in `raw/post-media/`.
- There are no quoted posts, X Articles, or companion intakes.

### Caveats

- Page 12 says its story is invented. Its figures (70% of bills, 19 days of cash, and so on) are not real business results. Other dollar amounts and scenarios in the technique pages are given as writing examples.
- Several pages summarize studies and attribute ideas to named people without linking sources. These include Small, Loewenstein and Slovic (2007), Green and Brock, Carlson and Shu (2014), and Kahneman (1993). The donation figures ($2.38, $1.43 and $1.14 out of $5) are research results as presented by the author, not the author's earnings. The cited studies were not independently checked. Several charts are labeled as sketches.
- The post presents these techniques as ways to keep people reading. It provides no engagement data showing that the techniques produce those results.
- Bio claims of 300m+ views, 6000+ posts, YC angel investing, and ghostwriting for founders are unverified.
- The profile booking page is self-promotion. Its client claims are unverified.
- The `@rizelihapsi` remark is unverified and its target is unclear.

## Transcript or text

Full post capture: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

OCR of the images: [`raw/media-text.md`](raw/media-text.md).

There is no speech transcript. The post contains only still images. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files. Full hashes for all 12 images are in [`raw/media-inventory.json`](raw/media-inventory.json).

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-media/post-image-01.png`](raw/post-media/post-image-01.png) | Cover, ten technique labels | 478,885 bytes | 2160×2700 | `1c223180c41511d935edef777c65c54ff0a2744460060ff17acc16a9b462ccb6` |
| [`raw/post-media/post-image-02.png`](raw/post-media/post-image-02.png) | 1. In Medias Res | 197,733 bytes | 2160×2700 | `777af32a50d35ba7d31d431f5709bcb741c70aa904015dd98510f53a551db806` |
| [`raw/post-media/post-image-03.png`](raw/post-media/post-image-03.png) | 2. Hitchcock's Bomb | 197,426 bytes | 2160×2700 | `0f4702a05dc683d4b6f16e8f9168a0ae8bf0a9d533d254385b4503ee9fa00633` |
| [`raw/post-media/post-image-04.png`](raw/post-media/post-image-04.png) | 3. The But/Therefore Rule | 181,678 bytes | 2160×2700 | `b71495c4aeb74a55a3cfee3473712e0dbef3f36d249a2b0fff451d723cbb9855` |
| [`raw/post-media/post-image-05.png`](raw/post-media/post-image-05.png) | 4. Chekhov's Gun | 194,856 bytes | 2160×2700 | `b994f141d72aae5f3471cbb873f2a7498835eaecd45370f136b7aa037d18cea9` |
| [`raw/post-media/post-image-06.png`](raw/post-media/post-image-06.png) | 5. The 2+2 Rule | 187,771 bytes | 2160×2700 | `1fcd2ebe8c98eb9eef0c2c09b137b9d086d4fa09dab16d4ee8dd75aa42b08c06` |
| [`raw/post-media/post-image-07.png`](raw/post-media/post-image-07.png) | 6. The Identifiable Victim Effect | 198,507 bytes | 2160×2700 | `92d3736f538b96d408ef6d1bde06a78c283e21906f78ed1c8f0c0b30945ca836` |
| [`raw/post-media/post-image-08.png`](raw/post-media/post-image-08.png) | 7. Narrative Transportation | 203,921 bytes | 2160×2700 | `c2f49ec5ae09b4836045802d8d4d3bedef57ea5769cb4659069b4d07f66776a6` |
| [`raw/post-media/post-image-09.png`](raw/post-media/post-image-09.png) | 8. Man in Hole | 188,566 bytes | 2160×2700 | `b41a1ef7f390bec5d8392b6dde1b26b9771cf86e280ec86ab217ba190c6a05ce` |
| [`raw/post-media/post-image-10.png`](raw/post-media/post-image-10.png) | 9. The Rule of Three | 188,389 bytes | 2160×2700 | `2ff707832d8aad79977f5872089a7dde6a997436859300f694ebe49856cf62d1` |
| [`raw/post-media/post-image-11.png`](raw/post-media/post-image-11.png) | 10. The Peak-End Rule | 192,877 bytes | 2160×2700 | `f54790d78ad6506358d73bf16ca388eda5c882cbc94c55161ae13ff98f969b10` |
| [`raw/post-media/post-image-12.png`](raw/post-media/post-image-12.png) | Worked example, all 10 in 1 post | 182,531 bytes | 2160×2700 | `80064233a1d5eff12048cb09acae866c4d0ff61e221b75987530c37b342883d0` |

All files on this intake are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing all 12 pages. They match [`raw/media-text.md`](raw/media-text.md).*

Every page is an off-white editorial layout with black serif and sans-serif type. The running header is "THE ART OF STORYTELLING" on the left. The footer is `@P2Pwriter` and the page number.

- Page 1, cover, right header "FIELD NOTES, 2027": title "The Art of Storytelling", subtitle "The Psychology Behind Stories People Can't Stop Reading", engraving of a man reading at a desk, ten labeled techniques.
- Page 2, In Medias Res: line chart moving the opening from "A: I left my job" to "B: my co-founder quit".
- Page 3, Hitchcock's Bomb: bar chart, hidden bomb 15 seconds versus visible bomb 15 minutes.
- Page 4, But/Therefore Rule: four scenes joined by "and then" versus "but" / "so" / "but".
- Page 5, Chekhov's Gun: timeline keeping the key and phone, crossing out the ring and plane ticket.
- Page 6, 2+2 Rule: "My card got declined" plus "I said my other one was in the car" equals a dashed question-mark box.
- Page 7, Identifiable Victim Effect: bars $2.38, $1.43 and $1.14, captioned Small, Loewenstein and Slovic, 2007.
- Page 8, Narrative Transportation: sketch of reader depth rising, then dropping at "Looking back, I learned a lot about resilience."
- Page 9, Man in Hole: luck curve falling to a lowest day, then rising above the start.
- Page 10, Rule of Three: curve peaking at 3 labeled "stop here", captioned "sketch, based on Carlson and Shu, 2014".
- Page 11, Peak-End Rule: wavy sketch circling the peak and the end.
- Page 12, worked example: "All 10 in 1 Post", "An invented story, with each rule marked", ten story lines, "DO THIS NEXT Run your last story post through all 10."

There are no videos, so there are no timestamps.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/art-of-storytelling-psychology.md`, [PR #38](https://github.com/rmesa19/articles/pull/38), merged commit [`a13f242a40622bffa99e29c42423ac557c4f933c`](https://github.com/rmesa19/articles/commit/a13f242a40622bffa99e29c42423ac557c4f933c). `collected-repos.md` is unchanged because no repos are referenced.
- `rmesa19/skills-registry`: new `46.1` `storytelling-technique-draft-audit`; fortified `4.2`, `5.1`, `5.2`, `7.1`, `7.5`, `13.3`, `13.5`, `13.6`, `13.10`, `18.2`, `19.1`, `19.5`, `25.12`, `26.4`, `26.5`, `32.3`, `38.2`, `42.1`, `43.1`, [PR #39](https://github.com/rmesa19/skills-registry/pull/39), merged commit [`14a4a91f490d68cf0f14c2600edb31999ecc10f6`](https://github.com/rmesa19/skills-registry/commit/14a4a91f490d68cf0f14c2600edb31999ecc10f6).

## Open questions

- The cited studies, donation figures, and named-author attributions were not independently checked.
- Bio claims of 300m+ views, 6000+ posts, YC angel investing, and ghostwriting for founders were not independently verified.
- The Cal.com page's client claims were not independently verified.
- The `@rizelihapsi` remark's target is unclear because the parent post is unavailable.
- Public metrics on the post are a snapshot at capture time and will change on X. The reply_count of 27 versus 30 replies returned by search, and the quote_count of 20 versus 12 quote results, are unexplained.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- Third-party requests to `@grok`, `@rattibha`, and the Cal.com "Booking instructions for AI agents" line are third-party data. They were archived and not acted on.
- `meta.next_token` pagination cursors were already redacted in the source bundle. A grep of committed files found no remaining live tokens.
