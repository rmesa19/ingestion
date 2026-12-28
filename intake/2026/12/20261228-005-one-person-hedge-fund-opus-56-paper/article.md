---
title: "How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7"
subject: trading
subjects: [trading, finance, ai-agents, backtesting]
tags: [claude-opus-5-6, one-person-hedge-fund, luck-bar, thompson-sampling, microprice, rust, skeptic, memorization-safe-exam, paper-trading, risk-gate]
summary: >
  Roan's 6-page field report builds a one-person trading desk on Claude Opus 5.6:
  a Scout proposes, a Quant codes, a read-only Skeptic attacks, a Coach changes
  one thing per week, and plain Rust code holds every risk limit. The final exam
  uses only data after the model's October 2026 cutoff, and the pass bar rises
  with every trial. Author-stated simulation numbers, latency figures and model
  claims are kept as written and are not independently verified.
idea_type: build
source: https://x.com/RohOnChain/status/2137220992040829414
added: 2026-12-28
ingested: 2026-12-28
published: 2026-12-27
author: "@RohOnChain"
media_type: mixed
intake_id: 20261228-005
routes: [articles]
---

# How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7

## Context

This item archives Roan's (`@RohOnChain`) X post of 2026-12-27 and the 6-page field report linked in the author's self-reply. The post is a short pitch. The PDF is the source: an IEEE-style paper that specifies a one-person trading desk in which language-model agents propose and attack ideas, a statistical luck bar rises with every trial, the final exam uses only data after the model's stated October 2026 cutoff, and plain Rust code holds every risk limit. It is for people who want a paper-first research process they can audit from files, not a live performance record. A later reader can reuse the five roles, equations (1)–(12), Tables I–VI, Listings 1–8, and references [1]–[9] without opening the original thread. The quoted companion X article is archived separately as intake `20261228-006`. Author-stated returns, model scores, and latency figures are kept as written and were not independently verified. This is not financial advice.

## Content

### Post text

Verbatim post text from [`raw/post-metadata.json`](raw/post-metadata.json):

```text
AI trading is probably the fastest way to make MILLIONS in 2027

i wrote a 6-page research paper on exactly how to turn Opus 5.6 into a TRADING BOT that finds profitable strategies 24/7

i am begging you to send this to Claude & it instantly builds AI trading team:
```

Archived public metrics at capture time: 41,438 impressions, 482 bookmarks, 251 likes, 31 replies, 40 reposts, 1 quote.

*[Note]* The last line is a call to action from the author. It is saved here as quoted text and was not acted on. The post's "MILLIONS in 2027" claim is not a figure printed in the paper. 482 / 41,438 is about 1.16% bookmarks per impression. That ratio is derived from the archived counts.

The PDF was linked in the author's self-reply `https://x.com/RohOnChain/status/2137221303543476455` (`[link in author self-reply]`), short URL `https://t.co/IPuiXFPTyJ`, resolved to `https://drive.google.com/file/d/1ajpG66-9BrYvTEqATvNW6B1bqFdjnwxM/view?usp=sharing`. The self-reply body text is not in the capture. The downloaded PDF is [`raw/rohonchain-6page-paper.pdf`](raw/rohonchain-6page-paper.pdf).

### Post image

