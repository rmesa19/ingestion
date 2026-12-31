---
title: "React Bits: Free Animated React Components, Backgrounds and Agent Skill"
subject: software-engineering
subjects: [software-engineering, marketing, ai-agents]
tags: [react, react-bits, animated-components, ui-components, shadcn-registry, tailwind, mcp, landing-pages, commons-clause]
summary: >
  React Bits is a free library of 220+ animated React components and backgrounds
  that you install one at a time through the shadcn CLI or copy by hand, plus an
  agent skill and five browser tools for making backgrounds, product shots, logos,
  textures and sounds. It is a quick way to give a landing page or app screen real
  motion, under an MIT + Commons Clause license that allows commercial sites but
  bans reselling the components.
idea_type: reference
source: https://github.com/DavidHDev/react-bits
added: 2026-12-31
ingested: 2026-12-31
published: unknown
author: "David Haz (@DavidHDev)"
media_type: text
intake_id: 20261231-001
routes: [articles]
---

# React Bits: Free Animated React Components, Backgrounds and Agent Skill

## Context

Landing pages, product sites and app screens often look the same because they use the same static component kits. React Bits, by David Haz, is a public GitHub repository and docs site (reactbits.dev) that offers animated React components to fix that: text reveals, cursor effects, galleries, small interface controls and shader backgrounds. Each one is copied into your own project instead of installed as a package, so you own and can edit the code. It is for developers and designers building React sites, and for coding agents working on them. The repo also ships an agent skill that tells a model how to pick, install and compose these components well. This write-up is based on the repository at commit `9dccc7e` (2026-12-29). Rudy sent the link to be filed in the articles collection, so the last part looks at how it fits his projects.

## Content

### What it is

The README describes it as:

> Animated React components for websites people remember.
> 220+ free animated components and backgrounds for React.
> Tune them yourself, or hand them to your agent.

"Every component has a live demo with controls, and comes in four flavors: JavaScript or TypeScript, styled with CSS or Tailwind." The README's category table:

| Category | Count | What you'll find |
|---|---:|---|
| Text Animations | 33 | Split text, typewriters, rotating words and scroll reveals |
| Animations | 39 | Cursor effects, hover interactions, borders and image effects |
| Components | 48 | Cards, navigation, carousels and galleries |
| Micro | 34 | Buttons, toggles, indicators and other small interface details |
| Backgrounds | 67 | Gradients, particles, grids and shader effects for whole sections |

*[Note] The component folders at this commit number 34, 39, 49, 51 and 69 (242 in all), so the README table seems to lag newer additions, mostly in Micro. The listing is in the archived `repo-component-listing.txt`.*

A few names from each category, from that listing:

- **Text Animations:** SplitText, BlurText, ScrollReveal, CountUp, RotatingText, DecryptedText, ShinyText, TextType.
- **Animations:** FadeContent, ClickSpark, GlareHover, StarBorder, LogoLoop, MetallicPaint, ImageTrail, PixelTransition.
- **Components:** SpotlightCard, Masonry, DepthCarousel, CardNav, PillNav, Dock, ProfileCard, Stepper, MagicBento.
- **Micro:** StatusMark, LatticeLoader, SquishSwitch, GlideSelect, RubberSegment, HoldButton, SignalOrb, CallChip, SourceStack, PromptBar.
- **Backgrounds:** GradientWaves, LightRays, DotGrid, Aurora, Silk, Particles, Threads, Hyperspeed, LiquidChrome.

The Micro set includes components made for AI products, such as `SignalOrb` (voice state), `CallChip` (a tool call) and `SourceStack` (the evidence behind an answer).

### How you install a component

From the README, with the shadcn CLI (the suffix picks JS or TS, then CSS or TW for Tailwind):

```bash
npx shadcn@latest add @react-bits/SplitText-TS-TW
```

Or with jsrepo:

```bash
npx jsrepo@latest add https://reactbits.dev/r/SplitText-TS-TW
```

Or by hand: open a component's Code tab, pick the flavor, and paste the files into the project.

The skill's installation guide adds that you can search and preview before writing anything:

```sh
npx shadcn@latest search https://reactbits.dev/r/registry.json --query "loader" --limit 8
npx shadcn@latest view https://reactbits.dev/r/StatusMark-TS-TW.json
npx shadcn@latest add https://reactbits.dev/r/StatusMark-TS-TW.json --dry-run
```

It also says a copied component brings its own packages ("`SplitText` needs both `gsap` and `@gsap/react`"), and to "Keep the React Bits license and copyright notice with copied source". The docs site's own dependencies include `gsap`, `motion`, `three`, `@react-three/fiber`, `ogl` and `matter-js`, which hints at what individual components pull in. *[Note] Check each component's own dependency list before adding it, because a WebGL background can add a large library to a page.*

