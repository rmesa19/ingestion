# Text in images and videos

Source material only. All 33 images were viewed and their text transcribed. Videos were sampled at one frame per second, with selected frames viewed directly; timestamps are seconds from the start. OCR sections are automatic readings and may contain recognition errors. Repeated and continuously changing chart, order-book and market-trade ticks are not listed individually.

## post-media/post-video-01.mp4

[video 1 of 1 attached to post]

Label: **backtest**. The P&L panel reads "start $115.40 · backtest", and the first log line reads "8:26 AM Ready — Backtest on Coinbase prices, start $115.40". The words "backtest" are small; there is no large SIMULATION banner.

Animated trading dashboard titled "Grok Bot", with tabs Trade, Markets, Orders and Risk, status "Scanning", and tickers XLM-USD, UNI-USD and HBAR-USD. Below are total P&L and an equity curve, a candlestick chart labeled "Coinbase" with intervals 1m, 3m, 5m, 15m, 30m, 1h or 4h and "Indicators", an order-book depth display with Bids and Asks, a Market trades table (Price, Size, Time), and a "Grok Bot log" panel marked "3 coins, 4 rules". Order-book and market-trade numbers change continuously.

Start (0s):
~~~text
Grok Bot | Trade | Markets | Orders | Risk
Scanning | Dec 27, 11:51:50 AM ET
XLM-USD 0.11478 | UNI-USD 4.587 | HBAR-USD 0.04732
Balance $114.48
Total P&L since Dec 27
start $115.40 · backtest
−$0.92
Return −0.8%
Trades 0, 0 won
Best trade $0.00
Open P&L −$0.92
8:28 AM Coins — XLM, UNI, HBAR
8:27 AM Risk — Stop 1.5%, take profit 2.2%, 20x, one trade at a time
8:27 AM Rules — Close outside the 15 min range, volume 2.5x, BTC not against
8:26 AM Ready — Backtest on Coinbase prices, start $115.40
~~~

End (39s):
~~~text
Grok Bot — now
HBAR short hit take profit +$2,209.47 | Balance $7,418.33
Total P&L since Dec 27
start $115.40 · backtest
+$7,302.93
Return +6,328.4%
Trades 18, 15 won
Best trade +$2,209.47
Open P&L $0.00
HBAR-USD $0.04294
No open position
12:34 PM Take profit — Closed at 0.04276, balance $7,418.33 +$2,209.47
10:21 AM Short — 2,382,826 HBAR at 0.04372, stop 0.04438
10:20 AM Signal — Broke the low on 6.9x volume, BTC −0.29% in 5 min
10:18 AM Scan — Price is close to the 15 min low, 0.04397
~~~

### Log entries read by OCR

One frame per second was sampled. Icons that mark coins may appear as stray characters. The author describes the large UNI stop as happening "right before midnight on December 30"; the video log shows it at 11:26 PM.

~~~text
00s | 11:30AMShort — 20,109 XLM at 0.11478, stop 0.11650
00s | 11:29AM Signal — Broke the low on 2.8x volume, BTC -0.14% in 5 min
00s | 11:27AMScan — Price is close to the 15 min low, 0.11481
00s | 8:28AMCoins — XLM, UNI, HBAR
00s | 8:27 AMRisk — Stop 1.5%, take profit 2.2%, 20x, one trade at a time
00s | 8:27 AMRules — Close outside the 15 min range, volume 2.5x, BTC not against
00s | 8:26AMReady — Backtest on Coinbase prices, start $115.40
02s | 9:11PMTake profit — Closed at 0.11225, balance $164.35 +$48.95
03s | 9:33PMShort — 29,320 XLM at 0.11211, stop 0.11379
04s | 6:55AMTake profit — Closed at 0.10964, balance $234.06 +$69.71
05s | 7:08AMLong — 104,423 HBAR at 0.04483, stop 0.04416
05s | 7:05AM Scan F)) Price is close to the 15 min high, 0.04482
07s | 8:16 PMLong — 1,429 UN at 4.664, stop 4.594
07s | 8:11PMTake profit — Closed at 0.04582, balance $333.26 +$99.20
09s | 10:41PMLong — 1,971 UNI at 4.816, stop 4.743
09s | 10:40PMSignal — Broke the high on 10.7x volume, BTC +0.09% in 5 min
09s | 10:35PMTake profit — Closed at 4.767, balance $474.51 +$141.25
11s | 11:58PMStop — Closed at 4.743, balance $324.62 -$149.89
12s | 10:38PMScan — Price se to the 15 min high, 4.801
13s | 5:47 AMShort — 204,159 HBAR at 0.04529, stop 0.04597
15s | 11:17PMLong — 2,910 UNI at 4.525, stop 4.457
15s | 10:54PMTake profit — Closed at 0.04429, balance $658.42 +$196.10
17s | 1:06 AMLong — 4,038 UNI at 4.644, stop 4.574
19s | 9:17AMLong — 240,890 XLM at 0.11082, stop 0.10916
19s | 9:15AMTake profit — Closed at 4.746, balance $1,334.81 +$397.33
21s | 10:36 AMShort — 167,471 XLM at 0.10905, stop 0.11069
21s | 10:14AMStop — Closed at 0.10916, balance $913.17 -$421.64
23s | 1:23 PMLong — 5,513 UN/ at 4.718, stop 4.647
24s | 4:33 PMLong — 7,670 UNI at 4.828, stop 4.756
24s | 4:30PMTake profit — Closed at 4.821, balance $1,851.70 +$551.19
25s | 5:11PMTake profit — Closed at 4.934, balance $2,636.49 +$784.79
26s | 6:17PMLong — 1,172,035 HBAR at 0.04499, stop 0.04432
28s | 8:01PMLong — 14,884 UNI at 5.044, stop 4.969
28s | 7:55PMTake profit — Closed at 0.04598, balance $3,753.90 +$1,117.41
30s | 11:30PMShort — 1,115,119 HBAR at 0.04606, stop 0.04675
30s | 11:26PMStop — Closed at 4.969, balance $2,568.12 -$1,185.78
32s | 5:23 AMTake profit — Closed at 0.04505, balance $3,657.45 +$1,089.33
33s | 5:26 AM Short — 1,626,258 HBAR at 0.04498, stop 0.04565
35s | 10:21AM Shor FQ 2,382,826 HBAR at 0.04372, stop 0.04438
35s | 10:18AMTake profit — Closed at 0.04399, balance $5,208.86 +$1,551.40
39s | 12:34PM Take profit — Closed at 0.04276, balance $7,418.33 +$2,209.47
~~~

## post-media/quoted-article-cover.jpg

[cover image of article quoted in post]

~~~text
Illustrated cover showing five robot-like figures at a desk facing a hooded person.
24/7 TRADING TEAM
GROK + ASTRA + OPUS
FULL GUIDE 2027
SCOUT | DOUBT | SIZE | EXIT | DIARY
~~~

## post-media/quoted-article-01.jpg

[image 1 embedded in article quoted in post]