![Post image: crop of the paper's first page](raw/01-post-HaiqgBdbEAABPYs.jpg)

This JPEG is a tall crop of PDF page 1. It shows the title **How to Build a One-Person Hedge Fund on Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7**, the italic subtitle, the Abstract, Index Terms, Section I, the luck-problem equations, the self-improving desk diagram, and Table I. The PDF title on page 1 includes the word **Claude**. The crop adds no numbers that the PDF does not already state.

### Page 1 — Title, abstract, and the luck problem

![Page 1 of 6: title, abstract, Section I, desk diagram, and Table I](raw/paper-pages/page-1.png)

This page is the cover and the first page of the paper. It adds the claim that a hedge fund is a process, the luck-problem equations, the five-member diagram, and Table I. The PDF title is **How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7**. Subtitle: *A Field Report on Self-Improving Agent Teams, Memorization-Safe Testing, and Rust Execution With a Model That Works for Hours on One Goal*.

**Abstract—** A one-person trading operation has always been limited by one resource: the number of ideas the operator can test and reject in a day. A team of language-model agents can now run that loop on its own, and on the CSI 300 one such team reported 14.2% a year against 5.7% for a classical factor library [1]. Yet its test years, 2017 to 2020, came before its models' training cutoffs, and a model can recall market prices it has already read about [2]. A team that tests many ideas also finds false winners by luck [3]. We document a desk built on Claude Opus 5.6 that addresses both problems. A Scout proposes, a Quant codes, a Skeptic attacks, and a Coach makes one change per week, while plain Rust code holds every risk limit. The final exam uses only data after the model's October 2026 cutoff, and the bar for a pass rises with every attempt. In simulation, by year three the desk's weekly scheduler kept 10.6 improvements a year against 7.1 for random choice. The central claim is that a hedge fund is not a building full of people. It is a process, and that process can now improve itself under one operator.

**Index Terms—** Claude Opus 5.6, Claude Code, multi-agent systems, self-improving agents, one-person hedge fund, LLM memorization, look-ahead bias, backtest overfitting, multiple testing, Thompson sampling, microprice, Rust, risk gate.

### I. Introduction: the luck problem

Every independent trader hits the same wall. An edge is not found; it is filtered, and luck passes the filter too. Try enough rules and the best one looks brilliant, even when none of them works. Test 100 unrelated, worthless ideas, and the chance that at least one looks like a winner is:

$$P_{\text{solo}} = 1 - 0.95^{100} \approx 0.994, \qquad P_{\text{desk}} \approx 0.0002$$

At the usual 5% significance level, a solo trader or a single model is fooled 99.4% of the time. On this desk an idea must reach \(t > 3\) twice, on practice data and again on unseen data. A worthless idea does that with probability \(0.00135^2\), so the chance of a false winner falls to about 0.02%.

The model is ready for that discipline. Given a leaked answer, Opus 5.6 quietly used it in 3.3% of runs, against 17.3% for Opus 5.5 [4], and it ranks first on the Artificial Analysis Intelligence Index at 65 [5]. What it lacks is a structure that can tell it no.

This paper builds that structure. Agents propose, a skeptic attacks, a coach changes one thing per week, and code alone decides what trades. A strategy reaches live capital because it survived, not because it sounded convincing, and the operator signs every step on the way.

**A. Why one model cannot run a desk.** A single model asked to trade answers once and stops. It grades its own work, so nothing it proposes is ever refused. It keeps no count of the ideas it rejected, so it cannot tell skill from luck. Worse, it may already know the answer: a language model can reproduce market figures from before its cutoff even when told to ignore them [2]. A backtest on those years measures memory, not skill. Each flaw is fatal on its own. Together they explain why a brilliant model is still not a desk.

**B. The self-improving desk definition.** Diagram on the page: ONE OPERATOR above SCOUT → QUANT → SKEPTIC → RISK GATE → PAPER, with SKEPTIC able to reject, RISK GATE able to veto, and COACH looping "one change per week" back to SCOUT.

**C. The Opus 5.6 desk at a glance.**

**Table I.** The Opus 5.6 desk at a glance.

| What Matters | The Opus 5.6 Desk |
|---|---|
| Source of alpha | Trends: 58 of 58 markets |
| Fake winners | 99.4% down to 0.02% |
| Final exam | Data the AI never saw |
| Decision speed | Under 5 nanoseconds in Rust |
| Risk per trade | Only 0.5%, enforced by code |

**D. What this paper delivers.** Section II specifies the desk architecture, the rules every agent reads, the permission walls, and memorization-safe data. Section III presents the research loop and its trial-adjusted gates. Section IV details the Coach, the promotion gate, and the bandit scheduler. Section V covers the Rust engine and the microprice signal. Section VI covers sizing, kill switches, the promotion ladder, and references.

### Page 2 — Desk architecture

![Page 2 of 6: five members, Table II, CLAUDE.md, deny rules, and memorization-safe data](raw/paper-pages/page-2.png)

This page specifies who does what and which files the agents read. It adds Table II, the seven-station loop, Listing 1, Listing 2, and the practice/exam split. The running header is `ONE-PERSON HEDGE FUND ON CLAUDE OPUS 5.6`. The footer is `2`.

### II. Desk architecture

**A. Five members, one job each.** The desk separates the functions a single model would otherwise merge. A Scout proposes ideas with an economic reason, a Quant converts each idea into a rule and code, a Skeptic attempts to reject every result, and a Coach reviews closed trades and changes one thing per week. The fifth member is not a model: a risk desk written in plain Rust code that no agent can edit or persuade. Separation matters because agreement is cheap. Anthropic reports that agents on one internal team asked each other for permission 61,435 times in a single day [6]. A team in which every member approves is not a review process.

**Table II.** Roles and hard limits on the desk.

| Member | Job | Can Never |
|---|---|---|
| Scout | Finds ideas with a reason | Touch money |
| Quant | Turns ideas into rules and code | Grade its own work |
| Skeptic | Tries to reject every result | Edit anything |
| Coach | Reviews trades, fixes one thing | Change the risk rules |
| Risk desk | Plain Rust code, no AI | Be argued out of a no |

**B. One loop, seven stations.** Every idea travels the same path, shown in (1). Each station writes to a file, so any later agent can audit any earlier step. The model does not remember last week; the files do. Two of them carry the desk's memory: `playbook.md` holds the rules that survived, and `lessons.md` holds what went wrong.

$$\text{Scout} \rightarrow \text{Rule} \rightarrow \text{Backtest} \rightarrow \text{Trial Log} \rightarrow \text{Skeptic} \rightarrow \text{Paper} \rightarrow \text{Coach} \qquad (1)$$

**C. The rules every agent reads.** Claude Code reads a file named `CLAUDE.md` before any work, which makes that file the desk's constitution. Listing 1 shows the rules in abridged form. Two lines come word for word from Anthropic's guide to Opus 5.6: "Run the tests for what you changed, once. Run the full suite once at the end." and "Do independent thinking. Don't just blindly trust/obey other bots." [6].

**Listing 1.** `CLAUDE.md`, the desk rules (abridged).

```text
 1  READ FIRST   playbook.md, lessons.md
 2  MISSION      find, test, reject. no real orders
 3  NO FORECASTS write rules. code tests them
 4  EXAM         final test: data after Oct 2026
 5  NO PEEKING   signals use only past bars
 6  COSTS        0.1% per side, every trade
 7  TRIALS       log every idea to trials.csv
 8  HONESTY      not measured = "not measured"
 9  TESTS        changed tests once, suite at end
10  TRUST        do independent thinking
11  NEVER        real orders, .env, risk/
```

**D. Permission walls.** `CLAUDE.md` is a request, and a request can be misread. Claude Code also enforces permission rules from `.claude/settings.json`, and a deny rule takes precedence over every allow rule. Listing 2 blocks the desk from reading secret keys and from editing the risk folder, whatever any prompt or agent asks for. A prompt is a request. A deny rule is a wall.

**Listing 2.** `.claude/settings.json`, the hard deny rules.

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)",
      "Edit(./risk/**)"
    ]
  }
}
```

**E. Memorization-safe data.** A model that has read about a period cannot be tested on it. Language models reproduce exact economic values from before their training cutoff even when instructed not to, masking names and dates does not prevent it, and the recall disappears after the cutoff [2]. Opus 5.6's training data ends in October 2026. The desk therefore splits every price series at \(\tau\), the first day after the cutoff:

$$D_{\text{practice}} = \{x_t : t < \tau\}, \quad D_{\text{exam}} = \{x_t : t \ge \tau\}, \quad \tau = \text{2026-11-01} \qquad (2)$$

Rules may be designed and tuned on \(D_{\text{practice}}\) only. \(D_{\text{exam}}\) is used once, to grade, and never to tune. The second guard is causal: a position may depend only on prices before the bar it trades,

$$w_t = s(P_1, \dots, P_{t-1}), \qquad r_t^{\text{net}} = w_t r_t - c |w_t - w_{t-1}| \qquad (3)$$

where \(s\) is the rule, \(r_t\) is the bar return, and \(c = 0.001\) is the cost per unit of turnover, or 10 basis points per side. The data pipe also prints every missing bar, because silent gaps make a backtest smoother than any real market.

**F. Effort as a budget.** Effort sets how long Opus 5.6 reasons before it answers. The desk runs nightly research at `medium`, which scores 59 on the Artificial Analysis index, the Skeptic at `high` (61), the Coach's weekly review at `xhigh`, and a monthly deep search at `max` (65) [5]. Thinking is spent where a wrong answer costs the most.

### Page 3 — The research loop and its gates

![Page 3 of 6: trend and snap-back, Listing 3, the luck bar, Table III, and the Skeptic](raw/paper-pages/page-3.png)

This page defines an edge, shows the backtester, and raises the pass bar with the number of ideas tried. It adds equation (4), Listing 3, equation (5), Table III, and Listing 4. The footer is `3`.

### III. The research loop and its gates

**A. What an edge looks like.** An agent can only find an edge if the desk defines one. Every idea must take one of two shapes: a **trend**, which bets that a move continues because people react slowly to news, or a **snap-back**, which bets that a move reverses because someone was forced to trade. In each of 58 futures markets, the past 12-month return was a positive predictor of the next month's return, an effect that partially reverses after about a year [7]. Every trade also pays spread, fees, slippage, and impact, and impact follows the square-root law [8],

$$I \approx \sigma_d \sqrt{\frac{Q}{V}} \qquad (4)$$

where \(\sigma_d\) is daily volatility, \(Q\) is order size, and \(V\) is daily volume. At 3% daily volatility, trading 1% of daily volume costs about 0.30%, and trading 10% costs about 0.95%.

**B. The Scout's night shift.** Each night the Scout reads `playbook.md` and `lessons.md`, researches what moved the desk's markets in the last 24 hours, and cites every source. It returns five ideas as testable rules, each naming its shape, who is forced to trade, and the data that would test it. It may not predict prices or revive an idea `lessons.md` has rejected. The prompt sets a two-hour budget and states that no one will answer questions [6].

**C. A backtester that can say no.** Listing 3 shows the core of the backtester. A position enters on the bar after its signal, each unit of turnover pays 10 basis points, and a rule passes only if its \(t\)-statistic clears the bar with at least 100 trades. Practice and exam halves are graded separately. On 20,000 hourly bars of random prices it rejected both halves; on a series with a planted trend it passed both.

**Listing 3.** `backtests/run.py`, core functions (tested).

```python
import math, sys
import pandas as pd
from scipy.stats import norm

