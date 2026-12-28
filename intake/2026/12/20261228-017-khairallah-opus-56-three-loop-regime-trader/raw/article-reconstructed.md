# How to Turn Claude Opus 5.6 Into a 24/7 Autonomous Trader

- **Author**: Khairallah AL-Awady (`@eng_khairallah1`)
- **Quoted article post**: https://x.com/eng_khairallah1/status/2135374551097745913
- **Article URL**: https://x.com/i/article/2135013587789701121
- **Article ID**: 2135013587789701121
- **Published**: 2026-12-22T13:59:00.000Z (2026-12-22 08:59 ET, EST)
- **Relationship**: `[article quoted in post]` by https://x.com/eng_khairallah1/status/2137254002043822579
- **Reconstruction**: Draft.js blocks from fxtwitter, with code fences restored from MARKDOWN entities, bold and italic preserved.

![Cover](article-media/cover-HaJc-bIWAAA1Tjf.jpg)

I'm going to break down the EXACT framework to turn Claude Opus 5.6 into a 24/7 autonomous trader, step by step.

Bookmark this :)

Most AI trading bots don't blow up on day one.

They blow up on the **first market regime shift**.

You backtest a momentum bot during a clean trending quarter. The equity curve climbs from the bottom-left to the top-right. You wire it to an exchange API, smile at the first week of green fills, and go to sleep. Three weeks later, CPI prints hot, implied volatility expands 40%, trends turn into violent two-way chop, and your static rules get shredded in forty-eight hours.

Meanwhile, the other half of X tries the opposite mistake: they pipe raw 5-minute candles straight into an LLM and ask it, *"Should I buy or sell right now?"* That fails even faster. Language models hallucinate structure in random noise, flip bias every candle, and bleed your account dry on taker fees and slippage.

Both camps miss the actual job.

You do not need an AI that predicts the next 60 seconds of price action, and you definitely should not pretend to race Wall Street market makers on sub-millisecond feeds. Retail has a real structural advantage that multi-billion-dollar funds quietly envy: **zero institutional size impact, zero quarterly redemption pressure, and the freedom to sit in cash when the environment turns hostile.**

With Anthropic's release of **Claude Opus 5.6** on December 21, 2026, you can finally exploit that edge around the clock. Not by asking Opus to day-trade candles, by turning it into the brain of a **Self-Adapting Three-Loop Regime Desk** that classifies the market environment, pits independent strategy sleeves against each other in a live shadow order book, and hands execution to a deterministic Python kernel locked behind hard circuit breakers.

Here is the exact architecture, math, runnable code, Claude Code sandbox, and 30-day rollout to build it from scratch.

## 1. Why Static Bots Die (And What Markets Actually Are)

Every retail trading script is built on a hidden lie: that the statistical relationship you found in last year's candles will still be there next month.

It won't. Markets are not physics engines with fixed gravitational constants. They are living ecosystems where every profitable pattern attracts capital until the pattern mutates, gets crowded, or dies completely.

MIT finance professor Andrew W. Lo captured this reality better than anyone in *Adaptive Markets*:

> "Financial markets don't follow economic laws. Financial markets are a product of human evolution, and follow biological laws instead.""The key to these laws is adaptive behavior in shifting environments... Survival is the ultimate force driving competition, innovation, and adaptation."— **Andrew W. Lo**, *Adaptive Markets: Financial Evolution at the Speed of Thought* (Princeton University Press, 2017)
Read that second sentence again. **Adaptive behavior in shifting environments.**

A breakout strategy that compounds smoothly during a quiet low-volatility uptrend will get whipsawed to death inside a mean-reverting range. A carry or basis trade that harvests steady yield during calm weeks can erase six months of gains in a single afternoon when a macro shock triggers forced deleveraging.

When you deploy a single static bot, you are silently betting that one market weather pattern will last forever. It never does.

When you build an **adaptive regime desk**, you stop asking the wrong question (*"What is the one best strategy?"*) and start running a continuous loop around two much better questions:

1. **What market regime are we actually in right now?**
2. **Which independent strategy sleeves are proving — in live shadow execution today — that they belong in this regime?**
And notice the horizon where this shines: **4-hour to 5-day swings**. At 5-second horizons, you are fighting colocated market makers and paying spread on every tick. At 6-month macro horizons, you get two data points a year and zero statistical feedback. At 4-hour to 5-day horizons, you have hundreds of clean observations per year, zero latency disadvantage, limit-maker fill control, and enough time for an autonomous Opus 5.6 desk to read cross-asset context before committing a single dollar.

That shift in framing is the difference between a fragile script and an autonomous trading system that can actually survive 24/7.

