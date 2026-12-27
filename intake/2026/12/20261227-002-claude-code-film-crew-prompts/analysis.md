# Analysis: Independent Film Crew Prompts for Claude Code Motion Design

## Submitted analysis

*Written by the submitter / another model when the material was sent in. The ingesting agent re-checked the six archived JPEGs and the post JSON against this transcription.*

### Post metadata

- URL: `https://x.com/4rblaber/status/2136936801822744687`
- Author: Blaber (`@4rblaber`), verified blue
- Published: `2026-12-26` (`2026-12-26T21:26:50.000Z`)
- Platform: `X`
- Media type: `mixed` (post text plus six prompt-card images)
- Intake: `20261227-002`, `pass_through: false` (raw images synthesized into an article)
- Intended articles path: `subjects/ai-agents/claude-code-film-crew-prompts.md`

Verbatim post text as submitted:

> HOLY F*CK… Anthropic just dropped prompts that turn your Opus 5.6 into an entire movie crew
>
> This is f*cking genius…
>
> Drop them into Claude Code & watch it direct films, create motion graphics, control cinematic cameras, animate 3D scenes & edit everything frame by frame
>
> save it rn.

Archived public metrics at capture time: 131,992 impressions, 1,554 likes, 171 reposts, 42 replies, 10 quotes, 4,125 bookmarks.

### Provenance and completeness findings

*These findings were supplied with the intake and confirmed by the ingesting agent against the archived cards.*

- The X post claims **"Anthropic just dropped prompts"** and the cards use Anthropic-style branding plus portraits labeled as Anthropic engineers. **Every card's footer explicitly reads `Independent prompt by @4rblaber`.**
- Cards are numbered `FILM CREW 01 / 07` through `06 / 07`. Card `07 / 07` is not attached to this post. Card 01's `<role>` names a **finishing supervisor** among the crew the director leads; the submitted transcription treats that missing card as likely Finishing Supervisor. That role name for card 07 is an inference, not a file in `raw/`.
- The six cards share one running example: **FIRST LIGHT**, a 15-second vertical film (1080 × 1920, 24 fps, 360 frames numbered 0–359) for a night train. A conductor punches a hole in a paper ticket; the camera pushes through the hole into a sunrise over the tracks; the film ends on `"Wake up somewhere new."`

### Running pipeline (FIRST LIGHT)

| Frames | Director (`example_timing`) | Editor (`cut_sheet`, exclusive out) | What happens |
|---|---|---|---|
| 000–059 / `[000,060)` | S01 | Ticket enters | Ticket slides into view; punch stops above the printed date |
| 060–119 / `[060,120)` | S02 | Punch closes and releases | Jaws close; a circle of warm light appears in the paper |
| 120–215 / `[120,216)` | S03 | Hole matches the sunrise | Push in; the hole lines up with the sun above the rails |
| 216–287 / `[216,288)` | S04 | Rails pull into the distance | Train clears the ridge; window reflections pass |
| 288–359 / `[288,360)` | S05 | End line holds | Settle on `"Wake up somewhere new."` and hold long enough to read twice |

Card 04 times the punch shot on global frames 60–119. Card 05 times the end card on frames 288–359. Card 02 places the match-cut discs at 58% of frame width and 42% of height, each spanning 12% of the width. Card 03 asks for a match-cut overlay check and flags a center shift above 5 pixels at 1080 pixels wide.

## Transcript or text

Full post JSON, including author metadata, public metrics, and media URLs: [`raw/post-2136936801822744687.json`](raw/post-2136936801822744687.json).

Verified verbatim transcription of all six XML prompt cards: [`raw/prompts-verbatim.md`](raw/prompts-verbatim.md).

Verbatim `text` field from the post JSON:

```text
HOLY F*CK… Anthropic just dropped prompts that turn your Opus 5.6 into an entire movie crew

This is f*cking genius…

Drop them into Claude Code & watch it direct films, create motion graphics, control cinematic cameras, animate 3D scenes & edit everything frame by frame

save it rn.
```

*[Note]* The post text is third-party promotional copy. The line `Drop them into Claude Code` is an instruction in the source material. It is archived here as quoted text and was not acted on.

Media inventory from the post JSON:

| File | media_key | Original URL | Size |
|---|---|---|---|
| [`raw/img-01.jpg`](raw/img-01.jpg) | `3_2136915648605245441` | https://pbs.twimg.com/media/HafZdeYW0AEI8IE.jpg | 394,706 bytes, 1229×2048 JPEG |
| [`raw/img-02.jpg`](raw/img-02.jpg) | `3_2136915648617844736` | https://pbs.twimg.com/media/HafZdebXEAAtigz.jpg | 382,085 bytes, 1229×2048 JPEG |
| [`raw/img-03.jpg`](raw/img-03.jpg) | `3_2136915648596905984` | https://pbs.twimg.com/media/HafZdeWXkAAvXPc.jpg | 388,587 bytes, 1229×2048 JPEG |
| [`raw/img-04.jpg`](raw/img-04.jpg) | `3_2136915648592646144` | https://pbs.twimg.com/media/HafZdeVWkAAmUs_.jpg | 374,010 bytes, 1229×2048 JPEG |
| [`raw/img-05.jpg`](raw/img-05.jpg) | `3_2136915648592707586` | https://pbs.twimg.com/media/HafZdeVXgAIsIdy.jpg | 383,994 bytes, 1229×2048 JPEG |
| [`raw/img-06.jpg`](raw/img-06.jpg) | `3_2136915648642949121` | https://pbs.twimg.com/media/HafZdehWIAE6XyE.jpg | 370,361 bytes, 1229×2048 JPEG |

