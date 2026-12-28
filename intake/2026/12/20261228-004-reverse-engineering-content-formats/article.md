---
title: "Reverse Engineering Content Formats from Public Evidence"
subject: marketing
subjects: [marketing, ai-agents]
tags: [content-formats, reverse-engineering, seen-inferred, fisher-exact-test, launchpoint, creative-testing, greg-isenberg, short-form-video, selection-bias]
summary: >
  Launchpoint's December 2026 working paper treats a finished post as a shipped
  product and the format underneath it as the source. It splits a post into six
  layers, labels each note SEEN or INFERRED, compares 10 outliers with 10 ordinary
  posts from the same accounts, and proposes a 12-post test that changes one layer
  at a time. The case study has no comparison group and the test has not been run.
idea_type: technique
source: https://x.com/Tristanrhee3/status/2137393234909233548
added: 2026-12-28
ingested: 2026-12-28
published: 2026-12-28
author: "@Tristanrhee3"
media_type: mixed
intake_id: 20261228-004
routes: [articles]
---

# Reverse Engineering Content Formats from Public Evidence

## Context

This item archives Tristan Rhee's (`@Tristanrhee3`, CEO `@launchpoint`) X post of 2026-12-28 and the four page images of Launchpoint's working paper, Reverse Engineering Content Formats from Public Evidence. The post text is a short method summary. The paper is the source: a LaTeX-styled working paper from Launchpoint, New York, dated December 2026 and marked not peer reviewed. It is for people who make short-form video, carousels, or long posts and want a way to describe a format from public evidence, compare high performers with ordinary posts from the same accounts, and test one layer at a time. A later reader can reuse the six layers, the 10-versus-10 sample, the FIXED / VARIABLE / UNKNOWN spec, Equations (1) and (2), prompts A.1–A.4, and the five-day plan without opening the original thread. The paper says the case study has no comparison group and the proposed test has not been run, so it makes no claim that the method improves performance.

## Content

### Post text

Verbatim post text from [`raw/post-metadata.json`](raw/post-metadata.json):

```text
how to reverse engineer any content format:

every format that CAN be reverse engineered WILL be reverse engineered.

break each post into hook, promise, sequence, proof, turn, and response.

compare 10 high performers with 10 average posts from the same accounts to find real differences (only about one in 1,200 posts reaches 1M views).

rebuild promising patterns with original content and test one variable at a time across creators before scaling.
```

Archived public metrics at capture time: 18,256 impressions, 403 bookmarks, 193 likes, 25 replies, 17 reposts, 7 quotes.

*[Note]* 403 / 18,256 is about 2.21% bookmarks per impression, and 403 / 193 is about 2.09 bookmarks per like. Those ratios are derived from the archived counts. They are not printed on the paper. The post's "about one in 1,200" restates Figure 1's approximate ratio of 1 in 1,170 in rounder language.

### Page 1 — Title, abstract, Figure 1, and the start of the model

![Page 1 of 4: title, abstract, introduction, Figure 1, background, and the start of the six-layer model](raw/01-HamIX9iWYAEdn5v.png)

This page is the cover and the first page of the working paper. It adds the claim that a finished post is a shipped product and the format is the source, the three contributions, and Figure 1, the company-reported view distribution. The running header is `Reverse Engineering Content Formats` / `Launchpoint Working Paper`. The footer is `1`. Section 3 breaks at the bottom of the right column and continues on page 2.

**Reverse Engineering Content Formats** · **Launchpoint Working Paper**

**Reverse Engineering Content Formats from Public Evidence**

Launchpoint, New York, NY, `hello@launchpointhq.com`

Working paper, December 2026. Not peer reviewed.

**Abstract**

A finished post is a shipped product, and the format underneath it is the source. We describe a method for recovering that format from public evidence. The method divides a post into six layers, separates what was seen from what was inferred, and compares high-performing posts with ordinary posts from the same accounts. The comparison matters because large results are rare: of more than 851,000 creator posts tracked by Launchpoint, about 1 in 1,170 reached one million views. We apply the labeling step to one public example, a 10-page post by Greg Isenberg, and turn the result into a format specification. We then propose a 12-post test that changes one layer at a time. The case study has no comparison group and the test has not been run, so we make no claim that the method improves performance.