~~~text
One trade has to get past all five
SCOUT — finds the setup
DOUBT — looks for a reason to say no
SIZE — turns it into a dollar amount
EXIT — moves the stop, closes the trade
DIARY — writes it all down
Change one text file and they switch from crypto to stocks.
~~~

## post-media/quoted-article-02.jpg

[image 2 embedded in article quoted in post]

~~~text
Lock the money first
In Grok Bot: Settings, General, under Bot
Auto Review (enabled)
When Grok Bot wants to:
place an order, sign a transaction or send money
It should:
Allow automatically | Ask first (highlighted)
Add Rule
redrawn from the Grok Bot settings labels
~~~

## post-media/quoted-article-03.jpg

[image 3 embedded in article quoted in post]

~~~text
Pick the card you trade
MARKET CARD — 5 min candles — 24/7 — MEMECOINS
MARKET CARD — 1 h candles — BTC ETH SOL — FUTURES
MARKET CARD — daily candles — US market — STOCKS

MEMECOINS | FUTURES | STOCKS
Coins 1 hour to 30 days old | BTC, ETH, SOL | Large US companies, long
$50K+ in the pool | Long or short, 1h candles | Daily candles
Position: 1% of account | Lose 1% if the stop hits | Lose 1% if the stop hits
Count all of it as lost | Max position: 3x account | Max position: 20%
~~~

## post-media/quoted-article-04.jpg

[image 4 embedded in article quoted in post]

~~~text
How a trade sounds in the group
DESK — 5 bots
SCOUT: SOL short. Closed at 70.50, under the 20-hour low of 71.27. Volume 6.1x.
DOUBT: Funding is fine, no Fed or CPI in the next 2 hours. I can't find a reason to say no. GO.
SIZE: Stop 71.76, that's 1.8% away. Risking $100 of $10,000, so $5,617 on paper.
EXIT: Closed at 64.23. The stop followed the price down from 71.76.
DIARY: +$493 on paper, 4.9x what was at risk. Every rule was kept.
example chat, prices from real SOL candles, December 3
~~~

## post-media/quoted-article-05.jpg

[image 5 embedded in article quoted in post]

~~~text
Same $100 at risk, three positions
$10,000 account. Pink is all you lose when you are wrong.
Memecoins — can go to zero, so all of it is the risk — $100
Stocks — stop 5% away — $2,000
Futures — stop 1.25% away — $8,000
position = risk ÷ distance to the stop
~~~

## post-media/quoted-article-06.jpg

[image 6 embedded in article quoted in post]

~~~text
Same 304 trades, different size
BTC, ETH, SOL futures, last 180 days, $10,000 start
$9,605 — risk 1% a trade
$2,666 — risk 5% a trade
$0.32 — 10x every trade
Vertical axis: $10K, $5K, $0
Horizontal axis: Aug, Sep, Oct, Nov, Dec
hourly Hyperliquid candles, fees and slippage in, funding not
~~~

## post-media/quoted-article-07.jpg

[image 7 embedded in article quoted in post]

~~~text
One trade, five bots
SOL short, December 3. A good one: two out of three lost.
SCOUT: broke $71.27, the 20-hour low, on 6.1x volume
DOUBT: funding fine, no reason to say no
SIZE: stop 1.8% away, risk $100, so a $5,617 short
EXIT: trailed the stop down, out at $64.23 in 14 hours
DIARY: +$493, 4.9x the risk
real 1h candles, rules run as plain code, no real order
~~~

## post-media/quoted-article-08.jpg

[image 8 embedded in article quoted in post]

~~~text
303 coins in, 6 left
One line is one real Solana coin.
216 under $50K in the pool
8 less than an hour old
37 too quiet
29 older than 30 days
4 unlocked, top-heavy or dumping
3 looked perfect, holders were linked
6 worth a look
GeckoTerminal + Rugcheck, Dec 31
~~~

## post-media/embedded-2132911701800477158-video.mp4

[video 1 of 1 attached to post embedded in article quoted in post]

Label: **demo**. The portfolio panel reads "start 42.18 USDT · demo". The accompanying post also says the repository only trades on paper. There is no large SIMULATION banner.

~~~text
Grok Bot Advanced | Markets | Trade | Copy | Earn
4 rules | UTC
AVAX-PERP | SUI-PERP | LINK-PERP
grok scanning · volume / levels
Portfolio — 46h · since Dec 10 11:58 UTC — start 42.18 USDT · demo
Total P&L
Unrealized | Best trade | Peak
Trades | Win rate | ROI
Order Book | Depth | Market Trades | Grok Bot log | 3 coins
12:16 RISK stop 1.5% · lev 20x
Positions | Open Orders | Trade History | Transaction History
Symbol | Size | Entry | Mark | Liq. | Margin | PNL (ROE %) | Exit / SL
~~~

Middle (19s):
~~~text
Balance 549.70 USDT
SUI-PERP 0.5751
SL 0.5834
SHORT 19,483 · 0.5748 · −5.75 USDT
EXIT 0.5672
Total P&L +507.52 USDT
wallet 549.70 · +1,203.24% net
Trades 17 · 17W 0L
SUI-PERP 20x — −19,483 SUI
~~~

End (39s):
~~~text
Balance 6,151.65 USDT
UTC 09:47:07
Total P&L +6,109.47 USDT
wallet 6,151.65 · +14,484.28% net
Best trade +$1,589 | Peak +$6,109
Trades 35 · 34W 1L
ROI +14,484.3%
closed SUI-PERP short · exit 0.5794 · +631.34 USDT · bot scanning SUI-PERP
~~~

### Log entries read by OCR

One frame per second was sampled.

