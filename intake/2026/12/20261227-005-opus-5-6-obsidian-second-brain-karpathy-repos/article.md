---
title: "Claude Opus 5.6 Builds a Second Brain in 14 Minutes"
subject: ai-agents
subjects: [ai-agents, productivity, software-engineering]
tags: [claude-opus-5-6, obsidian, second-brain, karpathy, llm-wiki, github-repos, claude-code]
summary: >
  @Mr_Buzzoni posts a 14-minute prompt that has Claude Opus 5.6 turn 7 Karpathy
  GitHub repos into an Obsidian second brain: 76 linked notes, 772 claims with
  file and line, and 17 contradictions. The attached 25-second dashboard video
  shows the reader, linker and checker loop. Frames from the archived MP4 show
  a learning-rate alert of 0.3 versus 0.6, matching the post text. The post
  quotes the ateve web-search article that gives the same wiki a way to check
  facts against the live web.
idea_type: build
source: https://x.com/Mr_Buzzoni/status/2137064936627212626
added: 2026-12-27
ingested: 2026-12-27
published: 2026-12-27
author: "@Mr_Buzzoni"
media_type: video
intake_id: 20261227-005
routes: [articles]
---

# Claude Opus 5.6 Builds a Second Brain in 14 Minutes

## Context

This item archives an X post by @Mr_Buzzoni, published 2026-12-27, that claims Claude Opus 5.6 built an Obsidian second brain from 7 Karpathy GitHub repositories and one prompt in 14 minutes. The post is useful as a record of that prompt, the seven repo URLs, Karpathy's llm-wiki gist, and a 24.9-second dashboard video of the claimed wiki. It is for people collecting AI-agent note-taking workflows, alongside the quoted ateve article that tries to keep a similar vault from going stale. Note counts, claim counts, star counts, and the 14-minute timing are the author's claims, not results measured in this archive. The video is a motion-graphics dashboard, not a screen recording of the model writing the notes.

## Content

### Post text

Verbatim post text from [`raw/post-2137064936627212626-full.md`](raw/post-2137064936627212626-full.md):

```text
i don't understand why everyone isn't doing this yet: Claude Opus 5.6 builds a second brain in 14 minutes

it got 7 of Karpathy's repos and one prompt

what came back:

> 76 linked notes
> 772 claims, each with file and line
> 17 places where his code disagrees with itself

learning rate 0.3 in one repo, 0.6 in another
good luck spotting that by hand

the 7 repos:

-> autoresearch ★103K
https://github.com/karpathy/autoresearch
-> nanoGPT ★66K
https://github.com/karpathy/nanoGPT
-> nanochat ★62K
https://github.com/karpathy/nanochat
-> llm.c ★32K
https://github.com/karpathy/llm.c
-> zero-to-hero ★27K
https://github.com/karpathy/nn-zero-to-hero
-> micrograd ★20K
https://github.com/karpathy/micrograd
-> minbpe ★11K
https://github.com/karpathy/minbpe

the prompt:

raw/ holds my repos, PDFs and notes.
Turn them into an Obsidian second brain in wiki/.

- raw/ is read-only
- start 4 subagents in parallel, one per group of files
- each one writes its own notes
- 60 to 80 notes, one idea each
- 60 to 140 words per note
- file names in kebab-case
- agree on names first, save them to wiki/index.md
- 5 or more [[note-name]] links per note
- end every claim with (raw/repo/file.py:line)
- then a fifth agent checks 40 claims and fixes the wrong ones
- it finds broken links and lonely notes
- it writes wiki/contradictions.md
- finish with a short report

the idea comes from Karpathy's llm-wiki:
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

now point it at your saved articles
```

*[Note]* The prompt and the line `now point it at your saved articles` are instructions in the source post. They are kept here as quoted text and were not acted on.

*[Note]* The star counts are the author's claims as printed in the post. They were not independently fetched from GitHub during intake. The post writes `zero-to-hero`; the GitHub URL is `karpathy/nn-zero-to-hero`.

### The prompt, kept verbatim

