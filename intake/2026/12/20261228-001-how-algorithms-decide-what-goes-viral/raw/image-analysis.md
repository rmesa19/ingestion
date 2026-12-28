# Image-by-Image Transcription & Analysis: "How Algorithms Decide What Goes Viral"

- **Source post**: https://x.com/vladsvitanko/status/2137172933818876190
- **Author**: Vlad (`@vladsvitanko`, user ID `1503103222302621701`)
- **Posted**: `2026-12-27T13:05:08.000Z`
- **Post text**: `How Algorithms Decide What Goes Viral https://t.co/rcNvDsOa8m`
- **Public metrics (at capture)**: 436,980 impressions, 3,934 bookmarks, 966 likes, 63 replies, 44 reposts, 23 quotes (~0.90% bookmark rate, ~4.07:1 bookmark-to-like ratio).
- **Attached media**: 8 editorial print-monograph portrait pages (`MONOGRAPH NO. 01 · DISTRIBUTION PHYSICS` / `8-PAGE FIELD GUIDE`, footer `FIELD MONOGRAPH · ATTENTION & RECOMMENDATION SYSTEMS`).

---

## Page 01 / 08 (`01-HajDLkeXEAAeiyj.jpg`)

- **Header**: `MONOGRAPH NO. 01 · DISTRIBUTION PHYSICS` | `8-PAGE FIELD GUIDE`
- **Title**: **How Algorithms Decide *What Goes Viral***
- **Subtitle**: Ten structural mechanics behind modern recommendation engines: why most posts stall inside the first hour, and what forces a feed to push an unknown account to millions.
- **Left column (Introduction)**:
  - Most people treat social feeds like a popularity contest among their followers. Modern recommendation engines do the exact opposite. Platforms like X, TikTok, Reels, and YouTube Shorts run interest-graph auctions where every post competes from zero against millions of candidates.
  - Follower count only buys you the first test batch. After that, the ranking model stops caring who you are and starts measuring one thing: **how strongly strangers react when your post interrupts their scroll.**
  - Once you understand how feeds score early velocity, dwell time, bookmarks, replies, and negative feedback, virality stops looking like luck and starts looking like an engineering system.
  - **CORE PRINCIPLE**: *Followers give you a seed sample. Strangers decide your reach. Every viral post passes a sequence of expanding tests.*
  - Inside this 8-page guide: the exact ranking pipeline, signal weights, dwell-time physics, cross-cluster bridging, and the three repeatable structures that clear the out-of-network gate.
- **Right column — `01 · THE FIRST-HOUR GATE`: Why Reach Is Decided Early**:
  - Every new post enters a small initial test cohort. The ranker watches engagement velocity inside the first **30 to 90 minutes** while applying a steep time-decay curve.
  - If early readers scroll past without pausing, the model predicts low future engagement and throttles distribution before the post ever leaves your follower graph.
  - **FIG. 01 — Freshness Decay vs. Breakout Velocity** (line chart: Y-axis `IMPRESSIONS / HR`, X-axis `0h`, `1–2h`, `6h`, `12h`, `24h+`; shaded `SEED GATE` band from `0h` to `1–2h`):
    - Solid breakout curve rises steeply through the seed gate (`Clears threshold -> out-of-network`), peaks around `6h–12h`, and stays elevated through `24h+`.
    - Dashed baseline curve (`Typical post (stalls in-network)`) peaks low near `1–2h` and decays toward zero by `6h–12h`.
    - Caption: *Clearing the seed gate unlocks secondary distribution waves across adjacent interest clusters for 24 to 72 hours.*
  - **Takeaway**: Front-load your sharpest tension or visual payoff into the first frame. A slow warm-up never gets the chance to reach page two.

---

## Page 02 / 08 (`02-HajDLkfWIAAEf3V.jpg`)

- **Left column — `02 · THE SIGNAL HIERARCHY`: Not All Engagement Counts Equally**:
  - Ranking models do not sum likes and call it a day. They predict the probability of every distinct action a user might take, then multiply each probability by a learned weight.
  - Low-friction actions like a passive double-tap carry the smallest signal. **High-intent actions** (bookmarking to return later, replying in a back-and-forth exchange, sharing via DM, or clicking through to follow) tell the model the post genuinely shifted the reader's behavior.
  - **FIG. 02 — Relative Signal Weight by User Action** (horizontal bar chart):
    1. `Reply + author thread` — `VERY HIGH`
    2. `Bookmark / Save` — `HIGH`
    3. `DM / Off-platform share` — `HIGH`
    4. `Repost / Quote` — `MED-HIGH`
    5. `Dwell + media swipe` — `MEDIUM`
    6. `Passive Like` — `BASELINE`
    7. `Mute / Report / Hide` — `SEVERE NEGATIVE PENALTY` (red bar)
    - Caption: *Relative hierarchy across open-sourced feed rankers (X Heavy Ranker and short-form video systems). High-intent actions dominate passive likes.*
  - This is why a post with **500 likes and 900 bookmarks** routinely out-distributes a post with 2,000 likes and 30 bookmarks. Likes measure polite agreement; bookmarks and replies measure real utility or tension.
  - Even more important: replying back to thoughtful comments inside the first hour turns a passive broadcast into a live conversation thread, multiplying your ranking score.
