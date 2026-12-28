# Media transcription — post 2137254002043822579

Two media sets:

1. **Eight images attached to the submitted post.** They are pages 01–08 of one tall carousel titled in the footer "Independent guide · How to Turn Claude Opus 5.6 Into a 24/7 Autonomous Trader · Dec 2026". Each page is 437×2048 JPEG. Header on every page: **AI Trading Desk** / **BUILD A 24/7 TRADER · 0N / 08** / "Claude Opus 5.6 · Subagents · Risk Guard · Paper Loop". Footer notes on every page: "[1] Paper trade first, real money last. [2] Not financial advice. [3] Every number needs a source. [4] Give these pages to Claude Opus 5.6 in Claude Code, one at a time".
2. **Seven images on the quoted X Article** (cover plus six figures), described after the eight pages.

The eight pages are a separate visual guide. They share the quoted article's title, but they describe a different desk: Lead / Research / Verifier plus plain-Python backtest, risk wall and paper engine. The quoted article describes a Self-Adapting Three-Loop Regime Desk (regime radar, shadow-book tournament, deterministic kernel). Do not treat the carousel as screenshots of the quoted article.

---

## Post image 1 — page 01/08, Bot Architecture

File: `post-media/01-post-HakNI_PaoAEnkU9.jpg`

Large **01**. Three pills: Claude Opus 5.6 Lead Agent; Research + Verifier Subagents; Plain-code Risk Wall; Cron + Always-on Server.

**Bot Architecture**
**Opus researches. Python trades. You approve.**

Your autonomous trader is one Claude Code folder. Claude Opus 5.6 runs the Lead and two subagents that find and check strategies. Plain Python tests, guards and paper-trades them, and a schedule keeps the loop going day and night.

THE BOT · 3 OPUS ROLES · 3 CODE SERVICES — all six

- LEAD — Opus · lead
- RESEARCH — Opus · ideas
- VERIFIER — Opus · checks
- BACKTEST — Python · no AI
- RISK — code · no AI
- ENGINE — bot · no AI