### Using it with a coding agent

React Bits works with the shadcn MCP server, so Claude Code, Cursor, Codex, VS Code and Antigravity can find and add components. The README's setup is to add the registry to `components.json`:

```json
{
  "registries": {
    "@react-bits": "https://reactbits.dev/r/{name}.json"
  }
}
```

Then connect a client, for example `npx shadcn@latest mcp init --client claude`.

The repo also ships its own agent skill at `skills/react-bits/SKILL.md`, with four reference guides (art direction, backgrounds, interactions, installation). Its description says it is for "React landing pages, animated backgrounds, text reveals, galleries, interactive cards, loaders, controls, and sound feedback when motion or visual design is part of the task". The most useful rules in it, quoted:

> Never invent a registry item or its API.

> Keep backgrounds inside a positioned section, never fixed to the viewport.

> Give motion one clear job per region. If every effect stops, the hierarchy should survive.

> Tie feedback to real events. Test interrupted motion, keyboard and touch, slow or failed operations, and a change of motion preference. Keep content and controls usable without effects.

The skill's table for choosing by what the visitor can do:

| Need | Starting points | Deciding detail |
| --- | --- | --- |
| Light behind a headline | `LightRays`, `GradientWaves`, `DotGrid` | Direct attention, carry a horizon through the type, or show precise alignment. |
| A title entrance | `SplitText`, `FadeContent` | Stagger short words or bring a whole lockup into focus. Keep essential text visible on first paint. |
| Product cards | `SpotlightCard`, `FocusLens` | Suggest which card is active or let someone inspect a real detail. A card still needs a link or button for its action. |
| Browse work | `Masonry`, `DepthCarousel`, `LiquidDrag` | Show many at once, step through a sequence, or put one cutout and its title on stage. |
| Navigation | `PillNav`, `CardNav` | Direct destinations or grouped links. Check current route, back navigation, Escape, and focus return. |
| Choices and settings | `SquishSwitch`, `RubberSegment`, `GlideSelect` | A binary setting, a few visible alternatives, or a longer list. Separate draft changes from saves. |
| Waiting or progress | `LatticeLoader`, `StatusMark`, `RefineFrame` | Waiting with no known duration, a task with explicit states, or a media job with a real preview. |
| Agent activity | `SignalOrb`, `CallChip`, `SourceStack` | Show voice state, a tool call, or the evidence behind an answer. Keep the answer itself easy to read. |

The backgrounds guide gives a layering recipe for a hero: the section owns the background (`position: relative`, `isolation: isolate`), the art fills an absolute layer with `aria-hidden="true"` and `pointer-events: none`, a soft gradient sits above the art and below the copy, and the art layer alone fades into the next section's exact surface color. Its example starts a `GradientWaves` hero with `motionOK` false on the server and first render, then turns it on after mount from the app setting and `prefers-reduced-motion`.

The interactions guide ties each loader to a real state, for example `StatusMark` takes `pending`, `running`, `done`, `failed`, `cancelled`, and "During `running`, omit `progress` when unknown." For a `SquishSwitch` it warns that "Crossing the midpoint three times can produce three changes before release", so a save should fire once, on the final value.

*[Note] The skill's files are instructions written for an agent. They are kept here as quoted material. The skill closes by pointing to React Bits Pro "only when relevant".*

### Five free browser tools

From the README:

- **Background Studio:** browse every animated background, start from a preset and tune it live. Export the code, a high-resolution image or a looping MP4 or WebM video.
- **Center Stage:** turn a screenshot or screen recording into a product shot on phones, laptops and browsers, with 3D tilt, depth of field, shadows and type. Export 4K images, 4K video, GIFs or a link.
- **Shape Magic:** design a logo mark from shapes, patterns, text or your own SVG, then give it a 3D material like chrome, glass or neon. Export SVG, PNG, favicons, video or React.
- **Texture Lab:** run photos, videos or your camera through 160 one-click styles and 75+ stackable effects, from ASCII and halftone to glass and glitch.
- **Sound Lab:** audition 200 interface and video sounds, tune them, then install one with a single command or download WAV, MP3 or OGG.

### License: MIT + Commons Clause

This is not plain MIT. From `LICENSE.md`:

> You may use this Software, including for any commercial purpose, **so long as you do not sell, sublicense, or redistribute the components themselves-whether alone, in a bundle, or as a ported version.**

> What you make with the tools is yours to use. You can use exported code, images, videos, and audio files in any personal or commercial application, website, or product, including paid ones. **You may not sell or redistribute the exports on their own, either individually or as the product itself, such as a sound, texture, background, or template pack.**

