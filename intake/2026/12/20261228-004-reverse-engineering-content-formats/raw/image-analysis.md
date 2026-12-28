# Reverse Engineering Content Formats from Public Evidence

- **Source post**: https://x.com/Tristanrhee3/status/2137393234909233548
- **Posted by**: Tristan Rhee (`@Tristanrhee3`, CEO `@launchpoint`)
- **Paper attribution**: Launchpoint, New York, NY (`hello@launchpointhq.com`) — Working paper, December 2026. Not peer reviewed.
- **Format**: 4-page LaTeX-styled working paper posted as 4 high-resolution page images (`01-HamIX9iWYAEdn5v.png` through `04-HamIY9AXsAACLpL.jpg`).

---

## Abstract & Keywords

**Abstract:**
A finished post is a shipped product, and the format underneath it is the source. We describe a method for recovering that format from public evidence. The method divides a post into six layers, separates what was seen from what was inferred, and compares high-performing posts with ordinary posts from the same accounts. The comparison matters because large results are rare: of more than 851,000 creator posts tracked by Launchpoint, about 1 in 1,170 reached one million views. We apply the labeling step to one public example, a 10-page post by Greg Isenberg, and turn the result into a format specification. We then propose a 12-post test that changes one layer at a time. The case study has no comparison group and the test has not been run, so we make no claim that the method improves performance.

**Keywords:** content formats, reverse engineering, short-form video, case selection, creative testing

---

## Section 1 — Introduction (Page 1)

People scrolling past see a finished post. The *format* is the set of repeatable choices underneath it, such as how it opens and where the proof sits. Software is similar: people use the product and rarely see its source code.

On December 24, 2026, Greg Isenberg argued that the cost of understanding how anything works is falling toward zero, and that this includes viral formats and content strategies [2]. His guide suggests collecting 20 posts that did at least five times an account's usual views and looking for what more than half of them share.

We build on that advice and change the sample. Studying winners alone can't show what made them different. If nine of ten winners open with a question and nine of ten ordinary posts do too, the question explains nothing. This paper contributes:
1. a six-layer model for describing a post (Section 3);
2. a comparison and testing procedure (Section 4);
3. a worked teardown of one public post (Section 5).

### Figure 1 — Creator posts tracked by Launchpoint, by views reached (Page 1)
*Log-scale bar chart. Company-reported, all-time as of November 18, 2026, across TikTok, Instagram and other platforms. Each group includes those to its right. Ratios are approximate. Mean: 5,916 views per post.*

| Views Reached | Posts | Approximate Ratio |
|---|---|---|
| All | 851,000+ | 1 in 1 |
| 10K+ | 26,500+ | 1 in 32 |
| 100K+ | 6,212 | 1 in 137 |
| 1M+ | 726 | 1 in 1,170 |

---

## Section 2 — Background (Page 1)

### 2.1 Reverse engineering with agents
REA, short for Reverse Engineer Anything, is a free, open-source tool that connects a coding agent to software analysis tools [4]. It returns evidence, such as functions and network requests, along with the limits of what it examined. REA inspects software. It does not analyze posts. We borrow three of its habits: ask one specific question, cite evidence, and say what is unknown.

### 2.2 Selecting on the outcome
Choosing cases because they succeeded is a known source of error. Geddes [1] shows that causes shared by every selected case may be just as common among cases where the outcome never happened. A swipe file of viral posts has the same weakness.

### 2.3 How rare large results are
Figure 1 shows how many creator posts tracked by Launchpoint reached each view threshold [3]. The mean was 5,916 views per post.

---

## Section 3 — A Six-Layer Model (Pages 1–2)

Descriptions such as "great storytelling" are hard to check. We split a post into six layers and record something observable in each (Table 1). The same layers apply to a video, a carousel or a long post.

### Table 1 — The six layers of a format, with the question each one answers and the evidence to record

| Layer | Question | Evidence to record |
|---|---|---|
| Hook | What appears first? | Exact opening words and first frame |
| Promise | What will the viewer get? | The line that says or shows it, with its time or page |
| Sequence | What order do things come in? | A numbered list of shots or sections |
| Proof | Why should anyone believe it? | Each demo, number, example or source |
| Turn | Where does the viewer's understanding change? | The time or page, and what changed |
| Response | What is the viewer asked to do? | The exact request, or "none" |

Every note carries one of two labels:
- **SEEN** means another person could open the post and confirm it.
- **INFERRED** means the analyst is explaining why it might work.
- A layer can also be missing. It is then recorded as `"none found,"` because a guess would spoil the later comparison.