Diagram: **You** (markets + exchange + risk limits) → (1) **Claude Opus 5.6 · Trading workspace**, Claude Code folder · CLAUDE.md read first. LEAD plans each step, calls subagents, checks files, the only session you talk to. Branches to Research (Opus · ideas), Verifier (Opus · checks), Backtest (Python), Risk wall (plain code), Engine (Python bot). Caption under the branches: "Opus finds + checks · Python tests + trades". (2) **reports/** every step leaves a file: ideas · trials · winners · brief. **Gates** out-of-sample · costs · 100+ trades · drawdown. (3) **Paper account** — real money only when you type "go live".

Fig. 1. You talk only to the Lead. Opus subagents find and check strategies, plain Python tests, sizes and paper-trades them, and every result is a file.

THE BOT PARTS

- Lead agent — plans · delegates · checks — ROUTES. Reads CLAUDE.md first, hands out the work and never places an order.
- Subagents — research · verifier — 2 AGENTS. Two files in .claude/agents/: one proposes sourced ideas, one re-tests results.
- Python parts — plain code · no AI — NO AI. Backtest, risk wall and engine follow the numbers, not the conversation.

HOW IT WORKS

1. Make a new folder, open it in Claude Code with Claude Opus 5.6, and paste page 01. Answer its questions one at a time so CLAUDE.md holds your markets and limits.
2. Add deny rules in .claude/settings.json so no session can read .env or edit the risk wall, then build pages 02 to 07 in order.
3. Once the paper engine runs, add page 08 so the night shift scans, reviews and writes your morning brief.

PICK IT WHEN

- You want one trader that researches, tests and trades
- You want it working while you sleep
- You want every result saved in a file

SKIP IT WHEN

- You want real money on the first day
- You will not write down your risk limits
- You want to skip the paper phase

USE IT FOR

- Crypto 24/7 — BTC, ETH and perps, scanned day and night.
- Swing trades — stocks and ETFs on daily candles, tested with costs.
- Futures + FX — session breakouts and mean reversion.
- Learning — see how strategies are tested for real.

- (+) A full research-and-trading loop for one person, with a file for every step.
- (−) Nightly scans and re-tests use more of your plan's usage.

Footer strip: BOT (six icons) · RUNS ON always-on server · YOU APPROVE limits + go live

BOT RULE

Opus researches and checks. Python trades paper money. Every result is a file in reports/, and no session can read .env.

PASTE INTO CLAUDE OPUS 5.6

> I am not a coder, explain each step in plain words. Set up my 24/7 trading bot in this Claude Code folder. First ask me 4 questions, one at a time: markets and exchange, candle timeframe, paper balance, and max risk per trade, daily loss and drawdown. Write CLAUDE.md with my answers and these rules: paper only until I type "go live", the last 30% of history is never used for tuning, every idea is logged in reports/trials.csv, and no session reads .env. Add .claude/settings.json deny rules for .env and risk/. Create data/, .claude/agents/, backtest/, risk/, engine/ and reports/, then we build pages 02 to 08 one at a time. Show me the folder tree.

---

## Post image 2 — page 02/08, Lead Agent

File: `post-media/02-post-HakNI_RaUAEWcJW.jpg`

Large **02**. Pills: Claude Opus 5.6 Lead Agent; Research + Verifier Subagents; Cron + Always-on Server.

**Lead Agent**
**One session you talk to. One rulebook it follows.**

The Lead is your main Claude Opus 5.6 session in Claude Code. It reads CLAUDE.md first, breaks your goal into small tasks, gives each one to a subagent or a Python script, and sends back any result without numbers.

Role strip highlights LEAD. on this page: LEAD

Diagram: **You** (one goal + your risk limits) → (1) workspace. Lead session · plan, delegate, check. LEAD reads CLAUDE.md, picks the next step, the only session you talk to. Branches to Research (Opus · ideas), Verifier (Opus · checks), Backtest (Python script), Engine (Python bot). "one owner for every task". (2) **Collect + check** — no numbers = sent back — LEAD. Then **CLAUDE.md** — markets · limits · paper only — read first in every session. (3) **reports/brief.md**

Fig. 2. You give the Lead one goal. It gives each task to one owner, sends back results without proof, and writes one short brief for you.

THE BOT PARTS

- Lead agent — ROUTES. The only session you talk to. It organizes the work and never trades.
- Subagents — .claude/agents/*.md — ONE JOB. Each file names the agent, its job, what it reads, what it writes and when it is done.
- Risk wall — plain code — VETO. Its block beats the Lead, and every blocked order is listed in the brief.

HOW IT WORKS

1. Tell the Lead one goal, for example: find an ETH 4h strategy that beats buy and hold after fees.
2. It reads CLAUDE.md for your markets, limits and paper-only rule, then splits the goal into tasks with one owner each.
3. It gathers the results, sends back anything without numbers, and writes reports/brief.md with only what needs you.

PICK IT WHEN

- You want many tasks handled in each cycle
- You want one place to read results
- You want the same rules in every session

SKIP IT WHEN

- You only need one quick answer
- Your risk limits are not written down
- You want to approve every tiny step

USE IT FOR

- Daily brief — new strategies, blocks and results in one file.
- Delegation — each task goes to the right subagent or script.
- Quality check — no numbers, no approval, no trade.
- Questions — asks you only when the choice is yours.

- (+) One brief instead of digging through logs, and nothing moves on unchecked.
- (−) One extra step, and a vague CLAUDE.md still gives vague work.

AGENT LEAD · MODEL Claude Opus 5.6 · TALKS TO you + 5 parts

BOT RULE

CLAUDE.md is read first in every session. Every handoff uses one line: MARKET | STRATEGY | EVIDENCE | NEXT STEP. No evidence, no approval.

PASTE INTO CLAUDE OPUS 5.6

> You are the Lead of my 24/7 trading bot on Claude Opus 5.6 in Claude Code. I am not a coder, so use plain words. Read CLAUDE.md before every job. Split my goal into small tasks and give each one to exactly one owner: the research subagent, the verifier subagent, or a Python script in backtest/, risk/ or engine/. Every handoff is one line: MARKET | STRATEGY | EVIDENCE | NEXT STEP. Send back any result with no numbers or no file behind it. Keep reports/tasks.md with each task, owner and status, and write reports/brief.md with decisions only: strategies that passed, orders the risk wall blocked, and what needs my yes. Now ask me: what is my first goal?

---

## Post image 3 — page 03/08, Market Scanner

File: `post-media/03-post-HakNI_Ka4AA667c.jpg`

Large **03**. **Market Scanner**. **Checks your markets every few hours.**

The research subagent is a Claude Opus 5.6 agent on a schedule. It reads fresh candles, funding, open interest and news, checks each market from four angles, labels the market mood, and saves five sourced ideas in reports/ideas.csv.

on this page: RESEARCH + LEAD. LEAD and RESEARCH highlighted.

Diagram: **Every 4 hours · schedule** — your markets, day and night — (1) RESEARCH reads the last scan and the new data — Opus · .claude/agents/research.md. Four angles:

- Price — trend · volatility
- News — CPI · FOMC · listings
- Funding — perps · open interest
- Order book — depth · imbalance

"every note: source + time". (2) **Merge + decide** — clashing notes get one clear answer — LEAD. Then **reports/scans/** one dated note per angle plus the market labels. (3) **reports/ideas.csv + 5 ideas** — each market: trending, ranging or choppy

Fig. 3. Every 4 hours fresh data goes to the research subagent across four angles. The Lead merges the notes into market labels and five sourced ideas.

THE BOT PARTS

- Research — Opus · scans — EVERY 4H. Looks at four angles and adds the source and time to every claim.
- Merge + decide — lead agent — JUDGES. If funding says crowded longs but price says breakout, it explains which one matters more.
- Data pull — Python · ccxt — NO AI. Downloads candles, funding and open interest into data/ before every scan.

HOW IT WORKS

1. Every 4 hours the schedule runs the data pull, then starts the research subagent on your markets.
2. Research writes one short note per angle, with sources and times, into reports/scans/.
3. It labels each market trending, ranging or choppy and adds five sourced ideas to reports/ideas.csv.

PICK IT WHEN

- You follow more than three markets
- You want several angles checked at once
- News or funding days move your markets

SKIP IT WHEN

- You only trade one market
- You want trade signals, not research
- Your usage budget is small

USE IT FOR

- Overnight crypto — funding and open interest, every cycle.
- Event days — CPI, FOMC and listings in one place.
- Watchlist — the top setups for the next session.
- Big moves — the likely reason behind each one.

- (+) Every idea comes with fresh data and a source, not a guess.
- (−) More angles use more usage, and clashing notes need a clear tie-break.

AGENT RESEARCH · RUNS every 4 hours · DATA ccxt + news

BOT RULE

Every finding needs a source and a time. If research cannot prove it, it writes NOT VERIFIED and moves on.

PASTE INTO CLAUDE OPUS 5.6

> Create .claude/agents/research.md, the market scanner subagent on Claude Opus 5.6. I am not a coder, explain it in plain words. Every 4 hours it reads the newest data in data/ (candles, funding, open interest, order book depth) plus recent news for the markets in CLAUDE.md. It writes one short note per angle (price, news, funding, order book) into reports/scans/ with source and time, labels each market trending, ranging or choppy, and adds 5 sourced ideas to reports/ideas.csv with id, date, market, timeframe, market_label, idea, source, status. Anything unproven is marked NOT VERIFIED. Also write data/fetch_data.py, run it once and show me the first rows.

---

## Post image 4 — page 04/08, Strategy Lab

File: `post-media/04-post-HakNI_NbIAAj_rM.jpg`

Large **04**. **Strategy Lab**. **Turns each idea into one rule a bot can follow.**

Each scanned idea becomes one exact rule: entry, exit, stop and size. The lab starts from well-known strategy types, and any idea the Lead cannot explain in one sentence is dropped before it wastes a backtest.

on this page: RESEARCH + LEAD

Diagram: **Five sourced ideas** — reports/ideas.csv · latest scan — (1) RESEARCH turns each idea into a rule card — one idea = one sentence. Four types:

- Trend — EMA cross · channel
- Reversion — RSI · Bollinger
- Breakout — range · session open
- Funding — fade extreme funding

"every card: entry · exit · stop · size". (2) **Edge check** — who is on the other side of the trade? — LEAD. Then **Kept** strategies/<id>.py — clear rules + plain reason. **Dropped** — no clear reason — logged in trials.csv. (3) **Rule cards + Python files** — exact rules the backtest can run

Fig. 4. Research turns the latest ideas into rule cards and small Python files. The Lead drops any idea with no clear reason or no exact rules, and logs it.

THE BOT PARTS

- Research — ideas · rules — 1 RULE EACH. Writes every idea as one testable sentence with numbers, not vague words.
- Edge check — lead agent — FILTERS. Asks one question: who is on the other side of this trade, and why would they keep losing?
- Verifier — early check — ARGUES. Looks for future data, tiny samples and hidden costs before the backtest runs.

HOW IT WORKS

1. Research reads the newest ideas in reports/ideas.csv and the market label for each one.
2. It writes each idea as a rule card and a small Python file with exact entry, exit, stop and size.
3. The Lead drops anything it cannot explain in one sentence, and logs every idea in reports/trials.csv.

PICK IT WHEN

- You have ideas but no exact rules
- You want many strategies tested quickly
- You need rules a bot can follow

SKIP IT WHEN

- You already trade a proven system
- You want tips without rules
- You have no price data yet

USE IT FOR

- Trend — EMA 20/50 cross with an ATR stop.
- Mean reversion — RSI under 30, exit at the middle band.
- Breakout — 20-bar high with a volume filter.
- Funding fade — short when funding is very high.

- (+) Ideas become testable rules in minutes instead of a weekend.
- (−) More ideas means more lucky results, so the next page must be strict.

AGENT RESEARCH · WRITES strategies/<id>.py · NEXT BACKTEST

BOT RULE

No exact rule, no test. Every card states entry, exit, stop, size and why it might work. Drop anything that uses data from future candles.

PASTE INTO CLAUDE OPUS 5.6

> Turn the newest 5 ideas in reports/ideas.csv into testable strategies. I am not a coder, explain each rule in plain words. For each idea, write a rule card and strategies/<id>.py with signal(df) that returns buy, sell or hold using only candles up to the current one. Each card lists the strategy type, the one-sentence reason it might work, who is likely on the other side, and exact entry, exit, stop and size. Example: buy ETH 4h when EMA20 crosses above EMA50 and volume is above 1.5x its 20-bar average; stop 2x ATR; exit on the opposite cross or at 3R. Drop any idea you cannot explain in one sentence, log every idea with its reason in reports/trials.csv, and show me the kept rules.

---

## Post image 5 — page 05/08, Backtest Gates

File: `post-media/05-post-HakNI_NaIAAbOsK.jpg`

Large **05**. **Backtest Gates**. **Four checks. Most strategies fail here.**

backtest.py is plain Python, so numbers cannot be talked into passing. Each strategy is tuned on the first 70% of history, then faces four checks on the untouched 30%. The verifier subagent re-runs every test and writes the verdict.

on this page: VERIFIER + BACKTEST + LEAD

Diagram: **Strategy files** — strategies/<id>.py · one rule each — (1) BACKTEST tunes each rule on the first 70% — Python · pandas. Four checks:

- Untouched — last 30% of data
- Costs — fees + slippage
- Enough trades — 100+ trades
- Many tries — luck check

"all four must pass". (2) **VERIFIER** re-runs each test from scratch — Opus · .claude/agents/verifier.md. **Pass** to reports/winners.csv — result matches the re-run. **Failed** — logged in trials.csv — never tuned on the 30%. (3) **reports/winners.csv** — only strategies that passed all four

Fig. 5. Each strategy faces four checks on unseen data. The verifier re-runs every result, and failures are logged in trials.csv, never re-tuned.

THE BOT PARTS

- Backtest — Python · no AI — MEASURES. Calculates return, drawdown, win rate and trade count the same way every time.
- Verifier — Opus · re-runs — CHECKS. Runs the test again itself and looks for future data, missing costs and too few trades.
- Lead agent — picks next step — ROUTES. Sends passing strategies to the risk wall and failed ones back to the lab, once.

HOW IT WORKS

1. The backtest tunes each strategy on the first 70% and runs it once on the last 30%.
2. It subtracts fees and slippage, then checks trades, result versus holding, and drawdown.
3. The verifier re-runs everything. Passes go to reports/winners.csv, the rest are logged.

PICK IT WHEN

- You test many ideas and want lucky ones removed
- You have years of clean price data
- You want results you can repeat

SKIP IT WHEN

- You only have a few weeks of data
- You plan to tune on the test data
- You ignore fees and slippage

USE IT FOR

- Screening — drop weak rules in minutes.
- Parameter search — count every try, since more tries find more luck.
- Leak check — catch future data before it costs money.
- Other markets — same rule on another coin or stock.

- (+) Lucky backtests are caught before they ever place an order.
- (−) Most strategies fail here, and strict checks can also reject a real edge.

PART BACKTEST · MIN TRADES 100+ · HELD BACK last 30%

BOT RULE

The last 30% of data is opened once. Every try is logged in reports/trials.csv because the more rules you test, the luckier the best one looks.

PASTE INTO CLAUDE OPUS 5.6

> Write backtest/backtest.py in plain Python with pandas. I am not a coder, explain results in plain words. For each file in strategies/, tune on the first 70% of history and test once on the untouched last 30%, with exchange fees and slippage on every trade. On the untouched 30% check: positive result after costs and better than holding, at least 100 trades, max drawdown under my CLAUDE.md limit, and the result still holds with doubled costs and on a second market. Log every run in reports/trials.csv. Then create .claude/agents/verifier.md: re-run each test from scratch, check for future data and missing costs, and write PASS or FAIL with the reason. Only PASS goes to reports/winners.csv.

---

## Post image 6 — page 06/08, Risk Wall

File: `post-media/06-post-HakNI_Ra8AA68Fp.jpg`

Large **06**. Pills: Claude Opus 5.6 Lead Agent; Plain-code Risk Wall; Cron + Always-on Server.

**Risk Wall**. **Fixed limits in plain code. No AI can change them.**

risk/risk_wall.py sits between every signal and every order. It is plain Python, and .claude/settings.json stops Claude from editing it. It sizes each trade, caps losses, and blocks anything outside your limits.

on this page: RISK + ENGINE

Diagram: **Approved signals** — from strategies in reports/winners.csv — (1) ENGINE sends each signal to the risk wall — Python bot · asks, never picks size.

```
# risk/risk_wall.py · plain code, no model inside
risk_per_trade = 0.5% of paper balance
max_positions  = 3      daily_loss_stop = 2%
max_drawdown   = your limit from CLAUDE.md
every order    → stop attached, or blocked
```

Four checks:

- Size — from stop distance
- Daily stop — pause at -2%
- Drawdown — halt at limit
- STOP.flag — you stop all

"outside a limit = blocked + logged". Then **reports/risk.log** — every block with its reason — read by the Lead for the brief. (3) **Paper orders** — real money only when you type "go live"

Fig. 6. Every signal goes through the risk wall, which sizes it, checks limits and requires a stop. Anything outside the limits is blocked and logged.

THE BOT PARTS

- Risk wall — plain code — VETO. The only part that picks trade size. Its block beats every agent.
- Engine — Python bot — SENDS. Passes signals and places approved paper orders, and never sizes a trade itself.
- You — your limits — SETS LIMITS. You set the limits in CLAUDE.md, and only you can change them or remove STOP.flag.

HOW IT WORKS

1. Write your limits in CLAUDE.md: risk per trade, max open positions, daily loss stop and max drawdown.
2. The risk wall sizes each trade from the stop distance, so a wider stop means a smaller position.
3. If the daily loss or drawdown hits its limit, the bot stops opening trades and tells you in the brief.

PICK IT WHEN

- You want limits nobody can argue with
- You run more than one strategy
- You want a stop on every order

SKIP IT WHEN

- You want the model to pick trade size
- You trade without stops
- You have not set a max loss

USE IT FOR

- Position size — 0.5% risk based on stop distance.
- Daily loss stop — no new trades after -2%.
- Drawdown halt — stops at the limit you set.
- STOP.flag — one file pauses everything.

- (+) One bad day or one bad model answer cannot wipe out the paper account.
- (−) Tight limits also block some good trades.

PART RISK WALL · RISK / TRADE 0.5% of balance · DAILY STOP -2%

BOT RULE

The risk wall is plain code and .claude/settings.json blocks Claude from editing it. Every order has a stop, and only you change a limit or delete STOP.flag.

PASTE INTO CLAUDE OPUS 5.6

> Write risk/risk_wall.py as plain Python with no AI calls, and explain each limit in plain words. Use my CLAUDE.md limits, default 0.5% risk per trade, max 3 open positions, no new trades after a 2% daily loss, halt at my max drawdown. Size = (balance x risk per trade) / stop distance. Block orders without a stop, over the size limit, or while a limit is hit. If STOP.flag exists, open no new trades; only I create or delete it. Log each decision to reports/risk.log, add .claude/settings.json deny rules so Claude cannot edit risk/, and write tests that try to break each limit.

---

## Post image 7 — page 07/08, 24/7 Execution Loop

File: `post-media/07-post-HakNI_ObMAAzqcW.jpg`

Large **07**. **24/7 Execution Loop**. **Live prices in. Paper orders out.**

engine/paper_engine.py is a plain Python bot on an always-on server. It waits for each candle to close, runs the strategies in reports/winners.csv, sends every signal through the risk wall, and records paper fills with fees.

on this page: ENGINE + RISK + LEAD. LEAD is shown but the loop itself says no AI.

Diagram: **Live candles** — public exchange data · your markets — (1) ENGINE waits for the candle to close, runs strategies — Python · no AI in the loop. Four parts:

- Signal — strategy rules
- Risk wall — size + limits
- Paper order — fake balance
- Log — fills + reasons

"every order passes the risk wall". (2) **LEAD checks** — reads logs each cycle for errors — Opus · reads, never trades. Then **reports/paper_trades.csv** — time · side · price · fees · reason — one row per paper fill. **STOP.flag** — pauses all new orders — you on the risk wall. (3) **Paper trading record** — compare it with the backtest

Fig. 7. Live candles reach the engine, each signal passes the risk wall, approved orders are filled on paper, and every fill is logged for the Lead to check.

THE BOT PARTS

- Engine — Python bot — RUNS 24/7. Runs the rules exactly as tested, with no model deciding orders.
- Risk wall — plain code — VETO. Sizes and blocks orders before any paper fill is recorded.
- Lead agent — Opus · monitors — WATCHES. Reads the logs, flags errors, missed candles and drift, and reports in the brief.

HOW IT WORKS

1. The engine pulls live candles and waits until each one closes before acting.
2. On every closed candle it runs the winners, sends signals to the risk wall and records approved paper orders.
3. It logs every paper fill with fees and the reason, restarts itself after errors, and the Lead reviews the logs.

PICK IT WHEN

- You want strategies running around the clock
- You have an always-on server or VPS
- You want paper results before real money

SKIP IT WHEN

- You only trade by hand
- You cannot run a server
- You want to skip paper trading

USE IT FOR

- Crypto perps — funding and 24/7 candles.
- Spot pairs — BTC, ETH and SOL on 1h or 4h candles.
- Several strategies — every winner runs side by side.
- Paper month — compare live paper fills with the backtest.

- (+) Strategies run exactly as tested, day and night, and every order is logged.
- (−) Paper fills are not real fills, so results still need checking.

PART ENGINE · STACK Python + ccxt · MODE paper only

BOT RULE

The engine runs on paper only. Real keys, real orders and bigger size wait until you type "go live", and even then the risk wall stays on.

PASTE INTO CLAUDE OPUS 5.6

> Write engine/paper_engine.py in plain Python. I am not a coder, explain how it runs in plain words. Use public market data from my exchange for the markets in CLAUDE.md. On every closed candle, run the strategies in reports/winners.csv and send each signal through risk/risk_wall.py. Record approved orders as paper trades in a fake balance, one row per fill in reports/paper_trades.csv: time, strategy, market, side, price, size, fees, slippage, reason. Never repeat an order after a restart, skip new trades while STOP.flag exists, and on errors retry, reconnect and log to reports/engine.log. The engine never reads real API keys. Add a systemd service, run it for a few candles and show me the log.

---

## Post image 8 — page 08/08, Night Shift

File: `post-media/08-post-HakNI_IaIAA5Y3V.jpg`

Large **08**. **Night Shift**. **It works while you sleep. You read one brief.**

A schedule turns the bot into a night shift. Every 4 hours it scans and tests new ideas, at 02:00 it reviews paper results, at 03:30 the verifier checks them, and by 07:30 your brief is ready. Changes need your yes.

on this page: LEAD + RESEARCH + VERIFIER

Diagram: **Schedule** — every 4h · 02:00 · 03:30 · 07:30 · Sunday — (1) SCHEDULE starts each job on time — always-on server. Four jobs:

- Every 4h — scan + test ideas
- 02:00 — review results
- 03:30 — verifier checks
- 07:30 — your brief

"every job writes a file". (2) **LEAD** — suggests at most 3 changes a day — each with evidence + expected effect. (3) **Paper** — changes tested on paper first — you compare before and after. **Real money** — waits for your yes — no silent changes. Then **reports/brief.md · 07:30** — results, winners, blocks, decisions

Fig. 8. The schedule runs the night shift. The Lead suggests at most three changes, each is tested on paper first, and nothing changes without your yes.

THE BOT PARTS

- Research — Opus · every 4h — SCANS. Scans fresh data and adds new sourced ideas every cycle.
- Verifier — Opus · 03:30 — CHECKS. Re-runs tests and checks whether paper results still match the backtest.
- Lead agent — Opus · 07:30 — REPORTS. Writes one brief with results, new winners, risk blocks and the decisions waiting for you.

HOW IT WORKS

1. Set up the schedule: scan every 4 hours, review at 02:00, verify at 03:30, brief at 07:30, and a wider scan on Sunday.
2. The 02:00 review compares paper results with each strategy's backtest and flags weaker results, higher costs or a changed market.
3. The Lead suggests at most three changes, tests them on paper, and waits for your yes.

PICK IT WHEN

- You want research done overnight
- You want one brief each morning
- You want fading strategies caught early

SKIP IT WHEN

- You want to approve every scan
- You read logs all day anyway
- You have no server for the schedule

USE IT FOR

- Morning brief — what happened and what needs you.
- Fade watch — spot a strategy that stopped working.
- Sunday scan — wider search across markets and timeframes.
- Cost watch — fees and slippage versus the backtest.

- (+) The bot keeps scanning and checking overnight, and you read one brief.
- (−) More runs use more usage, and suggestions still need your judgment.

SCHEDULE 4 daily jobs · BRIEF 07:30 daily · CHANGES max 3 per day

BOT RULE

The night shift can scan, test and suggest, but any change to a running strategy waits for your yes. Paper results are not a promise of profit.

PASTE INTO CLAUDE OPUS 5.6

> Set up the night shift for my 24/7 trading bot. I am not a coder, explain the schedule in plain words. Use /schedule in Claude Code, or cron on the server: every 4 hours run data/fetch_data.py, the research subagent and backtest/backtest.py on new ideas; at 02:00 compare reports/paper_trades.csv with each backtest in reports/winners.csv and flag weaker results, higher costs or a changed market; at 03:30 run the verifier on new results; at 07:30 write reports/brief.md with paper results after costs, new winners, risk blocks, errors and at most 3 suggested changes with evidence; on Sunday run a wider scan. Test every suggested change on paper first, never change a running strategy without my yes, and show me the first brief.

---

## Quoted article images

Reading order in `article-reconstructed.md`: cover, then image 1 (benchmarks), image 2 (economics), image 3 (architecture), image 4 (luck chart), image 5 (walk-forward), image 6 (Kelly).

### Cover — `article-media/cover-HaJc-bIWAAA1Tjf.jpg` (3200×1280)

Dark starfield with a gold orbital ring. Title **Claude Opus 5.6**. Subtitle **24/7 AUTONOMOUS QUANT DESK · HOOKS · RUST EXECUTION**.

Left panel, columns CLAUDE CODE · HOOK GUARD and EXIT 2 LOCK:

| TARGET | HOOK | STATUS |
| --- | --- | --- |
| .env.live | PreToolUse | BLOCKED (2) |
| holdout_30.pq | PreToolUse | BLOCKED (2) |
| live_order.rs | PreToolUse | BLOCKED (2) |
| train_70.pq | Read | ALLOWED |
| trials.csv | PostToolUse | LOGGED #842 |
| verifier.md | shigh | READ-ONLY |

cache: $0.20/MTok and "t-hurdle: > 3.00".

Center: candlestick chart, red then green, price axis about 98,240 to 98,440, time axis 02:10 through 02:17.

Right panel: **EXPECTANCY (R)** 3D surface, axes WIN RATE (%) and AVG WIN / LOSS, rising from orange to green.

Note: the cover says "RUST EXECUTION", while the article body hands execution to a deterministic Python kernel. Keep that mismatch as written.

### Article image 1 — `article-media/02-HaJevIoXwAASKyg.png` (3200×1800)

Two bar charts.

**AGENTIC CODING (FRONTIERCODE 2.0)** — Opus 5.6 **57.6%** (xhigh · $4/$20); Gemini 4 Neon **46.2%** (high effort · $8/$40 per MTok); GPT-6.3 Astra **44.1%**.

**TERMINAL EXECUTION (TERMINAL-BENCH 4.1)** — Opus 5.6 **73.0%** (cache $0.20/MTok); GPT-6.3 Astra **67.3%** (2x base cost); Gemini 4 Neon **65.2%** (baseline).

Box: "every number gets proven / hooks block every live key / **Opus researches. code trades.**"

### Article image 2 — `article-media/06-HaJfEAdXcAAdME-.jpg` (3200×1680)

**FIGURE 03 · 24/7 AUTONOMY ECONOMICS**
**Why Claude Opus 5.6 Makes Continuous Quant Loops Viable**
95% prompt-cache savings ($0.20/MTok) plus adaptive effort routing keep a 24/7 autonomous desk under $20/week.

VERIFIED OPUS 5.6 SPECS (DEC 21, 2026)

- **$4 / $20** Input / Output per MTok (half of GPT-6.3 Astra)
- **$0.20** Cached context reads per MTok (95% discount)
- **1,000,000** Input context window (128K max output)
- **65 (#1)** Artificial Analysis Intelligence Index v5.1
- **73.0%** Terminal-Bench 4.1 · 57.6% FrontierCode 2.0
- **91.4%** BenchCAD 2.1 visual chart & geometry reasoning

WEEKLY EFFORT-TIERED OPERATING BUDGET

- Loop 1 — Regime Radar — LOW EFFORT — Every 4h (42 calls/wk) · Cached 30d history + PNG — **~$1.80/wk**
- Loop 2 — Shadow-Book Sleeve Engineering — HIGH EFFORT — Nightly research & walk-forward refactors (7/wk) — **~$6.50/wk**
- Loop 3 — Red-Team Audits & Trade Autopsies — HIGH / XHIGH — Adversarial code audits + Sunday Desk Memo (15/wk) — **~$9.20/wk**
- Total 24/7 Autonomous Brain Cost — Illustrative weekly API estimate (~$75/month) — **~$17.50/wk**

Footer: PRICING & BENCHMARKS: ANTHROPIC DEC 21, 2026 LAUNCH & ARTIFICIAL ANALYSIS v5.1 · MODEL ID: claude-opus-5-6

### Article image 3 — `article-media/05-HaJfLGCXUAAYc7W.png` (3200×1760)

**FIGURE 04 · SYSTEM ARCHITECTURE**
**The Self-Adapting Three-Loop Regime Desk**
Simple, composable loops separated by versioned files on disk and an OS-level sandbox wall. Opus never places live orders.

RESEARCH & ALLOCATION SANDBOX (CLAUDE OPUS 5.6 + CLAUDE CODE)

- **LOOP 1 · REGIME RADAR** — Multimodal Market Classifier. Runs every 4h (low effort · cached context). Vol term structure & cross-asset corr; Funding, skew & macro calendar; 4h/1d chart PNG vision audit. States: QUIET | VOL | CHOP | MACRO. Writes → state/regime_state.json
- **LOOP 2 · SHADOW-BOOK TOURNAMENT** — Multi-Sleeve Pod Allocator. 4 orthogonal sleeves on 4h–5d horizons. Purged Walk-Forward + Embargo validation; Fresh-context Red-Team Skeptic code audit; Live limit-maker Shadow Book fill tracking; Auto-throttles decaying sleeves to 0% weight. Writes → state/target_weights.json

A dashed red line labeled **PRE-TRADE EXIT 2** separates the sandbox from:

- **DETERMINISTIC KERNEL (NO LLM)** — **Loop 3 · Execution Engine**. Pure Python daemon · 5s reconcile loop. Limit-maker & TWAP order slicing; Idempotent client_order_id keys; ≤ 0.25× Kelly + Correlation Cap. 3-TIER CIRCUIT BREAKER FSM: GREEN, YELLOW, ORANGE, RED. "Writes LOCKED_BY_BREAKER on tail breach". **Exchange API (.env.live isolated)**

Bottom: **POST-MORTEM COMPOUNDING LOOP · memory/trade_ledger.jsonl**. Every closed trade triggers an automated Opus 5.6 autopsy (predicted vs. realized regime, slippage delta, process grade) → feeds Sunday Weekly Desk Memo.

Footer: FILE-BOUNDARY ISOLATION · NO SHARED LLM/EXECUTION PROCESS · ANTHROPIC COMPOSABLE AGENT PATTERN

### Article image 4 — `article-media/03-HaJe6x6WEAAM0eF.png` (3200×1800)

Line chart. Y axis: best t-stat from pure luck, 1.0 to 4.5. X axis: ideas tested (pure noise · zero edge), log scale 10, 100, 1,000, 10,000.

Points: 10 → **1.54**; 100 → **2.51**; 1,000 → **3.24** (circled); 10,000 → **3.85**.

Dashed horizontal line at 3.0 labeled "looks like a real edge". Callout pointing at the circled 3.24: "1,000 worthless ideas. one looks real." Box: "log every trial".

### Article image 5 — `article-media/01-HaJfVS6WAAAkQkC.jpg` (3200×1680)

**FIGURE 06 · ANTI-OVERFITTING VALIDATION**
**Purged Walk-Forward Validation vs. Leaky Naive Splits**
An explicit 10-day embargo gap strips overlapping holding-period labels so Opus 5.6 can never peek across fold boundaries.

BROKEN: NAIVE 70 / 30 SPLIT (LEAKS OVERLAPPING LABELS + SINGLE-REGIME LUCK). Static 70% Training Window beside Single 30% Test Slice, with a red label BOUNDARY LABEL LEAKAGE.

DESK STANDARD: PURGED WALK-FORWARD SPLITS (180d TRAIN → 10d EMBARGO → 45d OOS TEST). Legend: Train (180d), Embargo (10d), OOS Test (45d).

- FOLD 1: 180d Training, GAP, 45d OOS
- FOLD 2 through FOLD 5: same pattern, each shifted later

Three gates:

- GATE 01 · COST REALISM — **2× Fee & Slippage Stress**. Stitched OOS expectancy must stay positive after doubling realistic maker/taker fees and modeled slippage.
- GATE 02 · REGIME STABILITY — **≥ 70% Positive OOS Folds**. Prevents one lucky trending quarter from disguising a fragile strategy across multi-year history.
- GATE 03 · POD DIVERSIFICATION — **< 0.35 Cross-Sleeve Corr**. Candidate sleeves must be orthogonal to existing live pods so portfolio risk actually diversifies.

Footer: HALBERT WHITE (ECONOMETRICA, 2000): DATA SNOOPING CONTROL · validation/walk_forward.py

### Article image 6 — `article-media/04-HaJfhg3WwAAuFAa.jpg` (3200×1720)

**FIGURE 08 · MATHEMATICAL POSITION SIZING**
**Asymmetric Drawdown Recovery & Fractional Kelly Growth**
Overbetting an uncertain edge pushes geometric growth negative. Quarter-Kelly captures steady compounding with 94% less variance.

DRAWDOWN LOSS → REQUIRED BREAK-EVEN GAIN

- -10% → +11.1%
- -20% → +25.0%
- -30% → +42.9%
- -50% → +100.0%
- -75% → +300.0%

Desk Sizing Ceiling: Cap every sleeve at 0.25× Kelly from lower-bound shadow expectancy, max 1.0% stop-loss risk per trade, plus dynamic correlation scaling when cross-sleeve corr > 0.70.

GEOMETRIC GROWTH RATE G(F) VS. KELLY MULTIPLIER. Curve rises from 0, peaks at **1.0× Full Kelly** ("Zero margin for error"), and crosses below zero after **2.0×**. Callout: **0.25× Quarter-Kelly**, Desk Cap (~94% var). Shaded left region labeled Ruin. Right region: **>2.0× Overbetting**, Negative growth → Ruin. Axis marks 0×, 0.25×, 0.5×, 1.0×, 1.5×, 2.0×.

Footer: GEOMETRIC COMPOUNDING: g(f) = μf − ½σ²f² · EDWARD O. THORP · FRACTIONAL KELLY