- **Right column — `03 · ASYMMETRIC DOWNRANKING`: The Negative-Signal Trap**:
  - Most people only optimize for upvotes and ignore the other half of the loss function. Recommendation systems heavily penalize content that drives users to mute, block, click "not interested," or close the app.
  - A single mute or hide signal can erase the ranking credit of dozens of likes. Pure rage-bait gets clicks in minute ten and quietly dies by hour two once negative feedback accumulates.
  - **Table (Signal Type / Model Read / Impact)**:
    | Signal Type | Model Read | Impact |
    |---|---|---|
    | Bookmark | High future utility | `BOOST` |
    | Back-and-forth | Active pull | `BOOST` |
    | Fast scroll-past | Weak hook | `DECAY` |
    | Mute / Hide | Feed damage | `THROTTLE` |
    | App exit | Session killer | `THROTTLE` |
  - **DESIGN RULE**: *Optimize for high-intent saves and real debate, never cheap bait that triggers mutes and hides.*
  - **Diagnostic check**: If a post earns high replies but stalls under 10K views, check whether the tone provoked annoyance rather than genuine curiosity.

---

## Page 03 / 08 (`03-HajDLmkXEAAto1c.jpg`)

- **Top diagram — `FIG. 03`: How a Post Moves From 1,500 Candidates Into a Stranger's Feed** (4-stage pipeline with feedback loop):
  1. `1. CANDIDATE SOURCING`: `~1,500 posts pulled` — `50% In-Network (following)`, `50% Out-of-Network (clusters)`
  2. `2. HEAVY RANKER`: `Neural net scores each` — `Predicts P(save), P(reply), P(dwell), P(mute)`
  3. `3. HEURISTICS & FILTERS`: `Author diversity & safety` — `Caps repeat authors, removes muted/blocked`
  4. `4. CLUSTER EXPANSION`: `Bridge to new graphs` — `Top posts jump from niche -> adjacent -> mass`
  - Dashed feedback loop from stage 4 back to stage 2: `REAL-TIME ENGAGEMENT LOOP RE-SCORES EVERY FEW MINUTES`.