## 2. Why Claude Opus 5.6 Changes the 24/7 Economics

Until recently, running a frontier reasoning model around the clock on a personal trading desk had an ugly math problem: API token burn could easily exceed what a modest account could realistically earn.

Claude Opus 5.6 (claude-opus-5-6), released December 21, 2026, changes that equation across three concrete dimensions:

- **Flat Frontier Pricing + 95% Prompt Cache Discount:** Opus 5.6 stays at **$4 per million input tokens** and **$20 per million output tokens** — half the base price of GPT-6.3 Astra ($8/$40). More importantly for a 24/7 autonomous desk, Anthropic's prompt caching cuts repeated context reads by 95% down to **$0.20 per million cached tokens**. Your entire desk constitution, sleeve registry, and 30-day rolling regime history stay warm in cache for pennies a day.
- **Adaptive Effort Routing (low / medium / high / xhigh):** Opus 5.6 keeps thinking always enabled, but lets you dial reasoning depth per task. Routine 4-hour regime classifications run at low effort (where Anthropic's launch benchmarks show Opus 5.6 performs nearly identically to medium on standard tasks while slashing token burn). Deep nightly sleeve engineering, code refactoring, and red-team audits step up to high or xhigh.
- **Top-Ranked Systems Engineering & Visual Reasoning:** Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index v5.1 at **65**, hits **57.6% on FrontierCode 2.0**, **73.0% on Terminal-Bench 4.1**, **79.3% on Terminal-Bench-Science**, and **91.4% on BenchCAD 2.1** visual reasoning — all inside a **1,000,000-token context window** with **128,000 max output tokens**.

![Article image 1](article-media/02-HaJevIoXwAASKyg.png)

Translate those specs into a realistic weekly API operating budget for a 24/7 desk (*illustrative cost model based on $4/$20 base + $0.20 cached reads*):

- **Loop 1 — Regime Radar** (every 4 hours, low effort, cached 30-day context + 1 chart PNG): 42 calls/week → **~$1.80/week**
- **Loop 2 — Shadow-Book Engineering & Walk-Forward Analysis** (nightly session, high effort): 7 sessions/week → **~$6.50/week**
- **Loop 3 — Red-Team Skeptic Audit + Trade Autopsies + Sunday Desk Memo** (daily + weekly, high/xhigh effort): ~15 calls/week → **~$9.20/week**
- **Total 24/7 Autonomous Brain Cost:** **~$17.50 per week** (~$75/month).
You are spending less than a single dinner per week to operate a tireless quant desk that classifies regimes every four hours, audits every line of strategy code in an isolated context window, and writes a brutally honest autopsy of every closed trade.

![Article image 2](article-media/06-HaJfEAdXcAAdME-.jpg)

## 3. The Architecture: A Self-Adapting Three-Loop Regime Desk

Before writing a single line of Python, anchor your design in what Anthropic's own engineering team discovered after reviewing dozens of production agent deployments:

> "Consistently, the most successful implementations weren't using complex frameworks or specialized libraries. Instead, they were building with simple, composable patterns."— **Anthropic**, *Building effective agents* (December 2024)
Do not build a fragile 12-agent group chat where bots debate each other in infinite loops and burn $40 of tokens arguing about RSI. Build **three tight, composable closed loops** communicating only through versioned JSON files and append-only logs on disk:

1. **Loop 1 — The Regime Radar (Opus 5.6 Multimodal + 1M Context):** Runs every 4 hours (and immediately on volatility spikes). Reads cross-asset quantitative telemetry plus a rendered multi-timeframe chart PNG, classifies the market into one of four explicit regimes, and writes state/regime_state.json.
2. **Loop 2 — The Shadow-Book Tournament (Multi-Sleeve Pod Allocator):** Runs four orthogonal strategy sleeves continuously inside a live **Shadow Order Book** with realistic limit-maker fill simulation. Validates every candidate sleeve via **Purged Walk-Forward Validation**, and dynamically rotates target capital weights toward sleeves whose *live shadow expectancy* matches their out-of-sample distribution — throttling decaying sleeves to 0% before they bleed real money.
3. **Loop 3 — The Deterministic Execution & Circuit-Breaker Kernel (Pure Python):** Reads approved target weights and state/regime_state.json, places limit-maker and TWAP-sliced orders with idempotent client_order_id keys, reconciles exchange fills every 5 seconds, and enforces a **3-Tier Circuit-Breaker State Machine** (GREEN → YELLOW → ORANGE → RED). **Claude Opus 5.6 never sits in the order-execution hot path.**
Wrapping all three loops is **The Post-Mortem Compounding Loop (memory/trade_ledger.jsonl)**: every closed trade triggers an automated Opus 5.6 autopsy comparing predicted regime, modeled slippage, and realized outcome so the desk compounds its own institutional memory week after week.

![Article image 3](article-media/05-HaJfLGCXUAAYc7W.png)

## 4. Loop 1: The Regime Radar

A regime classifier does not try to guess whether Bitcoin or SPY will be up 0.4% at noon. It answers a far cleaner, far more durable question: **what market physics are currently in charge?**

Our Regime Radar classifies the market into exactly four mutually exclusive states:

1. **QUIET_TREND** — Realized volatility below its 60-day median, persistent directional efficiency across 4h and 1d bars, orderly cross-asset correlations, and no tier-1 macro catalyst inside the next 24 hours.
2. **VOL_EXPANSION** — Implied volatility term structure inverting or spiking >1.5σ above its rolling mean, expanding intraday true ranges, breakout continuation or cascading deleveraging underway.
3. **MEAN_REVERT_CHOP** — Price oscillating repeatedly across rolling weekly VWAP, compressed directional efficiency ratio, elevated false-breakout failure rate.
4. **MACRO_EVENT_RISK** — Within 12 hours of FOMC, CPI, NFP, major central-bank rate decisions, or an abnormal cross-asset correlation snap (equities, yields, and crypto suddenly trading at 0.85+ correlation).
Why put Claude Opus 5.6 in Loop 1 instead of a two-line moving-average threshold?

Because regime transitions show up across **heterogeneous signals simultaneously** before any single lagging indicator flips: volatility term-structure slope, perpetual funding and options skew, upcoming macro calendar headlines, *and* visual higher-timeframe chart geometry (rendered by Matplotlib into a crisp PNG and handed to Opus 5.6's vision encoder, which scores 91.4% on BenchCAD 2.1).

With prompt caching at $0.20/MTok, your static system instructions and 30-day regime transition history stay pinned in cache. Each 4-hour tick sends only the compact JSON telemetry snapshot and the fresh chart PNG.

Here is the production radar/regime_radar.py module:

```python
import base64
import json
from datetime import datetime, timezone
from pathlib import Path
import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are the Regime Radar for an autonomous multi-sleeve trading desk.
Classify the current market into EXACTLY ONE state:
- QUIET_TREND
- VOL_EXPANSION
- MEAN_REVERT_CHOP
- MACRO_EVENT_RISK

Return ONLY valid JSON with keys:
{
  "regime": "<STATE>",
  "confidence": 0.0-1.0,
  "vol_percentile_60d": float,
  "invalidation_trigger": "<specific numeric condition>",
  "allowed_sleeves": ["<sleeve_ids>"],
  "rationale": "<max 2 sentences, data-cited>"
}
Never recommend individual trades or entries. Classify environment only."""

def classify_regime(telemetry: dict, chart_png_path: Path, history_jsonl: str) -> dict:
    chart_b64 = base64.standard_b64encode(chart_png_path.read_bytes()).decode("utf-8")

    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=1024,
        thinking={"type": "enabled", "budget_tokens": 1024},
        output_config={"effort": "low"},
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": f"30-DAY REGIME HISTORY:\n{history_jsonl}",
                        "cache_control": {"type": "ephemeral"},
                    },
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": "image/png",
                            "data": chart_b64,
                        },
                    },
                    {
                        "type": "text",
                        "text": f"LIVE TELEMETRY ({datetime.now(timezone.utc).isoformat()}):\n{json.dumps(telemetry, indent=2)}",
                    },
                ],
            }
        ],
    )

    text_blocks = [b.text for b in response.content if b.type == "text"]
    state = json.loads(text_blocks[-1])
    state["timestamp_utc"] = datetime.now(timezone.utc).isoformat()

    out_path = Path("state/regime_state.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(state, indent=2))
    return state
```

Look closely at the discipline baked into those 65 lines:

- **Zero directional hallucination:** Opus is forbidden from picking entries or sizing trades.
- **Explicit invalidation trigger:** Every classification must state the exact numeric threshold that proves it wrong (for example, *"60d realized vol crosses above 75th percentile or BTC/SPX 7d correlation exceeds 0.80"*).
- **Deterministic hysteresis in code:** Outside the LLM, a 2-tick confirmation rule prevents the desk from flip-flopping regimes on a single noisy bar — except MACRO_EVENT_RISK, which activates immediately on a scheduled calendar event or 3σ volatility spike.

## 5. Loop 2: The Shadow-Book Tournament (Multi-Sleeve Pod Allocation)

Elite multi-strategy funds do not stake the firm on a single monolithic algorithm. They run independent pods with **orthogonal return drivers**, track every pod's live slippage and risk-adjusted decay in real time, and aggressively reallocate capital away from pods whose edge is fading.

You can run the exact same pod architecture on a single persistent Linux box using four uncorrelated sleeves designed for 4h–5d horizons:

1. **Sleeve A — Volatility-Compression Breakout (vol_breakout):** Waits for realized volatility to compress into its bottom 15% over a 30-day lookback, then enters range expansion confirmed by spot volume and cross-exchange participation. *Active in QUIET_TREND and early VOL_EXPANSION.*
2. **Sleeve B — Cross-Asset Relative-Value / Pairs (rel_value_pairs):** Trades dollar-neutral cointegrated spreads (for example, correlated sector ETFs or high-beta vs. benchmark crypto pairs) when z-scores stretch past ±2.2σ with mean-reversion half-life under 72 hours. *Active in MEAN_REVERT_CHOP.*
3. **Sleeve C — Carry & Basis Convergence (carry_basis):** Captures persistent futures/perpetual basis or roll-yield dislocations when funding skews extreme while spot volatility remains contained. *Active in QUIET_TREND and MEAN_REVERT_CHOP; automatically flattened ahead of MACRO_EVENT_RISK.*
4. **Sleeve D — Post-Catalyst Drift (catalyst_drift):** Never gambles *before* an announcement. Enters structured multi-day continuation *after* major earnings surprises, protocol upgrades, or macro repricing events establish institutional directional flow. *Active in VOL_EXPANSION and post-event transitions.*
The Live Shadow Order Book: Earn Your Weight Before Touching Real Dollars

Here is the core engineering rule that kills paper-to-live heartbreak: **every sleeve — whether live or still in testing — runs 24/7 inside a Live Shadow Order Book.**

Naive paper traders pretend that touching a candle's low means you got filled cleanly at that price. Real markets don't work like that. Your Shadow Order Book subscribes to live top-of-book bid/ask ticks, posts virtual **limit-maker orders**, and enforces three realistic fill rules:

1. **Trade-Through Requirement:** A virtual buy limit at $100.00 only fills if live market prints actually trade *below* $100.00 (or cumulative traded volume at $100.00 exceeds 2× the displayed queue depth).
2. **Queue-Miss Penalty:** Unfilled passive limits after the sleeve's timeout window either cancel (logging an opportunity miss) or cross the spread at the live ask plus explicit taker fees.
3. **Live Slippage Ratio Tracking:** Every virtual fill logs slippage_ratio = realized_shadow_slippage / modeled_backtest_slippage.
Every night at 00:00 UTC, the deterministic allocator computes each sleeve's **Live Expectancy Health Ratio**:

```plaintext
health_ratio = rolling_30d_shadow_expectancy / walk_forward_oos_expectancy
```

Capital allocation follows one transparent, emotionless rulebook:

- **health_ratio >= 0.80 AND current regime matches sleeve's allowed regimes:** Sleeve receives up to its full target pod weight (capped at 35% per sleeve so no single pod can dominate the account).
- **0.40 <= health_ratio < 0.80:** Automatic **50% weight throttle** until live shadow execution stabilizes.
- **health_ratio < 0.40 OR slippage_ratio > 2.0 OR regime mismatch:** Sleeve is throttled to **0% live weight** automatically. It keeps running in the Shadow Book with zero real capital at risk so the allocator can detect objectively when its regime and edge return.
*Illustrative paper-trading example:* Suppose during a calm Q1 uptrend, vol_breakout holds 35% live weight and carry_basis holds 30%, while rel_value_pairs sits at 10% and 25% stays in cash. In Week 6, macro data surprises hawkish and the Regime Radar flips to MEAN_REVERT_CHOP. Within 48 hours, vol_breakout's shadow fills start whipping and its regime gate closes. Its live weight automatically steps down to 0% while rel_value_pairs scales up to 35% — with zero panic, zero emotional overrides, and zero 2:00 AM coding emergencies.

## 6. Killing Backtest Illusion With Purged Walk-Forward Validation

Why do 95% of backtests look like guaranteed hedge-fund empires on your monitor and immediately bleed money when connected to a real broker?

Because of **data snooping and label leakage**.

When you give Claude Opus 5.6 a Linux terminal and a historical database, it can generate, test, and tweak forty parameter combinations before you finish your coffee. Without strict econometric guardrails, an autonomous coding agent doesn't discover alpha — it memorizes historical noise with terrifying efficiency.

Econometrician Halbert White nailed this exact problem in *Econometrica* long before LLMs could iterate at machine speed:

> "Data snooping occurs when a given set of data is used more than once for purposes of inference or model selection. When such data reuse occurs, there is always the possibility that any satisfactory results obtained may simply be due to chance rather than to any merit inherent in the method yielding the results. This problem is practically unavoidable in the analysis of time-series data, as typically only a single history measuring a given phenomenon of interest is available for analysis."— **Halbert White**, *"A Reality Check for Data Snooping,"* *Econometrica*, Vol. 68, No. 5 (September 2000)

![Article image 4](article-media/03-HaJe6x6WEAAM0eF.png)

Standard 70/30 train-test splits are completely broken for financial time series for two reasons:

1. **Boundary Label Leakage:** If your strategy holds positions for 3 to 5 days, the outcome labels on the last 5 days of your training window overlap directly with price action inside the start of your test window. Your optimizer literally peeks into the test set.
2. **Single-Regime Illusion:** If your single 30% test slice happens to fall during a roaring bull trend, a naive long-biased strategy passes with flying colors and then implodes the moment the volatility regime shifts.
The engineering fix is **Purged Walk-Forward Validation** with a mandatory **Embargo Gap**:

- Roll a fixed **Training Window** (e.g., 180 days of 4h bars) forward across multiple years of market history.
- Insert a strict **Purge & Embargo Gap** (at least 2× your sleeve's maximum holding period — e.g., 10 days) between every training fold and its out-of-sample test fold, stripping out overlapping labels and allowing serial correlation to decay.
- Score the frozen parameters on the untouched **Out-of-Sample Test Fold** (e.g., 45 days), step forward by 45 days, and stitch together 10 to 16 consecutive non-overlapping out-of-sample folds covering trends, crashes, and sideways chop.
Here is the exact validation/walk_forward.py splitter your desk enforces on every candidate sleeve:

```python
from dataclasses import dataclass
from typing import Iterator
import numpy as np
import pandas as pd

@dataclass(frozen=True)
class WalkForwardFold:
    fold_id: int
    train_idx: np.ndarray
    test_idx: np.ndarray
    train_start: pd.Timestamp
    test_start: pd.Timestamp
    test_end: pd.Timestamp

def purged_walk_forward_splits(
    timestamps: pd.DatetimeIndex,
    train_bars: int = 1080,     # 180 days of 4h bars
    embargo_bars: int = 60,     # 10-day purge & embargo gap (2x max hold)
    test_bars: int = 270,       # 45 days strictly out-of-sample per fold
    step_bars: int = 270,       # non-overlapping OOS test folds
) -> Iterator[WalkForwardFold]:
    n = len(timestamps)
    fold_id = 0
    cursor = 0

    while cursor + train_bars + embargo_bars + test_bars <= n:
        train_end = cursor + train_bars
        test_start = train_end + embargo_bars
        test_end = test_start + test_bars

        yield WalkForwardFold(
            fold_id=fold_id,
            train_idx=np.arange(cursor, train_end),
            test_idx=np.arange(test_start, test_end),
            train_start=timestamps[cursor],
            test_start=timestamps[test_start],
            test_end=timestamps[test_end - 1],
        )
        fold_id += 1
        cursor += step_bars
```

No sleeve is allowed to enter the live Shadow Book unless its **stitched out-of-sample folds** clear three hard mathematical gates:

1. **2× Cost Stress Test:** Net expectancy remains meaningfully positive when you *double* realistic exchange fees and modeled slippage.
2. **Cross-Fold Consistency:** Positive net return in at least **70% of walk-forward folds** — proving no single lucky quarter carried the equity curve.
3. **Orthogonality Gate:** Pairwise return correlation **< 0.35** against all existing live sleeves. A new strategy that is 0.85 correlated to an existing sleeve does not add alpha; it secretly doubles your concentration risk.

![Article image 5](article-media/01-HaJfVS6WAAAkQkC.jpg)

## 7. Asymmetric Drawdown Math & Fractional Kelly Sizing

You can discover a genuine, durable edge — and still blow up your account in two months if you size it recklessly.

Losses and gains are not symmetrical. Drawdown recovery math is brutally convex:

Peak-to-Trough Drawdown Gain Required Just to Break Even     **-10%** +11.1%   **-20%** +25.0%   **-30%** +42.9%   **-50%** **+100.0%**   **-75%** **+300.0%** (game over)

Mathematician and legendary quant hedge-fund pioneer Edward O. Thorp — who brought the Kelly Criterion from Bell Labs into blackjack and Wall Street — laid out the exact reason "Full Kelly" destroys real-world traders who treat noisy market estimates like casino odds:

> "Three caveats: (1) The Kelly Criterion may lead to wide swings in the total wealth, so most users choose to bet some lesser fraction, typically one-half Kelly or less; (2) for investors with short time horizons or who are averse to risk, other approaches may be better; (3) an exact application of Kelly requires exact probabilities of payoffs such as those in most casino games; to the extent these are uncertain, which is generally the case in the investment world, the Kelly bet should be based on a conservative estimate of the outcome."— **Edward O. Thorp**, *A Man for All Markets: From Las Vegas to Wall Street, How I Beat the Dealer and the Market* (2017)
Look at the geometric growth curve when you step down from Full Kelly (1.0×) to **Fractional Kelly**:

- **Full Kelly (1.0×):** Maximum theoretical long-run growth *only* if you know the exact true win rate and payoff ratio. Overestimate your edge by 50% (which happens constantly during regime shifts), and you accidentally cross 2.0× true Kelly — where expected geometric growth turns **negative** and ruin becomes mathematical certainty.
- **Half-Kelly (0.50×):** Captures **75%** of maximum theoretical geometric growth while slashing portfolio variance by **75%**.
- **Quarter-Kelly (0.25×):** Captures **~44%** of maximum theoretical growth while slashing variance by **~94%**. Even if your true live edge turns out to be *half* of what your walk-forward model estimated, Quarter-Kelly still sits safely in the sweet spot of positive compounding.
Our desk enforces three stacked sizing ceilings on every single order:

1. **0.25× Kelly Cap** computed from the *lower 90% confidence bound* of the sleeve's live shadow expectancy (never its historical peak).
2. **Per-Trade Stop-Loss Risk Cap:** Maximum **0.50% to 1.00% of total account equity** risked to the hard stop on any individual position.
3. **Dynamic Correlation Haircut:** If the 14-day rolling correlation across active sleeves spikes above 0.70, the execution kernel automatically scales gross portfolio exposure down proportionally so four "independent" positions never morph into one hidden 4× leveraged bet.

![Article image 6](article-media/04-HaJfhg3WwAAuFAa.jpg)

## 8. Loop 3: The Deterministic Kernel, Claude Code Sandbox & 3-Tier Circuit Breakers

Now we harden the perimeter.

Oaktree Capital co-founder Howard Marks boiled decades of navigating market crashes down to two lines every autonomous-trading builder should memorize:

> "It's more important to ensure survival under negative outcomes than it is to guarantee maximum returns under favorable ones.""Investment survival has to be achieved in the short run, not on average over the long run."— **Howard Marks**, *The Most Important Thing* (Oaktree Capital Management, 2011)
That principle dictates one non-negotiable engineering rule: **never trust a natural-language prompt to guard live money.** Prompts are probabilistic. Operating-system hooks and deterministic state machines are binary.

Sandboxing Claude Opus 5.6 Inside Claude Code

When you run Claude Code powered by Opus 5.6 to develop sleeves, inspect telemetry, and run nightly autopsies, lock the workspace with three native controls:

1. **CLAUDE.md Desk Constitution:** Pins the hard invariants in every session — no LLM order placement, mandatory purged_walk_forward_splits(), mandatory <= 0.25× Kelly, mandatory unit tests before any merge.
2. **Four Isolated Subagents (Fresh Context Windows, Zero Groupthink):**regime-analyst (low/medium effort): Runs Loop 1 telemetry + chart inspection.
sleeve-engineer (high effort): Writes and refactors strategy modules inside sleeves/.
red-team-skeptic (xhigh effort, read-only): Launches in a completely fresh context window with one adversarial mandate — *break the sleeve engineer's code* by hunting for look-ahead bias, survivorship bias, hidden fee drag, or illiquid fills.
post-mortem-auditor (high effort): Audits closed trades and appends structured lessons to memory/trade_ledger.jsonl.

3. **OS-Level PreToolUse Shell Hook (Exit Code 2):** Wire .claude/settings.json so any tool call trying to read .env.live, edit kernel/circuit_breaker.py, or run live broker scripts is physically rejected by the OS shell before execution:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write|Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 scripts/guard_sandbox.py"
          }
        ]
      }
    ]
  }
}
```

If guard_sandbox.py sees any path touching .env.live, kernel/, or live API keys, it prints a reason to stderr and exits with code 2 — halting the tool call cold. Opus 5.6 can draft proposed kernel improvements inside staging/, and **only you** inspect the diff and promote them to production.

The 3-Tier Circuit-Breaker State Machine

Inside kernel/circuit_breaker.py, your deterministic Python execution daemon runs a reconciliation loop every 5 seconds — comparing local target positions against live exchange balances, checking market-feed freshness, and driving a 4-state safety machine:

- **GREEN (Normal Operations — 1.00× Allocation):** Full approved sleeve weights active. Passive limit-maker and TWAP-sliced execution with idempotent client_order_id hashes so network retries can never double-submit an order.
- **YELLOW (Throttle — 0.50× Allocation):** Triggered at **-2.0% daily drawdown** OR **60-day realized volatility ≥ 90th percentile**. All new entry sizes cut in half automatically; carry leverage capped; alert pushed to your phone.
- **ORANGE (Entry Freeze — 0.00× New Entries):** Triggered at **-4.0% daily drawdown** OR **live slippage > 2.5× modeled assumption**. Zero new positions allowed; existing positions stay under deterministic stop-loss and take-profit management only.
- **RED (Hard Kill — Flatten & Lock):** Triggered at **-6.0% weekly drawdown**, **stale market feed > 30 seconds**, OR **exchange/local position desync > 10 seconds**. Immediately cancels all open orders, flattens live exposure in controlled slices, writes an immutable state/LOCKED_BY_BREAKER file that blocks automatic restarts, and pages you. Resuming requires manual human sign-off.
Here is the core deterministic implementation (kernel/circuit_breaker.py):

```python
from enum import Enum
from dataclasses import dataclass
from pathlib import Path
import json
import time