**Keywords:** content formats, reverse engineering, short-form video, case selection, creative testing

### 1 Introduction

People scrolling past see a finished post. The *format* is the set of repeatable choices underneath it, such as how it opens and where the proof sits. Software is similar: people use the product and rarely see its source code.

On December 24, 2026, Greg Isenberg argued that the cost of understanding how anything works is falling toward zero, and that this includes viral formats and content strategies [2]. His guide suggests collecting 20 posts that did at least five times an account's usual views and looking for what more than half of them share.

We build on that advice and change the sample. Studying winners alone can't show what made them different. If nine of ten winners open with a question and nine of ten ordinary posts do too, the question explains nothing. This paper contributes:

1. a six-layer model for describing a post (Section 3);
2. a comparison and testing procedure (Section 4);
3. a worked teardown of one public post (Section 5).

### Figure 1 — Creator posts tracked by Launchpoint, by views reached

Log-scale bar chart. Company-reported, all-time as of November 18, 2026, across TikTok, Instagram and other platforms. Each group includes those to its right. Ratios are approximate.

| Views reached | Posts | Approximate ratio |
|---|---|---|
| All | 851,000+ | 1 in 1 |
| 10K+ | 26,500+ | 1 in 32 |
| 100K+ | 6,212 | 1 in 137 |
| 1M+ | 726 | 1 in 1,170 |

*[Note]* On the page the vertical axis is labeled `Posts (log scale)`, with gridlines at 10², 10⁴ and 10⁶. The table is the counts and ratios printed on the bars. The mean of 5,916 views per post is stated in section 2.3, not inside the Figure 1 caption.

### 2 Background

**2.1 Reverse engineering with agents**

REA, short for Reverse Engineer Anything, is a free, open-source tool that connects a coding agent to software analysis tools [4]. It returns evidence, such as functions and network requests, along with the limits of what it examined. REA inspects software. It does not analyze posts. We borrow three of its habits: ask one specific question, cite evidence, and say what is unknown.

**2.2 Selecting on the outcome**

Choosing cases because they succeeded is a known source of error. Geddes [1] shows that causes shared by every selected case may be just as common among cases where the outcome never happened. A swipe file of viral posts has the same weakness.

**2.3 How rare large results are**

Figure 1 shows how many creator posts tracked by Launchpoint reached each view threshold [3]. The mean was 5,916 views per post.

### 3 A six-layer model

Descriptions such as "great storytelling" are hard to check. We split a post into six layers and record some-

### Page 2 — Six layers, comparison, specification, and the test design

![Page 2 of 4: Table 1, SEEN and INFERRED labels, sampling, Tables 2 through 4, and Equation (1)](raw/02-HamIYPKX0AAc45Q.png)

This page finishes the six-layer model and lays out the method through the first two decision rules. It adds Table 1 (what to record in each layer), the rule that a missing layer is `"none found"`, the 10-outlier / 10-ordinary sample, a made-up Fisher exact comparison, a made-up rebuild of one 30-second format, and the 4-creator by 3-hook assignment. The footer is `2`. Decision rule 3 and Equation (2) continue on page 3.

thing observable in each (Table 1). The same layers apply to a video, a carousel or a long post.

**Table 1.** The six layers of a format, with the question each one answers and the evidence to record.

| Layer | Question | Evidence to record |
|---|---|---|
| Hook | What appears first? | Exact opening words and first frame |
| Promise | What will the viewer get? | The line that says or shows it, with its time or page |
| Sequence | What order do things come in? | A numbered list of shots or sections |
| Proof | Why should anyone believe it? | Each demo, number, example or source |
| Turn | Where does the viewer's understanding change? | The time or page, and what changed |
| Response | What is the viewer asked to do? | The exact request, or "none" |

Every note carries one of two labels. SEEN means another person could open the post and confirm it. INFERRED means the analyst is explaining why it might work. A layer can also be missing. It is then recorded as `"none found,"` because a guess would spoil the later comparison.

### 4 Method