- **Left column — `04 · INTEREST-GRAPH CLUSTERING`: Why Niche Clarity Beats Broad Topics**:
  - Before a ranking model can push your post to strangers, it has to know **which strangers will care**. Platforms group users into overlapping interest clusters (such as X's SimClusters or vector embeddings) based on who they follow and what they save.
  - Accounts that post random, unrelated topics every day produce noisy embeddings. When a post goes live, the system tests it on the wrong audience, sees weak engagement, and kills distribution early.
  - Accounts with a sharp topical lane train the graph cleanly. Every new post lands in front of high-affinity readers first, raising the odds of clearing the initial velocity gate.
  - **CLUSTER LAW**: *If the algorithm cannot tell who your audience is, it will test your best work on the wrong room.*
- **Right column — `05 · THE BRIDGE MECHANISM`: How Posts Jump Across Clusters**:
  - A post trapped inside one tight niche usually caps out at 10K to 50K impressions. Reaching 500K+ requires **cross-cluster bridging**: engaging readers who sit at the intersection of two or more large communities.
  - When a reader from an adjacent cluster bookmarks or replies to your post, the graph uses that user as a bridge to test your post inside their entire neighborhood.
  - **Table (Topic Framing / Reachable Clusters / Ceiling)**:
    | Topic Framing | Reachable Clusters | Ceiling |
    |---|---|---|
    | Hyper-internal jargon | 1 narrow sub-cluster | `5K–20K` |
    | Clear craft breakdown | 2–3 adjacent clusters | `50K–250K` |
    | Universal human/tech law | 5+ overlapping graphs | `500K–5M+` |
  - **BRIDGE RULE**: *Write from deep niche expertise, but frame the lesson so an outsider can grasp it in one glance.*

---

## Page 04 / 08 (`04-HajDLoFXkAA-sLB.jpg`)

- **Left column — `06 · DWELL-TIME PHYSICS`: The Silent Metric Behind Every Feed**:
  - Long before a user taps any button, the client measures **how many seconds they stopped scrolling**. Modern feeds track viewport dwell time, image expansion, carousel swipes, and whether someone clicked "Show more."
  - A one-line platitude takes 1.2 seconds to read and produces almost zero dwell. A dense visual, an 8-page monograph, or a sharp multi-part breakdown holds attention for 20 to 90 seconds, signaling deep absorption even before a single like arrives.
  - **Code/Formula box (`SIMPLIFIED EXPECTED-VALUE SCORE`)**:
    `Score = w1·P(dwell) + w2·P(save) + w3·P(reply) + w4·P(share) - w5·P(mute/hide)`
  - Notice what happens when you pair **high dwell** with **high bookmark intent**: two of the strongest positive terms fire together on the exact same impression.
  - **ATTENTION RULE**: *Make the first frame readable in two seconds, and the full asset worth two minutes.*
  - Multi-image portrait sets excel here because each swipe generates a fresh interaction event inside the exact same feed slot.
- **Right column — `07 · THE BOOKMARK-TO-LIKE RATIO`: Why Utility Beats Applause**:
  - A healthy viral post leaves a distinct statistical fingerprint: its **bookmark rate** (bookmarks divided by impressions) climbs above 1%, and its bookmark-to-like ratio approaches or exceeds 1:1.
  - People like jokes and forget them. People bookmark reference guides, frameworks, diagrams, and mental models because they feel a mild fear of losing the information if they scroll away.
  - **FIG. 04 — The 4 Quadrants of Feed Content** (2x2 matrix: Y-axis `LOW SAVE INTENT` to `HIGH BOOKMARK / SAVE INTENT`, X-axis `LOW DWELL / SHARE` to `HIGH DWELL & SHARE`):
    - Top-left (`QUIET ARCHIVE`): **Dry Link Dumps** — *Saved, rarely shared*
    - Top-right (`OUTLIER ZONE`, highlighted): **Reference Monographs & Original Breakdowns** — `1.5%–3%+ bookmark rate`
    - Bottom-left (`FEED NOISE`): **Generic Advice** — *Scrolled past in <1s*
    - Bottom-right (`FAST BURN`): **Memes & Hot Takes** — *High likes, low retention*
    - Caption: *High-save, high-dwell assets compound longest because they keep resurfacing in out-of-network feeds for 24 to 72 hours.*
  - **Rule of thumb**: Ask before publishing, "Would a stranger feel regret if they lost this post in their timeline?"

---

## Page 05 / 08 (`05-HajDLkiW0AAifsW.jpg`)

- **Top banner quote** (`SECTION 08–09 · SOCIAL PHYSICS`):
  > *"Agreement earns a silent like. Productive tension forces someone to quote you, argue with you, or send your post to a group chat."*
- **Left column — `08 · QUOTE-RATIO & DEBATE LOOPS`: Productive Friction vs. Cheap Outrage**:
  - Replies and quote-posts are distribution multipliers because every quote injects your original post into a **second author's follower graph** with fresh commentary attached.
  - The line between a 1M-view debate and a throttled flame war is simple: **intellectual tension** invites smart people to add their own stance, whereas lazy insults trigger mutes and reports.
  - When a live industry shift is already unfolding (a pricing backlash, a platform policy change, a major product launch), taking a clear, specific stance rides pre-existing attention without inventing fake outrage.
  - **Table (Debate Type / Primary Action / Outcome)**:
    | Debate Type | Primary Action | Outcome |
    |---|---|---|
    | Specific stance | Thoughtful quotes & replies | `COMPOUNDS` |
    | Bland consensus | Few likes, zero quotes | `FLATLINES` |
    | Personal attack | Mutes, blocks, reports | `PENALIZED` |
  - **DEBATE LAW**: *Attack a broken assumption or industry consensus, never a person. Ideas invite quotes; insults invite mutes.*
- **Right column — `09 · DARK-SOCIAL MULTIPLIER`: The Shares You Never See Publicly**:
  - A massive share of viral reach happens off the public timeline: someone copies a link and drops it into Slack, WhatsApp, iMessage, or a private Discord with two words: *"read this."*
  - When recipients click back in, platforms register external referral traffic and DM shares as **ultra-high-conviction signals**. A post that makes the sender look smart or helpful travels fastest through private channels.
  - **FIG. 05 — Why People Share Privately (Social Currency)** (ranked bar chart):
    1. `"This explains something we just talked about"` — `UTILITY` (longest bar)
    2. `"Finally someone put my exact view into words"` — `IDENTITY` (medium-long bar)
    3. `"You need to see this before everyone else does"` — `ALPHA` (medium bar)
    4. `"Look at this creator's self-promotion"` (tiny bar)
    - Caption: *Nobody DMs a sales pitch to their friends. People DM clear mental models, sharp takes, and early alpha.*
  - **The group-chat test**: Before posting, picture a smart friend pasting your link into a 5-person chat. What two-word caption would they write above it?

---

## Page 06 / 08 (`06-HajDLkfWIAE-aUh.jpg`)

- **Left column — `10 · FORMAT FATIGUE & HALF-LIFE`: Why Yesterday's Template Stops Working**:
  - Every breakout format follows an adoption curve. When the first few accounts publish a fresh visual structure (a print-monograph carousel, a chain-quote wave, or a raw receipt screenshot), the feed rewards it because readers have not yet built banner blindness to it.
  - Within days or weeks, copycats flood the timeline with identical layouts and recycled hooks. Scroll-stop rates fall, early velocity drops, and the format enters decay.
  - **FIG. 06 — The 4-Stage Format Lifecycle** (bell-like adoption curve):
    - Stages: `1. Origin` -> `2. Breakout` (shaded `BEST WINDOW`) -> `3. Saturation` (`Copycats dilute novelty & stop-rate`) -> `4. Fatigue`.
    - Caption: *Borrow the underlying mechanic early while changing the topic, angle, and visual identity completely.*
  - The winners never clone the surface skin of a viral post. They isolate the **structural mechanic** (why it stopped the scroll) and apply it to an original subject before saturation sets in.
  - Speed matters here: catching a breakout format inside its first 48 hours is worth ten times more than copying it two weeks later.
- **Right column — `11 · THE SMALL-ACCOUNT ADVANTAGE`: How 4K Accounts Beat 400K Accounts**:
  - Because out-of-network ranking depends on **engagement rate per impression** rather than raw follower totals, a 4,000-follower account with a 2.5% bookmark rate can routinely outperform a 400,000-follower account coasting on generic posts.
  - Large accounts often suffer from bloated, inactive follower graphs built years ago. When their post enters the seed cohort, low engagement from dormant followers drags down their early velocity score.
  - **Table (Account State / Seed-Batch Signal / Multiple)**:
    | Account State | Seed-Batch Signal | Multiple |
    |---|---|---|
    | 4K sharp niche | Dense active readers | `20x–50x+` |
    | 40K focused | Fast replies & saves | `10x–25x` |
    | 400K diluted | Dormant graph drag | `0.3x–2x` |
  - **OUTLIER LAW**: *Study small accounts pulling 20x to 50x their follower count. They have zero fame subsidy, only pure format and hook craft.*
  - When a famous person gets 500K views, you cannot tell if the idea worked or their name did. When a 4K account gets 200K views, **the mechanic itself is proven**.
  - Build your swipe file around outlier multiples (views divided by followers), not raw view totals from celebrity accounts.

---

## Page 07 / 08 (`07-HajDLoJXkAADHyt.jpg`)

- **Header — `12 · THREE STRUCTURAL ARCHETYPES THAT BREAK OUT`: What Actually Clears the Out-of-Network Gate**:
  - Across millions of feed impressions, most non-celebrity breakouts fall into three repeatable structures. Each archetype wins by firing a distinct combination of ranking signals.
- **Archetype A · The Reference Monograph — Multi-Page Visual Field Guide**:
  - Short 5 to 7 word title caption paired with 6 to 8 dense portrait pages. Too valuable to absorb in one scroll, forcing an immediate bookmark and high multi-image dwell time.
  - Metrics: `BOOKMARK INTENT: VERY HIGH` | `DWELL TIME: VERY HIGH` | `SHELF LIFE: 48–72 HOURS`
- **Archetype B · The Live Debate Stance — Sharp Take Inside an Active Storm**:
  - Posted within hours of a live industry controversy, pricing shift, or major launch. Wins via reply depth and quote-post cascades across overlapping tech and builder graphs.
  - Metrics: `REPLY & QUOTE DEPTH: VERY HIGH` | `EARLY VELOCITY: EXTREME` | `SHELF LIFE: 6–18 HOURS`
- **Archetype C · The Insider Receipt — First-Hand Data or Primary Proof**:
  - A real screenshot, benchmark, experiment, or behind-the-scenes observation nobody else could fabricate. Wins via dark-social shares and high-authority replies.
  - Metrics: `DARK-SOCIAL SHARES: VERY HIGH` | `TRUST / FOLLOW RATE: HIGHEST` | `SHELF LIFE: 24–48 HOURS`
- **PORTFOLIO PRINCIPLE**: *Monographs build bookmarks, live debates build velocity, and insider receipts build trust. Rotate all three instead of repeating one note.*
- **Bottom two-column guidance**:
  - **WEEKLY MIX THAT COMPOUNDS**: Pair 1 reference monograph per week with 2 to 3 live debate stances and 1 first-hand receipt. Each format feeds the others by expanding your active cluster graph.
  - **WHAT TO CUT IMMEDIATELY**: Generic tips, recycled quotes, and polite summaries fire zero strong signals: low dwell, low saves, low replies, and fast scroll-past decay.

---

## Page 08 / 08 (`08-HajDLoNXEAIS9yC.png`)

- **Header — `13 · THE COMPLETE FIELD REFERENCE`: All Ten Mechanics on One Page**:
  - Save this sheet as a pre-flight audit for any piece of content competing in an interest-graph feed.
- **Summary Table**:
  | # | Mechanism | What the Algorithm Measures | Practical Lever |
  |---|---|---|---|
  | 01 | First-Hour Gate | Early velocity before decay | Front-load clarity in frame 1 |
  | 02 | Signal Hierarchy | Saves, replies, shares > likes | Build for utility or real debate |
  | 03 | Negative Penalty | Mutes, hides, fast app exits | Skip cheap bait and click-lies |
  | 04 | Cluster Clarity | Topic consistency of your graph | Stay sharp in 1–2 core lanes |
  | 05 | Cross-Cluster Bridge | Engagement from adjacent graphs | Frame niche truth universally |
  | 06 | Dwell-Time Physics | Seconds stopped + media swipes | Reward pausing with real depth |
  | 07 | Bookmark Ratio | Saves per impression (>1% wins) | Deliver reference-grade density |
  | 08 | Quote-Post Loop | Secondary distribution via quotes | Take clear stances on live shifts |
  | 09 | Dark-Social Shares | DM forwards & copied links | Give readers social currency |
  | 10 | Format Half-Life | Novelty before banner blindness | Adapt mechanics early, never clone |
- **Three Laws**:
  - **LAW I · EARN THE STOP**: If frame one does not arrest a stranger's thumb in under two seconds, the rest never gets read.
  - **LAW II · EARN THE SAVE**: Likes are applause. Bookmarks, replies, and DMs are the proof that moves a post out of network.
  - **LAW III · RESPECT DECAY**: Every format has a shelf life. Keep the psychological physics; keep reinventing the surface.
- **Bottom dark bar (`60-SECOND PRE-PUBLISH CHECK` | `BOOKMARK FOR LATER`)**:
  `1. Clear in 2 seconds? · 2. Worth saving or quoting? · 3. Zero cheap bait? · 4. Readable outside your bubble?`

---

## Author Follow-Up Prompt & Verification Caveats

- **Author follow-up audit prompt** (`https://x.com/vladsvitanko/status/2137288673125187643`):
  > Drop all 8 pages into Claude, ChatGPT or Grok with your last 10 posts and run this:
  >
  > "Audit my last 10 posts against these 8 mechanics. Tell me which signal I'm starving, which habit is triggering silent negative weights, and rewrite my 3 worst hooks to clear the first-hour velocity gate."
  - Note: the follow-up reply says "8 mechanics" (matching the 8 pages), while the monograph itself enumerates 10 mechanics (sections 01–10) plus section 11 (Small-Account Advantage), section 12 (Three Structural Archetypes), and section 13 (Summary Reference).
- **Platform claim & verification caveat**:
  - In replies (`2137285293887648082`), `@vladsvitanko` claims these principles reflect current feed mechanics on X, LinkedIn, and other interest-graph social platforms.
  - In a critical reply (`2137302158026686858`), `@doguabaris` pushed back that parts of the diagram (e.g., 1,500 candidates, SimClusters, Heavy Ranker) reflect X's 2023 open-sourced Heavy Ranker architecture rather than verified 2026 weights, noting that bookmarks were not an explicit scored weight in X's 2023 published Heavy Ranker weights and that candidate age filters were shorter than 72 hours. Treat the numerical thresholds (30–90 min seed gate, 1,500 candidates, 24–72h shelf life, >1% bookmark rate, 20x–50x multiples) as **practitioner heuristics / editorial model** rather than verified current platform source code.