class DeskState(str, Enum):
    GREEN = "GREEN"
    YELLOW = "YELLOW"
    ORANGE = "ORANGE"
    RED = "RED"

@dataclass
class RiskSnapshot:
    daily_pnl_pct: float
    weekly_pnl_pct: float
    vol_percentile_60d: float
    slippage_ratio: float           # realized / modeled
    feed_age_seconds: float
    position_desync_seconds: float

class CircuitBreaker:
    LOCK_FILE = Path("state/LOCKED_BY_BREAKER")

    def evaluate(self, snap: RiskSnapshot) -> tuple[DeskState, float, str]:
        if self.LOCK_FILE.exists():
            return DeskState.RED, 0.0, "Manual unlock required after prior RED lock"

        # Tier 3: RED — Hard Kill
        if (
            snap.weekly_pnl_pct <= -0.06
            or snap.feed_age_seconds > 30.0
            or snap.position_desync_seconds > 10.0
        ):
            self._trip_red_lock(snap)
            return DeskState.RED, 0.0, "Hard kill triggered: flatten all & lock API"

        # Tier 2: ORANGE — Halt New Entries
        if snap.daily_pnl_pct <= -0.04 or snap.slippage_ratio > 2.5:
            return DeskState.ORANGE, 0.0, "Entry freeze: manage exits only"

        # Tier 1: YELLOW — 50% Size Throttle
        if snap.daily_pnl_pct <= -0.02 or snap.vol_percentile_60d >= 90.0:
            return DeskState.YELLOW, 0.50, "Throttle active: 50% size cap"

        return DeskState.GREEN, 1.00, "Normal operations"

    def _trip_red_lock(self, snap: RiskSnapshot) -> None:
        self.LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
        payload = {"tripped_at": time.time(), "snapshot": snap.__dict__}
        self.LOCK_FILE.write_text(json.dumps(payload, indent=2))