**4.1 Sampling**

Collect 20 posts by hand or with permitted tools:

- **10 outliers**, each with at least five times the account's median views;
- **10 ordinary posts**, each near the median, from the same accounts and platform, on similar dates.

We use the median because a single hit can pull up an account's mean.

**4.2 Comparison**

Label all 20 posts, then count each SEEN feature in both groups. Table 2 gives a made-up example. Two features separate the groups by a visible margin, but with ten posts per group only the larger gap would be unusual by chance. Checking many features also raises the odds of a false lead. We therefore treat a gap as a reason to test, and never as a finding.

**Table 2.** Made-up comparison of 10 outliers and 10 ordinary posts. `p` is from a two-sided Fisher exact test, with no correction for multiple features.

| Feature | Outliers | Ordinary | p |
|---|---|---|---|
| Opens with a question | 9/10 | 9/10 | 1.00 |
| Shows result first | 8/10 | 2/10 | 0.02 |
| Names an audience | 7/10 | 3/10 | 0.18 |
| Under 30 seconds | 6/10 | 5/10 | 1.00 |

**4.3 Specification**

Write the format as a one-page spec that someone else could build from. Each line is FIXED (held constant), VARIABLE (free to change) or UNKNOWN (the evidence can't say).

**4.4 Reconstruction**

Keep the order of the layers, the approximate timing and the type of proof. Replace the topic, script, demo and setting. Never take wording, footage, a face, a thumbnail or a visual identity. Table 3 shows a made-up pair of videos that share a format and nothing else.

**Table 3.** One format, two 30-second videos. Both videos and both apps are made up.

| Sec. | Layer | Original: budgeting app | Rebuild: meal planning app |
|---|---|---|---|
| 0–3 | Hook | Alert: "Where did it all go?" | Fridge: "Any dinner in here?" |
| 3–8 | Promise | "I'll check one month of spending." | "I'll plan three dinners from this shelf." |
| 8–20 | Proof | App sorts the month's charges | App matches the food to three recipes |
| 20–25 | Turn | A forgotten subscription appears | Only one ingredient is missing |
| 25–30 | Response | "Check your last month." | "Tell me what's on your shelf." |

**4.5 Testing**

Change one layer and hold the rest as steady as possible. In the design in Table 4, four creators each post three hooks, for 12 posts. The order varies so that no hook always goes first.

**Table 4.** Proposed test: three hooks (A, B, C) by four creators.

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

### Page 3 — Case study, limitations, and the start of the references

![Page 3 of 4: Equation (2), Tables 5 and 6, the format spec, limitations, conclusion, disclosure, and references 1 and 2](raw/03-HamIYlVXMAAHLO_.png)

This page closes the test design and records the one worked example. It adds the paper's own statement that the design is a weak test, Table 5's early public counts on the Isenberg post, the six-layer teardown in Table 6, the FIXED / VARIABLE / UNKNOWN spec, five limitations, the conclusion, the commercial disclosure, and references [1] and [2]. The footer is `3`.

3. Otherwise, treat the hook as unproven and test another layer.

This is a weak test on its own. If all three hooks were equally good, the chance that one still wins with at least three of four creators is:

$$3 \left[ \binom{4}{3} \left(\frac{1}{3}\right)^3 \frac{2}{3} + \left(\frac{1}{3}\right)^4 \right] = \frac{1}{3} \qquad (2)$$

Repeat before scaling.

### 5 Case study

**5.1 Material**

We applied the labels to Isenberg's post [2], which is a set of 10 page images. Counts were read about seven hours after publishing, at 47,415 views (Table 5). That is about 32 bookmarks and 19 likes per 1,000 views.

**Table 5.** Public counts on the case-study post, about seven hours after publishing.

| Action | Count | Per 1,000 views |
|---|---|---|
| Bookmarks | 1,526 | 32.2 |
| Likes | 903 | 19.0 |
| Replies | 140 | 3.0 |
| Reposts | 98 | 2.1 |
| Quotes | 24 | 0.5 |

**5.2 Observations**

Table 6 lists the six layers. More bookmarks than likes fits a reference that people intend to revisit. It doesn't prove that they will.

**Table 6.** Six-layer teardown of the case-study post. The middle column can be checked against the original. The right column is our interpretation.

| Layer | SEEN | INFERRED |
|---|---|---|
| Hook | "Anything" in the title, over one diagram | Broad appeal |
| Promise | "How to" title and a contents list | Readers expect a method |
| Sequence | 9 chapters, each opening with a highlighted sentence | Easy to skim |
| Proof | 7 tables, 8 figures, one made-up company throughout | One example links the ideas |
| Turn | The last chapter moves from copying to what can't be copied | Leaves readers with a question about their own business |
| Response | 9 exercises and 6 copyable prompts | A reason to save it |

**5.3 Resulting specification**

- **FIXED:** 10 pages, each readable alone; a cover with a title, one diagram and a contents list; one emphasized sentence in each chapter opening; one action on every page after the cover; one page of copyable prompts.
- **VARIABLE:** subject, examples and data; number of tables and figures; margin notes, look and layout.
- **UNKNOWN:** which parts led to bookmarks; how much the author's audience mattered; whether the format works for anyone else.

The lines under FIXED are starting choices. One post can't show that any of them is necessary.

### 6 Limitations

1. **The case study is one post.** We did not compare it with Isenberg's ordinary posts, so we can't say which layer mattered. The counts are also early.
2. **The labels are ours.** We did not measure whether two people would label the same post the same way.
3. **The reach data is company-reported.** It covers posts tracked by Launchpoint and may not represent posts in general.
4. **Much of performance is hidden.** Public evidence doesn't show when viewers left, what paid spend sat behind a post, who bought, how many earlier attempts failed, or how far the audience trusted the author. An analyst can fill some of these gaps only for their own accounts.
5. **Views don't equal customers.** The score in Section 4.5 measures reach. Signups and sales need their own tracking.

### 7 Conclusion

A format can be described from public evidence. Comparing outliers with ordinary posts shows which parts are worth testing, and repeated tests show whether they work for a given account. The next step is to run the full procedure, comparison group included, and report the result whether or not it supports the method.

### Disclosure

Launchpoint works with creators and brands and tracks verified views, and so has a commercial interest in this subject. AI models helped draft and check this paper.

### References

- [1] B. Geddes. How the cases you choose affect the answers you get: Selection bias in comparative politics. *Political Analysis*, 2:131–150, 1990. https://doi.org/10.1093/pan/2.1.131
- [2] G. Isenberg. How to reverse engineer anything with AI agents. Post on X, December 24, 2026. https://x.com/gregisenberg/status/2136204093592920465

### Page 4 — Remaining references, prompts, and the five-day plan

![Page 4 of 4: references 3 and 4, Appendix A prompts A.1 through A.4, and Appendix B's five-day plan](raw/04-HamIY9AXsAACLpL.jpg)

This page finishes the bibliography and gives the copyable prompts and the five-day plan. References [3] and [4] sit at the top of the left column. Appendix A fills the rest of that column. Appendix B occupies the right column, and the lower right of the page is blank. The footer is `4`.

- [3] Launchpoint. Platform snapshot, November 18, 2026. Company-reported data.
- [4] morluto. REA: Reverse Engineer Anything. GitHub repository, MIT License, 2026. https://github.com/morluto/rea

### Appendix A — Prompts

*[Note]* Appendix A and Appendix B are prompts and a plan printed in the working paper. They are saved here as quoted text. They were not run during intake.

Paste in transcripts, screenshots and notes, since an assistant may not be able to open links. Check every quote against the original.

**A.1 Collect and label.** Use only the posts I paste below. Number them. Label hook, promise, sequence, proof, turn and response for each post. Quote the evidence with its time or page. Mark each note SEEN or INFERRED. If a layer is missing, write "none found".

**A.2 Compare.** Group A is outliers. Group B is ordinary posts. Count each SEEN feature in both groups, out of 10. Sort by the gap between groups. Flag features that are equally common. Don't claim that any feature caused views.

**A.3 Write the spec.** Turn this comparison into a one-page format spec. Use FIXED, VARIABLE and UNKNOWN. Cite post numbers for every FIXED line. Put weak evidence under UNKNOWN. Leave out the original wording.

**A.4 Attack our draft.** Compare our draft with the spec and the originals. List claims that lack our own proof, and wording too close to an original. Find where a viewer might get confused. Name the weakest layer and say why. Don't rewrite it.

### Appendix B — A five-day plan

- **Day 1.** Choose one question. Collect 10 outliers and 10 ordinary posts.
- **Day 2.** Label the six layers in all 20.
- **Day 3.** Compare the groups and write the spec.
- **Day 4.** Draft your version with your own proof and three hooks. Run prompt A.4.
- **Day 5.** Set your decision rules. Publish the first test posts.

Results come later, once each post has been live for seven days.

## Sources

- Original post: [Reverse Engineering Content Formats from Public Evidence](https://x.com/Tristanrhee3/status/2137393234909233548) by Tristan Rhee (`@Tristanrhee3`, CEO `@launchpoint`), published 2026-12-28 (`2026-12-28T03:40:32.000Z`), with four working-paper page images.
- Paper attribution printed on page 1: Launchpoint, New York, NY, `hello@launchpointhq.com`. Working paper, December 2026. Not peer reviewed.
- Post JSON with verbatim text, author metadata, public metrics, and media URLs: [raw/post-metadata.json](raw/post-metadata.json)
- Submitted page transcription: [raw/image-analysis.md](raw/image-analysis.md)
- Archived pages: [page 1, title, abstract, and Figure 1](raw/01-HamIX9iWYAEdn5v.png), [page 2, six layers and method](raw/02-HamIYPKX0AAc45Q.png), [page 3, case study and limitations](raw/03-HamIYlVXMAAHLO_.png), [page 4, prompts and five-day plan](raw/04-HamIY9AXsAACLpL.jpg)
- Original image URLs: [page 1](https://pbs.twimg.com/media/HamIX9iWYAEdn5v.png), [page 2](https://pbs.twimg.com/media/HamIYPKX0AAc45Q.png), [page 3](https://pbs.twimg.com/media/HamIYlVXMAAHLO_.png), [page 4](https://pbs.twimg.com/media/HamIY9AXsAACLpL.jpg)
- Reference [1] as printed: B. Geddes, *Political Analysis* 2:131–150, 1990, [https://doi.org/10.1093/pan/2.1.131](https://doi.org/10.1093/pan/2.1.131)
- Reference [2] as printed: G. Isenberg, post on X, 24 December 2026, [https://x.com/gregisenberg/status/2136204093592920465](https://x.com/gregisenberg/status/2136204093592920465)
- Reference [3] as printed: Launchpoint platform snapshot, 18 November 2026, company-reported data. The pages give no separate URL.
- Reference [4] as printed: morluto, REA, MIT License, 2026, [https://github.com/morluto/rea](https://github.com/morluto/rea)
- Intake analysis and page notes: [analysis.md](analysis.md)
- Already filed in `rmesa19/articles`: [subjects/marketing/reverse-engineering-content-formats.md](https://github.com/rmesa19/articles/blob/main/subjects/marketing/reverse-engineering-content-formats.md) ([PR #11](https://github.com/rmesa19/articles/pull/11), commit [`de1e413a89c41dd31cab3b243f6aa8ec2e8db583`](https://github.com/rmesa19/articles/commit/de1e413a89c41dd31cab3b243f6aa8ec2e8db583))
- Already filed in `rmesa19/skills-registry`: section 21 (`21.1`–`21.5`) plus fortified `5.1`, `7.1`, `7.5`, `13.1`, `13.2`, `13.6`, `19.2`, `19.4`, and `19.6` in `master-ai-skills-registry.md` ([PR #11](https://github.com/rmesa19/skills-registry/pull/11), commit [`7e4844f0fd1d5cbf17be204571f4a55bedf1b699`](https://github.com/rmesa19/skills-registry/commit/7e4844f0fd1d5cbf17be204571f4a55bedf1b699)). `routing.json` defines only the `articles` route, so this handoff is recorded in notes and here, and the `routed` entry is the articles file.