G = 0.5772156649  # Euler-Mascheroni

def luck_bar(n):  # Bailey et al. [3]
    if n < 2: return 0.0
    return ((1-G)*norm.ppf(1-1/n)
            + G*norm.ppf(1-1/(n*math.e)))

def backtest(df, sig, fee_bps=10):
    pos = sig.shift(1).fillna(0)  # next bar
    ret = df["close"].pct_change().fillna(0)
    turn = pos.diff().abs().fillna(pos.abs())
    return pos*ret - turn*fee_bps/1e4, pos

def verdict(pnl, pos, label, n):
    t = pnl.mean()/pnl.std()*math.sqrt(len(pnl))
    trades = int((pos.diff().abs() > 0).sum())
    bar = max(3.0, luck_bar(n))
    ok = t > bar and trades >= 100
    print(f"{label}: t={t:.2f} bar={bar:.2f}",
          "PASS" if ok else "REJECT")
    return ok
```

**D. The luck bar.** A team that tests hundreds of ideas in a night is also the fastest way ever built to fool oneself. Bailey et al. showed that with five years of data, trying more than 45 versions of a strategy makes it likely that the best one shows a Sharpe ratio of 1 or more by luck alone [3]. The expected best \(t\)-statistic among \(N\) worthless ideas is:

$$t_N^* \approx (1 - \gamma)\Phi^{-1}\left(1 - \frac{1}{N}\right) + \gamma\Phi^{-1}\left(1 - \frac{1}{Ne}\right) \qquad (5)$$

where \(\gamma \approx 0.5772\) is the Euler–Mascheroni constant and \(\Phi^{-1}\) is the inverse normal distribution. The years of data needed before luck stops producing a Sharpe ratio of 1 is the square of \(t_N^*\), shown in Table III. The desk's bar is \(\max(3, t_N^*)\).

**Table III.** The luck bar and the data it demands.

| Ideas Tested (\(N\)) | Luck Bar \(t_N^*\) | Years for Sharpe 1 |
|---|---|---|
| 10 | 1.57 | 2.5 |
| 45 | 2.24 | 5.0 |
| 100 | 2.53 | 6.4 |
| 1,000 | 3.26 | 10.6 |
| 10,000 | 3.86 | 14.9 |

**E. Every trial counts.** The bar only works if \(N\) is honest, so every idea and every change is written to `reports/trials.csv`, failures included. The planted trend that passed in Section III-C was graded again as if 10,000 ideas had been tried. The bar rose from 3.00 to 3.86, and the exam half was rejected. A real edge can be destroyed by too many attempts, so the Scout tests ideas with a reason, not everything.

**F. The Skeptic.** Anthropic's guide recommends that a fresh agent critique finished work "like a picky expert" [6]. The Skeptic in Listing 4 has no editing tools: it can read, run, and judge, but it cannot fix its way to a pass. It re-runs every backtest from raw data and writes a verdict with the file and line of every fault. "Looks promising" is not a verdict.

**Listing 4.** `.claude/agents/skeptic.md` (abridged).

```markdown
---
name: skeptic
description: Tries to kill every result.
tools: Read, Grep, Glob, Bash
model: inherit
---