```

No prompt injection, no hallucinated tool call, and no Sunday-night gap can talk its way past LOCKED_BY_BREAKER.

## 9. The Secret Weapon: The Post-Mortem Compounding Loop

Most traders — human and algorithmic — repeat the exact same failure modes for years because nobody forces them to separate *process quality* from *short-term PnL luck*.

Your autonomous desk closes that loop automatically.

Every time any live or shadow trade closes — winner or loser — the execution kernel emits a structured trade packet containing entry/exit timestamps, predicted regime at entry, actual realized regime during the hold, modeled vs. realized slippage, maximum favorable/adverse excursion (MFE/MAE), and a clean trade-lifecycle chart PNG.

Every night, the post-mortem-auditor subagent (Opus 5.6 at high effort) audits every closed packet and appends one structured record to memory/trade_ledger.jsonl:

```json
{
  "trade_id": "2026-12-22-vb-014",
  "sleeve": "vol_breakout",
  "predicted_regime": "QUIET_TREND",
  "realized_regime": "MEAN_REVERT_CHOP",
  "expected_slippage_bps": 4.0,
  "realized_slippage_bps": 11.5,
  "process_grade": "REGIME_MISS",
  "root_cause": "Entered 3 hours before unscheduled tariff headline spiked 4h realized vol.",
  "action_item": "Tighten Loop 1 volatility-jump interrupt from 2.0 sigma to 1.5 sigma."
}
```

Look at what that single ledger unlocks:

- **Pinpointing the real bug:** If vol_breakout lost money because Loop 1 was slow to detect MEAN_REVERT_CHOP, you fix the Regime Radar instead of overfitting Sleeve A's moving averages.
- **Self-calibrating execution costs:** If realized slippage runs 2× higher than shadow estimates on a specific venue, the kernel raises that sleeve's slippage hurdle automatically.
- **Catching lucky rule-breakers:** A winning trade that violated correlation caps still gets graded as a risk violation so bad habits never get reinforced.
Every Sunday evening, Opus 5.6 ingests the entire week's trade_ledger.jsonl inside its 1M context window and delivers one tight **Weekly Desk Memo**:

1. Sleeve-by-sleeve shadow vs. live expectancy table.
2. Every regime transition caught on time vs. caught late.
3. Exact top two code upgrades proposed for Monday's review.
That is how an autonomous system stops being a static script and starts compounding engineering intelligence every single week.

## 10. Your 30-Day Launch Blueprint (Plus Starter Prompt)

Do not connect a funded account on weekend one. Earn live capital one week at a time:

- **Week 1 — Data Pipeline & Regime Radar:** Stand up clean 4h/1d OHLCV, funding/basis, and macro-calendar ingestion. Run radar/regime_radar.py every 4 hours logging state/regime_state.json. Review its classifications manually for 7 straight days to calibrate your thresholds.
- **Week 2 — Purged Walk-Forward & Shadow-Book Tournament:** Engineer 2 to 4 orthogonal sleeves, validate each through purged_walk_forward_splits() plus a fresh-context red-team-skeptic audit, and deploy every passing sleeve into the live Shadow Order Book. Zero real dollars yet.
- **Week 3 — Micro-Live Behind Full Circuit Breakers:** Allocate a tiny micro-live stake (1%–5% of intended capital) to the top 1–2 sleeves whose live shadow expectancy tracks their walk-forward baseline. Deliberately simulate YELLOW, ORANGE, and RED triggers on a staging key to prove LOCKED_BY_BREAKER halts and flattens cleanly under fire.
- **Week 4 — Weekly Post-Mortem Compounding:** Activate the nightly post-mortem-auditor and Sunday Weekly Desk Memo. Only scale allocation incrementally once live fill slippage stays within ±15% of your Shadow Book across at least one full market regime shift.
Copy-Paste Claude Code Starter Prompt

Drop this into an empty repository running Claude Code on **Claude Opus 5.6** to scaffold the entire desk cleanly on day one:

```plaintext
You are building a Self-Adapting Three-Loop Regime Trading Desk in Python.

