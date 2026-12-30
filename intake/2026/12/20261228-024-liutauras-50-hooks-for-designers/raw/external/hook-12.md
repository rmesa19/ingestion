# Hook 12: original post

Relationship: [link in author self-reply] — author reply https://x.com/liutauras_liu/status/2137550200118116658
Short URL: https://t.co/xRq5APnzMG
URL: https://www.linkedin.com/posts/lisa-demchenko-5a7490130_a-few-designers-reached-out-about-how-i-build-ugcPost-7513687676827459586-mlSm

- Author: Lisa Demchenko
- Published: 2026-10-07 03:52:27 PM EDT
- LikeAction: 929
- CommentAction: 43

## Full text

A few designers reached out about how I build a design system from scratch these days. Here’s my process in a nutshell.

The short version: tokens first, real screens second, components last.

Tokens first.
Before any screen exists, Claude sets up the foundations: spacing (2–64), radii (8, 12, full), colours and type. Everything gets a semantic name, like text/brand and bg/surface, so every later decision has something to point at.

I design real UI, wired to the specs.
Every gap, corner and colour points at a token. No magic numbers. If I reach for a value that doesn’t exist, it’s a signal: either the scale has a gap or I’m about to make a one-off.

Claude turns what works into components.
Once a pattern holds up in a real screen, Claude turns it into a DS component, with variants, properties and token bindings, and adds it to the library.

Why components last? Components designed up front fit a guess. Components pulled out of real screens fit the product. And you never end up cleaning out a library full of things nobody used.

I run all of this in Claude Cowork now, connected to Figma. The same loop works from the terminal with Claude Code and the Figma MCP.

How do you approach it: components first, or extract them as you go? | 43 comments on LinkedIn

## LinkedIn video

The LinkedIn post includes a video (1280x719, duration PT34S). The LinkedIn video file itself was not downloaded.

Comment count: 43
