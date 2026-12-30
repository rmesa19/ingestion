# Analysis: mikasa on Lauren Tan's coordinator roster, 10 free agent tools, and a Grok Bot usage course

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels, unverified claims and the capture inventory were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). The video transcript was supplied as [`raw/transcript.md`](raw/transcript.md). OCR and visual notes were supplied as [`raw/media-text.md`](raw/media-text.md). Pages linked from the main post were supplied under [`raw/external/`](raw/external/). The quoted article text is copied here as [`raw/quoted/article.md`](raw/quoted/article.md). The quoted article's images, embedded posts, nested videos and remaining external pages live on pass-through intake `20261228-030`. The prepared capture also listed raw API dumps `post.json`, `thread.json`, `thread-page2.json` and `quoted/quoted-and-embedded-posts.json`. Those files are not stored here. The ingesting agent rebuilt the split 206-second video, confirmed its SHA-256, packed it, and verified the packed file.*

### Post metadata

- URL: `https://x.com/m1kasa_ai/status/2137999269151863214`
- Author: mikasa (`@m1kasa_ai`, user ID `1674331628993126400`). Bio: "rare name xd"
- Published: `2026-12-29` (`2026-12-29T19:48:42.000Z`, Tuesday 2026-12-29 2:48:42 PM ET)
- Platform: `X`
- Media type: `video`
- Intake: `20261228-029`, `pass_through: false`
- Companion: quoted X Article by another author archived as pass-through intake `20261228-030`, relationship `[article quoted in post]`
- Intended articles path: `subjects/ai-agents/m1kasa-lauren-tan-perf-demon-roster.md`
- ID convention: the post date is 2026-12-29, but intake IDs follow the sequential `20261228-*` series on `main` (latest `20261228-023`), not the post date and not a fresh `20261230-*` day counter. Intakes `20261228-022` and `20261228-023` were also ingested on `2026-12-30` and kept the `20261228` prefix. This item is `20261228-029`.

The full note-tweet text is in [`raw/post.md`](raw/post.md) and [`raw/README.md`](raw/README.md). The post attaches a 206-second vertical video and quotes gatsby's article. No author self-replies were found.

Archived public metrics at capture time: 21,560 impressions, 295 bookmarks, 172 likes, 2 replies, 18 reposts, 0 quotes, 6,420 video views. Paid partnership: false.

### Video

`post-media/video-2137998794318839809.mp4`: rebuilt from two store parts. Verified 52,411,441 bytes, SHA-256 `cc8e4877b5ede7ec2ab4d0856a2d5652d2e67afe6ad581953d16d40ae78c6c09`, 1080×1920, 206.001 s. Packed gzip+binary into 3 parts (52,076,026 packed bytes). `unpack_media.py --verify-only`: OK. Ten keyframes are in [`raw/video-frames/`](raw/video-frames/).

The automatic transcript describes Omarchy Linux VM control, a disk-cleanup bot named Crumb, and pstack evals before a pull request lands. It does not contain "Perf Demon", "4,730", "$46.9M", "1.88 million" or "31,000 bookmarks".

### Unverified claims and self-promotion

- Unverified: that Lauren Tan is a SpaceXSI engineer; that her earlier post had 1.88 million views and 31,000 bookmarks; that the video is a livestream.
- Unverified: the quotation attributed to Lauren Tan about rejecting 4,730 bad pull requests. This wording does not appear in the video transcript.
- Unverified: $46.9M saved in broken builds, 4,730 bad PRs blocked, and the claim that her setup outships whole engineering organizations.
- Unverified: "Everything below is 100% FREE" and "Total cost: $0". docs.x.ai lists paid API pricing. Grok-1 needs substantial GPU hardware. The quoted article describes paid Grok Bot subscriptions.
- Microsoft AutoGen, listed as a resource, is archived according to its README.
- Nothing collected shows that Lauren Tan, SpaceXSI or @0xg4tsby endorses this post. The 99%/1% statement is unsupported.
- The post is hype framing around a video and a tool list. It does not sell a product of mikasa's own in the captured text.

*[Note]* Bookmark/save calls to action and the ten tool links are third-party data. They were archived and not acted on.

### Raw API dumps not archived

- `post.json` (66,716 bytes): post id `2137999269151863214`, created `2026-12-29T19:48:42.000Z`, note_tweet present, metrics as above, quoted-post reference and video attachment.
- `thread.json` (60,603 bytes): search returned only the main post.
- `thread-page2.json` (41 bytes): empty second page.
- `quoted/quoted-and-embedded-posts.json` (92,494 bytes): the quoted article post plus 10 related posts.

## Transcript or text

Post: [`raw/post.md`](raw/post.md). Main-video transcript: [`raw/transcript.md`](raw/transcript.md). Quoted article copy: [`raw/quoted/article.md`](raw/quoted/article.md).

## Visual notes (keyframes, timestamps)

*From [`raw/media-text.md`](raw/media-text.md) and the ten main-video keyframes.* Split screen: webcam plus a Mac Grok Bot chat signed in as "lauren". Sidebar bots include matcha, omarchy, dango (pstack) and crumb. Frames do not show a bot labeled Perf Demon.

## Downstream routing

`rmesa19/articles` PR #24 merged as `501eee87417b40946906677cbad8450f2a508543` filed this post as `subjects/ai-agents/m1kasa-lauren-tan-perf-demon-roster.md`. `rmesa19/skills-registry` PR #26 merged as `393c2aa6b5bb17c17a8b9bc380c2dff2910569e2` added no new skills and fortified 11.2, 11.3, 11.9, 20.1, 20.4, 29.2, 31.1. `routing.json` defines only the articles route, so the skills-registry handoff is recorded in notes.

## Open questions

- The caption's 1.88M views, 4,730 PRs and $46.9M claims are unverified and absent from the video transcript.
- Attribution of the video to Lauren Tan was not independently verified beyond the on-screen account name "lauren".
