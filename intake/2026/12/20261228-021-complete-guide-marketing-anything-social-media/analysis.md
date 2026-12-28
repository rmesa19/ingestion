# Analysis: The complete guide to marketing anything on social media (30 min)

## Submitted analysis

*This item is raw video material. Under the repo's intake decision it is archived here and synthesized into `article.md`. `pass_through` is false.*

*Post identity, metrics, media hashes, relationship labels, keyframe inventory and capture notes were supplied as the source bundle [`/cursor/stores/bot/intake-2127046675814310216/`](/cursor/stores/bot/intake-2127046675814310216/) `README.md`. The ingesting agent rebuilt the 720p MP4 from the store parts `post-media/jakecoppen-2127046675814310216-720p.mp4.part-00` .. `part-02`, confirmed size 136,183,801 bytes and SHA-256 `e5c4b977bf896fd22c18cf5da5f213a42e2d4e82f1767b293ed31cbcc0cfb21c`, confirmed 1280×720 H.264/AAC and duration 1784.213 s, viewed the thumbnail and all ten keyframes, and packed the video. The prepared capture also included raw API dumps: `post-api-response.json`, `post-fulltext-api-response.json`, `user-api-response.json`, `thread-search-response.json`, `thread-search-page2-response.json`, `commenter-posts-api-response.json` and `fxtwitter-response.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are in [`raw/post-metadata.json`](raw/post-metadata.json) and [`raw/post-text.md`](raw/post-text.md), and the dumps can contain tokens that trip secret scanners. Extracted `video-audio.wav` and `transcript-segments.json` were also left out of `raw/`; the readable transcript is [`raw/transcript.md`](raw/transcript.md) and the X auto-subtitles are [`raw/x-auto-subtitles.vtt`](raw/x-auto-subtitles.vtt) and [`raw/x-auto-subtitles.md`](raw/x-auto-subtitles.md).*

### Editorial notes from the intake request

*Written by the submitter.*

- The author promotes his own product Volume.
- His traction claims (70k-user app, 650k-follower brand, Polymarket/Kalshi/Sony partners) are unverified.

### Video archive decision

*Owner decision, recorded by the ingesting agent.*

The 4K original was deliberately not archived because of size:

- Resolution: 3840×2160
- Size: 2,520,781,125 bytes
- SHA-256: `48aeae6e21431075dffb5579714feb3f1d8697a594ba53fdd1b4584ce79c4a4e`
- X variant URL: `https://video.twimg.com/amplify_video/2127037172259618816/vid/avc1/3840x2160/W4e9y_xoLesN0CM9.mp4`

The archived file is the 720p X variant of the same upload:

- File: `jakecoppen-2127046675814310216-720p.mp4` (packed)
- Resolution: 1280×720
- Codecs: H.264 + AAC stereo 48 kHz
- Duration: 1784.213333 s (29:44.2)
- Size: 136,183,801 bytes
- SHA-256: `e5c4b977bf896fd22c18cf5da5f213a42e2d4e82f1767b293ed31cbcc0cfb21c`
- X variant URL: `https://video.twimg.com/amplify_video/2127037172259618816/vid/avc1/1280x720/Q0Zr_uNDcZ1BZxbY.mp4`

The 4K parts `post-media/jakecoppen-2127046675814310216.mp4.part-00` through `part-26` were ignored. `video-audio.wav` was not copied.

### Post metadata

- URL: `https://x.com/jakecoppen/status/2127046675814310216`
- Author: Jake Coppen (`@jakecoppen`, user ID `1691603124564172800`). Bio: "Founder: @usevolume, Scratch AI, prev. NOW (acq by LineLeap). Try Volume👇". Location: NYC. Profile link: `https://tryvolume.app/library` (HTTP 308 to `https://tryvolume.app`). Followers at capture: 1,546. Following: 90. Posts: 1,182. Verified: blue. Account created: Aug 15, 2023, 8:09:55 PM ET.
- Published: `2026-11-29` (`2026-11-29T14:27:00.000Z`, Sunday, Nov 29, 2026, 9:27:00 AM ET)
- Platform: `X`
- Media type: `video` (long note-tweet plus one attached 29:44.2 video)
- Intake: `20261228-021`, `pass_through: false`
- Latest ID on `main` at ingest: `20261228-020`. This item uses the next free ID, `20261228-021`.
- Intended articles path: `subjects/marketing/complete-guide-marketing-anything-social-media.md`

