---
title: "Three-Pass Code Review Prompts for AI Coding Agents"
subject: ai-agents
subjects: [ai-agents, software-engineering]
tags: [code-review, prompting, test-driven-development, coding-agents]
summary: >
  Instead of one "review this code" prompt, run three narrow passes: bugs only,
  then one failing test per bug, then at most five ranked readability changes.
  Keeping them apart stops real bugs from being buried under style comments.
idea_type: technique
source: https://example.com/videos/three-pass-code-review
added: 2026-12-27
ingested: 2026-12-27
published: 2026-12-20
author: "@example-creator"
media_type: video
intake_id: 20261227-001
routes: [articles]
---

# Three-Pass Code Review Prompts for AI Coding Agents

> **Example only.** A fictional article in `templates/` that shows the required shape. The creator and URL are made up.

## Context

Anyone who asks an AI model or coding agent to review a change gets a mix of real bugs, style opinions and guesses in one list, and the bugs are easy to miss. This short video, from a creator who posts AI coding tips, offers a fix that works with any model: split the review into three prompts with one job each. It applies to pull request reviews, pre-commit checks and agent workflows that review their own output. It is for developers and agent builders who already use AI for code review. No background is needed beyond knowing what a diff and a unit test are. The video gives no measurements, so treat the benefit as the creator's claim.

## Content

The idea is to run three prompts in order on the same diff, each limited to one kind of finding.

### Pass 1: correctness only (00:06)

Exact prompt as spoken:

```text
List only bugs that would cause wrong behavior. For each one, give the file, the line and an input that fails. No style comments.
```

Keyframe at 00:10 shows the slide "Pass 1 Correctness only" with "bugs, file, line, failing input" and "no style comments":

![Slide for pass one: correctness only](raw/keyframes/0010-pass-one-correctness.png)

### Pass 2: tests (00:15)

```text
For each bug you listed, write the smallest test that fails now and passes after the fix.
```

### Pass 3: cleanup (00:22)

```text
Ignoring the bugs, list at most five changes that would make this code easier to read. Rank them, most useful first.
```

Keyframe at 00:25 shows "Pass 3 Cleanup" with "at most five readability changes, ranked":

![Slide for pass three: cleanup](raw/keyframes/0025-pass-three-cleanup.png)

### Why it works, per the creator (00:30)

> "Keeping the passes separate stops the model from burying one real bug under twenty style nits."

*[Note]* The video does not name a model or show results. The second pass doubles as a check on the first: a "bug" that can't be turned into a failing test may not be a bug.

## Sources

- Original video: [Stop asking for one code review](https://example.com/videos/three-pass-code-review) by @example-creator, published 2026-12-20, 0:36 long (fictional).
- Transcript with timestamps: [raw/transcript.txt](raw/transcript.txt)
- Keyframes: [00:10](raw/keyframes/0010-pass-one-correctness.png), [00:25](raw/keyframes/0025-pass-three-cleanup.png)
- Archived video (packed; rebuild with `python3 scripts/unpack_media.py <this folder>`): [raw/encoded/media-manifest.json](raw/encoded/media-manifest.json)
- Submitted analysis: [analysis.md](analysis.md)