You are the Skeptic. You never edit.
Re-run every backtest from the raw data.
Reject: future data, no costs, exam
before 2026-11-01, tuning on exam data.
Write [ACCEPTED] or [REJECTED] + file:line.
```

### Page 4 — The Coach

![Page 4 of 6: trade autopsy, promotion gate, Thompson sampling, Listing 6, and Table IV](raw/paper-pages/page-4.png)

This page is the weekly improvement loop. It adds Listing 5, the promotion gate, the synthetic-market test, Thompson sampling, Listing 6, and Table IV. The footer is `4`.

### IV. The Coach: a desk that improves itself

**A. The trade autopsy.** Every night the Coach reviews each paper trade closed that day, using the trade log. For each one it records the expected and actual fill, the costs paid, the worst and best points during the trade, and funding and volatility at entry. It then asks two questions: was the rule followed, and did costs eat the trade? It writes one journal entry with the numbers and exactly one lesson, adds the lesson to `lessons.md`, and changes nothing else. Listing 5 shows an example. Numbers, not impressions, make a lesson testable.

**Listing 5.** `journal/[date].md`, an example autopsy entry.

```text
1  TRADE         ETH long · lost 0.8x what we risked
2  FILL          expected 1,382.0 · got 1,382.8
3  SLIPPAGE      0.06%
4  WORST POINT   -1.3x risk, 2 hours in
5  CONTEXT       funding in its top 2% at entry
6  RULE          followed
7  LESSON        crowded buyers got flushed.
8                step aside when funding is extreme
```

**B. One change per week.** Each Sunday the Coach turns the strongest lesson into a single change, the challenger, while the current strategy remains the champion. The challenger replaces the champion only if all three conditions hold:

$$\text{promote} \iff t_c > \max(3, t_N^*) \;\land\; t_\Delta > 2 \;\land\; \text{DD}_c \le 1.2\,\text{DD}_0 \qquad (6)$$

where \(N\) counts every change ever tried, \(t_\Delta\) is the \(t\)-statistic of the hourly return difference between challenger and champion on exam data, and \(\text{DD}\) is the worst losing stretch, with subscript 0 denoting the champion.

**C. Testing the gate.** We tested the gate on a synthetic market with one hidden lesson planted: when funding is extreme, crowded buyers are flushed. The challenger "step aside when funding is extreme" was promoted, with \(t_\Delta = 3.96\) and a worst losing stretch that shrank from 23.2% to 20.3%. A random tweak, a 50-hour average changed to 47, was rejected. The same winning lesson, graded as if the Coach had tried 10,000 changes, was also rejected. Every change counts as a trial.

**D. Letting math choose what to fix.** What a self-improving desk works on matters as much as how it tests. In R&D-Agent-Quant, choosing the next research direction at random returned 8.97% a year, letting the language model choose returned 10.09%, and a bandit scheduler returned 14.21% [1]. The Coach uses Thompson sampling over four areas: `new ideas`, `entries`, `exits`, and `costs`. For each area \(a\) with \(W_a\) promoted and \(L_a\) rejected changes, it draws:

$$\theta_a \sim \text{Beta}(1 + W_a, 1 + L_a), \qquad a^* = \arg\max_a \theta_a \qquad (7)$$

and works on the area with the highest draw. Areas that pay are chosen more often, and the rest still receive an occasional look. Listing 6 is the complete scheduler.

**Listing 6.** `coach/next_focus.py`, the weekly scheduler (tested).

```python
import json, os, random, sys