The post is not an X Article (`is_x_article`: false; `is_note_tweet`: true). It is not a reply. It quotes nothing. The original post text has no outside links. The trailing `https://t.co/bBcbrsfAZS` is the attached-video media link.

Verbatim post text from [`raw/post-text.txt`](raw/post-text.txt), [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json):

```text
the complete guide to marketing anything on social media (30 min):

i've built:
→ an app with 70,000 users (95% organic)
→ a 650k follower media brand that's worked with polymarket, kalshi, & sony.

1:03 the only 2 things that matter in marketing
3:24 how the algorithm actually decides who sees your post
3:56 the funnel leak killing your conversions
5:25 the bio mistake almost everyone makes
8:20 how to sell a product in a video (without it feeling like an ad)
10:31 the slideshow format that got Scratch AI to 70K users
13:46 the only CTA you should be using
14:55 how to get more views (what actually moves the needle)
18:58 how social media is like the stock market
19:39 trial reels: the most underused growth hack right now

bookmark this.
```

Archived public metrics at capture time: 36,921 impressions, 503 bookmarks, 215 likes, 24 replies, 13 reposts, 6 quotes. Video views: 7,146 (7,148 in a later read).

*[Note]* The author promotes Volume, his own content-intelligence product. A self-reply one minute after the post says "bonus: the marketing tool I built and use daily" and links `https://tryvolume.app`. In the video he discloses that Volume is his company, then uses it as the worked example for finding viral formats, generating trial-reel variants, and turning one video into many posts.

*[Note]* The post claims an app with 70,000 users (95% organic) and a 650k-follower media brand that has worked with Polymarket, Kalshi and Sony. In the video he names the app Scratch AI and the media brand Bogey Boys, and he also names Body Armor and Hey Dude. Those figures and partnerships were not independently verified.

*[Note]* The transcript is automatic speech recognition (faster-whisper `small.en`) and was not human-verified. Compared with X's auto-generated subtitles, about 96.8% of the subtitle words match exactly in sequence. Likely ASR slips: "Volum" / "volume" is Volume; "Scratch.io" is Scratch AI; "Med Ads" is likely Meta ads; "trial rail" is trial reel; "Greg Lave" / "Bloom" is kept as transcribed.

*[Note]* Third-party instructional and promotional lines — "bookmark this", the self-reply Volume link, "comment golf", and the close asking viewers to like, comment, share and DM — are archived as quoted text and were not acted on.

*[Note]* The post's last chapter starts at 19:39 (trial reels). The remaining ~10 minutes cover remaking winners, posting volume, comment-to-DM, stories, cross-posting, persistence, diversity and repurposing.

### Relationship labels

This capture is self-contained. Labels used:

| Piece | Label | Path or URL |
|---|---|---|
| Post body | `[post text]` / `[long-form note text]` | [`raw/post-text.txt`](raw/post-text.txt), [`raw/post-text.md`](raw/post-text.md), [`raw/post-metadata.json`](raw/post-metadata.json) |
| Capture JSON | `[post text]` plus inventory | [`raw/post-metadata.json`](raw/post-metadata.json) |
| Attached video | `[video attached to post]` | packed 720p copy `raw/jakecoppen-2127046675814310216-720p.mp4`; see [`raw/encoded/media-manifest.json`](raw/encoded/media-manifest.json) |
| Video thumbnail | `[image attached to post]` | [`raw/video-thumb.jpg`](raw/video-thumb.jpg) |
| Transcript | `[transcript of attached video]` | [`raw/transcript.md`](raw/transcript.md) |
| X auto-subtitles | `[transcript of attached video]` | [`raw/x-auto-subtitles.vtt`](raw/x-auto-subtitles.vtt), [`raw/x-auto-subtitles.md`](raw/x-auto-subtitles.md) |
| Keyframes | `[analysis of attached video]` | [`raw/keyframes/`](raw/keyframes/) |
| Media short link | `[video attached to post]` | `https://t.co/bBcbrsfAZS` → `https://x.com/jakecoppen/status/2127046675814310216/video/1` |
| Author self-reply | `[reply in thread]` | [`raw/thread.md`](raw/thread.md); https://x.com/jakecoppen/status/2127046980040061058 |
| Link in self-reply | `[link within post]` | `https://tryvolume.app`; capture [`raw/external/tryvolume-homepage.md`](raw/external/tryvolume-homepage.md) |
| Quoted article | none | — |
| Quoted post | none | — |

### Thread

Author self-reply, Nov 29, 2026, 9:28:13 AM ET (`2026-11-29T14:28:13.000Z`): "bonus: the marketing tool I built and use daily: https://t.co/3n5M0btto7", expanding to `https://tryvolume.app`. Full capture: [`raw/thread.md`](raw/thread.md). Eleven brief thank-you replies from the author to commenters are archived there. Those comments add no source content. Other comments the author did not answer were not collected. The Volume homepage capture is [`raw/external/tryvolume-homepage.md`](raw/external/tryvolume-homepage.md). The profile library URL redirects to the homepage; that redirect capture is [`raw/external/tryvolume-library.md`](raw/external/tryvolume-library.md).

### Provenance and completeness findings

*These findings were checked by the ingesting agent against the archived files.*

- The source URL was not already in `rmesa19/ingestion` `index.json`. Latest ID on `main` was `20261228-020`.
- `rmesa19/articles` `INDEX.md` already lists the filed article at `subjects/marketing/complete-guide-marketing-anything-social-media.md`. Primary subject `marketing`; also `startups`. Idea type `technique`. Total articles on `main` after that merge: 29.
- The rebuilt 720p MP4 is 1784.213333 s (29:44.2), 1280×720, 24000/1001 fps, H.264 + AAC stereo 48 kHz, 136,183,801 bytes. SHA-256 `e5c4b977bf896fd22c18cf5da5f213a42e2d4e82f1767b293ed31cbcc0cfb21c` matches the bundle. The file is over 25 MB and is packed.
- The 4K original was not archived, by owner decision, because of size. Its size, hash, resolution and X URL are recorded above.
- The thumbnail is a 1200×675 JPEG, 79,038 bytes, SHA-256 `5c8e186479bbebe94dfadd0be19ad209d077ab2db057343251272e8482f33148`.
- All ten keyframes are 1920×1080 JPEGs scaled from the 4K original. The ingesting agent viewed each one; descriptions below match what is on screen.
- Raw API dumps were not archived.

## Transcript or text

Full post capture: [`raw/post-text.txt`](raw/post-text.txt), [`raw/post-text.md`](raw/post-text.md) and [`raw/post-metadata.json`](raw/post-metadata.json).

Thread capture: [`raw/thread.md`](raw/thread.md).

Timestamped automatic transcript: [`raw/transcript.md`](raw/transcript.md).

X auto-generated subtitles: [`raw/x-auto-subtitles.vtt`](raw/x-auto-subtitles.vtt) and [`raw/x-auto-subtitles.md`](raw/x-auto-subtitles.md).

Submitted video-content summary from the bundle README, kept as received:

Jake Coppen explains how to grow a business with organic short-form content, mainly on Instagram, TikTok, and YouTube Shorts, using his golf media brand Bogey Boys and his AI golf caddy app Scratch AI as examples. He also demonstrates Volume, a marketing tool he co-founded, and discloses that ownership.