What that means in practice *[Note: Claude's reading, not legal advice]*:

- **Allowed:** using components in your own app, a paid SaaS, or a client's website you build for a fee, as long as the copyright and permission notice stays with the copied code.
- **Not allowed:** selling a UI kit, template pack or theme made of React Bits components, publishing a port of them, or offering the tools as a hosted service.
- Some Texture Lab and Shape Magic effects are adapted from Paper Shaders (Apache 2.0) and Shaders.com (MIT), with notices in the tools' folders.

### Pro and other ports

React Bits Pro is a paid add-on (annual or lifetime) with more components, marketing blocks, app UI, Next.js and Astro templates, an MCP server and an "Agent Kit". The README quotes praise from `@shadcn` and `@juandadotdev`. *[Note] Those are vendor testimonials, not checked.* Official ports exist for Vue (vue-bits.dev), Svelte (sveltebits.xyz) and Solid (solid-bits.dev).

### Why it's a good idea

*[Note] This section is Claude's own reading.*

- **You own the code.** Copy-in components avoid a heavy dependency and can be edited freely, which suits a product with its own design system.
- **Agent-ready.** A shadcn registry plus a written skill means a coding agent can search, preview and install the exact variant, instead of guessing an API.
- **Quality rules come with it.** The skill's rules (no fixed backgrounds, motion tied to real state, reduced-motion fallbacks, a still frame that works on its own) are good practice for any animated UI, with or without this library.
- **Marketing assets for free.** Center Stage and Background Studio produce launch visuals from screenshots without a designer.

### How Rudy could use it

*[Note] Claude's suggestions, based on what the project notes say about each project. Nothing has been built.*

- **CoachLoom (React 19 + TypeScript + Vite).** The components install straight into the cloud app. Good fits: `StatusMark` or `LatticeLoader` for honest loading and job states, `CountUp` for a coach milestone shown once, `SquishSwitch` or `RubberSegment` for settings with the save handled once on the final value, and `SpotlightCard` for coach package cards. Keep CoachLoom's own design tokens, and use the TS-CSS or TS-TW variant that matches neighbouring code.
- **CoachLoom marketing.** Center Stage can turn staging screenshots into phone mockups for the Instagram plan in `rmesa19/social-calendar`, and Background Studio can export a looping video background for a reel. *[Note] The license lets exports be used in "any personal or commercial application, website, or product"; posting them as part of a social post seems covered, but don't sell them as a pack.* The coachloom.app waitlist page is a static site, so a component would need React there, or the background could be used as an exported video or image.
- **Soliloquy Designs client sites.** Using components inside a client's site is allowed. Keep the license notice in the copied files, and don't bundle the components into a template or kit that Soliloquy sells. *[Note] Check each client site's stack first; the components need React.*
- **SJU law association site.** A restrained text reveal or `Masonry` gallery for photos the admins upload could fit, if the site is React. *[Note] Stack not checked.*
- **Twitch panels.** Shape Magic and Texture Lab can make panel art and a logo mark for the infamousruu channel.
- **Agent workflow.** Adding the `@react-bits` registry and the repo's `SKILL.md` to a project lets Claude or Codex install components in the same way each time, which suits Rudy's cross-model handoffs.

## Sources

- Repository: https://github.com/DavidHDev/react-bits (author David Haz, `@DavidHDev` on GitHub), read at commit `9dccc7e0f435e05c78c1464bce375cd37281b7d1`, 2026-12-29 15:15:44 +0200. Publication date of the repository: unknown.
- Docs and links named in the README, not fetched for this article: https://reactbits.dev/get-started/installation, https://reactbits.dev/get-started/mcp, https://reactbits.dev/tools, https://reactbits.dev/llms.txt, https://reactbits.dev/r/registry.json, https://pro.reactbits.dev
- License: [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)
- Submitted by Rudy in chat, 2026-12-31: "Run this through articles https://github.com/DavidHDev/react-bits"
- Archived files in this intake:
  - [README](raw/repo/README.md), [LICENSE](raw/repo/LICENSE.md), [CONTRIBUTING](raw/repo/CONTRIBUTING.md), [package.json](raw/repo/package.json)
  - [Agent skill SKILL.md](raw/repo/skills/react-bits/SKILL.md) and its references: [art direction](raw/repo/skills/react-bits/references/art-direction.md), [backgrounds](raw/repo/skills/react-bits/references/backgrounds.md), [interactions](raw/repo/skills/react-bits/references/interactions.md), [installation](raw/repo/skills/react-bits/references/installation.md)
  - [README hero image](raw/repo/public-assets-readme/hero-light.webp)
  - [Component folder listing](raw/repo-component-listing.txt) (generated by Claude from the repo tree)
  - [Analysis and intake notes](analysis.md)