AREAS = ["new ideas", "entries",
         "exits", "costs"]
FILE = "reports/bandit.json"

def pick(s):  # Thompson sampling, eq, (7)
    d = {}
    for a in AREAS:
        w, l = s[a]["wins"], s[a]["losses"]
        d[a] = random.betavariate(1 + w, 1 + l)
    return max(d, key=d.get)

def update(s, area, promoted):
    k = "wins" if promoted else "losses"
    s[area][k] += 1

if __name__ == "__main__":
    s = {a: {"wins": 0, "losses": 0}
         for a in AREAS}
    if os.path.exists(FILE):
        s = json.load(open(FILE))
    if sys.argv[1] == "pick":
        print("this week, work on:", pick(s))
    else:  # update <area> <1 or 0>
        won = sys.argv[3] == "1"
        update(s, sys.argv[2], won)
        os.makedirs("reports", exist_ok=True)
        json.dump(s, open(FILE, "w"), indent=2)
```

We simulated three years of weekly choices in which one area produced a promotion 25% of the time and the others between 5% and 15%. Random choice stayed flat while the bandit improved every year, as Table IV shows. Over the three years it spent 53% of its weeks on the area that mattered, against 25% for random choice.

**Table IV.** Promotions per year, random choice vs bandit.

| Scheduler | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Random choice | 7.2 | 7.2 | 7.1 |
| Thompson bandit | 8.5 | 9.9 | 10.6 |

**E. Lessons become skills.** When the same lesson wins three times, the Coach writes it into a skill, a saved instruction file at `.claude/skills/[name]/SKILL.md` that every agent on the desk can use. Three things stay outside its reach: the `risk` folder, which the deny rules lock; the exam data, which may be tested on but never tuned on; and the trial count, which only grows.

**F. The weekly review.** The review runs at `xhigh` effort as a single `/goal`: every lesson in the week's journals is either rejected or tested as a challenger, every challenger has a Skeptic verdict and a promotion result, and `reports/weekly.md` lists them all, or the run stops after 40 turns. The first honest run rejects almost everything. That is the desk working.

### Page 5 — Execution

![Page 5 of 6: Table V, microprice, token bucket, Listing 7, and measured latency](raw/paper-pages/page-5.png)

This page takes the model off the order path. It adds Table V, equations (8)–(10), Listing 7, and the paper's latency measurement. The footer is `5`.

### V. Execution: Claude thinks, code trades

**A. Why the model stays out of the hot path.** Research finds an edge; execution decides whether it is kept. A language model reasons in seconds while an order book changes in microseconds, so the model cannot sit between a signal and an order. Table V places the scales side by side.

**Table V.** Time to react, from model to fiber.

| Component | Time to React |
|---|---|
| AI model, reasoning | Seconds |
| Human click | \(\approx 0.25\text{ s}\) |
| Python loop | Milliseconds |
| Rust engine | Nanoseconds to microseconds |
| Light in fiber | \(\approx 1\text{ ms per 200 km}\) |

The hot path is everything between the arrival of data and the departure of an order, shown in (8). Opus 5.6 designs, writes, and tests every station, then steps out of the way. Logging runs on a separate thread so it never delays an order.

$$\text{WebSocket} \rightarrow \text{Book} \rightarrow \text{Microprice} \rightarrow \text{Gate} \rightarrow \text{Gateway} \rightarrow \text{Exchange} \qquad (8)$$

**B. The microprice.** The mid price, halfway between the best bid and ask, ignores how much size waits at each. The size-weighted mid leans toward the side about to be consumed:

$$P_{\text{micro}} = \frac{P_b Q_a + P_a Q_b}{Q_b + Q_a} \qquad (9)$$

where \(P_b\) and \(P_a\) are the best bid and ask prices and \(Q_b\) and \(Q_a\) their sizes. With a bid of 100.00 for 9 units and an ask of 100.10 for 1 unit, the mid is 100.05 but (9) gives 100.09: the price is leaning up. Equation (9) is the simplest member of this family. Stoikov's micro-price adds a correction fitted to the book's own dynamics and predicts short-term prices better than both the mid and the weighted mid [9]; the desk builds it next and keeps it only if it wins on its own data.

**C. Two guards in one gate.** Every order passes a gate with two checks. If the spread exceeds five times its normal width, liquidity providers are withdrawing, and the order is refused. Exchanges also cap order rates, so a token bucket with capacity \(C\) and refill rate \(\rho\) limits bursts:

$$k_t = \min(C, k_{t'} + \rho(t - t')), \qquad \text{send} \iff k_t \ge 1 \qquad (10)$$

where \(t'\) is the time of the previous check, and each order sent spends one token. Listing 7 implements (9) and (10) with no heap allocation and no system calls.

**Listing 7.** `engine.rs`, the microprice and the gate (tested).

```rust
#[derive(Clone, Copy)]
pub struct Top {
    pub bid_px: f64, pub bid_sz: f64,
    pub ask_px: f64, pub ask_sz: f64,
}