```
raw/ holds my repos, PDFs and notes.
Turn them into an Obsidian second brain in wiki/.

- raw/ is read-only
- start 4 subagents in parallel, one per group of files
- each one writes its own notes
- 60 to 80 notes, one idea each
- 60 to 140 words per note
- file names in kebab-case
- agree on names first, save them to wiki/index.md
- 5 or more [[note-name]] links per note
- end every claim with (raw/repo/file.py:line)
- then a fifth agent checks 40 claims and fixes the wrong ones
- it finds broken links and lonely notes
- it writes wiki/contradictions.md
- finish with a short report
```

### Video thumbnail

![Video thumbnail: Claude + Obsidian second brain dashboard](raw/video-13_2137028334844301312-thumb.jpg)

The thumbnail is one frame of the attached dashboard. Header: **CLAUDE + OBSIDIAN SECOND BRAIN**. Subtitle: **Opus 5.6 read 7 Karpathy repos and wrote 76 linked notes**. Top-right counters: **LINKS 437**, **SOURCES 772**. Status strip: **READER** 7 repos, 203 files; **LINKER** 437 links; **CHECKER** 17 conflicts. A preview card for `wiki/causal-self-attention.md` reads "Attention is the only GPT layer that mixes information across time" and **11 links, 13 sources, 109 words**. The command line is `> reader ingest raw/ --read-only`. Lower panels show SHARED CHAT, WRITE QUEUE 76/76, PAGE INSPECTOR with `raw/llm.c/train_gpt2.c:278`, GRAPH INDEX (NODES 76, LINKS 437, EDGES 3,893), RAW / IMMUTABLE with seven repo file counts and `0 edits in raw/`, SOURCE `llm.c/llmc/adamw.cuh`, CITATION MATRIX, and NIGHTLY CHECKER `OPENED 40 / 40` with `17 conflicts kept`. The still adds the public preview image. It does not show the later contradiction alerts.

### Video walkthrough

The original MP4 is 24.933 seconds, 1800×2250, H.264 at 60 fps, with a stereo AAC track, 37,844,527 bytes. It is packed in [`raw/encoded/media-manifest.json`](raw/encoded/media-manifest.json) because it exceeds 25 MB. There is no spoken voiceover on screen. Submitted analysis describes an upbeat electronic track. The ingesting agent confirmed the audio track is present and re-checked the picture against frames from the archived file.

Shared chrome: dark dashboard, title **CLAUDE + OBSIDIAN SECOND BRAIN**, subtitle **Opus 5.6 read 7 Karpathy repos and wrote 76 linked notes**, counters **LINKS 437** and **SOURCES 772**, a knowledge graph, a note preview, a command line, and lower monitoring panels.

| Time | What is on screen |
|---|---|
| `00:00` | Opening dashboard matching the thumbnail. Preview `wiki/causal-self-attention.md`. Command `> reader ingest raw/ --read-only`. |
| `00:01` | Preview `wiki/feed-forward-block.md`. SHARED CHAT includes `SAVED autoresearch.md`. |
| `00:02` | Preview `wiki/flash-attention.md`, `11 links 9 sources 89 words`. |
| `00:04` | Preview `wiki/parameter-group-learning-rates.md`. Command `> reader note --source file:line`. WRITE QUEUE `14/76`. |
| `00:07` | Preview `wiki/nanogpt.md`. Command `> linker link wiki/ --both-ways`. |
| `00:09`–`00:10` | Preview `wiki/special-tokens.md`, then `wiki/minbpe.md`. Command `> linker index --by-topic`. |
| `00:11`–`00:12` | Preview `wiki/autoresearch.md`, then `wiki/autonomous-experiment-loop.md`. Command `> checker open --claims 40`. |
| `00:14`–`00:15` | Preview `wiki/gradient-checking-against-pytorch.md`, then `wiki/gradient-summing.md`. Command `> checker fix --wrong-source`. |
| `00:17`–`00:18` | Preview `wiki/makemore-progression.md`. Command `> linker graph --lonely-notes`. |
| `00:19.5`–`00:20.0` | Yellow alert **CONTRADICTION FOUND / LEARNING RATE**: `nanochat: embedding LR 0.3` / `autoresearch: embedding LR 0.6` / `both kept, conflict marked`. Command `> checker flag parameter-group-learning-rates.md --both-sources`. |
| `00:20.5`–`00:21.0` | Alert **ROTARY EMBEDDINGS**: `nanochat: base 100,000` / `llm.c, Llama 3: base 500,000`. Command `> checker flag rotary-embeddings.md --both-sources`. |
| `00:21.5`–`00:22.0` | Alert **GRADIENT CLIPPING**: `nanoGPT: clips at 1.0` / `nanochat: no clipping at all`. Command `> checker flag gradient-clipping.md --both-sources`. |
| `00:23`–`00:24` | Dashboard returns to the opening causal-self-attention preview. NIGHTLY CHECKER `OPENED 40 / 40`. |