Scaffold this exact repository structure:
- CLAUDE.md (desk constitution: Opus never places live orders directly; all sleeve validation uses purged walk-forward splits with mandatory embargo gaps; all position sizing is capped at <= 0.25x Kelly and <= 1% per-trade stop risk)
- .claude/settings.json + scripts/guard_sandbox.py (PreToolUse hook exiting with code 2 if any tool attempts to read .env.live or modify kernel/circuit_breaker.py)
- .claude/agents/ (4 isolated subagent specs: regime-analyst, sleeve-engineer, red-team-skeptic, post-mortem-auditor)
- radar/regime_radar.py (Loop 1: classifies QUIET_TREND, VOL_EXPANSION, MEAN_REVERT_CHOP, MACRO_EVENT_RISK via claude-opus-5-6 with prompt caching + low effort)
- validation/walk_forward.py (Purged Walk-Forward splitter with mandatory embargo gap + 2x fee/slippage stress test + <0.35 sleeve correlation gate)
- shadow/shadow_book.py (Loop 2: live limit-maker shadow order book requiring trade-through fills + 30-day rolling expectancy pod allocator)
- kernel/circuit_breaker.py (Loop 3: deterministic GREEN/YELLOW/ORANGE/RED state machine + immutable LOCKED_BY_BREAKER file)
- memory/trade_ledger.jsonl (Post-mortem compounding schema + Sunday Weekly Desk Memo generator)

Start by writing CLAUDE.md, scripts/guard_sandbox.py, validation/walk_forward.py, kernel/circuit_breaker.py, and a full pytest suite proving:
1. No training bar ever leaks across the embargo gap into a test fold.
2. RED trips LOCKED_BY_BREAKER and refuses to return GREEN on restart until the lock file is manually removed.

Run pytest and verify every test passes before writing any exchange connector.
```

The market does not reward whoever posts the loudest AI hype screenshot on X.

It rewards whoever detects regime shifts early, forces every strategy sleeve to prove itself in live shadow execution before risking real dollars, and survives every tail shock with capital intact.

Claude Opus 5.6 puts a frontier quant brain inside your terminal for under twenty dollars a week. Build the three loops, lock the circuit breakers, and let the desk compound while you sleep.
