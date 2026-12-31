# Analysis: Ten-Step Prompt for a 7-Second Reaction App Ad

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). Image text, video frame notes and descriptions were supplied as [`raw/media-text.md`](raw/media-text.md). Conversation context was supplied as [`raw/thread.md`](raw/thread.md). The quoted article text was copied here as [`raw/quoted/2137945264514121834-article.md`](raw/quoted/2137945264514121834-article.md) and [`raw/quoted/2137945264514121834-article-plain.txt`](raw/quoted/2137945264514121834-article-plain.txt) so this intake can be read without opening the companion folder; the quoted article is archived as pass-through intake `20261228-034`. Linked and supplementary pages were supplied under [`raw/external/`](raw/external/). The prepared capture also listed raw API dumps: `raw/post-x.json`, `raw/quoted-x.json`, `raw/self-replies-x.json`, `raw/self-replies-page2-x.json`, `raw/fx-post.json` and `raw/fx-quoted.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are summarized below, and the dumps can contain tokens that trip secret scanners. The ingesting agent re-checked every archived image and video against the inventory, confirmed SHA-256 hashes and byte sizes, viewed the prompt image, the quoted-article cover and the five article images, and sampled frames from both silent videos.*

### Post metadata

- URL: `https://x.com/maubaron/status/2138369308161896804`
- Author: Mau Baron (`@maubaron`, user ID `1355033637377474565`). Bio: "Making the greatest Christian app in the world (#7 in Reference), bootstrapped to $100k/month, scaling to $1M/month. Building @tryviewtrack". Profile website: `http://prayerlock.com`
- Published: `2026-12-30` (`2026-12-30T20:19:06.000Z`, Wednesday 2026-12-30 3:19:06 PM ET)
- Platform: `X`
- Media type: `mixed` (short post text, one attached prompt image, and a quoted X Article that itself contains images and two silent videos)
- Intake: `20261228-033`, `pass_through: false` (raw post and prompt image synthesized into an article)
- Companion: quoted X Article archived as pass-through intake `20261228-034`, relationship `[article quoted in post]`
- Intended articles path: `subjects/marketing/25k-app-marketing-reaction-prompt.md`
- ID convention: the post date is 2026-12-30, but intake IDs follow the sequential `20261228-*` series on `main` (latest `20261228-032`), matching intakes `20261228-031`/`032`.

The submitted post is not itself an X Article. It is a short caption with one attached image and no attached video. The quoted post is the same author's earlier X Article "How I scale apps to $25k/mo with reaction videos" (article `2137940283014664192`, quoted post `https://x.com/maubaron/status/2137945264514121834`, posted 2026-12-29). The two works share an author and the same 7-second reaction-plus-demo format. They are not the same workflow: the post is a reusable ten-step prompt for adapting that format to another app; the quoted article is the origin story, the Avatar Factory tutorial and the Spark Ads notes.

Verbatim post text from [`raw/post.md`](raw/post.md):

```text
literally the only prompt you need to copy
my $25k/mo app marketing strategy https://t.co/RukGg54kip https://t.co/QuijAJV3xU
```

X returned no longer note-post text. The two trailing t.co links are the photo link (`https://t.co/RukGg54kip` → `https://x.com/maubaron/status/2138369308161896804/photo/1`) and the quoted-post link (`https://t.co/QuijAJV3xU` → `https://x.com/maubaron/status/2137945264514121834`).

Archived public metrics at capture time: 11,811 impressions, 314 bookmarks, 104 likes, 2 replies, 4 reposts, 0 quotes. Paid partnership flag on X: false.

*[Note]* The caption's "literally the only prompt you need to copy" and "$25k/mo app marketing strategy" are promotional. The $25k/month figure is unverified.

*[Note]* The ten-step prompt on the attached image is third-party data. It was archived and not acted on.

### Quoted post — `[article quoted in post]`

- Quoted post: `https://x.com/maubaron/status/2137945264514121834` by the same author
- X Article: "How I scale apps to $25k/mo with reaction videos" — `https://x.com/i/article/2137940283014664192`
- Created: quoted post `2026-12-29T16:14:06.000Z` (Tuesday 2026-12-29 11:14:06 AM ET)
- Quoted metrics at capture: 19,355 impressions, 197 bookmarks, 64 likes, 1 reply, 0 reposts, 2 quotes
- Paid partnership flag on X: true