---

## Section 4 — Method (Pages 2–3)

### 4.1 Sampling
Collect 20 posts by hand or with permitted tools:
- **10 outliers**, each with at least five times the account's median views;
- **10 ordinary posts**, each near the median, from the same accounts and platform, on similar dates.
We use the median because a single hit can pull up an account's mean.

### 4.2 Comparison
Label all 20 posts, then count each SEEN feature in both groups. Table 2 gives a made-up example. Two features separate the groups by a visible margin, but with ten posts per group only the larger gap would be unusual by chance. Checking many features also raises the odds of a false lead. We therefore treat a gap as a reason to test, and never as a finding.

#### Table 2 — Made-up comparison of 10 outliers and 10 ordinary posts (`p` is from a two-sided Fisher exact test, with no correction for multiple features)

| Feature | Outliers | Ordinary | p |
|---|---|---|---|
| Opens with a question | 9/10 | 9/10 | 1.00 |
| Shows result first | 8/10 | 2/10 | 0.02 |
| Names an audience | 7/10 | 3/10 | 0.18 |
| Under 30 seconds | 6/10 | 5/10 | 1.00 |

### 4.3 Specification
Write the format as a one-page spec that someone else could build from. Each line is:
- **FIXED** (held constant),
- **VARIABLE** (free to change), or
- **UNKNOWN** (the evidence can't say).

### 4.4 Reconstruction
Keep the order of the layers, the approximate timing and the type of proof. Replace the topic, script, demo and setting. Never take wording, footage, a face, a thumbnail or a visual identity. Table 3 shows a made-up pair of videos that share a format and nothing else.

#### Table 3 — One format, two 30-second videos (Both videos and both apps are made up)

| Sec. | Layer | Original: budgeting app | Rebuild: meal planning app |
|---|---|---|---|
| 0–3 | Hook | Alert: "Where did it all go?" | Fridge: "Any dinner in here?" |
| 3–8 | Promise | "I'll check one month of spending." | "I'll plan three dinners from this shelf." |
| 8–20 | Proof | App sorts the month's charges | App matches the food to three recipes |
| 20–25 | Turn | A forgotten subscription appears | Only one ingredient is missing |
| 25–30 | Response | "Check your last month." | "Tell me what's on your shelf." |

### 4.5 Testing
Change one layer and hold the rest as steady as possible. In the design in Table 4, four creators each post three hooks, for 12 posts. The order varies so that no hook always goes first.

#### Table 4 — Proposed test: three hooks (A, B, C) by four creators

| Creator | First post | Second post | Third post |
|---|---|---|---|
| Creator 1 | A | B | C |
| Creator 2 | B | C | A |
| Creator 3 | C | A | B |
| Creator 4 | A | C | B |

Read each post seven days after publishing. For creator `c` and hook `h`, the score is:

$$s_{c,h} = \frac{\text{seven-day views of the post}}{\text{median seven-day views of creator } c} \qquad (1)$$

The hook with the highest score wins for that creator. Record saves and tracked signups separately. Set the decision rules before publishing, and read them in order:
1. If every post scores below 1, revisit the promise.
2. Otherwise, if one hook wins with at least three of four creators, repeat the test.
3. Otherwise, treat the hook as unproven and test another layer.

This is a weak test on its own. If all three hooks were equally good, the chance that one still wins with at least three of four creators is:

$$3 \left[ \binom{4}{3} \left(\frac{1}{3}\right)^3 \frac{2}{3} + \left(\frac{1}{3}\right)^4 \right] = \frac{1}{3} \qquad (2)$$

Repeat before scaling.

---

## Section 5 — Case Study (Page 3)

### 5.1 Material
We applied the labels to Isenberg's post [2], which is a set of 10 page images. Counts were read about seven hours after publishing, at 47,415 views (Table 5). That is about 32 bookmarks and 19 likes per 1,000 views.

#### Table 5 — Public counts on the case-study post, about seven hours after publishing (47,415 views)

| Action | Count | Per 1,000 views |
|---|---|---|
| Bookmarks | 1,526 | 32.2 |
| Likes | 903 | 19.0 |
| Replies | 140 | 3.0 |
| Reposts | 98 | 2.1 |
| Quotes | 24 | 0.5 |

### 5.2 Observations
Table 6 lists the six layers. More bookmarks than likes fits a reference that people intend to revisit. It doesn't prove that they will.

#### Table 6 — Six-layer teardown of the case-study post (Middle column can be checked against the original; right column is interpretation)

| Layer | SEEN | INFERRED |
|---|---|---|
| Hook | "Anything" in the title, over one diagram | Broad appeal |
| Promise | "How to" title and a contents list | Readers expect a method |
| Sequence | 9 chapters, each opening with a highlighted sentence | Easy to skim |
| Proof | 7 tables, 8 figures, one made-up company throughout | One example links the ideas |
| Turn | The last chapter moves from copying to what can't be copied | Leaves readers with a question about their own business |
| Response | 9 exercises and 6 copyable prompts | A reason to save it |

### 5.3 Resulting specification
- **FIXED:** 10 pages, each readable alone; a cover with a title, one diagram and a contents list; one emphasized sentence in each chapter opening; one action on every page after the cover; one page of copyable prompts.
- **VARIABLE:** subject, examples and data; number of tables and figures; margin notes, look and layout.
- **UNKNOWN:** which parts led to bookmarks; how much the author's audience mattered; whether the format works for anyone else.

The lines under FIXED are starting choices. One post can't show that any of them is necessary.

---

## Section 6 — Limitations (Page 3)
1. **The case study is one post.** We did not compare it with Isenberg's ordinary posts, so we can't say which layer mattered. The counts are also early.
2. **The labels are ours.** We did not measure whether two people would label the same post the same way.
3. **The reach data is company-reported.** It covers posts tracked by Launchpoint and may not represent posts in general.
4. **Much of performance is hidden.** Public evidence doesn't show when viewers left, what paid spend sat behind a post, who bought, how many earlier attempts failed, or how far the audience trusted the author. An analyst can fill some of these gaps only for their own accounts.
5. **Views don't equal customers.** The score in Section 4.5 measures reach. Signups and sales need their own tracking.

---

## Section 7 — Conclusion & Disclosure (Page 3)
**Conclusion:** A format can be described from public evidence. Comparing outliers with ordinary posts shows which parts are worth testing, and repeated tests show whether they work for a given account. The next step is to run the full procedure, comparison group included, and report the result whether or not it supports the method.

**Disclosure:** Launchpoint works with creators and brands and tracks verified views, and so has a commercial interest in this subject. AI models helped draft and check this paper.

---

## References (Pages 3–4)
- `[1]` B. Geddes. How the cases you choose affect the answers you get: Selection bias in comparative politics. *Political Analysis*, 2:131–150, 1990. `https://doi.org/10.1093/pan/2.1.131`
- `[2]` G. Isenberg. How to reverse engineer anything with AI agents. Post on X, December 24, 2026. `https://x.com/gregisenberg/status/2136204093592920465`
- `[3]` Launchpoint. Platform snapshot, November 18, 2026. Company-reported data.
- `[4]` morluto. REA: Reverse Engineer Anything. GitHub repository, MIT License, 2026. `https://github.com/morluto/rea`

---

## Appendix A — Prompts (Page 4)
*Paste in transcripts, screenshots and notes, since an assistant may not be able to open links. Check every quote against the original.*

- **A.1 Collect and label.** Use only the posts I paste below. Number them. Label hook, promise, sequence, proof, turn and response for each post. Quote the evidence with its time or page. Mark each note SEEN or INFERRED. If a layer is missing, write "none found".
- **A.2 Compare.** Group A is outliers. Group B is ordinary posts. Count each SEEN feature in both groups, out of 10. Sort by the gap between groups. Flag features that are equally common. Don't claim that any feature caused views.
- **A.3 Write the spec.** Turn this comparison into a one-page format spec. Use FIXED, VARIABLE and UNKNOWN. Cite post numbers for every FIXED line. Put weak evidence under UNKNOWN. Leave out the original wording.
- **A.4 Attack our draft.** Compare our draft with the spec and the originals. List claims that lack our own proof, and wording too close to an original. Find where a viewer might get confused. Name the weakest layer and say why. Don't rewrite it.

---

## Appendix B — A Five-Day Plan (Page 4)
- **Day 1.** Choose one question. Collect 10 outliers and 10 ordinary posts.
- **Day 2.** Label the six layers in all 20.
- **Day 3.** Compare the groups and write the spec.
- **Day 4.** Draft your version with your own proof and three hooks. Run prompt A.4.
- **Day 5.** Set your decision rules. Publish the first test posts.
*Results come later, once each post has been live for seven days.*