~~~text
00s | Grok Bot log @ 3 coins
00s | 12:16 RISK stop 1.5% - lev 20x
00s | 12:16 SCAN avax : link - sui
00s | 12:19 SCAN link lid 7.387
01s | 12:23 SIGNAL 4.6x volume - btc ok
01s | 12:24 LONG 114 LINK @ 7.396
01s | 13:30 EXIT LINK +$14.95 ;
01s | 14:24 SCAN link floor 7.379
02s | 14:29 SHORT 155 LINK @7.360
02s | 15:07 EXIT LINK +$18.50
02s | 15:54 SCAN sui floor 0.5914
03s | 15:59 SHORT 2,564 SUI @ 0.5898
04s | 16:02 EXIT SUI +$2.64 |
04s | 16:49 SCAN avax lid 5.685
05s | 16:54 LONG 275 AVAX @ 5.690
05s | 18:10 EXIT AVAX +$6.17 }
05s | 18:26 SHORT 231 LINK @7.326
06s | 18:40 EXIT LINK +$8.10
06s | 18:39 SCAN sui lid 0.5885
07s | 18:44 LONG 3,144 SUI @ 0.5887
07s | 19:51 EXIT SUI +$0.40
07s | 20:21 SCAN sui floor 0.5860
08s | 20:26 SHORT 3,177SUI@0.5851
08s | 22:11 EXIT SUI +$22.99
08s | 22:32 SCAN avax floor 5.627
09s | 22:37 SHORT 412 AVAX @5.621
09s | 23:00 EXIT AVAX +$36.93
10s | 23:32 SHORT 426 LINK @7.176
10s | 00:32 EXIT LINK +$6.08
10s | 00:38 SCAN link lid 7.215
11s | 00:43 LONG 441 LINK @ 7.216
11s | 01:02 EXIT LINK +$21.24 :
11s | 01:46 SCAN sui floor 0.5755
12s | 01:51 SHORT 6,268 SUI@ 0.5749
13s | 03:01 EXIT SUI +$36.62
13s | 03:00 SCAN link floor 7.131
14s | 03:05 SHORT  608LINK @7.129
14s | 03:53 EXIT LINK +$29.39 |
14s | 04:09 SCAN sui lid 0.5777
15s | 04:14 LONG 8,504 SUI @ 0.5790
15s | 04:38 SCAN avax floor 5.644
16s | 04:43 SHORT 883 AVAX @ 5.640
16s | 06:20 EXIT AVAX +$79.06
16s | 07:03 SCAN sui floor 0.5711
17s | 07:07 SIGNAL  2.9x volume - btc ok
17s | 07:08 SHORT 11,492 SUI@0.5710
17s | 07:48 EXIT SUI +$82.13
17s | 08:23 SCAN sui lid 0.5676
18s | 08:28 LONG 14,442 SUI @ 0.5681
18s | 10:25 EXIT SUI +$103.15
19s | 10:48 LONG 1,826 AVAX @ 5.623
19s | 11:19 EXIT AVAX +$46.54
19s | 12:28 SCAN sui floor 0.5748
20s | 12:33 SHORT 19,483 SUI @ 0.5748
21s | 14:32 EXIT SUI +$139.17
21s | 14:31 SCAN link floor 6.994
22s | 14:36 SHORT 1,999 LINK @ 6.994
23s | 15:24 LONG 3,110 AVAX @ 5.594
23s | 15:55 EXIT AVAX +$216.14
24s | 16:48 SHORT 38,174SUI@0.5690
24s | 16:51 EXIT SUI +$1.72
24s | 16:54 SCAN sui lid 0.5726
25s | 16:59 LONG 37,994 SUI @ 0.5726
25s | 18:30 EXIT SUI +$396.57
26s | 18:57 SHORT 5,233 AVAX @ 5.673
26s | 20:17 EXIT AVAX +$269.42 y
27s | 21:01 SHORT 61,170 SUI @ 0.5734
27s | "21:01 EXIT SUI -$9.70
28s | 21:10 LONG 6,162 AVAX @ 5.661
28s | 21:14 EXIT AVAX +$76.80
29s | 22:10 SHORT 63,367 SUI @ 0.5747
30s | 22:12 EXIT SUI +$40.60
31s | 22:29 LONG 6,587 AVAX @ 5.652
31s | 00:08 EXIT AVAX +$747.16
31s | 00:46 SCAN link floor 7.205
31s | 00:51 SHORT 7,245 LINK @ 7.201
32s | 01:16 EXIT LINK +$9.00
33s | 01:24 LONG 7,241 LINK @ 7.230
34s | 02:09 SHORT 95,621 SUI @0.5781
34s | 02:20 EXIT SUI +$118.40
35s | Ean scan sui lid 0.5790
35s | 02:45 LONG = 99,528 SUI @ 0.5792
36s | 04:10 LONG 9,570 LINK @ 7.258
36s | 04:45 EXIT LINK +$269.68
37s | 04:47 LONG 12,789 AVAX @ 5.853
38s | 04:52 EXIT AVAX +$1,589.20
39s | 05:47 SHORT 182,471 SUI @ 0.5844
39s | 07:30 EXIT SUI +$188.51
39s | 07:56 SCAN sui floor 0.5834
39s | 08:00 SIGNAL 5.9x volume · btc ok
39s | 08:01 SHORT 189,311 SUI @ 0.5832
39s | 09:45 EXIT SUI +$631.34
~~~

## post-media/nested-2129949943808893283-article-cover.jpg

[cover image of article quoted by post embedded in article quoted in post]

Cover illustration showing a mock trading-desk chat.
~~~text
TRADING WITH GROK · FROM ZERO TO A 7-BOT DESK
EVERYTHING YOU NEED TO TRADE WITH GROK.
100% FREE · NO COURSE · EVERY PROMPT INSIDE ↓
$75 → $8,640
ONE NIGHT · 115X

TRADING DESK | 7 bots
TRADING DESK
SCOPE
RUG CHECK
DEV WATCH
SKEPTIC
WHALES
ENTRY

anything worth buying tonight?
SCOPE: Scanned 3,268 new memecoins. 3,238 were traps. 3 look clean 👀
WHALES: SOL volume is 2x its average. Smart wallets are buying. Alert set.
EXIT GUARD: Took profit on $ZORP: +1,740%.
YOUR AI TRADING TEAM FOR FREE
~~~

## post-media/nested-2129949943808893283-article-01.jpg

[image 1 embedded in article quoted by post embedded in article quoted in post]

Article caption: Step 1 · recreated from the Grok Bot app
~~~text
STEP 1 · CREATE A BOT
Search
Create your first Bot
SCOPE
Name
SCOPE
Get started
1. pick a color + shape
2. name it after its job
3. Get started
~~~

## post-media/nested-2129949943808893283-article-02.jpg

[image 2 embedded in article quoted by post embedded in article quoted in post]

Article caption: Step 2 · the bot repeats the job back and saves it
~~~text
STEP 2 · GIVE IT ITS JOB IN THE FIRST MESSAGE
SCOPE
front door · scans every 5 min
1. paste the prompt as your first message

User: You are SCOPE, the front door of my memecoin desk.

Every 5 minutes, look at the newest Solana pairs on
DexScreener and the newest launches on pump.fun.
Let a coin in only if ALL of these are true:
- it's at least 8 minutes old
- liquidity is at least $25,000
- it had at least 120 trades in the last hour

Remember all of this as your job.

SCOPE: Got it. I'm the front door of your desk. Every 5 minutes I'll scan new Solana pairs, let in only coins that are 8+ minutes old with $25k+ liquidity and 120+ trades an hour, and pass them to RUG CHECK. I'll never touch money.
✓ Saved to memory
2. it repeats the job back and saves it
Message SCOPE...
~~~

## post-media/nested-2129949943808893283-article-03.jpg

[image 3 embedded in article quoted by post embedded in article quoted in post]

Article caption: Step 4 · a routine lives in the bot's Details tab
~~~text
STEP 4 · PUT IT ON A SCHEDULE
Sidebar:
SCOPE — front door · scans every 5 min
RUG CHECK — gate 1 · contract checks
DEV WATCH — gate 2 · watches the dev
SKEPTIC — gate 3 · reads X
WHALES — gate 4 · follows the money
ENTRY — end of the belt · paper buys
EXIT GUARD — watches open positions

