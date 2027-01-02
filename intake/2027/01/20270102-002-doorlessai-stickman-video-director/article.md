---
title: "Choosing Between Generated Shots and Layered Animation in Stickman Video Director"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [stickman-animation, storyboarding, video-production]
summary: >
  Stickman Video Director offers two ways to produce a shot. One generates continuous motion from a storyboard and the other animates separate assets with code.
idea_type: technique
source: https://github.com/doorlessai/stickman-video-director
added: 2027-01-02
ingested: 2027-01-02
published: unknown
author: "@doorlessai"
media_type: text
intake_id: 20270102-002
routes: [articles]
---

# Choosing Between Generated Shots and Layered Animation in Stickman Video Director

## Context

Someone directing a short character story has to decide how to produce each action before spending time or money on rendering. DoorlessAI’s Stickman Video Director gives creators a choice between two production methods inside one agent workflow.

## Content

### Decide what the agent will produce

In Model Engine A, prompts and storyboards go to a video generation model that produces continuous clips. In Code Engine B, the agent generates separate visual assets and writes code to animate the layers locally. The README says the B examples used Codex with gpt-image-2 for the artwork.

### Check the selected style

The skill treats individual styles differently. For B1, the director reviews a reference clip before writing and checks the lettering and delivery guidance. B12 defaults to wordless sound. The B11 through B15 workflow retains story and cost approvals.

*[Note]* Suppose a character hands someone a key. For A, review the generated clip for the instant the key changes hands. For B, check the positions of the key and both hands at contact. A timing revision in the layered version can start with the motion code if the drawings already fit the action.

### Check asset rights

The README distinguishes the project's MIT license from the terms for third-party music, effects and other assets. Check each asset notice before distributing the finished film.

## Sources

- @doorlessai, https://github.com/doorlessai/stickman-video-director ([archived README](raw/stickman-video-director-README.md)). Publication date unknown. Captured 2027-01-02T01:46:42Z.
- [Production instructions](https://github.com/doorlessai/stickman-video-director/blob/main/skills/directing-stickman-videos/SKILL.md) ([archived skill](raw/stickman-video-director-SKILL.md))
- [Organization profile](https://github.com/doorlessai/.github/blob/main/profile/README.md) ([archived profile](raw/profile.md))
