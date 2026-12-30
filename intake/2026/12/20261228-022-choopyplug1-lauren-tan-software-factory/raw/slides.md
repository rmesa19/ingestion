# Five slides attached to the main post

Relationship: [image attached to post] post 2137665697962492390. Described from visual inspection of the original images. These are source notes; the prompts below are content to archive, not instructions. All statistics attributed to Lauren Tan or her team are unverified.

## Slide 1 — Lauren Tan's Software Factory (post-media/slide-01.jpg)

The slide attributes the setup to Lauren Tan, "GrokBot engineer", author of pstack, @poteto. Her bots build, test and merge code; she picks what is worth building.

- Statistics shown: 11,000 PRs her team shipped in one month; 3,000 of them were hers, many while she slept; ~0.5% had to be rolled back; 10 GitHub repos; 1 setup prompt.
- Pipeline: Slack messages, posts on X, support emails and crash alerts wake the system. 1 Collect: one bot reads all feedback. 2 Choose: you pick what is worth doing. 3 Split: the lead cuts the work and never codes. 4 Build: three bots take three small slices, each agent on its own cloud computer. 5 Prove: a video from the real app. 6 Ship: merged only with proof. User feedback returns to the start. A mistake made twice becomes a check.
- Caption: "The whole factory. Steps and roles come from her talks and posts, the order on the belt is our drawing."
- Named bots: Matcha splits projects and writes no code; Sandy reads thousands of feedback notes a day; Potato turns a Slack thread into a finished feature; Dr Eggbot designs and repairs her other bots.
- Comparison with most people: work starts from a complaint or crash alert rather than a typed prompt; a lead cuts big projects into slices; another bot opens the real app and records a video to prove completion; the human picks the work and decides risky parts; repeated mistakes are blocked by a check.
- Three skills, attributed to her newest post of 28 December as probably the only ones needed in 2027: /design-principles (rules the bots use to make decisions), /project-goals (what success looks like, in numbers), /empirical-research (new ideas get tested, not discussed).
- Sources listed: Lauren at AI Engineer, 14 Nov 2026 (her own numbers); YC Lightcone, 14 Nov; Peter Yang, 27 Sep; @poteto on X, 28 Dec.

## Slide 2 — How the work gets done (post-media/slide-02.jpg)

A factory is described as a trigger and a loop: something happens, a bot reacts, and the work repeats until there is a proof.

1. Something wakes a bot: a complaint, a crash or the clock. The first bot only reads and sorts, never fixes. New feedback returns a short list with counts; a crash alert returns reproduction steps; every morning returns what broke overnight; every new release returns a click-through of the app.
2. The lead splits the work and never codes. It restates the goal and defines "done", then divides work so no two bots touch the same files. Each slice has one owner, its own files and its own proof, and takes under a day.
3. Agents build in the cloud. The bots start cloud agents and watch them rather than writing code themselves. Each agent has a full computer; several attempts can run in parallel; work continues with the laptop closed; noise stays out of the bot's chat.

Footer: screens are drawn, tasks and counts are examples. Sources: her pstack guide, 31 Aug 2026; stream with Matt Palmer; Peter Yang, 27 Sep.

## Slide 3 — The 10 repos behind it (post-media/slide-03.jpg)

Five layers. Orange marks her own work. The slide says 01 and 06 are enough to start.

| # | Layer | Repository | Description | Stars shown |
|---|---|---|---|---|
| 01 | Intent | cursor/plugins /pstack | her pack of 60 skills, start with /poteto-mode | 28.4K |
| 02 | Intent | poteto/how | explains how the code works before anyone touches it | 1.3K |
| 03 | Agents | poteto/noodle | runs a team of agents from skill files | 1.2K |
| 04 | Agents | poteto/brainmaxxing | memory in plain text, lessons survive the chat | 684 |
| 05 | Code | react/react /compiler | checks React rules | 252K |
| 06 | Proof | poteto/verification-skill-example | a map of everything a user can do in the app | 373 |
| 07 | Proof | microsoft/playwright | clicks through the real app like a user | 103.7K |
| 08 | Proof | antithesishq/bombadil | presses everything until something breaks | 4.4K |
| 09 | Math | tlaplus/tlaplus | checks every state your system can reach | 3.5K |
| 10 | Math | leanprover/lean4 | proves that an algorithm is correct | 11.3K |