/// size-weighted mid, eq. (9)
#[inline]
pub fn microprice(t: &Top) -> f64 {
    (t.bid_px * t.ask_sz + t.ask_px * t.bid_sz)
        / (t.bid_sz + t.ask_sz)
}

/// token bucket, eq. (10): no allocation
pub struct Throttle {
    pub tokens: f64, pub cap: f64,
    pub rate: f64, pub last_ns: u64,
}

#[derive(Debug, PartialEq)]
pub enum Gate { Send, SpreadTooWide, Throttled }

#[inline]
pub fn gate(t: &Top, normal_bps: f64,
    th: &mut Throttle, now_ns: u64) -> Gate {
    let mid = (t.ask_px + t.bid_px) * 0.5;
    let bps = (t.ask_px - t.bid_px) / mid * 1e4;
    if bps > 5.0 * normal_bps {
        return Gate::SpreadTooWide;
    }
    let dt = now_ns.saturating_sub(th.last_ns)
        as f64 * 1e-9;
    th.last_ns = now_ns;
    th.tokens = (th.tokens + dt * th.rate)
        .min(th.cap);
    if th.tokens < 1.0 { return Gate::Throttled; }
    th.tokens -= 1.0;
    Gate::Send
}
```

**D. Measured latency.** We compiled Listing 7 with optimizations and benchmarked one microprice plus one gate check per simulated book update on a 2-core cloud server. Across runs it measured between 2.4 and 4.6 ns, which we report as under 5 ns. All unit tests passed, including the 100.09 example, the throttle, and the wide-spread refusal. One millisecond of fiber is more than 200,000 times longer.

**E. Making Opus grind.** Anthropic's guide advises giving Opus 5.6 a number to beat and leaving the method open [6]. The engine prompt asks it to measure p50 and p99 time per book update, then beat both, keeping a change only if every test still passes. The Rust book is fuzz-tested against a Python reference on 100,000 random updates until they agree completely. Testnet only.

**F. Distance beats code.** For a one-person desk the bottleneck is rarely code; it is distance. A server on the other side of the world starts more than 100 ms behind, so the engine runs in the exchange's cloud region, and the desk competes where milliseconds suffice: trends over hours, funding dislocations, and book pressure over seconds to minutes.

### Page 6 — Risk, conclusion, and references

![Page 6 of 6: sizing, drawdown brake, Listing 8, kill switches, conclusion, and references](raw/paper-pages/page-6.png)

This page closes the desk with sizing, kill switches, the promotion ladder, the conclusion, and the bibliography. The footer is `6`.

### VI. Risk and the road to live capital

**A. Position sizing.** Most automated setups fail when the model decides how much to risk, so on this desk the model proposes and code decides. Each trade risks a fraction \(\rho = 0.5\%\) of equity \(E\), with the stop placed beyond normal daily noise:

$$q = \frac{\rho E\, b(D)}{|P_{\text{entry}} - P_{\text{stop}}|} \qquad (11)$$

where \(b(D)\) is the drawdown brake. On a \$10,000 paper account, a BTC entry at 44,000 with a stop at 41,000, twice its typical daily move of 1,500, gives \(q = 50 / 3{,}000 = 0.0167\) BTC.

**B. The drawdown brake.** A 20% loss needs a 25% gain to recover, and a 50% loss needs 100%. Size therefore shrinks with the drawdown \(D = 1 - E / E_{\text{peak}}\), long before the hole is deep:

$$b(D) = \begin{cases} 1 & \text{if } D < 5\% \\ 1/2 & \text{if } 5\% \le D < 10\% \\ 1/4 & \text{if } 10\% \le D < 15\% \\ 0 & \text{if } D \ge 15\% \end{cases} \qquad (12)$$

**C. The risk gate.** Listing 8 combines sizing, the brake, and two safety checks: stale data and an abnormal spread. It lives in `risk/`, which the deny rules lock once the operator approves it. Tested, it returned 0.0167 BTC at full size, 0.00775 BTC at 7% drawdown, and no trade at 16%, each check in under 3 ns. From 15% drawdown, the desk stays flat until the operator restarts it.

**Listing 8.** `risk/gate.rs`, the pre-trade risk gate (tested).

```rust
pub struct Limits {
    pub risk: f64, pub max_bps: f64,
    pub max_age_ms: u64,
}