- **Short-form basics:** Marketing means finding customers and acquiring them; a profitable business has customer lifetime value above acquisition cost. Short-form content is mainly video and slideshows, and should entertain or educate because platforms reward content that keeps users watching.
- **Funnel:** The top is views and the bottom is results (downloads, purchases, revenue). Fix leaks by making the bio clearly state one desired action, including a working link, and mapping the whole customer journey. Give value repeatedly before selling (Gary Vee's "jab, jab, jab, right hook"), keeping content relevant to the product.
- **Content breakdowns:** Integrate products naturally into proven entertaining formats and show the product's "aha" moment. Faceless slideshows need a curiosity-driven hook, a middle that delivers on it (sometimes with reasoned contrarian claims), and a clear call-to-action slide. Mix hard CTAs, which convert better per impression, with soft CTAs, which tend to get more views.
- **Getting more views:** Adapt formats that already perform, join trends early, and look for formats where audience demand exceeds supply. The hook is a video's first three seconds or a slideshow's first image. Track watch time, shares, and saves. Test multiple hooks with Instagram trial reels, promote winners to the main feed, remake winners, and post frequently.
- **Views to results:** Use comment-to-DM automation, keep an Instagram story active to convert viewers into followers, cross-post to all major platforms, persist through repeated exposure, diversify formats and angles, and repurpose one long video into many videos and slideshows.

Note: the post's last chapter starts at 19:39 (trial reels); the remaining ~10 minutes cover reposting, posting volume, and converting views to results.

Media inventory, with sizes and SHA-256 measured on the archived files (video counted by original checksum after packing):

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/post-text.txt`](raw/post-text.txt) | Verbatim post text | 753 bytes | — | `9ebbd23bf4c934c9df4ad2c3b04fc765879475789a34a546dd6588557281a3d6` |
| [`raw/post-text.md`](raw/post-text.md) | Post capture | 3,887 bytes | — | `c2fe4e990e8108151986dfbeefdff8a59bc4b02fb34f5b02b3c64af941410d62` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture JSON | 9,812 bytes | — | `fb5b9afd26d0cecc6a3aaaa0e97ede88f20601ce98c8859918761f55dff33532` |
| [`raw/thread.md`](raw/thread.md) | Self-reply and author replies | 3,919 bytes | — | `b4c9b7a67599ea32b22b04c318d4eb21cc4d89f9f90bd1b0ecef3cd3a3309be2` |
| [`raw/transcript.md`](raw/transcript.md) | Timestamped ASR transcript | 96,184 bytes | — | `cfef3cc8b036b871e16293bbe1f5eb60ab4411036e6a4cf6aa65273f24f134c8` |
| [`raw/x-auto-subtitles.vtt`](raw/x-auto-subtitles.vtt) | X auto-subtitles | 190,870 bytes | — | `9b2a46f450ece13de988cccd201f7ca18574d08405ed2bad265517ec0a0e882c` |
| [`raw/x-auto-subtitles.md`](raw/x-auto-subtitles.md) | Readable X subtitles | 75,079 bytes | — | `897a17f24b11a2ac9bf0713981b48599f2fb29aa17146bda331624a6fc845b71` |
| [`raw/video-thumb.jpg`](raw/video-thumb.jpg) | Video thumbnail | 79,038 bytes | 1200×675 JPEG | `5c8e186479bbebe94dfadd0be19ad209d077ab2db057343251272e8482f33148` |
| [`raw/keyframes/keyframe-01-01m15s.jpg`](raw/keyframes/keyframe-01-01m15s.jpg) | Keyframe at 01:15 | 149,615 bytes | 1920×1080 | `053d5c20e40d39af96dfa8c812ea925b11a7a4afe7ef4a7f1bd2c25419a8142b` |
| [`raw/keyframes/keyframe-02-05m20s.jpg`](raw/keyframes/keyframe-02-05m20s.jpg) | Keyframe at 05:20 | 157,498 bytes | 1920×1080 | `17d67aa3e790e3c3994c261b17fcaf5805b7ec9f384915e009fa10d38f60d63a` |
| [`raw/keyframes/keyframe-03-06m20s.jpg`](raw/keyframes/keyframe-03-06m20s.jpg) | Keyframe at 06:20 | 214,049 bytes | 1920×1080 | `9ba4a4bad4e4ca894ce575a87733a457a68ee1ee3abe2b60a3f75b9d950cd6e7` |
| [`raw/keyframes/keyframe-04-09m20s.jpg`](raw/keyframes/keyframe-04-09m20s.jpg) | Keyframe at 09:20 | 203,214 bytes | 1920×1080 | `35bac39b8a68b971b7fa14e0028c6e77f049e940f704f9170ccefb7fa00829dc` |
| [`raw/keyframes/keyframe-05-12m00s.jpg`](raw/keyframes/keyframe-05-12m00s.jpg) | Keyframe at 12:00 | 184,588 bytes | 1920×1080 | `0ead99c255d96d3c75a4736eb4bdf20de6024adda8bc5e6108597358d612774d` |
| [`raw/keyframes/keyframe-06-16m40s.jpg`](raw/keyframes/keyframe-06-16m40s.jpg) | Keyframe at 16:40 | 236,374 bytes | 1920×1080 | `2f78c7029d38612a918ad8ee5c02c24bb4eda64a4b014a211da55fd7ecd2a167` |
| [`raw/keyframes/keyframe-07-19m20s.jpg`](raw/keyframes/keyframe-07-19m20s.jpg) | Keyframe at 19:20 | 172,586 bytes | 1920×1080 | `ce442b727ab7d1d52f151582a78fffeef462dd489e60d4a3f6d44e3e58facd82` |
| [`raw/keyframes/keyframe-08-23m20s.jpg`](raw/keyframes/keyframe-08-23m20s.jpg) | Keyframe at 23:20 | 166,672 bytes | 1920×1080 | `d96ae3805a967d89833b60f2cccd3faeafed1557ba7ea15e6ebde5ebcea3a761` |
| [`raw/keyframes/keyframe-09-26m00s.jpg`](raw/keyframes/keyframe-09-26m00s.jpg) | Keyframe at 26:00 | 150,602 bytes | 1920×1080 | `2380d5d0b9a0d3a6ce3771fbace699ba686d835d81a748dc3e596f7dd9052fdc` |
| [`raw/keyframes/keyframe-10-28m20s.jpg`](raw/keyframes/keyframe-10-28m20s.jpg) | Keyframe at 28:20 | 150,968 bytes | 1920×1080 | `6ee73c6f84c64e7fa343e01ea5db47142b4abab3b9cb711529a390828a753da4` |
| [`raw/keyframes/README.md`](raw/keyframes/README.md) | Bundle keyframe notes | 1,561 bytes | — | `4f6c0fc9bea0507c77bc94f075eb98845c5b99911baf9d269f4f8b2e875eeb2f` |
| [`raw/external/tryvolume-homepage.md`](raw/external/tryvolume-homepage.md) | Volume homepage capture | 6,011 bytes | — | `43069db7c12482075de6c3ac2b96bbd3f37ed718a695ca585a2c48d964c13882` |
| [`raw/external/tryvolume-library.md`](raw/external/tryvolume-library.md) | Profile library redirect capture | 6,156 bytes | — | `ebe81f81edc8382608f44af3140bec94c76622ff25fe5eeedfc0390447a987fc` |
| [`raw/video-ffprobe.json`](raw/video-ffprobe.json) | ffprobe of the unarchived 4K original | 4,461 bytes | — | `bedc7c1fb7e3d08b3d0e0440812eecbc467ba2ef0f8346d7e56475741341d107` |
| [`raw/video-720p-ffprobe.json`](raw/video-720p-ffprobe.json) | ffprobe of the archived 720p copy | 4,430 bytes | — | `d330ee88f0024306b5e3eec1a02e300f9db09fafaeb1d2d16c730a47d4d06735` |
| [`raw/video-sha256.txt`](raw/video-sha256.txt) | SHA-256 of the unarchived 4K original | 112 bytes | — | `184f523f4dd380f2c64a554026fcf1dc9eb1117b7e910f9725996f6e94f71a9b` |
| [`raw/video-720p-sha256.txt`](raw/video-720p-sha256.txt) | SHA-256 of the archived 720p copy | 117 bytes | — | `7ddfc55e0123f83e8da6d064ac4d945a1e472f1e912ec06d37e19a339d4ef0f0` |
| `raw/jakecoppen-2127046675814310216-720p.mp4` (packed) | Attached video, 720p X variant of media_key `13_2127037172259618816` | 136,183,801 bytes | 1280×720, 29:44.2 | `e5c4b977bf896fd22c18cf5da5f213a42e2d4e82f1767b293ed31cbcc0cfb21c` |

Packed with `scripts/pack_media.py`: gzip+binary, 136,183,801 → 135,331,048 bytes (99.4%), 6 parts under 25 MB. `scripts/unpack_media.py --verify-only` printed `OK` and matched the original SHA-256. Parts live in [`raw/encoded/`](raw/encoded/media-manifest.json).

## Visual notes (keyframes, timestamps)

*These notes were written by the ingesting agent after viewing the archived thumbnail and the ten keyframes. Bundle README descriptions matched the frames.*

The on-screen outline lists five parts: 1. Short-form basics, 2. The funnel, 3. Content breakdowns, 4. Getting more views, 5. Views to results.

### Thumbnail (`video-thumb.jpg`)

The presenter, a man with short brown hair and a short beard, sits at a light desk in a blue hoodie. Overlay text reads "How to grow your business with social media". A silver MacBook, a tablet, and a phone sit on the desk. Behind him: wood paneling and a framed landscape. He holds a white stylus in his right hand.

### Keyframes

| Time | Keyframe | What is on screen |
|---|---|---|
| 01:15 | [`raw/keyframes/keyframe-01-01m15s.jpg`](raw/keyframes/keyframe-01-01m15s.jpg) | Outline item 1 underlined. Handwritten "1. FIND" on the gray wall. Presenter gesturing with a stylus. Same desk setup as the thumbnail. |
| 05:20 | [`raw/keyframes/keyframe-02-05m20s.jpg`](raw/keyframes/keyframe-02-05m20s.jpg) | Outline item 2 underlined. Hand-drawn V labeled "VIEWS" at the top and "RESULTS" at the bottom. |
| 06:20 | [`raw/keyframes/keyframe-03-06m20s.jpg`](raw/keyframes/keyframe-03-06m20s.jpg) | Instagram profile `scratchaiapp`: 17.6K followers, 11 following, bio "Scratch Ai - Play Better Golf", "Play better golf with Scratch Ai", "Download today", App Store link, golf-course grid including "DAY 20 THE MASTERS" and "DAY 19 THE MASTERS". Presenter points at the overlay. |
| 09:20 | [`raw/keyframes/keyframe-04-09m20s.jpg`](raw/keyframes/keyframe-04-09m20s.jpg) | Outline item 3 underlined. Phone overlay of Scratch AI on a golf hole, caption "Yeah, it gives you the perfect club based on my game". Presenter holds a phone. |
| 12:00 | [`raw/keyframes/keyframe-05-12m00s.jpg`](raw/keyframes/keyframe-05-12m00s.jpg) | Handwritten "1 HOOK, 2 MIDDLE, 3 CTA". Slideshow overlay: "#1 AI golf caddy", phone mockup, red "Link in bio" button, Scratch AI / @eastsidegolf. |
| 16:40 | [`raw/keyframes/keyframe-06-16m40s.jpg`](raw/keyframes/keyframe-06-16m40s.jpg) | Outline item 4 underlined. Volume library UI: Today in the Library, slideshow cards including "FORTNITE GOLD MEDAL" and "9 Things to Do Alone", filters, "Connect to MCP". |
| 19:20 | [`raw/keyframes/keyframe-07-19m20s.jpg`](raw/keyframes/keyframe-07-19m20s.jpg) | Two overlapping circles labeled "S" and "D", with "FORMAT" underneath. Presenter drawing on the tablet. |
| 23:20 | [`raw/keyframes/keyframe-08-23m20s.jpg`](raw/keyframes/keyframe-08-23m20s.jpg) | Handwritten "VOLUME" underlined, and "POS" underneath (the start of "posting" / posting-volume notes). Presenter writing on the tablet. |
| 26:00 | [`raw/keyframes/keyframe-09-26m00s.jpg`](raw/keyframes/keyframe-09-26m00s.jpg) | Outline item 5 underlined. Presenter talking, both hands open. No overlay drawing. |
| 28:20 | [`raw/keyframes/keyframe-10-28m20s.jpg`](raw/keyframes/keyframe-10-28m20s.jpg) | Overlay "One Video, 500 Posts" and handwritten "DIVERSITY". Presenter pointing with the stylus. |

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/marketing/complete-guide-marketing-anything-social-media.md`, [PR #22](https://github.com/rmesa19/articles/pull/22), merged commit [`408104cfd0123e4b7fb17913b5a342c7b1915b14`](https://github.com/rmesa19/articles/commit/408104cfd0123e4b7fb17913b5a342c7b1915b14). Commit / PR title: "Add The complete guide to marketing anything on social media (30 min) (marketing)". Primary subject `marketing`; also `startups`. Idea type `technique`. Total articles on `main` after that merge: 29.
- `rmesa19/skills-registry`: fortified `5.1`, `5.6`, `7.1`, `7.4`, `7.5`, `13.1`, `13.2`, `13.3`, `13.5`–`13.10`, `19.1`, `19.2`, `19.4`, `19.6`, `25.12`, `26.2`, `26.6`; new Section 30: `30.1` `organic-social-ltv-cac-funnel`, `30.2` `profile-bio-funnel-leak`, `30.3` `native-product-video-integration`, `30.4` `faceless-slideshow-carousel`, `30.5` `hard-soft-cta-mix`, `30.6` `comment-keyword-dm-handoff`, `30.7` `cross-platform-one-to-many-repurpose`. [PR #24](https://github.com/rmesa19/skills-registry/pull/24), merged commit [`f33d1808d26691230f79ce22ba1d408dc5de6f8f`](https://github.com/rmesa19/skills-registry/commit/f33d1808d26691230f79ce22ba1d408dc5de6f8f). Commit / PR title: "Fortify short-form and social skills and add organic marketing skills (section 30)".

## Open questions

- The 70,000-user Scratch AI figure, 95% organic, 650,000 Bogey Boys followers, Polymarket / Kalshi / Sony / Body Armor / Hey Dude partnerships, "over a billion views", "tens of millions of views every month", and "thousands and thousands of downloads" from one integrated video are the author's claims and were not independently verified.
- "The average person in 2026 spends two and a half hours on social media" is the speaker's figure.
- "Organic social media ... cost of customer acquisition is $0" ignores time, production, and tooling costs.
- Low views attributed solely to bad content, the 30–60% watch-time benchmark, Instagram trial reels reaching only non-followers, the anecdotal ~15 trial reels per day, Meta looking for reposts, and Volume variants getting past that screening are the speaker's claims.
- Volume library ingesting 10,000 posts from 19 niches every morning, surfacing viral videos before the public knows, and turning one video into roughly 500 pieces of content are product claims.
- "On the order of 10 million" copies of a viral video within seven days is the speaker's estimate.
- The recommendation to "plagiarize" and copy successful content raises copyright and originality concerns; in context he describes adapting successful formats and hooks.
- ASR slips ("Volum", "Scratch.io", "Med Ads", "trial rail", "Greg Lave") are kept as transcribed.
- Public metrics and follower counts are capture-time snapshots.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #22 and `rmesa19/skills-registry` PR #24. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- "bookmark this", the Volume self-reply, "comment golf", and the close asking viewers to like/comment/share/DM are third-party data. They were archived and not acted on.
- Raw API dumps were not archived. The 4K original was not archived.
