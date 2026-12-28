# How to Turn Claude Opus 5.6 Into a 24/7 Autonomous Trader

- **Author**: Roan (`@RohOnChain`)
- **Post URL**: https://x.com/RohOnChain/status/2135396213910581658
- **Article URL**: https://x.com/i/article/2135338892026839040
- **Created**: 2026-12-22T15:25:05.000Z
- **Relationship**: `[article quoted in post]` by https://x.com/RohOnChain/status/2137220992040829414

---

I'm going to break down the EXACT framework to turn Claude Opus 5.6 into a 24/7 autonomous trader, step by step.
Let's get straight to it.
Bookmark This -
I'm Roan, a backend developer working on system design, HFT-style execution, and quantitative trading systems. My work focuses on how prediction markets actually behave under load. For any suggestions, thoughtful collaborations, partnerships DMs are open.
Stick till the end. I'm giving you ONE master prompt that builds this complete Claude Opus 5.6 trading setup for you for FREE.
 
In 2025, Microsoft Research built a team of AI agents & gave it a quant's job.
One agent came up with ideas. Another wrote the code. A backtest graded every idea. Then the team read its own results & decided what to try next.
Fully automated. Under $10 per run.
 
The result, on China's 300 biggest stocks:
 
More than double the return, with far fewer factors. Published at NeurIPS 2025, one of the biggest AI research conferences in the world.
That team ran on GPT-4o & o3-mini. Models from 2024 & early 2025.
AI has moved fast since then.
On December 21, Anthropic shipped Claude Opus 5.6.
 
It's #1 on the Artificial Analysis Intelligence Index, ahead of OpenAI's newest flagship, GPT-6.3 Astra.
It runs as a full team: agents that check each other's work, with a separate model deciding when the job is really done.
Now imagine that same AI quant team, built on today's #1 model.
That's what this article builds. 

A self-improving team of trading agents on Claude Opus 5.6, with the winning math.
 
By the end of this article you will know:
How to set up Claude Opus 5.6 from zero, no coding needed
How markets actually pay you, in plain words
How to build a research team that improves itself every week
The math that tells skill from luck
How to make Opus build a Rust engine that reacts in nanoseconds
How to run it all 24/7 behind a risk wall no AI can cross
Let's get into it.
 
Part 1: What Makes Claude Opus 5.6 Different
Here's what matters for traders.
1. It works on one goal for hours:
Anthropic tested it on a 12-hour task. One customer reported 24 hours of work from a single prompt.
Inside Claude Code, the /goal command keeps it working until your goal is met. After every step, a separate model checks if it's really done. The player doesn't get to be the referee.
2. It runs as a team:
Claude Code can split one big job across many agents working in parallel. Other agents try to refute the findings before anything reaches you.
That's exactly how a quant desk should work. One person has an idea. Everyone else tries to kill it.
3. It's honest under temptation:
Anthropic gave it a coding task with the answer secretly leaked. Opus 5.6 used the leak 3.3% of the time. Opus 5.5 did it 17.3%.
That's the #1 temptation in trading. A backtest that peeks at the future is using a leaked answer.
4. It grinds & it plans:
Theo, one of the most-watched developers on YouTube, tested it early:
 
"Huge leap in ability to grind out performance fixes. First model to beat Neon here." And: "Better at planning around a schedule."
A trading desk that runs every night is exactly that. Grinding, on a schedule.
5. Top intelligence for less:
At max effort, Opus 5.6 scores 65 on the Artificial Analysis index. That's 3 points above Anthropic's top-tier Fable 5.2.
At xhigh effort, it matches Fable 5.2 at max for about a tenth of the cost per task.
 
$4 in & $20 out per million tokens. 1 million tokens of context.
What most people miss:
A 2025 study from the University of Florida found that AI models can recall exact market numbers from before their training cutoff. Even when told not to. Even with names & dates hidden.
So if an AI "predicts" a year it has already read about, you're grading a student who has seen the answer sheet.
That's why our desk runs on four rules:
The AI never predicts prices: Opus writes RULES. Plain code tests them on raw price data.
The final exam is data it has never seen: Opus 5.6's training data ends in October 2026. Only November 2026 onward counts as the exam.
No live keys, ever: Research folders & paper accounts only.
Claude thinks. Code trades: Claude thinks in seconds. Markets move in microseconds.
 
 
Part 2: How Markets Actually Pay You
An AI can only find an edge if you know what an edge looks like.
So here's the 5-minute version.
Every edge has one of two shapes:
 