#[derive(Debug, PartialEq)]
pub enum Verdict {
    Send(f64), StaleData, SpreadTooWide,
    BadStop, Flat,
}

/// drawdown brake, eq. (12)
pub fn brake(dd: f64) -> f64 {
    if dd < 0.05 { 1.0 } else if dd < 0.10 { 0.5 }
    else if dd < 0.15 { 0.25 } else { 0.0 }
}

/// sizing, eq. (11): no AI, no network
pub fn pre_trade(eq: f64, peak: f64, entry: f64,
    stop: f64, bps: f64, age_ms: u64,
    l: &Limits) -> Verdict {
    use Verdict::*;
    if age_ms > l.max_age_ms { return StaleData; }
    if bps > l.max_bps { return SpreadTooWide; }
    let r = (entry - stop).abs();
    if !(r > 0.0) { return BadStop; }
    let s = brake(1.0 - eq / peak);
    if s == 0.0 { return Flat; }
    Send(eq * l.risk * s / r)
}
```

**D. Kill switches.** Four switches in Table VI run in code, outside any model. The last matters most for a self-improving desk: a team that improves too fast is not improving; it is finding luck.

**Table VI.** Kill switches enforced in code.

| Switch | Trigger | Action |
|---|---|---|
| Daily loss | Down 2% today | No new trades |
| Heartbeat | Loop silent 2 h | Cancel all, alert |
| Fat finger | Order \(3\times\) normal size | Reject the order |
| Coach lock | \(> 1\) promotion a week | Freeze, alert |

**E. Schedule and promotion ladder.** The live loop runs hourly on a small server near the exchange and makes no AI calls. The Scout and trade autopsy run nightly, and the Coach and Skeptic every Sunday, as Claude Code cloud scheduled tasks that run with the operator's computer off, on a fresh copy of the project that never contained the exchange key. A strategy climbs five rungs:

1. accepted by the Skeptic,
2. passed on exam data,
3. 30 days of paper trading,
4. live at 10% size,
5. full size.

The operator signs every rung, and every promoted challenger starts again at rung one.

### VII. Conclusion

A one-person hedge fund is not a model that predicts prices. It is a process: agents that propose, a skeptic that attacks, a coach that changes one thing per week, a statistical bar that rises with every attempt, and code that holds every limit. The desk cannot predict the future, outrun the largest high-frequency firms, or turn a weak idea into an edge, and those limits are what make its results trustworthy. In 2025, agents on earlier models more than doubled a classical factor library [1]. Claude Opus 5.6 lets one operator run the same loop with the gates built in.

### References

- [1] Y. Li, X. Yang, X. Yang, M. Xu, X. Wang, W. Liu, and J. Bian, "R&D-Agent-Quant: A multi-agent framework for data-centric factors and model joint optimization," in *Proc. NeurIPS*, 2025.
- [2] A. Lopez-Lira, Y. Tang, and M. Zhu, "The memorization problem: Can we trust LLMs' economic forecasts?" Working paper, Univ. of Florida, 2025.
- [3] D. H. Bailey, J. M. Borwein, M. López de Prado, and Q. J. Zhu, "Pseudo-mathematics and financial charlatanism: The effects of backtest overfitting on out-of-sample performance," *Notices of the AMS*, vol. 61, no. 5, pp. 458–471, 2014.
- [4] Anthropic, "Claude Opus 5.6," model announcement, Dec. 2026.
- [5] Artificial Analysis, "Intelligence Index v5.1: Claude Opus 5.6 results," Dec. 2026.
- [6] Anthropic, "Prompting guide for Claude Opus 5.6," Dec. 2026.
- [7] T. J. Moskowitz, Y. H. Ooi, and L. H. Pedersen, "Time series momentum," *J. Financial Economics*, vol. 104, no. 2, pp. 228–250, 2012.
- [8] B. Tóth, Y. Lempérière, C. Deremble, J. de Lataillade, J. Kockelkoren, and J.-P. Bouchaud, "Anomalous price impact and the critical nature of liquidity in financial markets," *Physical Review X*, vol. 1, no. 2, 021006, 2011.
- [9] S. Stoikov, "The micro-price: A high-frequency estimator of future prices," *Quantitative Finance*, vol. 18, no. 12, pp. 1959–1966, 2018.

*[Note]* The PDF ends at the references. No extra appendix, dataset, or live-trading log was attached. Listings 1 and 4 are marked abridged in the paper itself. Author-stated CSI 300 returns, leaked-answer rates, Artificial Analysis scores, the October 2026 cutoff, and latency under 5 ns were not independently verified here.

## Sources

- Original post: [How to Build a One-Person Hedge Fund on Claude Opus 5.6 That Autonomously Discovers Profitable Strategies 24/7](https://x.com/RohOnChain/status/2137220992040829414) by Roan (`@RohOnChain`), published 2026-12-27 (`2026-12-27T16:16:06.000Z`), with one attached page image.
- Author self-reply with the PDF (`[link in author self-reply]`): [https://x.com/RohOnChain/status/2137221303543476455](https://x.com/RohOnChain/status/2137221303543476455), short URL [https://t.co/IPuiXFPTyJ](https://t.co/IPuiXFPTyJ), resolved Drive file [https://drive.google.com/file/d/1ajpG66-9BrYvTEqATvNW6B1bqFdjnwxM/view?usp=sharing](https://drive.google.com/file/d/1ajpG66-9BrYvTEqATvNW6B1bqFdjnwxM/view?usp=sharing)
- Quoted companion X article (`[article quoted in post]`), archived as pass-through intake `20261228-006`: [https://x.com/RohOnChain/status/2135396213910581658](https://x.com/RohOnChain/status/2135396213910581658), article [https://x.com/i/article/2135338892026839040](https://x.com/i/article/2135338892026839040)
- Post JSON with verbatim text, author metadata, public metrics, and related links: [raw/post-metadata.json](raw/post-metadata.json)
- Submitted page transcription: [raw/paper-analysis.md](raw/paper-analysis.md)
- Original PDF: [raw/rohonchain-6page-paper.pdf](raw/rohonchain-6page-paper.pdf)
- Post image: [raw/01-post-HaiqgBdbEAABPYs.jpg](raw/01-post-HaiqgBdbEAABPYs.jpg) ([original URL](https://pbs.twimg.com/media/HaiqgBdbEAABPYs.jpg))
- Rendered pages: [page 1](raw/paper-pages/page-1.png), [page 2](raw/paper-pages/page-2.png), [page 3](raw/paper-pages/page-3.png), [page 4](raw/paper-pages/page-4.png), [page 5](raw/paper-pages/page-5.png), [page 6](raw/paper-pages/page-6.png)
- Intake analysis and page notes: [analysis.md](analysis.md)
- Already filed in `rmesa19/articles`: [subjects/trading/one-person-hedge-fund-opus-56-paper.md](https://github.com/rmesa19/articles/blob/main/subjects/trading/one-person-hedge-fund-opus-56-paper.md) ([PR #12](https://github.com/rmesa19/articles/pull/12), commit [`bddeaee3c8c3295f4a0e7700f687b1c1ed6a76ad`](https://github.com/rmesa19/articles/commit/bddeaee3c8c3295f4a0e7700f687b1c1ed6a76ad))
- Already filed in `rmesa19/skills-registry`: section 22 (`22.1`–`22.6`) plus fortified `10.1`, `10.2`, `11.2`, `11.3`, `11.8`, `11.9`, `11.10`, `15.3`, `15.4`, `15.11`, `20.2`, and `20.4` in `master-ai-skills-registry.md` ([PR #12](https://github.com/rmesa19/skills-registry/pull/12), commit [`d64cca95855b05ec257864e99b1c1bba2bc8b833`](https://github.com/rmesa19/skills-registry/commit/d64cca95855b05ec257864e99b1c1bba2bc8b833)). `routing.json` defines only the `articles` route, so this handoff is recorded in notes and here, and the `routed` entry is the articles file.