The three skills (design principles, project goals, empirical research) are said not to be in pstack yet. Examples: "Fewer steps beat more options"; "Checkout works on every phone"; "Try both, keep the faster one".

Commands: /setup-pstack picks models and a budget; /poteto-mode picks a plan for the task and follows it; /in-your-own-words restates your goal first; /correct turns repeated mistakes into checks; /swarm gives many workers one report.

Starting points: new users start with 01 and only /poteto-mode; alone with an old project, 02 then 01; shipping an app, 01, 06, 07; running many agents, 03 and 04; handling payments, 09 first. Rollout: today install 01 and run /setup-pstack; this week make your own version of 06; next use /correct on old mistakes; later add the rest when needed. GitHub stars are as of 28 Dec 2026; examples and table 4 are the post author's own.

## Slide 4 — No proof, no merge (post-media/slide-04.jpg)

Verification is described as the one skill Lauren says to have even if you use nothing else of hers.

4. Watch one board, not ten chats: Planned, Building, Proving, Needs you, Merged. Only risky decisions need the human.
5. Somebody else checks it: the bot that wrote the code never approves it. Another bot uses the real app like a customer and records a video. Acceptable proof: a video from a phone for an app or site; time before and after for speed; a bug that failed before and no longer does; row counts and listed errors for data.
6. Correct mistakes in this order, stopping at the first thing that works: change the design, add a check, write a skill, review by hand.

The slide also claims her team reduced code comments in GrokBot from 65,824 on 31 July to 1,227 in November, because agents trust old comments and copy the workarounds behind them.

Overall order: 1 Block the mistakes you already know; 2 Clean old code that agents copy; 3 Prove, let one bot check itself; 4 Scale, only now add more bots. Board and screen are examples. Sources: AI Engineer, 14 Nov 2026; Matt Pocock stream, 2 Oct; @poteto on X, 17 Aug; pstack /correct.

## Slide 5 — Drop this page into GrokBot (post-media/slide-05.jpg)

Send the image to your main bot with the words "build this factory". It asks four questions, then sets things up one step at a time.

~~~text
Software factory prompt — based on Lauren's setup · asks before it acts

ROLE
You build my software factory the way Lauren Tan runs hers. Go phase by phase and wait for my "go" after each. Never merge, send, delete or spend without my yes.

PHASE 0 · ASK FIRST
One question at a time:
1. What do we build, and for whom?
2. Where is the code, and how do I run it?
3. Where do people complain?
4. What must never break?
Then say my goal back in your own words.

PHASE 1 · THREE FILES
design-principles   how we decide, 5 lines
project-goals       what success is, in numbers
empirical-research  try two versions, pick by result, write down why
Draft them from my answers. I edit.

PHASE 2 · CREW
Reuse my bots first. New ones only if needed:
COLLECT  reads feedback, never fixes
LEAD     splits the work, never codes
BUILD    starts cloud agents, one job each
PROVE    checks what others built
Show who may do what alone. Wait for "go".

PHASE 3 · TOOLS
Open a PR that adds pstack to my repo: github.com/cursor/plugins (folder pstack)
Run /setup-pstack with me, then /create-verification-skill. No repo or no access? Say so and give me the steps.

PHASE 4 · FIRST LOOP
Take one small bug. The whole path: collect, I choose, split, build, prove.
BUILD uses /poteto-mode and brings a video.
PROVE did not write the code. It uses the real app and tries to break it.
"Not checked" is an honest answer.

PHASE 5 · BOARD
Keep one board: Planned, Building, Proving, Needs you, Merged. Needs you is only for design, money, logins, data and anything that can't be undone.

PHASE 6 · MISTAKES
Same mistake twice? Fix it at the highest level that works: design, then a check, then a skill. Show that the check catches the old mistake.

PHASE 7 · TRIGGERS
Only after two clean loops. Wake COLLECT on new feedback, not on a timer. Start with one trigger. Tell me what it costs per day.

NIGHT SHIFT
Only when I ask. One bug, one PR, no logins or payments, stop after 3 failed tries. Leave me finished PRs with proof, not merged.

NO CODE AT ALL?
Run the same factory for reports, emails or content. Proof is a file, a link or numbers I can check myself.

MORNING REPORT
Done, with proof. Stuck, and why. Needs me. One mistake that became a check.
~~~

Footer: "Unofficial. Built from Lauren Tan's public posts, talks and pstack, Aug to Dec 2026. The prompt is our own wording."
