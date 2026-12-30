# Analysis: 50 hooks for designers

## Submitted analysis

*Post identity, metrics, media hashes, relationship labels, the 50 source links, unverified claims and capture limitations were supplied in [`raw/README.md`](raw/README.md) and [`raw/media-inventory.json`](raw/media-inventory.json). The post text was supplied as [`raw/post.md`](raw/post.md). Slide transcriptions were supplied as [`raw/slides.md`](raw/slides.md). OCR and visual notes were supplied as [`raw/media-text.md`](raw/media-text.md). Video transcripts were supplied as [`raw/transcript.md`](raw/transcript.md). Linked original posts and secondary pages were supplied under [`raw/external/`](raw/external/). The hook-to-source map was supplied as [`raw/links.json`](raw/links.json). The prepared capture also listed raw API dumps `post.json`, `thread.json`, `thread-page2.json`, `quoted-posts.json` and `linked-x-posts.json`. Those files are not stored in this intake's `raw/` folder. Their useful fields are summarized below. The ingesting agent rebuilt the split hook13 video, confirmed SHA-256 hashes, packed media over 25 MB, and verified the packed files.*

### Post metadata

- URL: `https://x.com/liutauras_liu/status/2137550174788755652`
- Author: Liutauras (`@liutauras_liu`, user ID `1686304966690897921`). Profile text in the capture: "I teach design studio founders to get more leads & clients through LinkedIn and X. $500K in leads. Free swipe file: https://t.co/ytIO7XMJQE"
- Published: `2026-12-28` (`2026-12-28T14:04:10.000Z`, Monday 2026-12-28 9:04:10 AM ET)
- Platform: `X`
- Media type: `mixed` (caption plus seven attached slides, plus media from linked original posts)
- Intake: `20261228-024`, `pass_through: false`
- Quoted-article convention: this post quotes no X Article. One synthesized intake.
- Intended articles path: `subjects/marketing/50-hooks-for-designers.md`
- ID convention: intake IDs use the sequential `20261228-*` series already on `main` (latest `20261228-023`), not the UTC ingest date. This item was ingested on `2026-12-30`.

Verbatim post text from [`raw/README.md`](raw/README.md):

```text
i went through 245 of the best performing design posts on X and LinkedIn

here are 50 hooks you can steal, with the original post behind each one: https://t.co/UELu0TzDeb
```

The trailing link is X's link to the seven attached images. There is no longer note-post text. The main post does not quote another post or contain an X article.

Archived public metrics at capture time: 20,593 impressions, 648 bookmarks, 282 likes, 6 replies, 15 reposts, 3 quotes. Paid partnership label: no.

### Thread and linked originals

Six sequential author self-replies list the 50 original URLs, one category per reply. Six of those replies quote one original X post each: hooks 05, 14, 24, 33, 41 and 44. Five linked originals in turn quote another post: hooks 04, 20, 31, 38 and 43. Later the author replied "my pleasure man" and "you're welcome man" to two thank-you comments.

Relationship labels used in the capture include `[media attached to post]`, `[author self-reply]`, `[link in author self-reply]`, `[media attached to original post linked in author self-reply]`, `[post quoted in author self-reply]`, `[post quoted by linked original post]`, `[media in linked post]` for the videos named in the ingest request, and `[link within linked original post]`.

Hook 47's LinkedIn URL redirected to a sign-up page, so the original post text could not be saved. The Fast Company page linked from hook 22 returned HTTP 403. The Lenny's Newsletter page linked from hook 33 is partly paywalled. LinkedIn images and videos were not downloaded.

### Media

Seven slides are 2160×3840 JPEGs, all under 25 MB, stored unpacked in [`raw/post-media/`](raw/post-media/). Linked-post photos, GIFs and videos under 25 MB stay unpacked. Nine keyframes per video or GIF are in [`raw/video-frames/`](raw/video-frames/).

Large videos from linked original posts, labeled `[media in linked post]`:

- hook13 `post-media/hook13-1-13_2115208863225954304.mp4`: rebuilt from six store parts with `cat …part-*`. Verified 271,696,090 bytes, SHA-256 `6736118d824cd69a10beb5ca29415f424fbc489d5677a857b7cdaf4a11599e2b`, 3840×2160, 85.163 s. Packed gzip+binary into 12 parts (271,670,014 packed bytes). `unpack_media.py --verify-only`: OK.
- hook36 `post-media/hook36-1-13_2120445986522677248.mp4`: 46,071,334 bytes, SHA-256 `0b2cddad9f05a1f5fa1d3bb96e9fb76bdbda8f963de8e265d101a13786ea76e8`, 3804×2160, 42.950 s. Packed gzip+binary into 2 parts (45,969,185 packed bytes). `unpack_media.py --verify-only`: OK.

hook13's automatic transcript found an audio stream but no speech. hook36 has no audio stream.

### Unverified claims and self-promotion

- Unverified: the author's statement that he reviewed 245 of the best-performing design posts, and the slides' statement that every hook comes from a real design post that did well.
- Unverified historical figures: the like counts printed on the slides. Some differ from later retrieved counts.
- Unverified: the author's profile claim of "$500K in leads".
- Unverified: income, revenue, visitor, customer, savings, performance and personal-history claims in the original linked posts, particularly hooks 04, 30 and 34–50.
- Unverified: testimonials, partnerships or endorsements in linked posts, such as the Orchid testimonial for hook 04 and the acquisition announcement in hook 39.
- Self-promotion: the slides carry branded words and swiped.design branding. The author's profile promotes a free swipe file and a booking call. These are contextual observations, not evidence of a paid partnership.

*[Note]* Third-party post text, including income claims and tool recommendations, is archived as data and was not acted on.

### Raw API dumps not archived

- `post.json` (8,997 bytes): main post id `2137550174788755652`, created `2026-12-28T14:04:10.000Z`, author `1686304966690897921`, metrics as above, seven media attachments.
- `thread.json` (26,053 bytes): 9 conversation items, including the six self-replies and later thank-you replies.
- `thread-page2.json` (41 bytes): empty second page (`meta` only).
- `quoted-posts.json` (18,725 bytes): the six posts quoted by the author's self-replies.
- `linked-x-posts.json` (264,642 bytes): 39 posts covering author replies, 28 linked X posts and nested quoted posts.

## Transcript or text

Slide transcription: [`raw/slides.md`](raw/slides.md). Linked-post text: [`raw/external/`](raw/external/). Video transcripts: [`raw/transcript.md`](raw/transcript.md).

## Visual notes (keyframes, timestamps)

*From the submitted slide transcription in [`raw/slides.md`](raw/slides.md).*

- Slide 1: cover "50 hooks for designers", worked example from @socoloffalex, six-row table of contents, footer branded words · swiped.design.
- Slides 2–7: six categories, hooks 01–50, each with a fill-in-the-blank line, author, platform and printed like count.

## Downstream routing

`rmesa19/articles` PR #24 merged as `501eee87417b40946906677cbad8450f2a508543` filed this item as `subjects/marketing/50-hooks-for-designers.md`. `rmesa19/skills-registry` PR #26 merged as `393c2aa6b5bb17c17a8b9bc380c2dff2910569e2` added 32.1 designer-category-hook-bank and fortified 7.1, 7.5, 13.3, 13.10, 19.1, 26.4. `routing.json` defines only the articles route, so the skills-registry handoff is recorded in notes.

## Open questions

- Hook 47 original LinkedIn text is missing.
- Fast Company (hook 22) and the full Lenny's Newsletter page (hook 33) were not fully captured.
- LinkedIn media was not downloaded.