The `RAW / IMMUTABLE` panel lists micrograd 8 files, nn-zero-to-hero 2 files, minbpe 15 files, nanoGPT 22 files, llm.c 101 files, nanochat 48 files, autoresearch 7 files, and `0 edits in raw/`. Those file counts add to 203, matching the header `7 repos, 203 files`.

*[Note]* Submitted analysis in [`raw/video-analysis.md`](raw/video-analysis.md) recorded top-right counters as `14 MINUTES`, `437 LINKS`, `772 CLAIMS`, `17 CONFLICTS`; a learning-rate alert of `0.1` vs `0.6`; a gradient-clipping pair of `nanoGPT` vs `micrograd`; a `DATA QUEUES` panel; and `GRAPH INDEX` edges of 437. Frames from the archived MP4 show `LINKS 437` and `SOURCES 772`; learning rate `0.3` vs `0.6`; a rotary-embeddings alert; gradient clipping as `nanoGPT: clips at 1.0` vs `nanochat: no clipping at all`; a `WRITE QUEUE` panel; and GRAPH INDEX `NODES 76`, `LINKS 437`, `EDGES 3,893`. The post text's `0.3` versus `0.6` matches the archived video alert.

### Quoted web-search article

The post quotes @Mr_Buzzoni's X Article **"Karpathy's Second Brain Has One Blind Spot: The Web. I Fixed Mine in Claude Code With One API Key"**, published 2026-12-21: https://x.com/Mr_Buzzoni/status/2134983041005101518. That article is a finished written piece and is archived as pass-through intake `20261227-006`, then processed in `rmesa19/articles`.

No wiki folder, claim list, or Opus 5.6 run of the seven repos was supplied with the intake. The video is a motion-graphics demo of the claimed second brain.

## Sources

- Original post: [Claude Opus 5.6 builds a second brain in 14 minutes](https://x.com/Mr_Buzzoni/status/2137064936627212626) by @Mr_Buzzoni (Mr. Buzzoni), published 2026-12-27 (`2026-12-27T05:56:00.000Z`), with a 24.9-second video.
- Quoted article: [Karpathy's Second Brain Has One Blind Spot: The Web. I Fixed Mine in Claude Code With One API Key](https://x.com/Mr_Buzzoni/status/2134983041005101518) by @Mr_Buzzoni, published 2026-12-21 (`2026-12-21T12:03:17.000Z`). Archived as intake `20261227-006`.
- Karpathy llm-wiki gist, as linked in the post: [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- Expanded post text: [raw/post-2137064936627212626-full.md](raw/post-2137064936627212626-full.md)
- Submitted video analysis: [raw/video-analysis.md](raw/video-analysis.md)
- Video thumbnail: [raw/video-13_2137028334844301312-thumb.jpg](raw/video-13_2137028334844301312-thumb.jpg)
- Packed video manifest (original 37,844,527 bytes, SHA-256 `941fc9559bc26ffb040927248c26b41a5fd2fe12af737132b973a0f9c0191c8b`): [raw/encoded/media-manifest.json](raw/encoded/media-manifest.json)
- Packed video parts: [raw/encoded/video-13_2137028334844301312.mp4.part001](raw/encoded/video-13_2137028334844301312.mp4.part001), [raw/encoded/video-13_2137028334844301312.mp4.part002](raw/encoded/video-13_2137028334844301312.mp4.part002)
- Analysis and re-check notes: [analysis.md](analysis.md)
- GitHub URLs as printed in the post: [autoresearch](https://github.com/karpathy/autoresearch), [nanoGPT](https://github.com/karpathy/nanoGPT), [nanochat](https://github.com/karpathy/nanochat), [llm.c](https://github.com/karpathy/llm.c), [nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero), [micrograd](https://github.com/karpathy/micrograd), [minbpe](https://github.com/karpathy/minbpe)