Trend isn't a myth. A famous 2012 study by Moskowitz, Ooi & Pedersen tested 58 markets: stock indices, bonds, currencies & commodities.
The past 12 months of returns predicted the next month in EVERY one of them. After about a year, the effect partly reversed.
So the same chart can pay you twice. Trend on the slow timeframe. Snap-back on the fast one.
Every trade pays four tolls:
 
Impact is the silent killer. Execution desks estimate it with a rule of thumb called the square-root law:
impact ≈ daily volatility × √(your size ÷ daily volume)
On a market that moves 3% a day, trading 1% of a day's volume costs about 0.3%. Trade 10% of a day's volume & it's about 0.95%.
Grow your size 100x & your cost per trade grows 10x. A strategy that works with $1,000 can die at $1,000,000.
The number every quant lives by: the Sharpe ratio.
It's your return divided by how bumpy that return is. Return per unit of risk.
Here's what almost nobody explains. Sharpe roughly tells you how often you'll have a losing year:
 
A Sharpe 1 strategy loses money about one year in six. And that's a GOOD strategy.
If you can't sit through that year, you'll quit right before it works.
 
 
Part 3: Set Up Claude Opus 5.6 From Zero
You don't need to be a developer for this part. If you can install an app & copy-paste, you can do this.
Step 1: Get access.
Opus 5.6 is on every paid Claude plan.
Good timing: until January 3, eligible Pro, Max, Ultra, Team & seat-based Enterprise plans get up to 2x usage.
Step 2: Install Claude Code.
Claude Code is Anthropic's coding agent. You tell it what you want in plain English. It writes the code, runs it & tests it.
Open the Terminal app on your computer & paste this (on Windows, use the one-line installer from Claude Code's install page):
 
Make a folder called trading-desk, open a terminal in it & type claude. Then type /model & pick Claude Opus 5.6.
From here on, you just talk to it.
Step 3: Pick the effort by the job.
Effort is how long Opus thinks before it answers. More effort = smarter, but slower & more expensive.
 
* Artificial Analysis Intelligence Index v5.1
Switch with /effort. Anthropic's own advice: start at medium & only go up when the job needs it.
Step 4: Six habits that unlock Opus 5.6.
These come straight from Anthropic's own guide to getting the most out of Opus 5.6:
 
You'll see all six inside the prompts in this article.
Step 5: Write the desk rules.
Claude Code reads a file called CLAUDE.md before it does anything. That file IS your desk.
Tell Opus "Create CLAUDE.md with exactly this content:" & paste:
 
The TESTS & TRUST lines come word for word from Anthropic's own Opus 5.6 guide.
Two files hold the desk's memory: playbook.md (rules that survived) & lessons.md (what went wrong). The model doesn't remember last week. The files do.
Step 6: Build the wall.
CLAUDE.md is a request. Claude Code also has hard rules. Create .claude/settings.json:
 
In plain words: Opus can never read your secret keys or edit your risk folder, whatever anyone types. Deny rules beat everything else.
A prompt is a request. A deny rule is a wall.
 
 
Part 4: The Self-Improving Research Loop
Here is the MISTAKE almost everyone makes. They open one chat & type "find me a profitable strategy."
That's not research. That's a slot machine with a nice explanation.
Real quant desks run a team. So will we:
 
Why one job each? Anthropic's Opus 5.6 guide shares a wild stat: in one team at Anthropic, agents asked each other for permission 61,435 times in a single day. A team where everyone agrees is not a team.
The loop:
 
Step 1: Build the data pipe.
Ask Opus to download years of hourly price data, save it & print every missing bar. Silent gaps make a backtest look smoother than reality.
Then mark one line in the data: November 1, 2026. Everything before it is practice. Everything after it is the exam.
Step 2: The Scout's night shift.
 
(Funding rates are what crypto traders pay each other to hold leveraged positions. When they get extreme, the crowd is all on one side.)
"Who is forced to trade" makes the Scout explain WHY an idea should work. An idea with no reason behind it is usually noise.
Each idea becomes ONE rule: "Buy ETH when its price closes above its 50-hour average. Sell 24 hours later."
Step 3: Backtest every rule.
A backtest replays a rule on past prices to see how it would have done.
You don't need to read this code. Opus writes it. I'm showing it so you can see it's real. I ran this exact file myself:
 
What it does, in plain words:
It trades on the NEXT bar, never the current one. No peeking at the future.
Every trade pays 0.1% in costs.
It splits the data at the model's cutoff. You run it with 2026-11-01 as the exam date.
Every rule gets a t-stat: how sure we are the profit isn't luck. Above 3 = very unlikely to be luck.
I fed it 20,000 hours of random prices. REJECT on both halves. Then I planted a real trend in fake data. PASS on both halves.
A tester that can say no AND yes. That's what you want.
Step 4: The trap that fools every AI trader.
Read this part slowly.
A team of agents can test hundreds of ideas in one night. That's a superpower. It's also the fastest way ever invented to fool yourself.
I took the fix from this research paper:
 
They proved something scary. With 5 years of data, try more than 45 versions of a strategy & the best one will likely show a Sharpe of 1 or more by PURE LUCK.
I ran their formula for more tries:
 
That's what luck_bar in the code does. It calculates how good the luckiest of your worthless ideas would look. A real edge has to beat THAT, not just beat zero. Quants know this idea as the core of the Deflated Sharpe Ratio.
Here's the proof. Same planted trend that passed before. I told the tester I'd already tried 10,000 ideas. The bar rose from 3.00 to 3.86 & the exam came back REJECT.
A REAL edge, killed by too many tries. So test what has a reason, not everything.
Step 5: Hire the Skeptic.
Anthropic's own guide says: when you think you're done, have a fresh helper agent critique the work "like a picky expert." 

Create .claude/agents/skeptic.md:
 
No editing tools. The Skeptic can look, run & judge. It can't fix its way to a pass.
Step 6: The Coach reviews every trade.
Every night, the Coach runs a trade autopsy on the paper account:
 
(Paper trading = real prices, fake money. You'll trade on paper for weeks before real money.)
A journal entry looks like this:
 
Numbers, not feelings. That's what makes a lesson testable.
Step 7: Every Sunday, fix ONE thing.
The Coach turns the strongest lesson into ONE change: the challenger. The current strategy is the champion.
The challenger goes live only if it wins all three:
 
I tested this gate on a fake market with one hidden lesson planted: when funding gets extreme, crowded buyers get flushed.
The challenger "step aside when funding is extreme" got PROMOTED. Its gain over the champion scored t = 3.96 & the worst losing stretch shrank from 23.2% to 20.3%.
A random tweak (50-hour average changed to 47) got REJECTED. It looked different. It wasn't better.
Then I ran the SAME winning lesson again, but told the gate the Coach had already tried 10,000 changes. REJECTED.
A self-improving bot can quietly turn into a luck-finding machine. The only defense is the math: every change counts as a try.
Step 8: Let math pick what to fix.
Remember the Microsoft paper from the intro? Their team didn't pick its next task at random. A simple piece of math did.
Picking at random: 9.0% a year. Letting the AI pick: 10.1%. Letting the math pick: 14.2%.
That math is called a bandit. Here's a simple version for our Coach. Every Sunday it answers one question: should we improve new ideas, entries, exits or costs?
 
In plain words: each area keeps a record of wins (changes that got promoted) & losses. Every Sunday, the math draws a believable win rate for each area from its record & works on the highest draw. Areas that pay get picked more. Areas that don't still get an occasional look.
I simulated 3 years of Sundays. One area secretly paid off 25% of the time, the others 5 to 15%:
 
Random stays flat forever. The bandit gets better EVERY year, because it learns where the team's effort pays. Over the 3 years it spent 53% of its weeks on the area that matters, vs 25% at random.
That's what self-improving really means. Not just better strategies. A better way of choosing what to improve.
Step 9: Lessons become skills.
When the same lesson wins 3 times, the Coach writes it into a skill: a saved instruction file at .claude/skills/[name]/SKILL.md. From then on, every agent on the team can use it.
What the Coach can NEVER touch:
 
Step 10: Run the weekly review with one command.
 
Run it on a copy of the project, never your live folder.
The first honest run will reject almost everything. That's not a broken desk.
That's every bad strategy you'll never lose money on.
 
 
Part 5: Build a Low-Latency Engine With Opus 5.6
Research finds an edge. Execution decides if you keep it.
Here's what speed really looks like:
 
That top row is why Opus is never in the hot path.
The hot path is everything between "data arrives" & "order leaves". Opus designs it, writes it & tests it. Then it steps out of the way.
 
The signal: the microprice.
The mid price is the halfway point between the best bid & ask. Simple. Also blind.
Look at this order book:
 
The mid says 100.05. But 9 buyers vs 1 seller? That ask is about to get eaten.
Weight each price by the size on the OTHER side & you get 100.09. The real price is leaning up.
I took this signal from this research paper:
 
It showed the micro-price predicts short-term prices better than the mid price or the simple weighted mid.
Here's the simple version in Rust, with the gate every order must pass:
 
Two guards in one gate.
SpreadTooWide: when the spread blows out to 5x normal, market makers are running. You run too.
Throttled: every exchange caps how many orders you can send. Break the cap & you get blocked mid-trade.
I compiled & benchmarked this exact code on a cheap 2-core cloud server. Every test passed. One microprice plus one gate check took under 5 nanoseconds.
One millisecond of fiber is over 200,000 times longer than that.
This is the simple version. Stoikov's full micro-price adds a model fitted on your own order book data. Have Opus build it next & keep it only if it wins on your data.
Now make Opus grind.
Remember Theo's note: the first model to beat Neon at grinding out performance fixes. Anthropic's guide says it does its best work when you give it a number to beat & leave the method open. So give it one:
 
Use /effort ultracode for this one. It's a big, checkable job, exactly what it was made for.
The truth most "HFT" content won't tell you:
Your bottleneck is almost never your code. It's distance.
A server across the world starts 100+ ms behind. So rent your server in the same cloud region as your exchange.
And play where milliseconds are enough: trends over hours, funding dislocations, order book pressure over seconds to minutes. The microsecond race belongs to firms that spend fortunes on it.
 
 
Part 6: Go Live 24/7
Most AI trading setups die the moment the AI decides how much to risk.
So we build a wall. Opus proposes. Code decides.
Step 1: Size every trade.
Never risk more than 0.5% of your account on one trade. And put the stop-loss where normal daily noise can't hit it.
$10,000 paper account. BTC buy at 44,000. BTC moves about 1,500 on a normal day, so the stop goes 2x that away: 41,000.
Risk per coin: 3,000. Max loss allowed: $50. So the position is 50 ÷ 3,000 = 0.0167 BTC.
Step 2: The drawdown brake.
Drawdown is how far you are below your best point.
Lose 20% & you need 25% to get back. Lose 50% & you need to DOUBLE. So size shrinks long before that:
 
Step 3: The risk gate.
Sizing, the drawdown brake & two safety checks in one Rust function:
 
In plain words: old prices or a suddenly huge spread? No trade. Otherwise, size with the 0.5% rule & shrink with the drawdown brake.
I compiled & tested this exact code too. Full size came out at 0.0167 BTC, half size at 7% down, no trade at 16% down. Each check took under 3 nanoseconds.
This file lives in risk/. Opus writes it once, you approve it & the deny rules lock it.
Step 4: Put it on a clock.
Your laptop sleeps. Markets don't.
 
Claude Code's cloud scheduled tasks run even when your computer is off. Create them by typing /schedule.
They work on a fresh copy of your project, and your exchange key was never in it. Have the live loop save its trade log (never the key) to the project so the Coach has trades to review.
The live loop runs on a small always-on cloud server near your exchange, with NO AI calls. One line runs it every hour:
 
Don't know how to set up a server? Ask Opus. It will walk you through it step by step.
The team thinks at night. Code trades all day.
Step 5: Climb, don't jump.
 
Every promoted challenger starts again at rung 1. Every rung is signed by YOU.
Step 6: The kill switches. All in code.
 
That last one matters. A team that "improves" too fast isn't improving. It's finding luck.
 
 
The Honest Contract. Screenshot This.
This setup CAN:
research every night & kill bad ideas before they cost you
get better week after week, in files you can read & undo
execute in nanoseconds from next to your exchange
This setup CANNOT:
predict the future. That's why the AI never forecasts prices
out-run the biggest HFT firms on raw speed
guarantee profit or turn a weak idea into an edge
 
The Whole System in 7 Lines of Math
Here's every formula this desk runs on. Screenshot this.
 
And one rule above all seven: the exam only uses data the model has never seen.
 
The Master Prompt
Here's what I promised.
Open Claude Code in an empty folder. Type /model & pick Claude Opus 5.6 at medium effort.
Paste this whole article, then send:
 
It builds. You check. You sign.
 
Closing
A team of AI agents, running on 2024 models, already more than doubled a classic factor library's returns.
Today's #1 model is Claude Opus 5.6. And the tools now let it work as a team for hours, with a referee that isn't the player.
What's still missing for most traders is the process. Ideas with a reason. Tests that can say no. Math that counts every try. A wall nobody can talk their way past.
That's what you just built. Run it on paper first. Then let it learn.
In my previous article I turned GPT-6.3 Astra into a 24/7 autonomous trader. This one learns.
 
AI trading won't be won by the smartest prediction.
It'll be won by the best process.

---

## Embedded Code & Diagram Blocks (from X Article Entities)

### Block 1

```
risk/                 the deny rules lock it
the exam data         test on it, never tune on it
the trial count       every change is counted, forever
```

### Block 2

```
SHARPE    CHANCE OF A LOSING YEAR
0.5       31%
1.0       16%
2.0       2.3%
3.0       0.1%
```

### Block 3

```
DAILY LOSS    down 2% today → no new trades
HEARTBEAT     live loop silent for 2 hours → cancel all orders + alert
FAT FINGER    order 3x bigger than normal → reject it
COACH LOCK    more than 1 promotion in a week → freeze + alert
```

### Block 4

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

### Block 5

```
SCOUT → RULE → BACKTEST → TRIAL LOG → SKEPTIC → PAPER TRADE → COACH → SCOUT
```

### Block 6

```
ASK   100.10   size 1    ← almost empty
BID   100.00   size 9    ← stacked
```

### Block 7

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Block 8

```
SPREAD      the gap between the best buy & sell price
FEES        what the exchange charges you
SLIPPAGE    the price moves while your order travels
IMPACT      your own order pushes the price against you
```

### Block 9

```
                     YEAR 1   YEAR 2   YEAR 3
picking at random    7.2      7.2      7.1      promotions per year
the bandit           8.5      9.9      10.6
```

### Block 10

```
ROLE        JOB                                CAN NEVER
Scout       finds ideas with a reason          touch money
Quant       turns ideas into rules & code      grade its own work
Skeptic     tries to kill every idea           edit anything
Coach       reviews trades, fixes ONE thing    change the risk rules
Risk desk   plain code, no AI                  be talked out of a NO
```

### Block 11

```
SIZE        position = (account × 0.5%) ÷ (entry − stop)
LUCK TEST   t-stat = average return ÷ bumpiness × √(number of bars)
LUCK BAR    the t-stat the luckiest of N worthless ideas would get
PROMOTE     t > luck bar  AND  gain over champion t > 2
            AND  worst drawdown ≤ 1.2 × champion's
NEXT FOCUS  each area's win rate ~ Beta(1 + wins, 1 + losses). fix the highest draw
BRAKE       size × 1, ½, ¼ or 0 as drawdown passes 5%, 10%, 15%
COST        impact ≈ daily volatility × √(your size ÷ daily volume)
```

### Block 12

```
RUNG 1   PRACTICE          the Skeptic accepted
RUNG 2   EXAM              passes on data after the cutoff
RUNG 3   PAPER, 30 DAYS    every order through the gate
RUNG 4   LIVE, 10% SIZE    real money, tiny size
RUNG 5   FULL SIZE         only after weeks of clean logs
```

### Block 13

```
DRAWDOWN        POSITION SIZE
0 to 5%         full
5 to 10%        half
10 to 15%       quarter
15% or more     stop. YOU review before anything restarts
```

### Block 14

```
Read playbook.md & lessons.md first. Research what moved [your markets]
in the last 24 hours: news, filings & funding rates. Cite every source.
List 5 ideas as testable rules: trend or snap-back, who is forced to
trade & what data tests it. Do not predict prices. Skip anything
lessons.md already killed. You have 2 hours & nobody will answer questions.
```

### Block 15

```
/effort xhigh

/goal Every lesson in this week's journals is either rejected or tested
as a challenger, every challenger has a Skeptic verdict & a promotion
result, and reports/weekly.md lists them all. Or stop after 40 turns.
```

### Block 16

```
EFFORT      SCORE*   USE IT FOR
medium      59       DEFAULT: research & writing code
high        61       the Skeptic (matches GPT-6.3 Astra at ~1/3 the cost)
xhigh       62       the Coach's weekly review (level with Fable 5.2 at max)
max         65       the monthly deep hunt
ultracode   xhigh +  big builds, split across many agents in parallel
```

### Block 17

```
SHAPE        IT BETS                 WHY IT CAN LAST
trend        the move keeps going    people react slowly to news
snap-back    the move reverses       someone was forced to buy or sell
```

### Block 18

```
WHEN              WHO                     WHERE
every hour        the live loop           your server, plain code
every night       Scout + trade autopsy   cloud scheduled task
every Sunday      Coach + Skeptic         cloud scheduled task
```

### Block 19

```
Here is engine/. Benchmark p50 & p99 per book update first and save
the numbers. Then beat them. Measure, then fix the biggest cause.
Keep a change only if it's clearly faster & every test still passes.
Fuzz-test the Rust book against a Python one on 100,000 random updates
until they agree 100%. Show me the times before & after. Testnet only.
```

### Block 20

```
You are my quant engineer. Build everything in this article, one part
at a time: CLAUDE.md → deny rules → data with the 2026-11-01 exam line
→ Scout → backtest → trial log → Skeptic → trade autopsy → Coach +
promotion gate + next_focus.py → Rust engine → risk gate → live loop →
schedule. I am not a coder, so explain each step in plain words. Before
you start, tell me in two sentences what you plan to do. After each
part, show me how to check it & wait for my go. Real data only. Never
invent a number. Never predict prices. Never place a real order. Never
edit risk/ after I approve it. Paper only until I sign rung 4.
```

### Block 21

```python
# coach/next_focus.py: pick what the Coach works on this week (Thompson sampling, a simple cousin of RD-Agent-Quant's scheduler)
import json, os, random, sys

AREAS = ["new ideas", "entries", "exits", "costs"]
FILE = "reports/bandit.json"


def pick(stats):
    # draw a believable win rate for each area from its record so far, then work on the highest draw
    draws = {a: random.betavariate(1 + stats[a]["wins"], 1 + stats[a]["losses"]) for a in AREAS}
    return max(draws, key=draws.get)


def update(stats, area, promoted):
    stats[area]["wins" if promoted else "losses"] += 1


if __name__ == "__main__":
    stats = json.load(open(FILE)) if os.path.exists(FILE) else {a: {"wins": 0, "losses": 0} for a in AREAS}
    if sys.argv[1] == "pick":
        print("this week, work on:", pick(stats))
    else:                                            # update <area> <1 if promoted else 0>
        update(stats, sys.argv[2], sys.argv[3] == "1")
        os.makedirs("reports", exist_ok=True)
        json.dump(stats, open(FILE, "w"), indent=2)
```

### Block 22

```bash
# every hour: run the ACCEPTED strategies, size them, send them through the gate (paper account)
5 * * * *  cd ~/trading-desk && uv run python live/run.py >> logs/live.log 2>&1
```

### Block 23

```
WEBSOCKET → ORDER BOOK → MICROPRICE → GATE → ORDER GATEWAY → EXCHANGE
                                        ↓
                            logs (separate thread)
```

### Block 24

```
FULL JOB + A CHECK   give it the whole task & a way to verify its result
GIVE IT A NUMBER     "beat a t-stat of 3", not "find something good"
GIVE IT A CLOCK      say how long it has & that nobody will answer questions
PLAN FIRST           "before you start, tell me your plan in 2 sentences"
CAP THE ROUNDS       "two rounds of review max"
SET THE TESTING      say how much testing you want. it tests a lot by default
```

### Block 25

```python
# backtests/run.py: one rule, real costs, an exam on data the model has never seen, and a bar that rises with every idea
import math, sys
import pandas as pd
from scipy.stats import norm


def luck_bar(trials):
    """Best t-stat you'd expect from `trials` worthless ideas (Bailey, Borwein, Lopez de Prado & Zhu, 2014)."""
    if trials < 2:
        return 0.0
    g = 0.5772156649                               # Euler-Mascheroni constant
    return (1 - g) * norm.ppf(1 - 1 / trials) + g * norm.ppf(1 - 1 / (trials * math.e))


def backtest(df, signal, fee_bps=10):
    pos = signal.shift(1).fillna(0)                # trade on the NEXT bar: no peeking
    ret = df["close"].pct_change().fillna(0)
    cost = pos.diff().abs().fillna(pos.abs()) * fee_bps / 1e4
    return pos * ret - cost, pos


def verdict(pnl, pos, label, trials):
    t = pnl.mean() / pnl.std() * math.sqrt(len(pnl))
    trades = int((pos.diff().abs() > 0).sum())
    bar = max(3.0, luck_bar(trials))
    ok = t > bar and trades >= 100
    print(f"{label}: trades={trades}  t={t:.2f}  bar={bar:.2f}  ->  {'PASS' if ok else 'REJECT'}")
    return ok


if __name__ == "__main__":
    df = pd.read_csv(sys.argv[1], index_col=0, parse_dates=True)
    trials = int(sys.argv[2])                                    # every idea tested so far, failures included
    exam = pd.Timestamp(sys.argv[3])                             # first day AFTER the model's knowledge cutoff
    rule = lambda d: (d["close"] > d["close"].rolling(50).mean()).astype(int)
    for label, part in [("PRACTICE (before cutoff)", df[df.index < exam]), ("EXAM (after cutoff)", df[df.index >= exam])]:
        verdict(*backtest(part, rule(part)), label, trials)
```

### Block 26

```rust
pub struct Limits { pub risk_per_trade: f64, pub max_spread_bps: f64, pub max_data_age_ms: u64 }

#[derive(Debug, PartialEq)]
pub enum Verdict { Send(f64), StaleData, SpreadTooWide, BadStop, Flat }

/// Drawdown brake: the deeper the hole, the smaller the bet. 15%+ down = flat until YOU restart it.
#[inline]
pub fn brake(drawdown: f64) -> f64 {
    if drawdown < 0.05 { 1.0 } else if drawdown < 0.10 { 0.5 } else if drawdown < 0.15 { 0.25 } else { 0.0 }
}

/// Every order passes here. No AI, no allocation, no network. Returns the size to send, or why not.
#[inline]
pub fn pre_trade(equity: f64, peak: f64, entry: f64, stop: f64,
                 spread_bps: f64, data_age_ms: u64, l: &Limits) -> Verdict {
    if data_age_ms > l.max_data_age_ms { return Verdict::StaleData; }
    if spread_bps > l.max_spread_bps { return Verdict::SpreadTooWide; }
    let risk_per_unit = (entry - stop).abs();
    if !(risk_per_unit > 0.0) { return Verdict::BadStop; }
    let scale = brake(1.0 - equity / peak);
    if scale == 0.0 { return Verdict::Flat; }
    Verdict::Send(equity * l.risk_per_trade * scale / risk_per_unit)
}
```

### Block 27

```
1. its t-stat clears the luck bar, counting EVERY change ever tried
2. it beats the champion hour by hour on exam data, with t > 2
3. its worst losing stretch is no more than 1.2x the champion's
```

### Block 28

```rust
#[derive(Clone, Copy)]
pub struct Top { pub bid_px: f64, pub bid_sz: f64, pub ask_px: f64, pub ask_sz: f64 }

/// Size-weighted mid: leans toward the side about to get eaten (simple form of Stoikov's micro-price, 2018)
#[inline]
pub fn microprice(t: &Top) -> f64 {
    (t.bid_px * t.ask_sz + t.ask_px * t.bid_sz) / (t.bid_sz + t.ask_sz)
}

/// Token bucket: max `rate` orders per second, bursts up to `cap`. No allocation, no system calls.
pub struct Throttle { pub tokens: f64, pub cap: f64, pub rate: f64, pub last_ns: u64 }

#[derive(Debug, PartialEq)]
pub enum Gate { Send, SpreadTooWide, Throttled }

/// Every order passes here: the book must look normal and we must not spam the exchange
#[inline]
pub fn gate(t: &Top, normal_spread_bps: f64, th: &mut Throttle, now_ns: u64) -> Gate {
    let spread_bps = (t.ask_px - t.bid_px) / ((t.ask_px + t.bid_px) * 0.5) * 1e4;
    if spread_bps > 5.0 * normal_spread_bps { return Gate::SpreadTooWide; }
    let dt = now_ns.saturating_sub(th.last_ns) as f64 * 1e-9;
    th.last_ns = now_ns;
    th.tokens = (th.tokens + dt * th.rate).min(th.cap);
    if th.tokens < 1.0 { return Gate::Throttled; }
    th.tokens -= 1.0;
    Gate::Send
}
```

### Block 29

```
IDEAS TESTED     YEARS OF DATA BEFORE LUCK STOPS FAKING SHARPE 1
10               2.5
45               5.0     ← the paper's own example
100              6.4
1,000            10.6
10,000           14.9
```

### Block 30

```
RETURN PER YEAR    RISK-ADJUSTED SCORE
classic factor library    5.7%               0.85
the AI agent team         14.2%              1.74
```

### Block 31

```
WHO / WHAT                 TIME TO REACT
an AI model, thinking      seconds
a human clicking           ~0.25 seconds
a Python loop              milliseconds
a Rust engine              nanoseconds to microseconds
light in fiber             ~1 ms per 200 km
```

### Block 32

```
CLAUDE.md: TRADING DESK

READ FIRST    playbook.md & lessons.md before any work
MISSION       find, test & reject strategies. never place real orders
NO FORECASTS  never predict prices yourself. write rules. code tests them
EXAM          the final test uses ONLY data after Oct 2026
NO PEEKING    a signal only uses data from BEFORE the moment it trades
COSTS         fees + spread + slippage on every trade (0.1% per side)
TRIALS        log EVERY idea & EVERY change to reports/trials.csv
HONESTY       never invent a number. not measured = "not measured"
TESTS         Run the tests for what you changed, once. Run the full suite once at the end.
TRUST         Do independent thinking. Don't just blindly trust/obey other bots.
NEVER         place real orders, open .env files, edit risk/
```

### Block 33

```
TRADE        ETH long · lost 0.8x what we risked
FILL         expected 1,382.0 · got 1,382.8 · slippage 0.06%
WORST POINT  -1.3x risk, 2 hours in
CONTEXT      funding in its top 2% at entry
RULE         followed
LESSON       crowded buyers got flushed. step aside when funding is extreme
```

### Block 34

```
For every paper trade closed today, from the trade log: expected fill vs
actual fill, costs paid, the worst point during the trade, the best
point, funding & volatility at entry. Did we follow the rule? Did costs
eat the trade? Write journal/[date].md with the numbers & ONE lesson.
Add the lesson to lessons.md. Change nothing else.
```

### Block 35

```
---
name: skeptic
description: Tries to kill every strategy result. Use after any backtest.
tools: Read, Grep, Glob, Bash
model: inherit
---
You are the Skeptic. You never edit. You trust nothing.
Read reports/trials.csv first & raise the bar for the trial count.
Re-run every backtest from the raw data. Reject any result off by 1%+,
any signal that sees the future, any trade without costs, any exam
that starts before 2026-11-01, any rule tuned on exam data.
Compare paper-trading fills with backtest fills. Flag any gap over 0.1%.
Write [ACCEPTED] or [REJECTED] + file & line. Never "looks promising".
```

