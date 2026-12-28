# Analysis: Opus 5.6: How to Build a 3D Motion Factory (Full Course)

## Submitted analysis

*This item arrived as a finished X Article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo.*

### Article metadata

- URL: `https://x.com/de1lymoon/status/2135367377093050517`
- X Article: `https://x.com/i/article/2131342090516766720`
- Author: Alex (`@de1lymoon`, user ID `962314221211062273`)
- Published: `2026-12-22` (`2026-12-22T13:30:30.000Z`)
- Platform: `X`
- Media type: `mixed` (article text and cover image)
- Intake: `20261228-010`, `pass_through: true`
- Status: `routed` after the already-completed handoff to `rmesa19/articles` was recorded
- Intended articles path: `subjects/ai-agents/opus-5-6-3d-motion-factory-full-course.md`

The article was quoted by `@de1lymoon` in `https://x.com/de1lymoon/status/2137302400721379668` (intake `20261228-009`). Relationship label in the capture: `[article quoted in post]`.

The article's own title is **"Opus 5.6: How to Build a 3D Motion Factory (Full Course)"**. It is a 7-lesson 3D / Blender course retuned for Opus 5.6: studio brief, concept-to-mesh, Blender cleanup, materials and light, a render-look-fix loop, mocap animation, and props from Claude 3D Builds, plus 10 extra daily-work prompts.

The capture records **7 lessons**, **21 code blocks**, **2 tables**, **23 code/table blocks** in total, and **11 embedded posts**. All 23 code/table blocks match the X API article entities. The 11 embedded post IDs match the X API set; they are placed in fxtwitter article order.

The quoting post's lead-in, kept as posted in [`raw/post-metadata.json`](raw/post-metadata.json):

> i don't think people realize how good Opus 5.6 is for creating anime
>
> give Claude the right 12 GitHub repos and you've got the foundation for your own f*cking anime studio
>
> ...
>
> save this and build one 30 second cut this weekend

The article post's own caption, from `quoted_article.post_text`:

> The biggest mistake in 3D right now:
>
> prompting Opus 5.6 like an image model and getting plastic renders...
>
> give it a brief, a reference and a way to check its own render
>
> I'll show you how, with 20 ready prompts inside:

Archived public metrics for the quoted article post at capture time: 387,322 impressions, 981 bookmarks, 377 likes, 34 reposts, 3 quotes, 18 replies.

*[Note]* The article body includes copy-paste prompts with braces, the line "Every prompt has braces. Fill them in and paste.", and the closing "Post it and tag me, I want to see what your studio makes." Those lines are third-party instructional text. They are archived as quoted text and were not acted on.

*[Note]* The quoting post is a 2D anime repo list. This article is a 3D / Blender pipeline. They share an author and an Opus 5.6 framing.

### Relationship labels

| Piece | Label | Path or URL |
|---|---|---|
| Complete article Markdown | `[article quoted in post]` | [`raw/quoted-article.md`](raw/quoted-article.md) |
| Capture JSON | `[article quoted in post]` | [`raw/post-metadata.json`](raw/post-metadata.json) `quoted_article` |
| Cover | `[image attached to quoted article]` | [`raw/article-media/cover-HaJX4z7WUAA3ryR.jpg`](raw/article-media/cover-HaJX4z7WUAA3ryR.jpg) |
| Quoting post | quoted by | intake `20261228-009`, `https://x.com/de1lymoon/status/2137302400721379668` |
| Launch post | `[link within quoted article]` | `https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6` |
| mcp-for-blender README | `[link within quoted article]` | `https://raw.githubusercontent.com/ahujasid/mcp-for-blender/HEAD/README.md` |
| 11 embedded posts | `[embedded post in quoted article]` | listed in `raw/post-metadata.json` `embedded_posts_in_article_order` |

## Transcript or text

Complete Markdown capture with the article text, 21 code blocks, 2 tables, 11 embedded posts, and the cover image reference: [`raw/quoted-article.md`](raw/quoted-article.md).

The 7 lessons named in the capture are: the studio brief; concept to mesh; cleanup in Blender; materials and light; the render, look, fix loop; animation; and props with Claude 3D Builds.

The full article body is **not** duplicated in this `analysis.md`. Processing happens in `rmesa19/articles` from the files in `raw/`.

The capture notes that the quoted article has a cover image and no additional article media entities. Embedded posts contain their own videos, which were not downloaded because they are references inside the quoted article rather than media of the primary post.

