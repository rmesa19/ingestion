---
title: "Checking Explainer Video Layouts Before Rendering"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [three-js, canvas, video-production, layout-testing]
summary: >
  DoorlessAI builds explainers as HTML scenes. A layout check tests the same project in landscape and portrait before the final video encode.
idea_type: technique
source: https://github.com/doorlessai/explainer-video
added: 2027-01-02
ingested: 2027-01-02
published: unknown
author: "@doorlessai"
media_type: text
intake_id: 20270102-001
routes: [articles]
---

# Checking Explainer Video Layouts Before Rendering

## Context

A narrated chart that fits a desktop player can lose a label on a phone. DoorlessAI’s Explainer Video gives a coding agent a production sequence for turning a brief into a film that can be checked at both frame shapes.

## Content

### Make the comparison visible

The README gives the agent a concrete scale problem.

> Using explainer-video, create a 25-second 16:9 film in the wealth-scale-skyscraper style comparing $1M vs $1B in physical height, with narration, captions, Foley, and -14 LUFS 1080p MP4 output.

The production guide starts with the engine directory, style and aspect ratio. It pairs narration with a shot plan, then builds deterministic HTML scenes. The organization profile identifies Three.js and Canvas as rendering tools.

### Check both frames before mixing

The guide places this check between scene authoring and the final audio mix.

```bash
node "$EXPLAINER_ROOT/core/render/readcheck.mjs" <project-html-or-style> --aspect both
```

The final step targets a 1080p MP4 and a mix at -14 LUFS.

*[Note]* For the height comparison, pause where both amounts appear. Check whether the smaller marker stays visible when the tall building fills the portrait frame. If the caption covers the marker, move the label in the scene and repeat the check before encoding.

## Sources

- @doorlessai, https://github.com/doorlessai/explainer-video ([archived README](raw/explainer-video-README.md)). Publication date unknown. Captured 2027-01-02T01:46:42Z.
- [Production instructions](https://github.com/doorlessai/explainer-video/blob/main/skills/explainer-video/SKILL.md) ([archived skill](raw/explainer-video-SKILL.md))
- [Organization profile](https://github.com/doorlessai/.github/blob/main/profile/README.md) ([archived profile](raw/profile.md))