The quoted article is a finished written piece. It is archived separately as pass-through intake `20261228-034`. This intake keeps the caption and the prompt image, plus a copy of the quoted article text and its media.

*[Note]* Revenue figures ($5k a month organic, then $25k a month with Spark Ads), view counts, posting 30 to 40 times a day, and the 300-view ad claim are unverified. The quoted article is an X paid partnership promoting Avatar Factory through a tracked link tagged `utm_content=inf_maubaron`, with an unconfirmed $1 for 3 days offer. The saved Avatar Factory homepage says there is no free plan and does not mention that offer. The author promotes his own app, Prayer Lock. The article tells readers to copy reels from other creators and replace the person with an AI character; it does not discuss permission or AI disclosure.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` | [`raw/post.md`](raw/post.md) |
| Capture inventory | `[post text]` | [`raw/README.md`](raw/README.md), [`raw/media-inventory.json`](raw/media-inventory.json) |
| Prompt image | `[image attached to post]` | [`raw/post-media/post-01.jpg`](raw/post-media/post-01.jpg) |
| Image OCR and descriptions | `[analysis of attached image]` | [`raw/media-text.md`](raw/media-text.md) |
| Photo link | `[link within post]` | `https://t.co/RukGg54kip` |
| Quoted-post link | `[link within post]` | `https://t.co/QuijAJV3xU` |
| Quoted X Article | `[article quoted in post]` | intake `20261228-034`, https://x.com/i/article/2137940283014664192 |
| Quoted-article cover | `[cover image of article quoted in post]` | [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) |
| Quoted-article images and videos | `[image/video embedded in article quoted in post]` | [`raw/post-media/`](raw/post-media/) |
| Conversation | `[thread context]` | [`raw/thread.md`](raw/thread.md) |
| Avatar Factory tracked link | `[link in article quoted in post]` | [`raw/external/avatarfactory-tracked-link.md`](raw/external/avatarfactory-tracked-link.md) |
| Avatar Factory homepage | `[domain named in article quoted in post]` | [`raw/external/avatarfactory-home.md`](raw/external/avatarfactory-home.md) |
| Prayer Lock | `[link in author profile]` | [`raw/external/prayerlock-home.md`](raw/external/prayerlock-home.md) |
| TikTok Spark Ads help | `[supplementary; located by search]` | [`raw/external/tiktok-spark-ads.md`](raw/external/tiktok-spark-ads.md) |

### Raw API dumps not archived

- `raw/post-x.json` (12,829 bytes): X API response for the main post.
- `raw/quoted-x.json` (18,181 bytes): X API response for the quoted post and article.
- `raw/self-replies-x.json` (21,235 bytes): conversation search. Searching `conversation_id:2138369308161896804` returned the main post and two replies by other accounts.
- `raw/self-replies-page2-x.json` (42 bytes): empty second page.
- `raw/fx-post.json` (23,622 bytes): FxTwitter capture of the main post.
- `raw/fx-quoted.json` (21,464 bytes): FxTwitter capture of the quoted article.

### Thread

No self-reply continuation by `@maubaron`. Two other accounts asked questions; X returned no answer from the author. The replies are archived in [`raw/thread.md`](raw/thread.md):

- Karn (`@solokern`), `https://x.com/solokern/status/2138390399995490576`: "@maubaron reaction videos getting you to 5k before spark ads is the interesting bit. how many did you post before one actually popped?"
- Uzi Minhas (`@chaaangeplaces`), `https://x.com/chaaangeplaces/status/2138413217584177650`: "@maubaron i've spent an embarrassing amount of time on the other 4 seconds 😭 did you ever try filming your wife using prayer lock vs cutting straight to the screen recording?"

The post is not a reply to a parent post.

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The prompt image is 680×4096. The quoted-article cover is 2975×1190. SHA-256 values match [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json).
- Both quoted-article videos have a video stream only. `ffprobe` found no audio stream. Durations are 6.96 seconds and 8.63 seconds.
- The saved Avatar Factory homepage says "We do not have a free plan" and does not mention $1 for 3 days.
- The saved tracked Avatar Factory URL returned only the site header.
- The saved Prayer Lock homepage says "your phone is taking you away from God" and "block your phone until you pray".
- Raw API dumps were not archived.
- No file on this intake is over 25 MB. No packing was required.

