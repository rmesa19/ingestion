# Media transcription — @m4lkxx post 2114338456750997922

X Article: **Harness, Loops, Graphs: What Each Layer Fixes and What It Breaks**
Post: https://x.com/m4lkxx/status/2114338456750997922
Article: https://x.com/i/article/2114299133674565632

Six PNG images: one cover and five diagrams inside the article. All are dark charcoal slides with thin white line art and uppercase labels, signed in the same "HLG" series. Every image was opened and read. No video is attached.

The X API lists the body images in `article.media_entities` order, which is not reading order. Reading order below follows the slide numbers printed on the images (HLG / 02 through HLG / 06) and the article headings that introduce them. The cover has no slide number.

| File | Role | Slide label | Size | Dimensions |
| --- | --- | --- | --- | --- |
| cover-00-HVegcI_W0AAQV7H.png | cover | (none) FIELD NOTE / AGENT SYSTEMS | 70,130 bytes | 2000x800 |
| img-04-HVegoNWXYAAC7Lm.png | body, "The 30-second map" | HLG / 02 / THE MAP | 116,732 bytes | 2000x960 |
| img-01-HVeD8HkXMAAPs_b.png | body, "And the ladder you climb with them" | HLG / 03 / THE LADDER | 111,768 bytes | 2000x960 |
| img-03-HVeEaPmXMAAP-av.png | body, Level 3 evidence ranking | HLG / 04 / THE CHECK | 104,168 bytes | 2000x960 |
| img-02-HVehtA8X0AAPYv4.png | body, Level 6 price of undo | HLG / 05 / THE GATES | 100,502 bytes | 2000x960 |
| img-05-HVeh6vKXUAAog6e.png | body, "Which level are you on?" | HLG / 06 / DIAGNOSTIC | 119,289 bytes | 2000x960 |

## cover-00 — Cover

Top left: FIELD NOTE / AGENT SYSTEMS
Top right: ENVIRONMENT / EVIDENCE / AUTHORITY

Title: HARNESS, LOOPS, GRAPHS
Subtitle: THE 7 LEVELS FROM BABYSITTING TO FLEET

A staircase of eight outlined blocks rising left to right, numbered along the baseline:
- 0, a small block labeled YOU
- 1 and 2, labeled HARNESS
- 3 and 4, labeled LOOPS
- 5 and 6, labeled GRAPHS
- 7, the tallest block, labeled LEARN

Footer, four phrases under the staircase: WHAT IT CAN DO | WHAT IS TRUE | WHAT HAPPENS NEXT | WHAT NEVER REPEATS

## img-04 — HLG / 02 / THE MAP

Top left: HLG / 02 / THE MAP
Top right: @M4LKXX

Title: RIGHT PIECES, EACH PIECE RIGHT
Subtitle: THE GRAPH PICKS THE PIECES. EACH LOOP CHECKS ONE. THE HARNESS HOLDS BOTH

Nested diagram:
- Outer solid frame, labeled 01 / HARNESS / ENVIRONMENT. Along its bottom edge: TOOLS · STATE · WALLS · TRACES
- Inner dashed frame, labeled 02 / GRAPH / AUTHORITY
- Inside the dashed frame, left to right:
  - SCOPE box
  - four arrows from SCOPE to four stacked nodes: FIX, AUDIT BILLING, AUDIT ADMIN, DOCS. Each of those four nodes has a small circular-arrow (loop) icon.
  - the four nodes converge into MERGE, labeled underneath "code node"
  - MERGE → GATE → PR
  - a dashed return arrow runs from GATE back to the FIX / audit / docs column, labeled RERUN ONLY WHAT FAILED
- Above the loop icons: 03 / LOOP / EVIDENCE

Footer: HARNESS = CAN | LOOP = TRUE | GRAPH = NEXT

## img-01 — HLG / 03 / THE LADDER

Top left: HLG / 03 / THE LADDER
Top right: @M4LKXX

Title: EVERY FIX CREATES THE NEXT FAILURE
Subtitle: EIGHT LEVELS. EACH ONE EXISTS BECAUSE THE ONE BELOW BREAKS

Eight rising boxes, left to right:

| Box | Name | Label | Text |
| --- | --- | --- | --- |
| L0 / CHAT | YOU | BREAKS | you are the bottleneck |
| L1 / HARNESS | HANDS | BREAKS | no memory, no walls |
| L2 / HARNESS | MEMORY | BREAKS | confidently wrong |
| L3 / LOOP | THE CHECK | BREAKS | repeats the mistake |
| L4 / LOOP | FEEDBACK | BREAKS | right steps, wrong shape |
| L5 / GRAPH | SHAPE | BREAKS | retries destroy good work |
| L6 / GRAPH | GATES | BREAKS | never gets smarter |
| L7 / LEARN | LESSONS | RESULT | same mistake never costs twice |

Footer: CLIMB IN ORDER. DESIGN FROM THE CHECK

Note: the subtitle says "eight levels" because it counts Level 0 through Level 7. The post and article title say "7 levels".

## img-03 — HLG / 04 / THE CHECK

Top left: HLG / 04 / THE CHECK
Top right: @M4LKXX

Title: THE EVIDENCE LADDER
Subtitle: A CHECK IS ONLY AS STRONG AS THE WEAKEST PROOF IT ACCEPTS

Left axis: HARD TO FAKE at the top, EASY TO FAKE at the bottom, with a vertical line between them.

| # | Kind | Description | Tag |
| --- | --- | --- | --- |
| 01 | DETERMINISTIC | tests exit 0 · schema validates · build compiles | PROOF |
| 02 | OBSERVABLE | the trace: did it run the test, or just say so | PROOF |
| 03 | INDEPENDENT | a reviewer in a separate context and prompt | SIGNAL |
| 04 | SELF-REPORT (dashed border) | "I'm confident" · "looks good" · "no errors" | NOT A CHECK |