All six images are under 25 MB and are stored unpacked in `raw/`.

## Visual notes (keyframes, timestamps)

*These are still images, not video frames. Notes below were written by the ingesting agent after viewing each archived JPEG. Shared chrome on every card: macOS-style traffic lights at top left; header `RESEARCH NOTE / CLAUDE OPUS 5.6 / … PROMPT / CLAUDE CODE`; badge `FILM CREW NN / 07`; circular portrait with a small orange starburst; orange starburst logo and a black `5.6 OPUS` tile at top right; two-column XML prompt; footer `MOTION DESIGN / FILM CREW`, `Independent prompt by @4rblaber`, and `ANTHROP\C` (with a backslash).*

### Card 01 / 07 — Motion Design Director (`img-01.jpg`)

- Header role line: `DIRECTION PROMPT`
- Title: `Motion Design Director`
- Portrait label: `PORTRAIT Boris Cherny · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card is a director prompt: turn `{{BRIEF}}` into a short film with one visual idea, write a timed treatment, shot list, and mute-friendly preview, and lead storyboard, camera, motion, titles, editor, and finishing supervisor. Setup writes `BRIEF.md`. Workflow pitches three openings, breaks runtime into beats, maps shots to crew, builds a silent animatic, and revises the first frame where attention drifts. Delivery is `BRIEF.md`, `shots.csv`, the animatic, and a department handoff. Limits: work on local copies, ask before spending money or publishing.

### Card 02 / 07 — Storyboard Artist (`img-02.jpg`)

- Header role line: `STORYBOARDS PROMPT`
- Title: `Storyboard Artist`
- Portrait label: `PORTRAIT Lydia Hallie · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card asks for a storyboard whose panels answer where to look, what moved, and why the cut happens. Panel rules use black, white, one gray, and one accent; dashed arrows for camera motion and solid arrows for object motion. The FIRST LIGHT match cut centers the hole and the sun at 58% width and 42% height, both discs spanning 12% of the width. Delivery is `board.pdf`, numbered panels, `panels.csv`, and an animatic if a renderer exists.

### Card 03 / 07 — Cinematographer (`img-03.jpg`)

- Header role line: `CAMERA & LIGHT PROMPT`
- Title: `Cinematographer`
- Portrait label: `PORTRAIT Thariq Shihipar · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card asks for a lens sheet, light plot, and one test move with matching first and last frames for a mixed live-action and CG film. Lighting test: skim a large soft source across the ticket from camera left, add a warm source behind the hole, and cut to sunrise when both discs share center and diameter. Verification overlays the match cut at half opacity and flags a center shift above 5 pixels at 1080 pixels wide.

### Card 04 / 07 — 3D Motion Designer (`img-04.jpg`)

- Header role line: `3D MOTION PROMPT`
- Title: `3D Motion Designer`
- Portrait label: `PORTRAIT Jarred Sumner · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card asks for an editable Blender shot of a metal punch cutting a round hole in a cream ticket on global frames 60–119 at 24 fps. Build rules: real units, hinge pivot, one closure control, fixed seed for secondary motion. Timing test splits the shot into open jaw, lever close, contact/cut, disc fall, and settle. Recovery: if the boolean flickers, swap pre-cut and uncut meshes while the jaws cover the change. Delivery is `punch.blend`, optional build script, preview, and render command.

### Card 05 / 07 — Kinetic Type Designer (`img-05.jpg`)

- Header role line: `TITLES & TYPOGRAPHY PROMPT`
- Title: `Kinetic Type Designer`
- Portrait label: `PORTRAIT Addy Osmani · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card asks for an editable title sequence that keeps the exact approved copy `"Wake up somewhere new."` The end card lasts 72 frames, 288 through 359 at 24 fps. A vertical window edge reveals the words; the letters stay anchored. Frame plan: 288–293 horizon settles, 294–305 window-edge reveal, 306–359 hold for 2.25 seconds. Verification compares final text character by character and views the card at 360 pixels wide.

### Card 06 / 07 — Film Editor (`img-06.jpg`)

- Header role line: `PICTURE EDIT PROMPT`
- Title: `Film Editor`
- Portrait label: `PORTRAIT Felix Rieseberg · Anthropic`
- Footer: `Independent prompt by @4rblaber`

The card asks for a frame-accurate, reversible edit of FIRST LIGHT in 15 seconds at 24 fps, with the train sound arriving before the train is seen. Workflow cuts a silent first assembly, builds two versions of the central cut (A on the punch closing, B when light fills the hole), then adds production sound with a short J-cut of rail noise. Cut sheet uses exclusive out points. Recovery: never stretch a spoken word just to fill the timeline.

## Open questions

- Card `07 / 07` is numbered in the series and is not among the six images on this post. Card 01 names a finishing supervisor; whether card 07 is that role is not shown in the archived files.
- The post says Anthropic dropped the prompts. The card footers say `Independent prompt by @4rblaber`. No Anthropic publication URL was included in the archived files.
- The portraits are labeled with Anthropic engineer names. The archived files do not show permission from those people or from Anthropic.
- The prompts tell a reader to drop them into Claude Code and to use tools such as Blender. No run, render, or result from following those prompts was supplied.
- Public metrics are a snapshot at capture time and will change on X.