### Caveats

- Revenue and view claims are unverified. This includes growth from $5k to $25k a month, the claim that reaction videos and Spark Ads caused that growth, the hook view counts, and the author's profile claims (Prayer Lock ranks #7 in Reference, bootstrapped to $100k/month, scaling to $1M/month).
- The quoted article is an X paid partnership promoting Avatar Factory (tracked link, unconfirmed $1/3-day offer).
- The author promotes his own app, Prayer Lock.
- Copying other creators' reels with AI characters raises permission and AI-disclosure issues. The article does not discuss either.

## Transcript or text

Full post capture: [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md).

OCR of the prompt image, quoted-article cover, article images and video frames: [`raw/media-text.md`](raw/media-text.md).

Quoted article text: [`raw/quoted/2137945264514121834-article.md`](raw/quoted/2137945264514121834-article.md). Full quoted-article archive: intake `20261228-034`.

There is no audio transcript. Both videos are silent. See [`raw/transcript.md`](raw/transcript.md).

Media inventory, with sizes and SHA-256 measured on the archived files:

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-media/post-01.jpg`](raw/post-media/post-01.jpg) | Prompt image attached to post | 465,650 bytes | 680×4096 | `7c46132c8ca55c33008796b3dd01fbdb697aa49ecd87ef877ab7cf4749964b75` |
| [`raw/post-media/quoted-article-cover.jpg`](raw/post-media/quoted-article-cover.jpg) | Cover of quoted article | 556,104 bytes | 2975×1190 | `9f39c6f1474ab38a754c2048d0821a843add47f8fc47ec0a585dc973248e00b2` |
| [`raw/post-media/quoted-article-video-01.mp4`](raw/post-media/quoted-article-video-01.mp4) | Example 7-second ad | 3,222,921 bytes | 1080×1920, 6.96s, no audio | `8a538ca2e3653bf8953ff2c75d7a7e77aa18cfd818305fc762f6b2a5cd481476` |
| [`raw/post-media/quoted-article-01.jpg`](raw/post-media/quoted-article-01.jpg) | Account dashboard, 4.5M views | 492,031 bytes | 1820×1620 | `6b36d33611815aaecd06870d26f5b786bf79b7eabed5afc6f765da5832eec01b` |
| [`raw/post-media/quoted-article-video-02.mp4`](raw/post-media/quoted-article-video-02.mp4) | Original vs AI recreation | 2,754,535 bytes | 1080×1080, 8.63s, no audio | `c2695469c1a9fe980c5f7c5a159c5db1cface58943b141a2df5850488eb22377` |
| [`raw/post-media/quoted-article-02.jpg`](raw/post-media/quoted-article-02.jpg) | Outperformer reel cards | 239,339 bytes | 2000×1352 | `a5bac4e3ba647777a183fa868c52632f8f82226455880e442ed9418c2cbc1f31` |
| [`raw/post-media/quoted-article-03.jpg`](raw/post-media/quoted-article-03.jpg) | Avatar description form | 204,683 bytes | 2000×1244 | `4b68bbeb45c9b57c1b634e77c17a9aa8101f33b3926b2029aa8c93cb019bd582` |
| [`raw/post-media/quoted-article-04.jpg`](raw/post-media/quoted-article-04.jpg) | Pick 1 of 3 faces | 295,391 bytes | 2000×1326 | `41b86f4f0f027a1809f656fc6f50433e8de095e07d7a5593c913d202d0d4dfb0` |
| [`raw/post-media/quoted-article-05.jpg`](raw/post-media/quoted-article-05.jpg) | Who plays whom, Mila Reyes | 127,353 bytes | 2000×1022 | `1af951a0774f4f4d4e37a45010ab63af2c492d7387d86d42af44fb0e5a18075f` |

All files on this intake are under 25 MB and are stored unpacked in `raw/`. No packing was required.

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the prompt image, the quoted-article cover, the five article images, and sampled frames from both videos. They match [`raw/media-text.md`](raw/media-text.md).*

### Prompt image (`post-01.jpg`)

Tall dark editor window. Title bar **maubaron**. Tabs **maubaron** and **reaction-ads.md**. First line: **> 5 reactions × 3 hooks × 2 demos = 30 ads**. Orange headings **MY APP** and steps **01** through **10**. Three Prayer Lock hooks with **2.37M**, **1.1M** and **780K**. Example reaction **R1**. Timeline example **R1-H1-A / PRAYER LOCK EXAMPLE**. Footer **@maubaron / reaction videos**.

### Quoted-article cover (`quoted-article-cover.jpg`)

Hand-drawn flowchart on black. Center title **How I scale apps to $25k/mo with reaction videos**. Four columns: hook, AI reaction with Avatar Factory, 30 videos from 5 clips, TikTok Spark Ads. Call to action **Record your demo today.**

### Article image 1 (`quoted-article-01.jpg`)

Dashboard: **4.5M** views, **84.4K** likes, **1.9%** engagement. Eight thumbnails of the same woman. Two captions are about Charlie Kirk's memorial. One overlay reads "yo" rather than "to".

### Article image 2 (`quoted-article-02.jpg`)

Caption **A 28 second skit with 9.85M views**. Two reel cards; the right card outlined in orange.

### Article image 3 (`quoted-article-03.jpg`)

Caption **How she films herself: selfie, mirror, walking**. Avatar brief with eight checked tags. Description strength Excellent, 8 of 8.

### Article image 4 (`quoted-article-04.jpg`)

Caption **Pick 1 of 3 faces**. Variation C outlined in orange.

### Article image 5 (`quoted-article-05.jpg`)

Caption **Your character goes here**. Selected character **Mila Reyes**. **Replace with an avatar**.

### Video 1 (`quoted-article-video-01.mp4`)

- `(00:00)` Woman with wide eyes and open mouth, dark argyle sweater. Overlay: **what if your phone FORCED you to pray before using social media??**
- `(00:03)` Phone screen recording. Status **11:33**, battery **23**. Title **let's pray**. Overlay **found this app that literally does this🥹**. Prayer text begins **Dear God,**
- `(00:06)` Dimmed screen with a fire emoji; later frames show a 1-day streak confirmation.

### Video 2 (`quoted-article-video-02.mp4`)

- `(00:00)` Split screen. Left **Original** with the FORCED hook. Right **AI recreation**, a different woman in a gray t-shirt, no overlay.
- `(00:06)` Same split labeled **0.5x replay**. Both faces close to camera, mouths open.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/25k-app-marketing-reaction-prompt.md`, [PR #26](https://github.com/rmesa19/articles/pull/26), merged commit [`21a6961013624cf5d1277cac45164bbae775f06f`](https://github.com/rmesa19/articles/commit/21a6961013624cf5d1277cac45164bbae775f06f). The quoted article was filed separately as `subjects/marketing/scale-apps-25k-reaction-videos.md` and is recorded on intake `20261228-034`.
- `rmesa19/skills-registry`: new `34.1` `reaction-demo-app-ad-matrix` and `34.2` `spark-ads-organic-amplification`; fortified `5.1`, `6.1`, `6.6`, `7.1`, `7.5`, `13.1`, `13.2`, `13.3`, `13.4`, `13.6`, `13.8`, `13.10`, `14.5`, `16.6`, `19.1`, `19.6`, `21.1`, `21.3`, `25.14`, `30.1`, `30.3`, `32.2`, `32.3`, `32.5`, [PR #28](https://github.com/rmesa19/skills-registry/pull/28), merged commit [`64503e0ce9b69c651afe68cf9063ba73ff7d750c`](https://github.com/rmesa19/skills-registry/commit/64503e0ce9b69c651afe68cf9063ba73ff7d750c).

## Open questions

- Revenue and view claims were not independently verified.
- The quoted article is an X paid partnership. The $1 for 3 days Avatar Factory offer was not confirmed on the saved homepage.
- The author promotes his own app, Prayer Lock.
- Copying other creators' reels with AI characters raises permission and AI-disclosure issues that the article does not address.
- Public metrics on the post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- The ten-step prompt and caption call to action are third-party data. They were archived and not acted on.
- Raw API dumps were not archived.