Footer: LOOP ON EVIDENCE, NOT ON CONFIDENCE

## img-02 — HLG / 05 / THE GATES

Top left: HLG / 05 / THE GATES
Top right: @M4LKXX

Title: GATE ON THE PRICE OF UNDO
Subtitle: NOT ON HOW SURE THE MODEL IS

Three cards:

1. REVERT A COMMIT / **ONE-CLICK UNDO** / docs · tests / one function / → SHIPS ON GREEN
2. FIX WHAT IT TOUCHED / **CLEANUP UNDO** / shared helpers · schemas / auth flow / → GREEN + TRACE + REVIEW
3. IT ALREADY HAPPENED (dashed border) / **NO UNDO** / migrations · deletes / sent emails · money / × A PERSON SIGNS

Footer: THE MODEL LABELS THE CHANGE. CODE DECIDES WHAT THE LABEL UNLOCKS

## img-05 — HLG / 06 / DIAGNOSTIC

Top left: HLG / 06 / DIAGNOSTIC
Top right: @M4LKXX

Title: WHICH LEVEL ARE YOU ON?
Subtitle: READ FROM THE TOP. STOP AT YOUR FIRST SYMPTOM

Columns: SYMPTOM | MISSING LEVEL

| Symptom | Missing level |
| --- | --- |
| You copy-paste between chat and terminal | → L1 HARNESS: HANDS |
| The agent retries what it already tried | → L2 HARNESS: MEMORY |
| "Done" means nothing until you check | → L3 LOOP: THE CHECK |
| Retries burn budget on the same error | → L4 LOOP: FEEDBACK |
| Every step is right, the whole is slow | → L5 GRAPH: SHAPE |
| One failure means rework, all needs you | → L6 GRAPH: GATES |
| The same mistake shows up every week | → L7 LEARNING |

Footer: THAT IS YOUR NEXT LEVEL. NOT THE ONE AFTER IT

## Code blocks dropped from the plain text

The API plain text leaves blank lines where these 13 blocks sat. Verbatim from `article.entities.code`, in API order (not article order):

### Code block 0

```
-> FIX auth/refresh.py ------\
ISSUE #482  ->  SCOPE  ->  -> AUDIT billing -------------> MERGE -> GATE -> PR
                         -> AUDIT admin --------------/
                         -> UPDATE docs --------------/
```

### Code block 1

```
FAILED      test_expired_session_redirect
EXPECTED    302 -> /login
SAW         302 -> /dashboard      (auth/refresh.py:61)
FENCE       auth/refresh.py only
DEAD ENDS   middleware reorder
```

### Code block 2

```
STRONGEST   deterministic   tests exit 0, schema validates, build compiles
            observable      the trace: did it really run the test, or just say so?
            independent     a reviewer in a separate context, with a separate prompt
WEAKEST     self-report     "I'm confident", "looks good", "no errors"
```

### Code block 3

```
PROGRESS.md
  goal       fix #482: login redirect loop
  tried      reorder auth middleware  ->  still red
  known      only happens when the session cookie is expired
  next       inspect auth/refresh.py
  never      touch migrations/
```

### Code block 4

```
GREEN when
  a new test reproduces #482 and FAILS on the current code
  the same test PASSES after the fix
  the full suite is green
  the diff touches only auth/
```

### Code block 5

```
FAILURE                                      LESSON BECOMES               LAYER
agent could not see production logs          read-only log tool           HARNESS
retried a dead approach from last week       entry in the never list      HARNESS (memory)
"fixed" with no reproducing test             new required check           LOOP
billing and admin audits overlapped          new split rule               GRAPH
```

### Code block 6

```
EXIT when
  green                          ->  done
  the same SAW comes back twice  ->  stop and escalate
  budget spent                   ->  stop and escalate
```

### Code block 7

```
ONE-CLICK UNDO   revert a commit         docs, tests, one function           ships on green
CLEANUP UNDO     fix what it touched     shared helpers, schemas, auth flow  green + trace + second opinion
NO UNDO          it already happened     migrations, deletes, sent emails, $  a person signs
```

### Code block 8

```
HARNESS   you      your hands run the code
LOOP      you      your eyes decide if it worked
GRAPH     you      your head decides what to do next
```

### Code block 9

```
HARNESS  =  what the agent CAN do      ->  environment
LOOP     =  what is actually TRUE      ->  evidence
GRAPH    =  what happens NEXT          ->  authority
```

### Code block 10

```
SYMPTOM                                              MISSING LEVEL
you copy-paste between chat and terminal             1  harness: hands
the agent retries approaches it already tried        2  harness: memory
"done" means nothing until you check it              3  loop: the check
retries burn budget on the same error                4  loop: feedback
every step is right, the whole thing is slow         5  graph: shape
one failure means rework, everything needs you       6  graph: gates
the same mistake shows up every week                 7  learning
```

### Code block 11

```
NODE    one bounded job: one input in, one output out
EDGE    a real dependency: this output feeds that input
STATE   what survives between nodes
```

### Code block 12

```
LEVEL 0   chat                 you are everything
LEVEL 1   harness: hands       it can act
LEVEL 2   harness: memory      it can continue
LEVEL 3   loop: the check      it can be wrong out loud
LEVEL 4   loop: feedback       it can get un-wrong
LEVEL 5   graph: shape         the work has the right form
LEVEL 6   graph: gates         mistakes stay small
LEVEL 7   learning             the same mistake never comes back
```