Media inventory (all under 25 MB, stored unpacked):

| File | What it is | Size | Dimensions | SHA-256 |
|---|---|---|---|---|
| [`raw/quoted-article.md`](raw/quoted-article.md) | Complete article Markdown, including 21 code blocks, 2 tables, 11 embeds and the cover reference | 22,098 bytes | — | `52e7f7303b3f45a4f3f0f6ac0f03337c6eb55e2ce712afb04ffe39e37282d797` |
| [`raw/post-metadata.json`](raw/post-metadata.json) | Capture of the quoting post and this quoted article | 28,307 bytes | — | `7bd1ecb4a713b6cadb8fa25db5567dc4b4b209591c2533ac8d6fe9f65d7bf83c` |
| [`raw/article-media/cover-HaJX4z7WUAA3ryR.jpg`](raw/article-media/cover-HaJX4z7WUAA3ryR.jpg) | Cover, 1983×793 | 290,875 bytes | 1983×793 JPEG | `ede507db3da7e412cf78c5dc5637d86749ce32a169f7bf2d82a2d74933b31327` |

The article Markdown embeds the cover inline as `article-media/cover-HaJX4z7WUAA3ryR.jpg`.

## Visual notes (keyframes, timestamps)

*This is the article cover, not a frame of the quoting post's video. Notes were written by the ingesting agent after viewing the archived image.*

![Cover: Opus 5.6, How to Build a 3D Motion Factory (Full Course)](raw/article-media/cover-HaJX4z7WUAA3ryR.jpg)

The cover is a cream field with pixel-art orange and purple bursts, plus small green plant sprigs at the bottom. A brown retro television sits in the centre. Its peach screen shows a white Claude spark and **Opus 5.6**. Below the set, large black type reads **Opus 5.6**, and a second line reads **How to Build a 3D Motion Factory (Full Course)**.

What it adds: it is the article's title card. It does not add lessons, prompts, benchmark numbers or Blender steps.

## Downstream routing already completed

*Recorded by the ingesting agent from the already-merged handoffs named in the intake request. This repo's `routing.json` currently defines only the `articles` route, so the articles handoff is the `routed` entry. The skills-registry handoff is recorded here and in `manifest.json` notes.*

- `rmesa19/articles`: `subjects/ai-agents/opus-5-6-3d-motion-factory-full-course.md`, [PR #14](https://github.com/rmesa19/articles/pull/14), merged commit [`8822fd8a7938fb5838cd75760ab25e1fb5acd34e`](https://github.com/rmesa19/articles/commit/8822fd8a7938fb5838cd75760ab25e1fb5acd34e). Commit message: "Add de1lymoon anime studio list and 3D motion factory course (ai-agents) (#14)".
- `rmesa19/skills-registry`: `master-ai-skills-registry.md` section 24 (`24.1`–`24.8`, Opus 5.6 3D Motion Factory) plus fortified existing skills, [PR #14](https://github.com/rmesa19/skills-registry/pull/14), merged commit [`af74cc8991ff769cece6ed42ce41106e41ce29e5`](https://github.com/rmesa19/skills-registry/commit/af74cc8991ff769cece6ed42ce41106e41ce29e5). Commit message: "Add 2D anime pipeline and 3D motion factory skills (sections 23-24) (#14)". The same PR also added section 23 for the quoting 2D anime post.

## Open questions

- Embedded demo videos inside the 11 quoted posts were not in the intake package, so they are not archived here. The tweet text of each embed is kept in `raw/quoted-article.md`.
- Benchmark percentages, API prices, effort-index scores, cost-per-task figures, and the "up to 2x usage until January 3" line are author-stated. They were not independently verified in this archive. The effort table in the source leaves the Low and Medium cost cells empty.
- Two embedded posts are dated November 2026 and describe pre-release or routed Opus 5.6 runs, before the 21 December 2026 launch named in the article. Those dates are kept as recorded.
- Public metrics on the quoted post are a snapshot at capture time and will change on X.
- Downstream routing was already completed before this intake was archived: `rmesa19/articles` PR #14 and `rmesa19/skills-registry` PR #14. Ingestion records the articles handoff; skills-registry is noted in `manifest.json` because `routing.json` defines only the articles route.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
- The quoting 2D anime post is a separate intake, `20261228-009`.