SCOPE
Chat | Details
every 5 minutes, run your scan.
1. ask in plain words
Done. I'll scan new Solana pairs every 5 minutes and pass anything that gets in to RUG CHECK. You can test it now from Details.
Routine created · every 5 minutes
2. it shows up in Details →
3. press Test to run it now →

Routines
Run the scan (enabled)
Instruction
Scan new Solana pairs and pass coins to RUG CHECK
When to run
Every 5 minutes
Test | Edit | Pause
Morning report
Every day at 07:00 · owned by ENTRY
~~~

## post-media/nested-2129949943808893283-article-04.jpg

[image 4 embedded in article quoted by post embedded in article quoted in post]

Article caption: Step 5 · three Ask first rules
~~~text
STEP 5 · NOTHING TOUCHES MONEY WITHOUT YOUR CLICK
Search
Settings
General
Bot
Notifications
Connected apps
Vault
Account
1. Settings → General
General
BOT
Auto-review (enabled)
Bots follow your rules before acting
2. turn on Auto-review ↓
Custom rules
Ask first — Ask first before connecting any wallet, signing, swapping or sending anything.
Ask first — Ask first before changing anything in /desk/wallets.txt.
Ask first — Ask first before running any script except watch.py.
+ Add rule
3. three Ask first rules
~~~

## post-media/nested-2129949943808893283-article-05.jpg

[image 5 embedded in article quoted by post embedded in article quoted in post]

Article caption: Step 6 · the bot pauses: Allow, Not now or Edit rule
~~~text
STEP 6 · WHAT A REAL BUY LOOKS LIKE: YOU SIGN
Sidebar:
SCOPE — front door · scans every 5 min
RUG CHECK — gate 1 · contract checks
DEV WATCH — gate 2 · watches the dev
SKEPTIC — gate 3 · reads X
WHALES — gate 4 · follows the money
ENTRY — end of the belt · paper buys
EXIT GUARD — watches open positions

ENTRY
Live mode is on. All four gates said GO on $ZORP. I want to buy $25.
Paused by your rule · Ask first
ENTRY wants to swap $25 → $ZORP
Rule: ask first before connecting any wallet, signing, swapping or sending anything.
Allow | Not now | Edit rule
the bot stops and waits for you
Allow · Not now · Edit rule
Message ENTRY...
~~~

## post-media/nested-2129949943808893283-article-06.jpg

[image 6 embedded in article quoted by post embedded in article quoted in post]

~~~text
Article caption: F-01 · one night on the belt: 3,268 coins in, 30 bought
99% of new coins never reach your wallet.
one night on the belt · each layer is one bot and one way you'd have lost money
3,268 NEW COINS IN
SCOPE — stops dead volume — −2,837 — 431 left
RUG CHECK — stops can't sell — −285 — 146 left
DEV WATCH — stops dev dump — −72 — 74 left
SKEPTIC — stops fake hype — −23 — 51 left
WHALES — stops bundles — −13 — 38 left
ENTRY — stops all-in size — −8 — 30 left
then EXIT GUARD watches every one
30 bought on paper
24 green · 6 red
~~~

## post-media/nested-2129949943808893283-article-07.jpg

[image 7 embedded in article quoted by post embedded in article quoted in post]

~~~text
Article caption: Step 3 · the six gate bots in one group
STEP 3 · PUT THE SIX GATE BOTS IN ONE GROUP
Search
Sidebar:
SCOPE — front door · scans every 5 min
RUG CHECK — gate 1 · contract checks
DEV WATCH — gate 2 · watches the dev
SKEPTIC — gate 3 · reads X
WHALES — gate 4 · follows the money
ENTRY — end of the belt · paper buys
EXIT GUARD — watches open positions

New group chat
1. New chat · ⌘⇧N
To: SCOPE, RUG CHECK, DEV WATCH, SKEPTIC, WHALES, ENTRY
2. add 2 to 6 bots
Group name
BELT
3. name it BELT
Group created with 6 bots. Tell us the shared goal and who owns the next step.
4. tell them the goal
This is our memecoin desk. Coins move by handoff: SCOPE → RUG CHECK → DEV WATCH → SKEPTIC → WHALES → ENTRY.
~~~

## post-media/nested-2129949943808893283-article-08.jpg

[image 8 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 1 / 7 · CLASS: SCOUT
THE FRONT DOOR
SCOPE
Lets in only coins that people actually trade.
"Too young. Too thin. Too quiet. Not getting in."
STATS
SPEED 10/10
PICKINESS 8/10
KILLS TONIGHT 10/10
PATIENCE 6/10
ABILITIES
01 Age check — younger than 8 minutes → stays outside
02 Liquidity floor — under $25,000 in the pool → stays outside
03 Activity check — fewer than 120 trades an hour → stays outside
ULTIMATE
THE DOOR: 87% of coins never get in
Stops: coins nobody trades
~~~

## post-media/nested-2129949943808893283-article-09.jpg

[image 9 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 2 / 7 · CLASS: GUARDIAN
GATE 1 OF THE BELT
RUG CHECK
Reads the contract. Only deals in facts.
"If you can't sell it, you don't own it."
STATS
ARMOR 10/10
ACCURACY 9/10
KILLS TONIGHT 7/10
MERCY 1/10
ABILITIES
01 Mint & freeze scan — someone can still mint or freeze → NO-GO
02 LP lock check — under 95% of liquidity locked → NO-GO
03 Sell test — zero sells or sell tax above 10% → NO-GO
ULTIMATE
HONEYPOT DETECTOR: green chart, no sells, no entry
Stops: coins you can't sell
~~~

## post-media/nested-2129949943808893283-article-10.jpg

[image 10 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 3 / 7 · CLASS: WATCHER
GATE 2 OF THE BELT
DEV WATCH
Checks the dev before you buy. Never stops watching after.
"You see a chart. I see who's holding the trigger."
STATS
SPEED 9/10
PARANOIA 10/10
KILLS TONIGHT 6/10
SAVES 8/10
ABILITIES
01 Background check — dev + wallets he funded hold over 4% → NO-GO
02 Exchange alarm — dev moves tokens to an exchange or a fresh wallet → NO-GO
03 Serial launcher — 3+ dead coins from the same dev this week → NO-GO
ULTIMATE
DEV MOVING → instant exit, no questions
Stops: the dev selling on you
~~~

## post-media/nested-2129949943808893283-article-11.jpg

[image 11 embedded in article quoted by post embedded in article quoted in post]

~~~text
Article caption: BLORB, 01:56: the dev moved 24%, we were out at −3.4%
LOSS #3 · DEV WATCH
THE NIGHT DESK
The dev sold at 01:56.
We were already out.
$BLORB · dev wallet moved 24% of the supply to an exchange · humans awake: 0
$BLORB · PRICE
01:56 · dev → exchange 24%
we sell: −3.4%
02:02 · six minutes later
−95%
Time axis: 01:15, 01:30, 01:45, 02:00, 02:15
~~~

## post-media/nested-2129949943808893283-article-12.jpg

[image 12 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 4 / 7 · CLASS: DETECTIVE
GATE 3 OF THE BELT
SKEPTIC
Paid to kill trades. Gets nothing for finding them.
"Forty accounts isn't a community. It's one guy."
STATS
DOUBT 10/10
READING SPEED 8/10
KILLS TONIGHT 5/10
TRUST 1/10
ABILITIES
01 Account age scan — most posts from accounts under 30 days → NO-GO
02 Copy-paste detector — 5+ posts with almost the same text → NO-GO
03 Copycat hunter — another mint pushed under the same ticker → NO-GO
ULTIMATE
3 REAL PEOPLE RULE: names them, or it's a NO
Stops: fake hype on X
~~~

## post-media/nested-2129949943808893283-article-13.jpg

[image 13 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 5 / 7 · CLASS: TRACKER
GATE 4 OF THE BELT
WHALES
Follows the money behind every holder list.
"Twenty wallets. One wallet behind them."
STATS
VISION 9/10
MEMORY 8/10
KILLS TONIGHT 4/10
HOMEWORK 10/10
ABILITIES
01 Bundle finder — wallets funded from one source hold over 15% → NO-GO
02 Top-10 check — the top 10 holders own over 25% → NO-GO
03 Smart money — fewer than 2 wallets from your list inside → NO-GO
ULTIMATE
SMART EXIT: your wallet sells → NO-GO instantly
Stops: twenty buyers that are one person
~~~

## post-media/nested-2129949943808893283-article-14.jpg

[image 14 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 6 / 7 · CLASS: BANKER
THE END OF THE BELT
ENTRY
The only bot that can say BUY. Its rules are about you.
"$25. Every time. No heroes."
STATS
DISCIPLINE 10/10
GREED 0/10
BUYS TONIGHT 6/10
CALM 10/10
ABILITIES
01 Fixed size — always $25, a win never makes it bigger
02 Max 3 open — never more than 3 positions at once
03 Daily stop — paper losses over $40 → done until tomorrow
ULTIMATE
LATE FILTER: already +250% in an hour → skip
Stops: going all in after a win
~~~

## post-media/nested-2129949943808893283-article-15.jpg

[image 15 embedded in article quoted by post embedded in article quoted in post]

~~~text
Character card
CHARACTER 7 / 7 · CLASS: BODYGUARD
WATCHES WHAT YOU HOLD
EXIT GUARD
Only cares about coins you already own. Checks every 10 seconds.
"I leave while you're still green."
STATS
REACTION 10/10
NERVES 10/10
EXITS TONIGHT 8/10
EGO 0/10
ABILITIES
01 Pool drain alarm — liquidity down 20% since entry → close
02 Stampede alarm — sells beat buys 4 to 1 → close
03 Hard stop — price 20% below entry → close
ULTIMATE
TRAILING ESCAPE: +100% → stop to entry, then −35% from the peak
Stops: riding a win back to zero
~~~

## post-media/nested-2129949943808893283-article-16.jpg

[image 16 embedded in article quoted by post embedded in article quoted in post]

~~~text
Article caption: ZORP: stop moves to entry at +100%, then follows the peak down 35%
LOSS #7 · EXIT GUARD
THE NIGHT DESK
Up 4x and holding?
The bot leaves while you're green.
$ZORP · one $25 paper ticket → 4 hours → nobody touched anything
$ZORP · PRICE
entry 01:15 · $25
02:08 · +100% → stop moves to entry
trailing stop · −35% from the peak
+1,740%
05:23 · closed by EXIT GUARD
Time axis: 01:15, 02:15, 03:15, 04:15, 05:23
~~~

## post-media/nested-2129658587316195613-video.mp4

[video attached to post embedded in article quoted by post embedded in article quoted in post]

Label: **paper desk**. The equity panel reads "start $75 · paper desk · 5 agents". The interface also shows a green "LIVE" indicator, which sits alongside that paper-desk label. No separate SIMULATION banner was seen.

Animated "conveyor belt" dashboard in a window titled "grok-bot / night-desk / belt". Coins pass through successive gates while equity, positions and a log update.

~~~text
grok-bot / night-desk / belt
> grok-bot desk --budget 75 --agents 5 --mode belt --until 06:40
LIVE
EQUITY
$320 → $1,280 → $3,900 → $8,640
start $75 · paper desk · 5 agents
BELT
IN | SCOPE (volume) | RUG CHECK (mint·LP·sell) | DEV WATCH (dev bag) | WHALES (smart $) | ENTRY (size·stop) | BOUGHT (30 max)
POSITIONS
LOG — tail -f desk.log
SCANNED | BOUGHT | GREEN / RED | BEST | OFF → RUGGED
Timeline: 22:30 — 01:56 — 05:23 — 06:40
thrown off ... · later rugged: ...
~~~

Middle (19s):
~~~text
02:07:37
$1,467.93 — 19.6x — +$1,392.93 since 22:30
BELT — 1,512 on belt · 13 bought
IN 1,512 | SCOPE 199 | RUG CHECK 68 | DEV WATCH 34 | WHALES 18 | ENTRY 13 | BOUGHT 13
thrown off: 1,494 · later rugged: 7
POSITIONS — 2 open
$ZORP 52m +135.2%
$YUMI 18m +23.8%
01:55:37 DEV — $BLORB dev → exchange 24%
01:55:58 SELL — $BLORB −3.4% · forced exit
01:56:28 OFF — sell test failed
02:01:58 RUG — $BLORB −95% · we were out
02:03:44 OFF — top10 > 64%
SCANNED 1,512 | BOUGHT 13 | GREEN / RED 8 / 3 | BEST $ZORP +135.2% | OFF → RUGGED 7
~~~

End (44s):
~~~text
06:40:00
$8,640.18 — 115.2x
BELT — 3,268 on belt · 30 bought
IN 3,268 | SCOPE 431 | RUG CHECK 146 | DEV WATCH 74 | WHALES 38 | ENTRY 30 | BOUGHT 30
thrown off: 3,238 · later rugged: 16
POSITIONS — 0 open
SCANNED 3,268 | BOUGHT 30 | GREEN / RED 24 / 6 | BEST $ZORP +1,740% | OFF → RUGGED 16
~~~

### Log entries read by OCR

One frame per second was sampled.

~~~text
00s | 21:59:46 OFF dev sold 8%
01s | 22:24:41 OFF dev holds 12%
01s | 22:31:20 OFF LP unlocked
02s | 22:41:21 OFF snipers 31%
02s | 22:47:31 OFF dev sold 8%
03s | 22:51:46 BUY  $TUNA - passed 5/5
03s | 23:00:51 RUG $HONKY -90% - thrown off
04s | 23:06:17 BUY $GLOOP - passed 5/5
05s | 23:22:37 BUY $BIBO - passed 5/5
05s | 23:26:15 RUG $MEEP -91% - thrown off
06s | 23:31:42 SELL $TUNA +148.0%
07s | 23:45:22 OFF <40 holders
07s | 23:49:51 RUG $SPIT -92% - thrown off
08s | 23:51:40 BUY  $KRILL - passed 5/5
08s | 23:58:55 SELL $BIBO +87.0%
09s | 00:04:22 SELL $MUUMU +59.0%
09s | 00:11:37 BUY $PONKO - passed 5/5
09s | 00:12:27 OFF dev holds 12%
10s | 00:17:04 RUG $VEXO -93% - thrown off
11s | 00:27:57 BUY $DOBBY - passed 5/5
11s | 00:33:24 SELL $PONKO +31.0%
12s | 00:34:12 OFF top10 = 64%
12s | 00:40:40 RUG $GRIFT -94% - thrown off
13s | 00:53:22 SELL $KRILL +260.0%
13s | 00:57:00 SELL $DOBBY +66.0%
13s | 00:58:48 BUY $NUGGO - passed 5/5
14s | 01:00:37 STOP $WIMBO -6.2%
14s | 01:04:15 RUG $DUMPY -95% - thrown off
15s | 01:06:36 OFF dev sold 8%
15s | 91:15:08 BUY  $ZORP - passed 5/5
16s | 01:17:48 OFF 0 smart wallets
16s | 01:27:51 RUG $RUGGO -96% - thrown off
17s | 01:35:06 BUY  $BLORB - passed 5/5
17s | 01:40:06 OFF <40 holders
18s | 01:48:20 OFF dev holds 12%
18s | 01:49:37 BUY $YUMI - passed 5/5
18s | 01:55:37 DEV! $BLORB dev — exchange 24%
19s | 01:55:58 SELL $BLORB -3.4% - forced exit
19s | 01:56:25 OFF sell test failed
20s | 02:07:46 RUG  $ZAPPO -97% - thrown off
21s | 02:11:48 OFF LP unlocked
21s | 02:18:40 SELL $YUMI +48.0%
22s | 02:31:09 OFF top10 = 64%
22s | 02:33:11 RUG $FLOPI -98% - thrown off
22s | 02:37:38 OFF bundled Launch
23s | 02:40:26 BUY $SNORT - passed 5/5
24s | 02:49:31 SELL $PLUMB +112.0%
24s | 02:56:46 BUY  $MOCHI - passed 5/5
25s | 03:00:24 RUG $BONK3 -99% - thrown off
25s | 03:01:17 OFF  <4@ holders
26s | 03:10:31 OFF no volume
26s | 03:13:06 BUY $TACO - passed 5/5
27s | 03:24:00 RUG $SLURP -90% - thrown off
27s | 03:29:26 BUY $PIPPA - passed 5/5
28s | 03:33:04 SELL $TACO +41.0%
28s | 03:33:48 OFF copycat name
28s | 03:43:54 OFF LP unlocked
29s | 03:52:04 OFF 0 smart wallets
29s | 03:53:02 RUG $WOOF2 -91% + thrown off
29s | 03:58:28 STOP $PIPPA -12.8% (-$59)
31s | 04:14:48 SELL $BEEP +57.0%
31s | 04:15:38 OFF <40 holders
31s | 04:16:37 BUY  $KIKI - passed 5/5
32s | 04:22:04 RUG $PEPEX -92% - thrown off
32s | 04:31:08 STOP $KIKI -5.1%
33s | 04:31:08 BUY  $QWAK - passed 5/5
33s | 04:32:27 OFF no volume
34s | 04:49:38 OFF  topl0 = 64%
34s | 04:51:06 SELL $LOLO +226.0%
35s | 04:52:55 RUG $MOONZ -93% - thrown off
35s | 05:02:00 SELL $QWAK +34.0%
36s | 05:03:48 BUY  $TUNA - passed 5/5
36s | 05:04:33 OFF snipers 31%
37s | 05:20:08 BUY $GLOOP - passed 5/5
37s | 05:23:46 SELL  $ZORP +1,740%
38s | 05:29:13 SELL $FROGO +133.0%
40s | 05:49:11 SELL $GLOOP +72.0%
40s | 05:51:00 BUY MOOMO - passed 5/5
41s | 06:00:14 OFF bundled Launch
41s | 06:03:42 SELL $BIBO +44.0%
41s | 06:03:42 BUY $KRILL - passed 5/5
42s | 06:07:19 RUG  $NOPEZ -95% - thrown off
43s | 06:18:13 SELL $MOOMO +29.0%
44s | 06:27:66 OFF dev holds82%2%
~~~

## post-media/nested-2129292123425906741-video.mp4

[video attached to post embedded in article quoted by post embedded in article quoted in post]

Label: the final morning report reads **06:40 · paper · nfa**. The dashboard also displays a green "LIVE" indicator. The post itself does not say paper or live. No separate SIMULATION banner was seen.

Similar animated conveyor-belt dashboard with large captions across the top.

~~~text
0s: 22:30 · gave grok bot $80. went to bed
5s: every new coin rides the belt
10s: 3,412 coins tonight. it bought 31
15s: 02:13 · dev dumped. bot was already out
20s: i was asleep for all of this
25s: 03:41 · $NUGGO hit 10x. it asked me
30s: it kept trailing $NUGGO
35s: 05:52 · sold $NUGGO +1,960%
45–46s: save this before tonight
~~~

~~~text
grok-bot / night-desk / belt
LIVE
EQUITY — $80 → … the chain — log scale
BELT
IN | SCOPE (volume) | RUG CHECK (mint·LP·sell) | DEV WATCH (dev bag) | WHALES (smart $) | ENTRY (size·stop) | BOUGHT (31 max)
POSITIONS — SYM | HELD | PATH | PNL
LOG — tail -f desk.log
SCANNED | PASSED 5/5 | GREEN / RED | BEST | OFF → RUGGED
~~~

Selected pop-ups:
~~~text
15s — DEV WATCH · ALERT · 02:13 — agent 3/5
$BLORB
dev wallet → exchange · 27% of supply
> position open · +3.1% · size $118
> closing before the dump…

25s — (partially faded pop-up)
WAKE-UP RULE #2 — 03:41
$NUGGO is up 10.4x
> lock it or keep going?
LOCK IT | KEEP GOING
✓ you: keep going · trail stays at 15%

35s — SOLD · 05:52 · trailing exit — held 4h 00m
$NUGGO +1,960%
+$1,881.60
~~~

End report:
~~~text
save this before tonight
morning-report.txt — 06:40 · paper · nfa
NIGHT DESK
22:30 → 06:40 · 5 agents · belt
$80 → $9,412.37 — 117.7x
Chart labels: $340, $1,350, $4,120, $9,412
BEST TRADE +1,960% — $NUGGO · 4h hold · trail
TRADES 25 / 6 — 31 bought · green / red
THROWN OFF → RUGGED 17 — went −90% before sunrise
3,412 scanned → 448 → 151 → 77 → 39 → 31 bought
$BLORB: dev dumped 02:13 · out at −2.6% · rugged −96% at 02:18
> lessons.md updated · 1 rule change proposed
~~~

### Log entries read by OCR

One frame per second was sampled. Only recognizable log-style lines are retained.

~~~text
00s | 21:92:59 OFF snipers Jit
00s | 21:59:46 OFF dev sold 8%
00s | 22:09:31 OFF copycat name
00s | 22:24:41 OFF dev holds 12%
00s | 22:31:20 OFF LP unlocked
01s | 22:39:04 BUY $FROGO - passed 5/5
02s | 22:47:31 OFF dev sold 8%
02s | 22:53:35 BUY $GLOOP - passed 5/5
03s | 23:04:28 RUG $HONKY -90% - thrown off
04s | 42:97:09 OFF agev nolds 14a
04s | 23:09:55 BUY $TUNA - passed 5/5
04s | 23:13:33 SELL $FROGO +58.0%
05s | 23:24:26 BUY $2ZUZU - passed 5/5
05s | 23:26:15 SELL $GLOOP +41.0%
05s | 23:31:42 RUG $MEEP -91% - thrown off
06s | 23:37:08 STOP $ZUZU -5.5%
06s | 23:40:46 BUY $BIBO - passed 5/5
06s | 23:45:22 OFF <40 holders
07s | 23:53:28 BUY $MOOMO - passed 5/5
07s | 23:54:57 OFF dev sold 8%
07s | 23:55:17 RUG $SPIT -92% + thrown off
07s | 23:57:06 SELL $TUNA +176.0%
07s | 00:02:46 OFF 0 smart wallets
08s | 00:08:00 BUY  $ZORP - passed 5/5
08s | 00:12:27 OFF dev holds 12%
08s | 00:18:53 SELL $BIBO +92.0%
08s | 00:20:42 RUG $VEXO -93% - thrown off
09s | 00:24:19 SELL $MOOMO +47.0%
09s | 00:26:08 BUY $PONKO - passed 5/5
09s | 00:34:12 OFF top10 = 64%
10s | 00:43:11 OFF snipers 31%
10s | 00:44:17 RUG $GRIFT -94% - thrown off
10s | 00:47:55 SELL $PONKO +33.0%
10s | 00:50:46 OFF no volume
10s | 00:55:11 BUY $WIMBO - passed 5/5
11s | 01:06:04 RUG $DUMPY -95% - thrown off
11s | 01:06:36 OFF dev sold 8%
11s | 01:11:31 SELL $WIMBO +26.0%
11s | 01:13:19 BUY $DOBBY - passed 5/5
12s | 01:15:08 SELL $KRILL +128.0%
12s | 01:26:02 RUG $RUGGO -96% - thrown off
12s | 01:27:51 SELL $ZORP +410.0%
13s | 01:40:06 OFF <40 holders
13s | 01:40:33 BUY $BLORB - passed 5/5
13s | 01:42:22 SELL $DOBBY +64.0%
13s | 01:51:59 BUY $NUGGO - passed 5/5
14s | 01:56:25 OFF sell test failed
14s | 01:56:53 RUG $ZAPPO -97% - thrown off
14s | 02:04:08 BUY $YUMI - passed 5/5
14s | 02:11:48 OFF LP unlocked
15s | 02:13:02 DEV! $BLORB dev — exchange 27%
15s | 02:13:24 SELL $BLORB -2.6% - forced exit
15s | 02:17:56 RUG $BLORB -96% - we were out
16s | 02:27:44 RUG $FLOPI -98% - thrown off
16s | 02:31:09 OFF top10 = 64%
16s | 02:33:11 SELL $YUMI +44.0%
17s | 02:38:37 BUY $FLEX - passed 5/5
17s | 02:44:30 OFF freeze auth on
18s | 02:47:42 RUG $BONK3 -99% - thrown off
18s | 02:53:08 BUY $SNORT - passed 5/5
19s | 03:01:17 OFF <40 holders
19s | 03:05:51 SELL $PLUMB +71.0%
19s | 03:09:28 BUY $MOCHI - passed 5/5
19s | 03:10:31 OFF no volume
20s | 03:16:44 RUG $SLURP -90% - thrown off
20s | 03:18:06 OFF dev holds 12%
20s | 03:25:48 BUY $TACO - passed 5/5
21s | 03:35:48 OFF copycat name
21s | 03:34:53 SELL $SNORT +102.0%
21s | 03:38:31 RUG $WOOF2 -91% - thrown off
23s | 03:47:35 SELL $TACO +38.0%
24s | 03:58:28 SELL $MOCHI +236.0%
24s | 04:00:17 BUY $PIPPA - passed 5/5
25s | 04:07:33 RUG $PEPEX -92% - thrown off
25s | 04:09:08 OFF snipers 31%
25s | 04:13:00 BUY $BEEP - passed 5/5
25s | 04:15:38 OFF <40 holders
26s | 04:27:31 BUY $LOLO - passed 5/5
27s | 04:32:27 OFF no volume
27s | 04:32:57 RUG $MOONZ -93% - thrown off
28s | 04:42:02 BUY $KIKI - passed 5/5
28s | 04:43:51 SELL $BEEP +52.0%
28s | 04:49:38 OFF top10 = 64%
29s | 04:54:44 BUY $ZORP - passed 5/5
29s | 05:02:00 RUG $GLITZ -94% - thrown off
30s | 05:07:26 BUY $QWAK - passed 5/5
31s | 05:20:08 BUY $FROGO - passed 5/5
31s | 05:27:24 SELL  $QWAK +31.0%
31s | 05:29:13 RUG $NOPEZ -95% - thrown off
32s | 05:34:40 SELL $ZORP +96.0%
32s | 05:37:57 OFF 0 smart wallets
33s | 05:43:44 BUY $HONK - passed 5/5
33s | 05:52:48 SELL $NUGGO +1,960%
34s | 05:56:26 SELL $TUNA +57.0%
34s | 06:00:04 STOP $HONK -6.0%
34s | 06:00:14 OFF bundled Launch
34s | 06:03:42 SELL $FROGO +142.0%
35s | 06:10:57 RUG $JEETO -96% - thrown off
36s | 06:05:42 SELL  FRUGU +142.UA
37s | 06:06:96 OFF Lr unlocked
37s | 06:25:28 SELL $GLOOP +63.0%
38s | 06:30:55 SELL $MOOMO +40.0%
38s | 06:36:22 SELL $BIBO +29.0%
~~~

## post-media/nested-2125628138247888904-article-cover.jpg

[cover image of article quoted by posts of @hodlevd (fifth level)]

~~~text
7 GROK BOT AGENTS · FULL SETUP INSIDE
STOP PAYING FOR TRADING BOT COURSES
I'M GIVING AWAY MY WHOLE SETUP
THE 7 AGENTS YOU GET, PASTE-READY
SCOUT — GUARD — BUNDLE — WHALE — HEAT — BRAIN — EXIT
✓ every prompt, word for word   ✓ every number   ✓ exit rules

/workspace/swarm/profiles
Name: GUARD
Job: gate 1, contract safety
Description:
1. mint authority open → NO-GO
2. freeze authority open → NO-GO
3. LP under 90% locked ... (partly covered)

ONLINE COURSE
TRADING BOT MASTERCLASS
$499 (crossed out)
FREE
EVERY PROMPT
NO CODE · NO PAYWALL · PASTE AND RUN
~~~

## post-media/nested-2125628138247888904-article-01.jpg

[image 1 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
7 GROK BOT AGENTS · ONE CHAT
SWARM · MAP
ONE NO-GO AND THE COIN IS DEAD
FEED — SCOUT: new launches; every 5 min; 10+ min old; $20k+ liq
GATE 1 — GUARD: KILL −6; mint open; freeze open; LP unlocked; honeypot
GATE 2 — BUNDLE: KILL −3; bundle 61%; dev holds 9%; top10 72%
GATE 3 — WHALE: KILL −2; smart 1/3; smart exit
GATE 4 — HEAT: KILL −1; heat 1.2; sells > buys; late +340%
VERDICT — BRAIN: BUY; 4 GO; X check; one reason; skip: copycat
WATCH — EXIT GUARD: OUT; +50% → 40%; +150% → 40%; trail −30%; abort fast
FOUR VOTE · BRAIN DECIDES · EXIT WATCHES · YOU SIGN
coin counts illustrative
~~~

## post-media/nested-2125628138247888904-article-02.jpg

[image 2 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
CREATE YOUR OWN · ABOUT 30 SECONDS PER BOT
SWARM · SETUP
COPY. PASTE. ONE BOT DONE.

FROM THIS ARTICLE · 04
COPY
Name: SCOUT
Job: watches new Solana memecoin launches
Description:
Every 5 minutes, check new Solana launches:
pump.fun's new list in your browser, and
DexScreener's latest token profiles feed.
Skip anything under 10 minutes old or
under $20k liquidity.
For each new mint, post to SWARM exactly:
SCOUT · <TICKER> · <mint> · age · liq
Never post the same mint twice.

→ PASTE

Create your own
NAME
SCOUT
JOB
watches new Solana memecoin launches
DESCRIPTION
Every 5 minutes, check new Solana launches: pump.fun's new list in your browser, and DexScreener's latest token profiles feed. Skip anything under 10 minutes old or under $20k liquidity. For each new mint, post to SWARM exactly…
✓ CREATE

THEN THE NEXT ONE
✓ SCOUT | GUARD | BUNDLE | WHALE | HEAT | BRAIN | EXIT GUARD
~~~

## post-media/nested-2125628138247888904-article-03.jpg

[image 3 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
EXIT GUARD · CHECKS EVERY 15 SECONDS
SWARM · EXIT
EVERY EXIT EXISTS BEFORE THE BUY
ENTRY $25
+50% → SELL 40%
+150% → SELL 40%
PEAK
−30% from peak
last 20% out
−25% → STOP, all out

ABORT
all out, no questions, if any:
pool liquidity −30% — LP pulled
dev wallet sells any — dev selling
top-10 holder sells 5% — whale dump
5m sells over 3× buys — panic
price −25% from entry — stop

TIME STOP · DEAD MONEY
6 hours without +20% → out
A PULLED POOL BEATS EVERYTHING
~~~

## post-media/nested-2125628138247888904-article-04.jpg

[image 4 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
ONE LINE PER BOT · NO PARAGRAPHS
SWARM · CHAT
A COIN'S WHOLE STORY IN SIX LINES

# SWARM 7 bots
PAPER MODE
SCOUT 14:02:07 — EXAMPLE · 7xK...pump · age 14m · liq $41k
GUARD 14:02:19 — GO · mint off, freeze off, LP 100% burned
BUNDLE 14:02:24 — GO · insiders 6%, dev 0%, top10 22%
WHALE 14:02:31 — GO · 4 of my wallets in, none selling
HEAT 14:02:33 — GO · heat 4.2, buys 2.1x sells
BRAIN 14:03:10 — BUY · 3 real posts, one CA · risk: thin pool

# SWARM 3 min later
KILL
SCOUT 14:05:41 — OTHER · age 11m · liq $28k
GUARD 14:05:52 — NO-GO · LP unlocked
BRAIN 14:05:53 — SKIP · killed at gate 1
DEAD IN 12S
NOBODY ARGUES
~~~

## post-media/nested-2125628138247888904-article-05.jpg

[image 5 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
GATES.MD · SCREENSHOT THIS
SWARM · GATES.MD
EVERY NUMBER ON ONE CARD
SCOUT (FEED): coin age ≥ 10 min; liquidity ≥ $20k; per run max 10; runs every 5m
GUARD (GATE 1): mint off; freeze off; LP locked ≥ 90%; honeypot no
BUNDLE (GATE 2): insiders ≤ 20%; dev wallet ≤ 5%; top 10 ≤ 30%
WHALE (GATE 3): your wallets in ≥ 3; sold last 1h 0; wallets.txt 20–50
HEAT (GATE 4): 5m vs hourly avg ≥ 3×; buys vs sells buys >; up in 1h ≤ 300%
BRAIN (VERDICT): gates 4 GO; X posts, 48h real; same ticker one CA; max wait 3 min
EXIT (EVERY 15s): +50% sell 40%; +150% sell 40%; last 20% trail −30%; stop −25%; no +20% in 6h → out
MONEY (PAPER FIRST): ticket $25 flat; open at once max 4; daily loss halt −$50; paper week 7 days
my numbers for a $25 ticket. a starting point, not advice.
~~~

## post-media/nested-2125628138247888904-article-06.jpg

[image 6 embedded in article quoted by posts of @hodlevd (fifth level)]

~~~text
KILLS.LOG · ONE LINE PER DEAD COIN
SWARM · LOG
THE KILL LOG IS THE REAL PRODUCT
/workspace/swarm/kills.log
$ tail -n 11 kills.log
14:05:52 KILLED SOLDOG   BUNDLE  dev holds 31%
14:09:13 KILLED FRENZ    GUARD   honeypot
14:11:40 KILLED GIGAPEPE BUNDLE  top10 72%
14:12:02 KILLED HODLR    GUARD   mint open
14:14:37 KILLED MEOWX    GUARD   LP unlocked
14:16:05 KILLED BONKLY   BUNDLE  bundle 61%
14:18:44 KILLED TOADZ    WHALE   smart 1/3
14:21:19 KILLED MOONCAT  HEAT    heat 1.2
14:23:50 KILLED PLANKY   WHALE   smart exit
14:27:31 KILLED DOGWIFI  GUARD   freeze open
14:29:15 KILLED PEPLOX   BRAIN   copycat CA on X

KILLED IN 24 MIN
11 coins
GUARD 4
BUNDLE 3
WHALE 2
HEAT 1
BRAIN 1

EVERY DAY
BRAIN rechecks the dead. the ones that rugged later go to rugs_dodged.log
~~~
