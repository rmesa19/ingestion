# Media descriptions and OCR

Visual descriptions are based on directly viewing the cover and representative frames of every animation. Tesseract OCR was run on the cover and all 80 extracted frames. OCR can misread text; the images take precedence. Dashboard figures are illustrative sample content.

## Cover image

[cover image of X article attached to post] post-media/cover.jpg

A dark banner with large white text on the left: "10 BOTS THAT WORK WHILE YOU SLEEP". Below it, a small outlined badge reads "10 PROMPTS ATTACHED". On the right is a large white rounded character face with two black slanted eyes, overlapping a darker rounded shape. Along the bottom right is a row of ten small, differently colored robot heads.

### OCR — post-media/cover.jpg

~~~text
10BOTS oe (i.
THAT WORK |
WHILE YOU ©

SLEEP

66560606686
~~~


## Animation 01 — Bot 6: Subscription Auditor

[animated media embedded in X article attached to post] Bot 6: Subscription Auditor

File: post-media/animation-01-16_2116558909557133312.mp4. Preview image: post-media/animation-01-preview.jpg. 12 seconds, no audio.

**Bot 06 — Subscription Auditor — what you get.** Labeled "SAMPLE OUTPUT". Headline: "$1,086 a year in subscriptions. $690 to save." The subtitle repeats the $86 guessed versus $219 paid subscription statistic and says the bot finds every charge in one pass of the inbox.

A mock audit of the last 12 months lists seven subscriptions:
- Video streaming A: $17.99/month, $216/year, used yesterday, keep.
- Video streaming B: $15.49/month, $186/year, 4 months ago, cancel.
- Cloud storage 2 TB: $9.99/month, $120/year, 3% of space used, downgrade.
- Fitness app: $14.99/month, $180/year, 7 months ago, cancel.
- Music: $11.99/month, $144/year, every day, keep.
- Old domain + hosting: $12.00/month, $144/year, site is offline, cancel.
- Paid newsletter: $8.00/month, $96/year, 0 opens in 90 days, cancel.

Side panels show a savings counter that rises to $690/yr ("4 cancels + 1 downgrade to the 200 GB plan"), "5 cancel notes, with a reply to each retention offer" with Review and Later buttons, and a flag that Video streaming A rose by $2.00 since March and twice in 12 months.

Steps: Inbox → Find → Normalize → Usage → Drift → Rank → Draft → Approve. Runs monthly; replaces a yearly money audit; never cancels or pays by itself. Footer source: C+R Research survey of 1,000 US consumers, 2022.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-01-frame-01.jpg (0.000 s)

~~~text
BOT 66 — SUBSCRIPTION AUDITOR — WHAT YOU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
suascrIPTION nonTH YEAR LAST USED VERDICT
Video streaming A $17.99 $216 yesterday KEEP
Video streaming B $15.49 $186 4 months ago tancee &
DRAFTED FOR YOU
Cloud storage 2 TB 9.99 120 3% of space used DOWNGRADE
Bi 2 § P 5 cancel notes, with a reply to each
retention offer
Fitness a| $14.99 $188 7 months ago CANCEL
Music $11.99 $144 every day KEEP
FLAGGED
Old domain + hosting $12.00 $144 site is offline CANCEL Video streaming A
+$2.99 since March
Paid newsletter $8.08 $96 opens in 90 days CANCEL Price went up twice in 12 months.
[a pes o1 02 03 04 05 06 07 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-02.jpg (1.714 s)

~~~text
BOT 96 — SUBSCRIPTION AUDITOR — WHAT YOU GET . SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
SUBSCRIPTION NonTH YEAR LAST USED verorcr
| Video streaming A $17.99 $216 yesterday KEEP
k
Video streaming B $15.49 $186 4 months ago CANCEL
DRAFTED FOR YOU
Cloud storage 2 TB 9.99 120 3% of space used DOWNGRADE
Bi 2 § P 5 cancel notes, with a reply to each
retention offer
Fitness a| $14.99 $188 7 months ago CANCEL
Music $11.99 $144 every day KEEP
FLAGGED
Old domain + hosting $12.00 $144 site is offline CANCEL Video streaming A
+$2.08 since March
Paid newsletter $8.08 $96  O opens in 90 days CANCEL Price went up twice in 12 months.
Manin 61 02 03 04 65 66 97 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-03.jpg (3.429 s)

~~~text
BOT 84 — SUBSCRIPTION AUDITOR — WHAT YOU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
SUBSCRIPTION NonTH YEAR LAST USED verorcr
| Video streaming A $17.99 $216 yesterday KEEP
| Video streaming B $15.49 $186 4 months ago CANCEL
=| ORAFTED FOR YOU
Cloud storage 2 TB 9.99 120 3% of space used DOWNGRADE
| Z § § a iy 5 cancel notes, with a reply to each
retention offer
Fitness a| $14.99 $188 7 months ago CANCEL
Music $11.99 $144 every day KEEP
FLAGGED
Old domain + hosting $12.00 $144 site is offline CANCEL Video streaming A
+$2.08 since March
Paid newsletter $8.08 $96  O opens in 90 days CANCEL Price went up twice in 12 months.
Manin 61 02 83 04 65 06 97 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-04.jpg (5.143 s)

~~~text
D BOT 06 — suBscRIPTION AUDITOR — WHAT YoU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
susscarerron WoNTH YEAR LAST seo veroret
| Video streaming A $17.99 $216 yesterday KEEP
| Video streaming B $15.49 $186 4 months ago CANCEL
DRAFTED FOR YoU
| Cloud storage 2 TB $9.99 $120 3% of space used DOWNGRADE

5 cancel notes, with a reply to each

: | retention offer
Fitness aj $14.99 188 7 months ago CANTE!
| ee : g ® Later

Music $11.99 $144 every day KEEP
FLAGGED
Old domain + hosting $12.00 $144 site is offline CANCEL Video streaming A
+$2.08 since March
Paid newsletter $8.00 $96 QO opens in 90 days CANCEL Price went up twice in 12 months.
Manin 61 02 83 04 05 06 07 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-05.jpg (6.857 s)

~~~text
BOT 84 — SUBSCRIPTION AUDITOR — WHAT YOU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
susscrrprion nowrn YEAR LAST USED verozcr
| Video streaming A $17.99 $216 yesterday KEEP
| Video streaming B $15.49 $186 4 months ago CANCEL
DRAFTED FOR YoU
| Cloud storage 2 TB $9.99 $120 3% of space used DOWNGRADE & cancel notes, with areply to each
retention offer
Fitness ay $14.99 $180 7 months ago CANCEL
| Music $11.99 $144 every day vee
FLAGGED
Old domain + hosting $12.08 $144 site is offline CANCEL Video streaming A
+$2.89 since March
Paid newsletter $8.00 $96  O opens in 90 days CANCEL Price went up twice in 12 months.
How IT ay a * a me 7 co
8 steps. Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not | price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-06.jpg (8.571 s)

~~~text
BOT 06

SUBSCRIPTION AUDITOR

WHAT YOU GET

SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

° audit - last 12 months - from receipts in your inbox cancels nothing itself
suascrTPT10N nonTH YEAR LAST USED VERDICT
| Video streaming A $17.99 $216 yesterday KEEP
| Video streaming B $15.49 $186 4 months ago CANCEL
A DRAFTED FOR YOU
Cloud storage 2 TB 9.99 120 3% of space used DOWNGRADE
8 § P 5 cancel notes, with a reply to each
retention offer
| Fitness app $14.99 $180 7 months ago CANCEL
| Music $11.99 $144 every day KEEP
FLAGGED
[ow domain + hosting $12.00 $144 site is offline ae Video streaming A
+$2.00 since March
Paid newsletter $8.00 $96 QO opens in 90 days CANCEL Price went up twice in 12 months.
[a pes ot 02 83 04 05 06 07 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each
month
go source: CéR Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-07.jpg (10.286 s)

~~~text
@® 807 06 — suascrtPTIoN AUDITOR — WHAT YoU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
susscrrprion WoNTH YEAR LAST useo verozcr
| Video streaming A $17.99 $216 yesterday KEEP
| Video streaming B $15.49 $186 4 months ago CANCEL
DRAFTED FOR YoU
| Cloud storage 2 TB $9.99 $120 3% of space used DOWNGRADE & cancel notes, with areply to each
retention offer
Fitness ay $14.99 $180 7 months ago CANCEL
| Music $11.99 $144 every day KEEP
FLAGGED
| old domain + hosting $12.08 $144 site is offline CANCEL Witsoe
+$2.89 since March
| Paid newsletter $8.00 $96  O opens in 90 days oe Price went up twice in 12 months.
How IT ay a * ne s a e co
8 steps. Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes —iby cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each
month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


### OCR — video-frames/animation-01-frame-08.jpg (11.880 s)

~~~text
® B07 06 — susscRIPTION AUDITOR — WHAT YoU GET : SAMPLE OUTPUT

$1,086 a year in subscriptions. $690 to save.

People guess they spend $86 a month on subscriptions and pay $219. It finds every charge in one pass of your inbox.

e audit - last 12 months - from receipts in your inbox cancels nothing itself
suascrrPT1oN nonTH YEAR LAST USED VERDICT
Video streaming A $17.99 $216 yesterday KEEP
Video streaming B $15.49 $186 4 months ago tance ©
DRAFTED FOR YOU
Cloud storage 2 TB 9.99 120 3% of space used DOWNGRADE
e » § P 5 cancel notes, with a reply to each
retention offer
Fitness a| $14.99 $188 7 months ago CANCEL
Music $11.99 $144 every day KEEP
FLAGGED
Old domain + hosting $12.00 $144 site is offline CANCEL Video streaming A
+$2.99 since March
Paid newsletter $8.00 $96 OQ opens in 90 days CANCEL Price went up twice in 12 months.
Mannie ot 02 83 04 05 06 07 08
8 steps Inbox Find Normalize Usage Drift Rank Draft Approve
12 months every charge per year used or not price hikes by cost cancel notes you decide
RUNS REPLACES NEVER THE NUMBER
monthly a yearly money audit cancels or pays by itself $86 guessed vs $219 paid each

month

i] source: C+R Research survey of 1,000 US consumers, 2022
~~~


## Animation 02 — Bot 4: Morning Brief

[animated media embedded in X article attached to post] Bot 4: Morning Brief

File: post-media/animation-02-16_2116559549045907456.mp4. Preview image: post-media/animation-02-preview.jpg. 12 seconds, no audio.

**Bot 04 — Morning Brief — what you get.** Labeled "SAMPLE OUTPUT". Headline: "Everything since last night, on one page". The subtitle says email takes 28% of the workweek and searching another ~20%, and that one page at 07:30 takes the first chunk back.

A mock Tuesday 07:30 brief contains:
- Decide: launch date Nov 12 or Nov 19; team waiting since Friday. Contractor quote of $2,400, approve or counter.
- Reply: Anna's contract edits, 3 days waiting; investor intro, propose call times.
- Meetings: 10:00 design review, bring final copy; 14:00 and 14:30 back to back, no agenda on the second.
- Owed to you: Mark's Q3 numbers, due yesterday; agency's first draft of the deck, due Thursday.
- News: AI agents, your market and a competitor, one line and link each.

Side panels show 117 emails, 64 chat messages, 23 mentions + DMs and 6 calendar events condensed into one ranked page. It never replies, accepts or declines; if nothing is new it sends "clear morning".

Steps: Sources → Read → Calendar → Owed → Stale → Rank → Write → Deliver. Runs every day at 07:30; replaces a chief of staff's morning. Bottom statistic: "~19 of 40 hours on email and searching". Footer source: McKinsey Global Institute, "The social economy", 2012.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-02-frame-01.jpg (0.000 s)

~~~text
Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

SAMPLE OUTPUT

Morning Brief “ae 8 ERED READ SINCE YOUR LAST BRIEF
Emails
jt + DECTDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.
Contractor quote: $2,400, approve or counter. Chat messages

2-repry

3+ MEETINGS

4 + OWED To You

5 + NEWS Alagents: one line + link
Your market: one line + link
Acompetitor: one line + link

Beene 61 02 83

8 steps. Sources Read Calendar

inbox, chats since last today
brief
RUNS REPLACES

every day at 07:30

Anna: contract edits - 3 days waiting

Investor intro: propose call times

10:00 design review - bring final copy
14:00 + 14:30 back to back - no agenda on the second

Mark: Q3 numbers - due yesterday

Mentions + DMs

ooo°7o

Calendar events

ranked: what to decide first, then

TP AGE sires wating on you

Agency: first draft of the deck - due Thursday

a chief of staff's morning

NEVER

replies, accepts or declines for you
Nothing new overnight? You get two words: "clear

morning’.
04 0s 86 07 08
Owed Stale Rank Write Deliver
both ways 3+ days decide first one page 07:30
NEVER THE NUMBER
replies or accepts for you ~19 of 40 hours on email and

searching

source: McKinsey Global Institute, "The social economy", 2012
~~~


### OCR — video-frames/animation-02-frame-02.jpg (1.714 s)

~~~text
Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief “ty 8 EEE) READ SINCE YOUR LAST BRIEF
Emails 117
+ DECIDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.

r Contractor quote: $2,400, approve or counter. Chat messages 64
Mentions + DMs 23

2» REPLY Anna: contract edits - 3 days waiting
Investor intro: propose call times Calendar events 6

3 + MEETINGS 10:00 design review - bring final copy

14:00 + 14:30 back to back - no agenda on the second ranked: what to decide first, then

‘VT PAGE! who's wating on you
4 + OWED TO YOU Mark: Q3 numbers - due yesterday
Agency: first draft of the deck - due Thursday

NEVER
S ° TELS Al agents: one line + link replies, accepts or declines for you

IC ALIEIASCLE Ld HLA: [las Nothing new overnight? You get two words: "clear
Acompetitor: one line + link morning’.

How oT a A * es es 6 2” ee

8 steps Sources Read Calendar Owed Stale Rank Write Deliver

inbox, chats | since Last today both ways 3+ days decide first one page 97:30
niet
RUNS REPLACES NEVER THE NUMBER
every day at 07:30 a chief of staff's morning replies or accepts for you ~19 of 40 hours on email and

searching

io) . source: McKinsey Global Instftute, "The social economy", 2012
~~~


### OCR — video-frames/animation-02-frame-03.jpg (3.429 s)

~~~text
© sor 04 — HoRNING BRIEF’ — wnat you GET SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief “ts & ACERS) READ SINCE YOUR LAST BRIEF
Emails 117
+ DECIDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.

Contractor quote: $2,400, approve or counter. Chat messages 64
Mentions + DMs 23

+ REPLY Anna: contract edits - 3 days waiting
rh Investor intro: propose call times Calendar events 6

3 + MEETINGS 10:00 design review - bring final copy

14:00 + 14:30 back to back - no agenda on the second ranked: what to decide first, then

TPAG] io’ wating on you
4 + OWED TO YOU Mark: Q3 numbers - due yesterday
Agency: first draft of the deck - due Thursday

NEVER
5° CES Al agents: one line + link replies, accepts or declines for you

IC ALIEIASCLE Ld HLA: [las Nothing new overnight? You get two words: "clear
Acompetitor: one line + link morning’.

How oT a e & es es 6 2” ee

8 steps Sources Read Calendar Owed Stale Rank Write Deliver

inbox, chats since Last today both ways 3+ days decide first one page 97:30
brief —
RUNS REPLACES NEVER THE NUMBER
every day at 07:30 a chief of staff's morning replies or accepts for you ~19 of 40 hours on email and

searching

io) . source: McKinsey Global Instftute, "The social economy", 2012
~~~


### OCR — video-frames/animation-02-frame-04.jpg (5.143 s)

~~~text
oe BoT 04

MORNING

BRIEF

WHAT YOU GET

SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief

| + DECIDE
| + REPLY

Anna: contract edits - 3 days waiting
Investor intro: propose call times

READ SINCE YOUR LAST BRIEF

Launch date: Nov 12 or Nov 19. Team waiting since Friday.
Contractor quote: $2,400, approve or counter.

tue » 67:30
Emails 117
Chat messages 64
Mentions + DMs 23
Calendar events 6

f + MEETINGS

10:00 design review - bring final copy
rh 14:00 + 14:30 back to back - no agenda on the second

ranked: what to decide first, then

4 + OWED To You

Mark: Q3 numbers - due yesterday

who's waiting on you

1page

Agency: first draft of the deck - due Thursday

NEVER

5 + NEWS Alagents: one line + link
Your market: one line + link
Acompetitor: one line + link

Beene 61 62 63

8 steps. Sources Read Calendar

inbox, chats since last today
brief
RUNS REPLACES

every day at 07:30

a chief of staff's morning

replies, accepts or declines for you
Nothing new overnight? You get two words: "clear

morning".
04 os 86
Owed Stale Rank
both ways 3+ days decide first

NEVER

replies or accepts for you

source: McKinsey Global Institute,

07 08
Write Deliver
one page 07:30

THE NUMBER

~19 of 40 hours on email and
searching

“The social economy”,
~~~


### OCR — video-frames/animation-02-frame-05.jpg (6.857 s)

~~~text
eo BOT 04

MORNING

BRIEF

WHAT YOU GET

SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief

| + DECIDE
| + REPLY

| + MEETINGS

Anna: contract edits - 3 days waiting
Investor intro: propose call times

10:00 design review - bring final copy
14:00 + 14:30 back to back - no agenda on the second

READ SINCE YOUR LAST BRIEF

Launch date: Nov 12 or Nov 19. Team waiting since Friday.
Contractor quote: $2,400, approve or counter.

tue » 67:38
Emails 117
Chat messages 64
Mentions + DMs 23
Calendar events 6

ranked: what to decide first, then

4 - OWED To You

Mark: Q3 numbers - due yesterday

who's waiting on you

1page

NEVER

replies, accepts or declines for you
Nothing new overnight? You get two words: "clear

morning".
04 os 86
Owed Stale Rank
both ways 3+ days decide first

N Agency: first draft of the deck - due Thursday
5 + NEWS Alagents: one line + link

Your market: one line + link

Acompetitor: one line + link
Beene 61 62 63
8 steps Sources Read Calendar

inbox, chats since last today
brief

RUNS REPLACES

every day at 07:30

a chief of staff's morning

NEVER

replies or accepts for you

source: McKinsey Global Institute,

07 08
Write Deliver
one page 07:30

THE NUMBER

~19 of 40 hours on email and
searching

“The social economy”,
~~~


### OCR — video-frames/animation-02-frame-06.jpg (8.571 s)

~~~text
@ 207 0% — noavrns sarer

WHAT YOU GET

SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief He a EER READ SINCE YOUR LAST BRIEF
Emails 117
+ DECIDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.
Contractor quote: $2,400, approve or counter. Chat messages 64
Mentions + DMs 23
+ REPLY Anna: contract edits - 3 days waiting
Investor intro: propose call times Calendar events 6

14:00 + 14:30 back to back - no agenda on the second

+ OWED TO YOU Mark: Q3 numbers - due yesterday
Agency: first draft of the deck - due Thursday

| + MEETINGS 10:00 design review - bring final copy

5 + NEWS y Alagents:

‘one line + link

Your market: one line + link
Acompetitor: one line + link

ranked: what to decide first, then

TP AGe sires wating on you

NEVER
replies, accepts or declines for you
Nothing new overnight? You get two words: "clear

HOW IT
WORKS ax
8 steps Sources

inbox, chats

RUNS

every day at 07:30

02 03
Read Calendar
since last today
brief

REPLACES

a chief of staff's morning

04

Owed
both ways

morning’.
0s 86 07 08
Stale Rank Write Deliver
3+ days decide first one page 07:30
NEVER THE NUMBER
replies or accepts for you ~19 of 40 hours on email and

searching

source: McKinsey Global Institute, "The social economy", 2012
~~~


### OCR — video-frames/animation-02-frame-07.jpg (10.286 s)

~~~text
WHAT YOU GET

SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief He a EER READ SINCE YOUR LAST BRIEF
Emails 117
+ DECIDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.
Contractor quote: $2,400, approve or counter. Chat messages 64
Mentions + DMs 23
+ REPLY Anna: contract edits - 3 days waiting
Investor intro: propose call times Calendar events 6

| + MEETINGS 10:00 design review - bring final copy

14:00 + 14:30 back to back - no agenda on the second

ranked: what to decide first, then

TP AGe sires wating on you

Agency: first draft of the deck - due Thursday

| * OWED TO YOU Mark: Q3 numbers - due yesterday

NEVER

+ NEWS Al agents: one line + link replies, accepts or declines for you
NGCUEPLIEISCIE Ln UNC: [tls Nothing new overnight? You get two words: "clear
r A competitor: one line + link meme

pee a1 62 63 04 05 06 07 08
8 steps Sources Read Calendar Owed Stale Rank Write Deliver

inbox, chats since last today both ways 3+ days decide first | one page 07:30

brief

RUNS REPLACES NEVER THE NUMBER
every day at 07:30 a chief of staff's morning replies or accepts for you ~19 of 40 hours on email and

searching

source: McKinsey Global Institute, "The social economy", 2012
~~~


### OCR — video-frames/animation-02-frame-08.jpg (11.880 s)

~~~text
SAMPLE OUTPUT

Everything since last night, on one page

Email takes 28% of the workweek and searching another ~20%. One page at 07:30 takes the first chunk back.

Morning Brief “ts 8 EERE) READ SINCE YOUR LAST BRIEF
Emails fo)
jt - DECIDE Launch date: Nov 12 or Nov 19. Team waiting since Friday.

Contractor quote: $2,400, approve or counter. Chat messages (0)
k Mentions + DMs fe)

2 + REPLY Anna: contract edits - 3 days waiting
Investor intro: propose call times Calendar events re}

3 + MEETINGS 10:00 design review - bring final copy

14:00 + 14:30 back to back - no agenda on the second

4 + OWED TO YOU Mark: Q3 numbers - due yesterday

ranked: what to decide first, then

TP AGe sires wating on you

Agency: first draft of the deck - due Thursday

5 - NEWS Al agents: one line + link
Your market: one line + link
Acompetitor: one line + link

WuRien cr 02 03
8 steps. Sources Read Calendar
inbox, chats since last today
brief
RUNS REPLACES
every day at 07:30 a chief of staff's morning
g

NEVER

replies, accepts or declines for you
Nothing new overnight? You get two words: "clear

morning’.
04 0s 06 07 08
Owed Stale Rank Write Deliver
both ways 3+ days decide first one page 07:30
NEVER THE NUMBER
replies or accepts for you ~19 of 40 hours on email and

searching

source: McKinsey Global Institute, "The social economy", 2012
~~~


## Animation 03 — Bot 3: Grok Swarm

[animated media embedded in X article attached to post] Bot 3: Grok Swarm

File: post-media/animation-03-16_2116559792730787840.mp4. Preview image: post-media/animation-03-preview.jpg. 12 seconds, no audio.

**Bot 03 — Grok Swarm — how a swarm runs.** Headline: "One orchestrator. A team of bots." The subtitle says one orchestrator splits a question into tasks, runs up to 10 bots in parallel and merges their work into one report.

A diagram starts with the goal "Should we launch in Germany next quarter?", goes to an orchestrator (plans, spawns, briefs, merges), and branches to six sample agents: market researcher, pricing analyst, competitor scout, regulation checker, customer voice and fact checker. Each agent gets one brief: a question, sources, format (claim, source, confidence) and deadline.

A sample ledger lists claims with source and confidence. An open conflict says the pricing analyst says €29 and customer voice says €19; both are kept. The final report contains answer first, evidence, open conflicts and next steps, and the top 10 claims are re-checked.

Steps: Goal → Plan → Spawn → Brief → Run → Ledger → Reconcile → Report. Runs on demand, up to 10 agents; replaces a small research team; never hides a disagreement. Footer: "ledger rows are a sample".

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-03-frame-01.jpg (0.000 s)

~~~text
GROK SWARM

6 BoT 03

HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

“Should we launch in
Germany next quarter?”

Market researcher

demand + growth

© Pricing analyst local prices
Orchestrator eo Competitor scout ahora theta
plans - spawns L
briefs - merges
Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers 9 Customer voice reviel
sources the only places it may
read
fo} Fact checker top 10 clains
FORMA claim - source «
confidence
AGENT PARAL P
DEADLINE results by 18:00, then 6 AGENTS - IN LEL - NO PEEKING
stop
HOW IT
ane o1 62 03 04 85
8 steps Goal Plan Spawn Brief Run
one question split tasks up to 18 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

EDGER - EVERY CLAIM LOGGED
CLAIM seo CONF

06 07 08

Ledger Reconcile Report

clain + onflicts answer first

THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-02.jpg (1.714 s)

~~~text
GROK SWARM

© sor 03

HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

“Should we launch in
Germany next quarter?”

v
Orchestrator

plans - spawns
briefs - merges

EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answer
sources _the only places it may
read
FORMAT claim - source «
confidence
DEADLINE results by 18:00, then
stop
HOW IT
WORKS we
8 steps Goal
one question
RUNS

on demand, up to 10 agents

|

Market researcher

ing analyst

demand + growth

‘local prices

eo Competitor scout who's there
Regulation checker rules, tax
rs fo) Customer voice reviews

fo} Fact checker

6 AGENTS
02 83

Plan ‘Spawn
split tasks up to 10

REPLACES

a small research team

top 10 claims

IN PARALLEL - NO PEEKING
04 os
Brief Run

one job each in parallel

NEVER

hides a disagreement

EDGER - EVERY CLAIN
CLAIM

Market +18% a year

06 07

Ledger Reconcile

clain + source show conflicts
THE RULE

LOGGED
SRC CONF

Link high

08

Report

answer first

conflicts are shown, never

averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-03.jpg (3.429 s)

~~~text
© sor 03

GROK SWARM HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

|

“Should we launch in

Germany next quarter?”

|©

v

Market researcher enand +

ing analyst

growth

‘local prices

Orchestrator Competitor scout who's there
plans - spawns
briefs - merges
Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers fo) Customer voice
sources the only places it may °
read
eo Fact checker top 10 clains
FORMA claim - source «
confidence
6 AGENTS - IN PARALLEL - NO PEEKING
DEADLINE results by 18:00, then . : .
stop
HOW IT
hie crt 02 83 04 05
8 steps Goal Plan Spawn Brief Run
one question split tasks up to 10 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

06

Ledger

claim + source

LEDGER - EVERY CLAIN LOGGED
cLATK SRC CONF
Market +18% a year Link high
3 direct rivals Link high
07 08
Reconcile Report

show conflicts answer first
THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-04.jpg (5.143 s)

~~~text
© sor 03

GROK SWARM HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

|

“Should we launch in

Germany next quarter?”

Market researcher demand + growth

| © na enalvet Boost arises
Orchestrator | roy Compattonscour were snare
plans - spawns ,
briefs - merges
Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers fo) Customer voice
sources the only places it may °
read
eo Fact checker top 10 clains
FORMA claim - source «
confidence
6 AGENTS - IN PARALLEL - NO PEEKING
DEADLINE results by 18:00, then . : .
stop
HOW IT
Mid crt 02 03 84 05
8 steps Goal Plan Spawn Brief Run
one question split tasks up to 18 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

Ledger

LEDGER - EVERY CLAIN LOGGED
CLAIM SRC CONF
Market +18% a year Link high
~ 3 direct rivals Link high
Typical price~€29/mo Link med
VAT registration needed link high
07 08

Reconcile Report

Claim + source show conflicts answer first
THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-05.jpg (6.857 s)

~~~text
BOT @3 — GROK SWARN

HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

“Should we launch in
Germany next quarter?”

|

Market researcher ‘enand +

growth

| © na enalvet Boost arises
Orchestrator | roy Compattonscour Mere snare
plans - spawns
briefs - merges
| Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers Customer voice reviews
sources the only places it may
read
fo} Fact checker top 10 clains
FORMA claim - source «
confidence
6 AGENTS - IN PARALLEL - NO PEEKING
DEADLINE results by 18:00, then . : .
stop
HOW IT
hie e1 02 03 04 85
8 steps Goal Plan Spawn Brief Run
one question split tasks up to 10 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

LEDGER - EVERY CLAIM
CLAIM
Market +18% a year

~ 3 direct rivals
Typical price ~€29 / mo
VAT registration needed

Churn risk in month 2

06 07

Reconcile

show conflicts

Ledger

claim + source

THE RULE

conflicts are shown, never

averaged

LOGGED

src

link

Link

link

link

none

08

Report

answer

con
high
high
ned

high

ow

first

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-06.jpg (8.571 s)

~~~text
© 80T 03 — Grok swaRH — HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

endeann |o Market researcher demand + growth
“Should we launch in
Germany next quarter?”

| © ing analyst local prices

v
© Orchestrator | roy Competitor scout Rees crere

plans - spawns
briefs - merges

| Regulation checker rules, tax

EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers |e Customer voice reviews

sources the only places it may
read

fo} Fact checker top 10 claims

FORMAT claim - source «
confidence

6 AGENTS © IN PARALLEL - NO PEEKING
DEADLINE results by 18:00, then

stop
HOW IT
owe oa 02 9s 04 0s
8 steps Goal Plan Spawn Brief Run

one question split tasks up to 10 one job each in paraltet
RUNS REPLACES NEVER

on demand, up to 10 agents a small research team

hides a disagreement

LEDGER - EVERY CLAIM LOGGED

CLAIM SRC CONF
Market +18% a year Link high
3 direct rivals Link high

Typical price~€29/mo Link med
VAT registration needed link high

Churn risk in month 2 none low

OPEN CONFLICT

Pricing analyst says €29, customer voice
says €19. Both kept.

07 08
Reconcile Report
claim + source show conflicts answer first
THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-07.jpg (10.286 s)

~~~text
© sor 03

GROK SWARM

HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

“Should we launch in
Germany next quarter?”

|

Market researcher denand + growth

| © ing analyst local prices
Orchestrator | roy Competiorscout a
plans - spawns .
briefs - merges
| Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers |e Customer voice reviews
sources the only places it may
read
Fact checker top 10 claims
FORMAT claim - source «
confidence
6 AGENTS © IN PARALLEL - NO PEEKING
DEADLINE results by 18:00, then . .
stop
HOW IT
aniee e1 02 03 04 85
8 steps Goal Plan ‘Spawn Brief Run
one question split tasks up to 18 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

LEDGER - EVERY CLAIM LOGGED
CLAIN SRC CONF
Market +18% a year Link high

—  3direct rivals Link high
Typical price~€29/mo Link med
VAT registrationneeded = Link high
Churn risk in month 2 none low

OPEN CONFLICT

Pricing analyst says €29, customer voice
says €19. Both kept.

Answer first Evidence

Open conflicts

Next steps

06 07 08
Ledger Reconcile Report
claim + source | show conflicts answer first

THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


### OCR — video-frames/animation-03-frame-08.jpg (11.880 s)

~~~text
GROK SWARM

© 107 03

HOW A SWARM RUNS

One orchestrator. A team of bots.

One orchestrator splits your question into tasks, runs up to 10 bots in parallel and merges their work into one report

YOUR GOAL

“Should we launch in
Germany next quarter?”

Market researcher

demand + growth

roy Pricing analyst Local prices
Orchestrator ©o Competitor scout een
plans - spawns
briefs - merges
Regulation checker rules, tax
EVERY AGENT GETS ONE BRIEF
QUESTION the one thing it answers 9 Customer voice reviews
sources the only places it may
read
fo} Fact checker top 10 claims
FORMA claim - source «
confidence
AGENT PARAL P
DEADLINE results by 18:00, then Ciba his othe bie SNe
stop
HOW IT
ania crt 02 03 04 85
8 steps Goal Plan Spawn Brief Run
one question split tasks up to 18 one job each in parattel
RUNS REPLACES NEVER

on demand, up to 10 agents

a small research team

hides a disagreement

EDGER - EVERY CLAIM LOGGED
CLAIM sec CONF
06 07 08
Ledger Reconcile Report
clain + show conflicts answer first
THE RULE

conflicts are shown, never
averaged

ledger rows are a sample
~~~


## Animation 04 — Bot 7: Group Chat Manager

[animated media embedded in X article attached to post] Bot 7: Group Chat Manager

File: post-media/animation-04-16_2116558712701698048.mp4. Preview image: post-media/animation-04-preview.jpg. 12 seconds, no audio.

**Bot 07 — Group Chat Manager — what you get.** Labeled "SAMPLE OUTPUT". Headline: "412 messages in. 6 items out." The subtitle cites 275 interruptions in the average workday and says it reads Telegram, Discord, Slack and WhatsApp and sends two digests.

A mock 18:00 digest from 9 groups lists:
- #founders chat: investor intro offered; wants a call this week (reply).
- #client · project north: deadline moved from Monday to Friday (deadline).
- #dev chat: release blocked, waiting on an API key from you (reply).
- #design team: final logo picked, option B (decision).
- #growth group: shared benchmark of 4.2% average reply rate on cold email (data).
- #building chat: water off Thursday 10:00 to 14:00; this row is being read and a label beginning "FIL" appears at its right edge.

Side panels show two drafted replies with Approve, Edit and Skip buttons, and daily counts: 412 messages read, 6 surfaced, 2 replies drafted, 0 sent alone.

Steps: Connect → Read → Filter → Dedupe → Weigh → Draft → Digest → Mute. Runs digests at 09:00 and 18:00; replaces reading every group chat; never sends without your OK. Footer source: Microsoft Work Trend Index 2025.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-04-frame-01.jpg (0.000 s)

~~~text
© 801 07 — croup cuat MANAGER — nuaT YoU ceT SAMPLE OUTPUT

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

° digest - 18:08 - 9 groups same news = one item EeeST VOU RTREnLY) © 2 DEARTED

#founders chat

REPLY
Investor intro offered. Wants a call this week.
r
#elient - project north
: ; DEADLINE
Deadline moved from Monday to Friday.
fdev chat
ae REPLY
Release blocked: waiting on an API key from you.
Ha t
‘Poli (eat ; _ pecrsron Edit Skip
Final logo picked: option B. Files in the thread.
growth group
. DATA
Shared benchmark: 4.2% avg reply rate on cold email. TODAY
#building chat
FYI alone
Water off Thursday 10:00 to 14:00. read
Wane 61 62 63 04 65 06 97 08
8 steps Connect Read Filter Dedupe Weigh Draft Digest Mute
pick groups everything nal only once per item key people rep twice a day the rest
t
RUNS REPLACES NEVER THE NUMBER
digests at 09:00 and 18:00 reading every group chat sends without your OK 275 interruptions in an average

workday

source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-02.jpg (1.714 s)

~~~text
© 201 07 — GRouP cHAT MANAGER — WHAT YoU GET

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

digest - 18:88 - 9 groups

#founders chat

Investor intro offered. Wants a call this week.

SAMPLE OUTPUT

Sane Hames= HB 2k oe NEEDS YOUR REPLY - 2 DRAFTED

REPLY

#elient - project north

Deadline moved from Monday to Friday.

DEADLINE

#dev chat
Release blocked: waiting on an API key from you.

#design team
Final logo picked: option B. Files in the thread.

growth group
Shared benchmark: 4.2% avg reply rate on cold email.

#building chat
Water off Thursday 10:00 to 14:00.

8 steps Connect Read Filter

pick groups everything signal only
RUNS REPLACES
digests at 09:00 and 18:00 reading every group chat

REPLY

DECISION Edit Skip

DATA
TODAY
04 95 06 07 08
Dedupe Weigh Draft Digest Mute
once per iten key people replies twice a day the rest
NEVER THE NUMBER
sends without your OK 275 interruptions in an average
workday

source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-03.jpg (3.429 s)

~~~text
© 207 07 — croup cHAT MANAGER — WHAT YoU GET

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

° digest - 18:80 - 9 groups same news = one item
#founders chat
- . REPLY
Investor intro offered. Wants a call this week.
#elient - project north
: . DEADLINE
Deadline moved from Monday to Friday.
#dev chat
REPLY
Release blocked: waiting on an API key from you.
#design team
a a . a DECISION
Final logo picked: option B. Files in the thread.
growth group
. DATA
Shared benchmark: 4.2% avg reply rate on cold email.
#building chat
FYI
Water off Thursday 10:00 to 14:00.
Monies e1 62 83 04 65
8 steps Connect Read Filter Dedupe Weigh
pick groups everything signal only once per item key people
—: cS
RUNS REPLACES NEVER

digests at 09:00 and 18:00 reading every group chat

sends without your OK

SAMPLE OUTPUT

NEEDS YOUR REPLY - 2 DRAFTED

Founders chat: are you free for a call with the
investor this week?

Skip

TODAY

412 2 1

06 07 08
Draft Digest Mute
ep twice a day the rest

THE NUMBER

275 interruptions in an average
workday

source:

Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-04.jpg (5.143 s)

~~~text
GROUP CHAT

© 807 07

MANAGER — WHAT YOU GET

SAMPLE OUTPUT

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

e digest - 18:00 - 9 groups
#founders chat
Investor intro offered. Wants a call this week.

fclient - project north

Deadline moved from Monday to Friday.

#idev chat
Release blocked: waiting on an API key from you.

same news = one item

NEEDS YOUR REPLY - 2 DRAFTED

Founders chat:

re you free for a call with the

#design team
Final logo picked: option B. Files in the thread.

growth group

Shared benchmark: 4.2% avg reply rate on cold email.

#building chat
Water off Thursday 10:00 to 14:00.

How IT

WORKS o 02 6

8 steps Connect Read Filter
pick groups everything

RUNS REPLACES

digests at 09:00 and 18:00 reading every group chat

RL investor this week?
Thursday 15:00 works.
DEADLINE link?
REPLY
DECISION Edit Skip
DATA
TODAY
FYE alone
04 0s 06 07 08
Dedupe Weigh Draft Digest Mute
once per item people twice a day the rest
t
NEVER THE NUMBER

sends without your OK 275 interruptions in an average

workday

source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-05.jpg (6.857 s)

~~~text
© 207 07 — croup cHAT MANAGER — WHAT YoU GET SAMPLE OUTPUT

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

e digest - 18:08 - 9 groups same news = one item EeeeTTOURTREnLY © 2 DEARTED
#roundera chet _ Founders chat: are you free for a call with the
‘i ; investor this week?
Investor intro offered. Wants a call this week.

fclient - project north

Thursday 15:00 works.
DeADLHE link?

Deadline moved from Monday to Friday.
Dev chat: who has the API key for the

dev chat release?
REPLY
Release blocked: waiting on an API key from you.
#design team
DECTSION TO Edit = Skip
Final logo picked: option B. Files in the thread. LY f reprove J
#growth group
" DATA
Shared benchmark: 4.2% avg reply rate on cold email. TODAY
#building chat 412 4 2
FYI alone
Water off Thursday 10:00 to 14:00.
Hanis crt 02 03 04 6s 06 97 08
8 steps Connect Read Filter Dedupe Weigh Draft Digest Mute
pick groups everything once per item key people rn twice a day the rest
ot
RUNS REPLACES NEVER THE NUMBER
digests at 09:00 and 18:00 reading every group chat sends without your OK 275 interruptions in an average
workday

i} source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-06.jpg (8.571 s)

~~~text
© 801 07 — GRouP cHAT MANAGER — WHAT YOU GET SANPLE OUTPUT

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

e digest - 18:80 - 9 groups same news = one item PSE CATT CER Peed
a eoundienelened Founders chat: are you free for a call with the
' ; BERLE investor this week?
| Investor intro offered. Wants a call this week.
Thursday 15:0( nd a calendar
fabian ceocieueqnenst : TeISLYRE link?
Deadline moved from Monday to Friday.
Dev chat: who has the API key for the
dev chat release?
REPLY
Release blocked: waiting on an API key from you.
it within the h
#design team = 7
Final logo picked: option B. Files in the thread.
growth group
. DATA
Shared benchmark: 4.2% avg reply rate on cold email.
#building chat
FYI alone
Water off Thursday 10:00 to 14:00.
Wane crt 02 03 04 6s 06 97 08
8 steps Connect Read Filter Dedupe Weigh Draft Digest Mute
pick groups everything once per iten ple replies twice a day the rest
RUNS REPLACES NEVER THE NUMBER
digests at 09:00 and 18:00 reading every group chat sends without your OK 275 interruptions in an average

workday

i} source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-07.jpg (10.286 s)

~~~text
© 201 07

GROUP CHAT MANAGER

WHAT YOU GET

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

e digest - 18:80 - 9 groups same news = one item
#founders chat
- . REPLY
Investor intro offered. Wants a call this week.
#elient - project north
: . DEADLINE
Deadline moved from Monday to Friday.
#dev chat
REPLY
Release blocked: waiting on an API key from you.
#design team
: . . _ DECISION
Final logo picked: option B. Files in the thread.
growth group
. DATA
Shared benchmark: 4.2% avg reply rate on cold email.
#building chat ae
Water off Thursday 10:00 to 14:00.
Hanis crt 02 03 04 6s
8 steps Connect Read Filter Dedupe Weigh
pick groups everything once per iten ple
RUNS REPLACES NEVER

digests at 09:00 and 18:00

reading every group chat

sends without your OK

SAMPLE OUTPUT

NEEDS YOUR REPLY - 2 DRAFTED

Founders chat: are you free for a call with the
investor this week?

Thursday 15:0¢
link?

nd a calendar

Dev chat: who has the API key for the
release?

it within the hi

TODAY

412 6

alone

06 97 08
Draft Digest Mute
twice a day the rest
THE NUMBER

275 interruptions in an average
workday

source: Microsoft Work Trend Index 2025
~~~


### OCR — video-frames/animation-04-frame-08.jpg (11.880 s)

~~~text
© sor 07

GROUP CHAT MANAGER — WHAT YOU GET

412 messages in. 6 items out.

The average workday has 275 interruptions. It reads Telegram, Discord, Slack and | WhatsApp and sends you two digests.

NEEDS YOUR REPLY

e digest - 18:80 - 9 groups same news = one item
#founders chat
5 . REPLY
Investor intro offered. Wants a call this week.
#elient - project north
: . DEADLINE
Deadline moved from Monday to Friday.
#dev chat
ae REPLY
Release blocked: waiting on an API key from you.
#design team
° . . _ DECISION
Final logo picked: option B. Files in the thread.
#growth group
. DATA
Shared benchmark: 4.2% avg reply rate on cold email. TODAY
#building chat
FYI
Water off Thursday 10:00 to 14:00.
Hanis o1 62 83 04 6s 06
8 steps Connect Read Filter Dedupe Weigh Draft
pick groups everything signal only once per item key people replies
RUNS REPLACES NEVER

digests at 09:00 and 18:00

reading every group chat

sends without your OK

(0)

SAMPLE OUTPUT

2 DRAFTED

Skip

(0) (0)

07 08
Digest Mute
twice a day the rest
THE NUMBER
275 interruptions in an average
workday
source: Microsoft Work Trend Index 2625
~~~


## Animation 05 — Bot 5: Content Repurposer

[animated media embedded in X article attached to post] Bot 5: Content Repurposer

File: post-media/animation-05-16_2116559096765648896.mp4. Preview image: post-media/animation-05-preview.jpg. 12 seconds, no audio.

**Bot 05 — Content Repurposer — what you get.** Labeled "SAMPLE OUTPUT". Headline: "Your best ideas, 14 days of drafts". The subtitle says it pulls outlier posts and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

A 14-day calendar grid places numbered ideas on the four platforms; outlined cells mark the strongest ideas. Four draft cards show a punchy X post (241/280 chars), a LinkedIn story and lesson (1,180/3,000), a casual Threads post (412/500), and an Instagram hook plus carousel outline (1,640/2,200).

Steps: Source → Read → Extract → Dedupe → Adapt → Fit → Calendar → Approve. Runs weekly, 14 days ahead; replaces a repurposing freelancer; never publishes anything. Bottom note: "7 platforms, 280 to 5,000 characters". Footer source: Buffer, character limits for each social network. The animation depicts four platforms while that bottom note mentions seven.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-05-frame-01.jpg (0.000 s)

~~~text
© BoT 05

CONTENT REPURPOSER

WHAT YOU GET

Your best ideas, 14 days of drafts

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

e calendar - next 14 days

: aa
Linkedin

Threads

Instagram

x FREE ACCOUNT

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

244 / 280 chars

18 ideas from your top posts

Linkedin

STORY + LESSON

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

1,189 / 3,000 chars

How IT
pone a1 02 03 04
8 steps. Source Read Extract Dedupe
top 10 posts in full 10 ideas no repeats
RUNS REPLACES
weekly, 14 days ahead a repurposing freelancer
og

outlined = strongest

Threads

CASUAL

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

05 06
Adapt Fit

per platform size Limits

NEVER

publishes anything

source

SAMPLE OUTPUT

never publishes

Instagram HOOK + CAROUSEL

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

1,649 / 2,200 chars

07 08
Calendar Approve
14 days you post

THE NUMBER

7 platforms, 280 to 5,000

characters

Buffer, character Limits for each social network
~~~


### OCR — video-frames/animation-05-frame-02.jpg (1.714 s)

~~~text
© BoT 05

CONTENT: REPURPOSER

WHAT YOU GET

Your best ideas, 14 days of drafts

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

e calendar - next 14 days

x
Linkedin

Threads

x FREE ACCOUNT

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

241 / 280 chars

HOW IT

18 ideas from your top posts

Linkedin

STORY + LESSON

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

1,189 / 3,000 chars

WORKS a1 02 03 04
8 steps Source Read Extract Dedupe

top 10 posts | in full 10 ideas no repeats
RUNS REPLACES

weekly, 14 days ahead

a repurposing freelancer

outlined = strongest

Threads

CASUAL

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

05 06
Adapt Fit

per platform size Limits

NEVER

publishes anything

source

mi) c ap

SAMPLE OUTPUT

never publishes

Instagram HOOK + CAROUSEL

Slide 1: "Your morning, on one
Page.” Slides 2-6: what goes
on it, and why.

1,640 / 2,200 chars

07 08
Calendar Approve
14 days you post

THE NUMBER

7 platforms, 280 to 5,000

characters

Buffer, character Limits for each social network
~~~


### OCR — video-frames/animation-05-frame-03.jpg (3.429 s)

~~~text
CONTENT: REPURPOSER SAMPLE OUTPUT

© sor os

Your best ideas, 14 days of drafts

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

WHAT YOU GET

e calendar - next 14 days - 19 ideas from your top posts

outlined = strongest

aa u Po J 2 | c Ys |

never publishes

~ 8 88 8 88 2 Bo

x FREE ACCOUNT Linkedin STORY + LESSON Threads CASUAL Instagram Wook + caRouseL

the best automation isn't the

clever one. it's the one that
gives you your mornings back.

ee
2441 / 280 chars

HOW IT

pone a1 02 93 04
8 steps. Source Read Extract

top 10 posts in full 10 ideas
RUNS REPLACES

weekly, 14 days ahead

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

—
1,180 / 3,000 chars

Dedupe
no repeats

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

1,640 / 2,200 chars

a repurposing freelancer

05 06 07 08
Adapt Fit Calendar Approve
per platform size Limits 14 days you post

NEVER THE NUMBER

publishes anything 7 platforms, 280 to 5,000

characters

source

Buffer, character Limits for each social network
~~~


### OCR — video-frames/animation-05-frame-04.jpg (5.143 s)

~~~text
CONTENT’ REPURPOSER — WHAT YOU GET

& s0T os

Your best ideas, 14 days of drafts

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

e calendar - next 14 days

18 ideas from your top posts

» fs | 2 Ls | ‘ Ps Js | :

x FREE ACCOUNT Linkedin

the best automation isn't the

clever one. it's the one that

gives you your mornings back.
team...

ee
2441 / 280 chars

————
1,180 / 3,000 chars

HOW IT

WORKS o1 02 83

8 steps Source Read Extract
top 10 posts in full 10 ideas

RUNS REPLACES

weekly, 14 days ahead a repurposing freelancer

STORY + LESSON

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my

Threads

week...

04 05
Dedupe Adapt
no repeats per platform

NEVER

publishes anything

source

outlined = strongest

CASUAL

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora

06
Fit
size Limits

SAMPLE OUTPUT

never publishes

Instagram HOOK + CAROUSEL

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

1,640 / 2,200 chars

07 08
Calendar Approve
14 days you post

THE NUMBER

7 platforms, 280 to 5,000

characters

Buffer, character Limits for each social network
~~~


### OCR — video-frames/animation-05-frame-05.jpg (6.857 s)

~~~text
CONTENT REPURPOSER SAMPLE OUTPUT

© sor os

Your best ideas, 14 days of drafts .

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

WHAT YOU GET

e calendar - next 14 days - 19 ideas from your top posts outlined = strongest

/ 8 8 @8o 8 oo oo.
88 8 288 8 eo |
8 e888 8 eo oo o
—88 © e|n 8 of ao

never publishes

Linkedin

Threads

x FREE ACCOUNT Linkedin Threads

STORY + LESSON

CASUAL

Instagram HOOK + CAROUSEL

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

ee
241 / 280 chars

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

———
1,180 / 3,000 chars

How IT

one a1 02 93 04

8 steps Source Read Extract Dedupe
top 10 posts in full 10 ideas no repeats

RUNS REPLACES

weekly, 14 days ahead

a repurposing freelancer

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

———
412 / 500 char:

95 06
Adapt Fit

per platform size Limits

NEVER

publishes anything

source

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

1,649 / 2,200 chars

07 08
Calendar Approve
14 days you post

THE NUMBER

7 platforms, 280 to 5,000

characters

Buffer, character Limits for each social network
~~~


### OCR — video-frames/animation-05-frame-06.jpg (8.571 s)

~~~text
© 207 05

CONTENT REPURPOSER

WHAT YOU GET

Your best ideas, 14 days of drafts

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

calendar - next 14 days

x

Linkedin

Threads

18 ideas from your top posts

SAMPLE OUTPUT

outlined = strongest - never publishes

caren aa ° Ls | ‘ Ts | ’ fe | °

x

FREE ACCOUNT

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

ee
2441 / 280 chars

Linkedin

STORY + LESSON

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

———
1,180 / 3,000 chars

How IT

one a1 02 93 04

8 steps Source Read Extract Dedupe
top 10 posts in full 10 ideas no repeats

RUNS REPLACES

weekly, 14 days ahead

a repurposing freelancer

Threads CASUAL,

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

412 / S00 char:

os

Adapt
per platform

06
Fit

size Limits

Instagram HOOK + CAROUSEL

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

649 / 2,200 chars

NEVER

publishes anything

source

07 08
Calendar Approve
14 days you post

THE NUMBER

7 platforms, 280 to 5,000

characters

Buffer, character limits for each social network
~~~


### OCR — video-frames/animation-05-frame-07.jpg (10.286 s)

~~~text
© vor os

CONTENT REPURPOSER

WHAT YOU GET

Your best ideas, 14 days of drafts _

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

calendar - next 14 days

x
Linkedin

Threads

x

FREE ACCOUNT

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

241 / 280 chars

18 ideas from your top posts

Linkedin

STORY + LESSON

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

———
1,180 / 3,000 chars

HOW IT

ene a1 02 93 04

8 steps Source Read Extract Dedupe
top 10 posts in full 10 ideas no repeats

RUNS REPLACES

weekly, 14 days ahead

a repurposing freelancer

be fs | i Po J: | i aa ‘ Ea ’ fs | ,

Threads CASUAL,

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

412 / 500 char:

SAMPLE OUTPUT

outlined = strongest - never publishes

Instagram HOOK + CAROUSEL

Slide 1: "Your morning, on one
Page.” Slides 2-6: what goes
on it, and why.

649 / 2,200 chars

0s 06 97 08
Adapt Fit Calendar Approve
per platform — size Limits 14 days you post
NEVER THE NUMBER
publishes anything 7 platforms, 280 to 5,000
characters
source: Buffer, character limits for each social network
~~~


### OCR — video-frames/animation-05-frame-08.jpg (11.880 s)

~~~text
CONTENT REPURPOSER

€} sor os

Your best ideas, 14 days of drafts -

It pulls your outlier posts-and rewrites each idea natively for X, LinkedIn, Threads and Instagram, inside each limit.

WHAT YOU GET SAMPLE OUTPUT

e calendar - next 14 days - 19 ideas from your top posts outlined = strongest - never publishes

* Ls | i Ga d aa g fo |: | : a a

ee fs | v Ls | ¥ aa Ls | a Ls | Ls | i
Threads ¥ CD % Ls | ‘ es E aa °
ane ew E fs | 4 fs | t f= | id L : | 5 aa
x FREE ACCOUNT Linkedin STORY + LESSON Threads CASUAL Instagram ook + caRouseL

the best automation isn't the
clever one. it's the one that
gives you your mornings back.

244 / 280 chars

Last month | stopped opening
email first. Here is what one
page at 07:30 changed for my
team...

1,180 / 3,000 chars

ok hear me out: a bot that
reads everything and hands
you one page. tried it fora
week...

Slide 1: "Your morning, on one
page.” Slides 2-6: what goes
on it, and why.

1,640 / 2,200 chars

wow iT a 2 os 04 0s 06 a oe
8 steps. Source Read Extract Dedupe Adapt Fit Calendar Approve
top 10 posts in full 10 ideas no repeats per platforn size Limits 14 days you post
RUNS REPLACES NEVER THE NUMBER
weekly, 14 days ahead a repurposing freelancer publishes anything 7 platforms, 280 to 5,000
characters

g source: Buffer, character Limits for each social network
~~~


## Animation 06 — Bot 1: Second Brain

[animated media embedded in X article attached to post] Bot 1: Second Brain

File: post-media/animation-06-16_2116560256163606528.mp4. Preview image: post-media/animation-06-preview.jpg. 12 seconds, no audio.

**Bot 01 — Second Brain — what you get.** Labeled "SAMPLE OUTPUT". Headline: "Saved once. Found when it matters." The subtitle says to send it anything saved; it reads it in full, links it by idea and brings it back when working on that topic.

A mock knowledge graph for work on a "pricing page" connects a central "New pricing page" node to four saved items: an article on anchoring in SaaS pricing (supports), a personal note on annual plan churn (extends), a podcast about killing the free tier (contradicts), and a PDF pricing survey of 1,200 founders.

A question panel asks "What did I save about annual plans?" and answers with three citations. A weekly review shows 23 saved, all read; 3 best ideas; 2 duplicates.

Steps: Capture → Read → Store → Link → Conflicts → Surface → Review → Answer. Runs always on, weekly review; replaces "a notes app you never update"; never shares your notes. Captures links, posts, PDFs, notes and voice memos.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-06-frame-01.jpg (0.000 s)

~~~text
© 101 01 — second BRAIN

Saved once. Found when it matters.

WHAT YOU GET + SAMPLE OUTPUT

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

° you're working on: pricing page 4 saved items surfaced AeVevauRtnorce

LINKING

Article: anchoring in
SaaS pricing
saved sep 3

jat did | save about annual plans?

Your note: annual plan
churn
saved aug 19

New pricing page

Podcast: why we killed
the free tier
saved oct 2

HOW IT
WORKS

8 steps Capture
Links, POFs

on

RUNS
always on, weekly review

PDF: pricing survey,
Uy 3 a WEEKLY REVIEW

1,200 founders
saved jul 28 23 3 2
saved, all read best ideas duplicates
02 03 04 0s 06 07 08
Read Store Link Conflicts Surface Review Answer
in full one record vy idea flag them when relevant weekly with Links
REPLACES NEVER CAPTURES
a notes app you never update shares your notes links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-02.jpg (1.714 s)

~~~text
@ 807 01 — secono BRAIN — WHAT YoU GET + SAMPLE OUTPUT

Saved once. Found when it matters.

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page 4 saved items surfaced Re rOURTACTES
LINKING jat did | save about annual plans?

Article: anchoring in Your note: annual plan
Saa$ pricing churn
saved sep 3 saved aug 19

SUPPORTS

New pricing page

Podcast: why we killed PDF: pricing survey,
4 found WEEKLY REVIEW
the free tier 1,200 founders
saved oct 2 saved jul 28 23 3 D)
saved, all read best ideas duplicates
WORKS o1 62 03 04 05 06 07 08
8 steps Capture Read Store Link Conflicts Surface Review Answer
Links, PDFs in full one record by idea flag them when relevant weekly with Links

RUNS REPLACES NEVER CAPTURES
always on, weekly review anotes app you never update shares your notes links, posts, PDFs, notes, voice

memos
~~~


### OCR — video-frames/animation-06-frame-03.jpg (3.429 s)

~~~text
© sor 01 — seconp BRAIN — WHAT YoU GET + SAMPLE OUTPUT

Saved once. Found when it matters.

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page 4 saved items surfaced Re rOURTACTES :
2
WTAE iat did | save about annual plans’
Article: anchoring in Your note: annual plan
SaaS pricing ain
saved sep 3 saved aug 19
supPoRTS
New pricing page
Podcast: why we killed PDF: pricing survey,
q aan WEEKLY REVIEW
ienestiey 1,200 founders
saved oct 2 saved jut 28 De) 3 D
saved, all read best ideas duplicates
wow tT a 02 os o« 0s 06 07 oe
8 steps Capture Read Store Link Conflicts Surface Review Answer
Links, PDFs in fut one record vy idea flag them when relevant weekly with Links
RUNS REPLACES NEVER CAPTURES
always on, weekly review a notes app you never update shares your notes links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-04.jpg (5.143 s)

~~~text
fo} BOT 61 — SECOND BRAIN

WHAT YOU GET

Saved once. Found when it matters.

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

4 saved items surfaced

ASK YOUR NOTES

jat did | save about annual plans?

e you're working on: pricing page
Article: anchoring in Your note: annual plan
Saa$ pricing churn
saved sep 3 saved aug 19

\

=

SUPPORTS. EXTENDS

New pricing page

LINKING
Podcast: why we killed

the free tier
saved oct 2

HOW IT

WORKS oe

8 steps Capture
Links, PDFs

RUNS

always on, weekly review

PDF: pricing survey,
1,200 founders
saved jul 26

62 03 04

Read Store Link

in full one record by idea
REPLACES

anotes app you never update

WEEKLY REVIEW

23

saved,

os

Conflicts
flag them

NEVER
shares your notes

3

+ SAMPLE OUTPUT

2

all read best ideas duplicates
06 07 08
Surface Review Answer
when relevant weekly with Links
CAPTURES

links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-05.jpg (6.857 s)

~~~text
© sor 01 — seconp BRAIN

Saved once. Found when it matters.

WHAT YOU GET

+ SAMPLE OUTPUT

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page 4 saved items surfaced
Article: anchoring in Your note: annual plan
Saa$ pricing churn
saved sep 3 saved aug 19

\

=

SUPPORTS EXTENDS

New pricing page

CONTRADICTS

LINKING
Podcast: why we killed
the free tier

saved oct 2

HOW IT

WORKS oe

8 steps Capture
Links, PDFs

RUNS

always on, weekly review

PDF: pricing survey,

1,200 founders
saved jul 28

62 03 04

Read Store Link

in full one record by idea
REPLACES

anotes app you never update

ASK YOUR NOTES

What did | save about annual plans?

Annual plans cut churn in your own data, and the
survey backs it!2!, One podcast argues the opposite
for early-stage teams!3),

[1] your note - aug 19 [2] pdf - jul 28
[3] podcast - oct 2

WEEKLY REVIEW

23 3 2

saved, all read best ideas duplicates
0s 06 07 08
Conflicts Surface Review Answer
flag then when relevant weekly with Links
NEVER CAPTURES
shares your notes links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-06.jpg (8.571 s)

~~~text
© 207 01 — second Brarn

Saved once. Found when it matters.

WHAT YOU GET

+ SAMPLE OUTPUT

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page 4 saved items surfaced
Article: anchoring in Your note: annual plan
SaaS pricing churn
saved sep 3 saved aug 19

\

=

SUPPORTS EXTENDS

New pricing page

CONTRADICTS.

wE

Podcast: why we killed
the free tier
saved oct 2

HOW IT

WORKS oe

8 steps Capture
Links, PDFs

RUNS

always on, weekly review

PDF: pricing survey,

1,200 founders
saved jul 28

62 03 04

Read Store Link

in full one record by idea
REPLACES

anotes app you never update

ASK YOUR NOTES

What did | save about annual plans?

Annual plans cut churn in your own data, and the
survey backs it!2!, One podcast argues the opposite
for early-stage teams!3),

[2] your note - aug 19 [2] pdf - jul 28
[3] podcast - oct 2

Answers from your saved items first. If it has to look
outside them, it says so.

WEEKLY REVIEW

23 3 2

saved, all read best ideas duplicates
0s 96 07 08
Conflicts Surface Review Answer
flag then when relevant weekly with Links
NEVER CAPTURES
shares your notes links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-07.jpg (10.286 s)

~~~text
fo} BOT 61 — SECOND BRAIN

Saved once. Found when it matters.

WHAT YOU GET

+ SAMPLE OUTPUT

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page 4 saved items surfaced
Article: anchoring in Your note: annual plan
Saa$ pricing churn
saved sep 3 saved aug 19

\

=

SUPPORTS EXTENDS

New pricing page

CONTRADICTS. SUPPORTS

wE

Podcast: why we killed
the free tier
saved oct 2

HOW IT

WORKS oe

8 steps Capture
Links, PDFs

RUNS

always on, weekly review

PDF: pricing survey,

1,200 founders
saved jul 28

62 03 04

Read Store Link

in full one record by idea
REPLACES

anotes app you never update

ASK YOUR NOTES

What did | save about annual plans?

Annual plans cut churn in your own data, and the
survey backs it!2!, One podcast argues the opposite
for early-stage teams!3),

[1] your note - aug 19 [2] pdf - jul 28
[3] podcast - oct 2

Answers from your saved items first. If it has to look
outside them, it says so.

WEEKLY REVIEW

23 3 2

saved, all read best ideas duplicates
65 06 07 08
Conflicts Surface Review Answer
flag them when relevant | weekly with Links
NEVER CAPTURES
shares your notes links, posts, PDFs, notes, voice
memos
~~~


### OCR — video-frames/animation-06-frame-08.jpg (11.880 s)

~~~text
© s0t 01 — second Brarn

Saved once. Found when it matters.

WHAT YOU GET

+ SAMPLE OUTPUT

Send it anything you save. It reads it in full, links it by idea and brings it back when you work on that topic.

e you're working on: pricing page

INKING

Article: anchoring in
SaaS pricing
saved sep 3

4 saved items surfaced

ASK YOUR NOTES

jat did | save about annual plans?

Your note: annual plan

churn
saved aug 19

New pricing page

Podcast: why we killed
the free tier
saved oct 2

HOW IT

WORKS oe

8 steps Capture
Links, PDFs

RUNS

always on, weekly review

PDF: pricing survey,
1,200 founders
saved jul 28

02 03 04

Read Store Link

in full one record by idea
REPLACES

anotes app you never update

WEEKLY REVIEW

23 3 2

saved, all read best ideas duplicates
0s 06 07 08
Conflicts Surface Review Answer
flag then when relevant weekly with Links
NEVER CAPTURES
shares your notes links, posts, PDFs, notes, voice
memos
~~~


## Animation 07 — Bot 9: Competitor Monitor

[animated media embedded in X article attached to post] Bot 9: Competitor Monitor

File: post-media/animation-07-16_2116558150950125569.mp4. Preview image: post-media/animation-07-preview.jpg. 12 seconds, no audio.

**Bot 09 — Competitor Monitor — what you get.** Labeled "SAMPLE OUTPUT". Headline: "Only what moved this week". The subtitle says it snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

A mock week-44 report covers 6 rivals with 5 changes:
- Competitor A, pricing: Pro plan $29 → $39/mo (high).
- Competitor B, launch: API plan none → waitlist open (high).
- Competitor C, hiring: sales team 1 → 7 open roles (medium).
- Competitor A, feature: SSO moved from Pro → Team plan (medium).
- Competitor D, copy: homepage "for teams" → "for agencies" (low).

Three interpretation bullets follow, and competitors E and F show nothing material.

Steps: List → Sources → Baseline → Watch → Diff → Score → Report → Silence. Runs a daily check and weekly report; replaces a market analyst's weekly; never "pads a slow week". Asks once for 5–10 competitors, then finds every source.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-07-frame-01.jpg (0.000 s)

~~~text
é BoT 09

COMPETITOR MONITOR — WHAT YOU GET

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

SAMPLE OUTPUT

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once

wHo TYPE WHAT BEFORE > AFTER IMPACT SOURCE

Competitor A Pricing Pro plan $29 > $39 /mo wreH pricing pare

Competitor B Launch API plan none > waitlist open HIGH changelog x

Competitor C Hiring Sales team 1 7 open roles NED job board

Competitor A Feature sso Pro > Team plan NED changelog

Competitor D Copy Homepage “for teams" > “for agencies” Low site

competitor E, F: nothing material this week

Wunies cr 02 83 04 05 66 07 08

8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, first snapshot every day only changes high / Low weekly table no padding

jobs
RUNS REPLACES NEVER ASKS ONCE
daily check, weekly report a market analyst's weekly pads a slow week 5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-02.jpg (1.714 s)

~~~text
© BoT 09

COMPETITOR

MONITOR

WHAT YOU GET

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

SAMPLE OUTPUT

° weekly report - week 44 - 6 rivals - diffed against the baseline S changes - same news once
wHo WHAT BEFORE > AFTER IMPACT source

| Competitor A Pricing Pro plan $29 > $39 /mo aren pricing poe
Competitor B Launch API plan none > waitlist open HIGH changelog
Competitor C Hiring Sales team 1 7 open roles NED job board
Competitor A Feature sso Pro > Team plan NED changelog
Competitor D Copy Homepage “for teams" > “for agencies” Low site
competitor E, F: nothing material this week
Wunies e1 62 83 04 05 66 07 08
8 steps List Sources Baseline Watch Diff Score Report Silence

5-10 rivals site, price, first snapshot every day only changes high / Low weekly table no padding
sees

RUNS REPLACES NEVER ASKS ONCE

daily check, weekly report

a market analyst's weekly

pads a slow week

5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-03.jpg (3.429 s)

~~~text
fo} BOT 09

COMPETITOR

MONITOR

WHAT YOU GET

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

SAMPLE OUTPUT

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once
wHo TYPE WHAT BEFORE > AFTER IMPACT source

| Competitor A Pricing Pro plan $29 > $39 / mo are pricing page

| Competitor B Launch API plan none > waitlist open HIGH changplog
Competitor C Hiring Sales team 1 7 open roles NED job board
Competitor A Feature sso Pro > Team plan NED changelog
Competitor D Copy Homepage “for teams" > “for agencies” Low site
competitor E, F: nothing material this week
Wunies e1 82 83 04 05 66 07 08
8 steps List Sources Baseline Watch Diff Score Report Silence

5-10 rivals site, price, first snapshot every day only changes high / Low weekly table no padding
jobs —

RUNS REPLACES NEVER ASKS ONCE

daily check, weekly report

a market analyst's weekly

pads a slow week

5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-04.jpg (5.143 s)

~~~text
x
@ 80T 09 — COMPETITOR MONITOR — WHAT YOU GET . SAMPLE OUTPUT

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once
wHo TYPE WHAT BEFORE > AFTER INPACT source

| Competitor A Pricing Pro plan $29 > $39 / mo aren pricing page

| Competitor B Launch API plan none ~ waitlist open HIGH changelog

| Competitor C Hiring Sales team 1 7 open roles MEO job bpard
Competitor A Feature sso Pro > Team plan NED changelog
Competitor D Copy Homepage “for teams" > “for agencies” Low site

Ais moving upmarket. Our $29 plan is now
the cheapest in the category.

competitor E, F: nothing material this week

How IT

pone a1 02 03 84 0s 86 07 08
8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, inst snapshot every day only changes high / Low weekly table no padding
jobs
RUNS REPLACES. NEVER ASKS ONCE
daily check, weekly report a market analyst's weekly pads a slow week 5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-05.jpg (6.857 s)

~~~text
fo} BOT 09

COMPETITOR MONITOR

WHAT YOU GET

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

SAMPLE OUTPUT

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once
wHo TYPE WHAT BEFORE > AFTER INPACT source
| Competitor A Pricing Pro plan $29 > $39 / mo aren pricing page
| Competitor B Launch API plan none > waitlist open HIGH changelog
| Competitor C Hiring Sales team 1 7 open roles NED job board
Competitor A Feature sso Pro > Team plan NED changgtog
Competitor D Copy Homepage “for teams" > “for agencies” Low site
Ais moving upmarket. Our $29 plan is now B is chasing power users. Ship our export
the cheapest in the category. feature before their API opens.
competitor E, F: nothing material this week
Monte. e1 62 83 04 65 66 07 08
8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, inst snapshot every day only changes high / Low weekly table no padding
jobs
RUNS REPLACES NEVER ASKS ONCE

daily check, weekly report

a market analyst's weekly

pads a slow week

5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-06.jpg (8.571 s)

~~~text
fo} BOT 69 — COMPETITOR MONITOR — WHAT YOU GET . SAMPLE OUTPUT

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once
wHo TYPE WHAT BEFORE > AFTER INPACT source

| Competitor A Pricing Pro plan $29 > $39 / mo aren pricing page

| Competitor B Launch API plan none > waitlist open HIGH changelog

| Competitor C Hiring Sales team 1 7 open roles NED job board

| Competitor A Feature sso Pro > Team plan NEO changelog

| Competitor D Copy Homepage “for teams" > “for agencies” Low ale
Ais moving upmarket. Our $29 plan is now Bis chasing power users. Ship our export Cis building outbound. Expect cold emails
the cheapest in the category. feature before their API opens. to our customers this quarter.

competitor E, F: nothing material this week

How IT

pone a1 02 03 04 0s 06 07 08
8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, inst snapshot every day only changes | high / Low weekly table _no padding
jobs
RUNS REPLACES. NEVER ASKS ONCE
daily check, weekly report a market analyst's weekly pads a slow week 5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-07.jpg (10.286 s)

~~~text
@ vor oy — comperrtoR MONITOR — WHAT YoU GET SAMPLE OUTPUT

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once
wHo TYPE WHAT BEFORE > AFTER INPACT source

| Competitor A Pricing Pro plan $29 > $39 / mo aren pricing page

| Competitor B Launch API plan none ~ waitlist open HIGH changelog

| Competitor C Hiring Sales team 1 7 open roles NED job board

| Competitor A Feature sso Pro > Team plan NEO changelog

| Competitor D Copy Homepage “for teams" > “for agencies” Low site
Ais moving upmarket. Our $29 plan is now B is chasing power users. Ship our export Cis building outbound. Expect cold emails
the cheapest in the category. feature before their API opens. to our customers this quarter.

competitor E, F: nothing material this week

wou aT aa ee es ak es 6 a 08
8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, inst snapshot every day only changes high / Low eekly table no padding
jobs
RUNS REPLACES NEVER ASKS ONCE
daily check, weekly report a market analyst's weekly pads a slow week 5-10 competitors, then finds
every source
~~~


### OCR — video-frames/animation-07-frame-08.jpg (11.880 s)

~~~text
fo} BOT 09

COMPETITOR

MONITOR

WHAT YOU GET

Only what moved this week

It snapshots every rival once, then checks pricing pages, changelogs and job boards against that baseline every day.

SAMPLE OUTPUT

° weekly report - week 44 - 6 rivals - diffed against the baseline 5 changes - same news once

wHo TYPE WHAT BEFORE > AFTER IMPACT SOURCE

Competitor A Pricing Pro plan $29 > $39 / mo nreH pricing! pave

Competitor B Launch API plan none > waitlist open HIGH changelog r

Competitor C Hiring Sales team 1 7 open roles NED job board

Competitor A Feature sso Pro > Team plan NED changelog

Competitor D Copy Homepage “for teams" > “for agencies” Low site

competitor E, F: nothing material this week

Monte. e2 02 83 04 65 96 07 08

8 steps List Sources Baseline Watch Diff Score Report Silence
5-10 rivals site, price, first snapshot every day only changes high / Low weekly table no padding

jobs
RUNS REPLACES NEVER ASKS ONCE

daily check, weekly report

a market analyst's weekly

pads a slow week

5-10 competitors, then finds

every source
~~~


## Animation 08 — Bot 10: Personal X Assistant

[animated media embedded in X article attached to post] Bot 10: Personal X Assistant

File: post-media/animation-08-16_2116557907533631488.mp4. Preview image: post-media/animation-08-preview.jpg. 12 seconds, no audio.

**Bot 10 — Personal X Assistant — what you get.** Labeled "SAMPLE OUTPUT". Headline: "Your queue at 08:00. Approve, edit or kill." The subtitle describes a researcher, writer and hook specialist for X that learns the user's voice from their last 50 posts.

A mock queue contains three drafts with Approve, Edit and Kill controls, each with a character count and no hashtags. They begin: "most people automate the wrong half of their week...", "I stopped reading 20 group chats...", and "3 prompts i run every morning before i open email...". Side panels show 56 DMs + mentions (3 need the user, 12 have a reply drafted, 41 ignored) and 5 drafted reply openings. Last week's panel says 3 posts beat the user's median, sharing the pattern of a number in the first line and a list below it.

Steps: Voice → Scan → Hooks → Draft → Triage → Track → Queue → Approve. Runs daily at 08:00; replaces a social media assistant; never posts, replies or DMs for the user. Setup asks once for niche, 20 accounts, posting times and 3 best posts.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-08-frame-01.jpg (0.000 s)

~~~text
roy BoT 10

PERSONAL X ASSISTANT

WHAT YOU GET

SAMPLE

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts arid hands you one queue a day.

e today's queve - 3 drafts in

your voice

outlier -

most people automate the wrong half of their week. here's the half that

pays back first V

Pm edit Kill

4.1x that account's median

nothing posts without you

Ly

digests. what changed:

angle: trending in your niche

your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

3 prompts i run every morning before i open email. copy them:

HOW IT

WORKS é1
8 steps Voice
learn my style
RUNS
daily at 08:00

03
Hooks

REPLACES

a social media assistant

posts, replies or DMs for you

os

Triage

bits

mentions

DMS + MENTIONS - 56
Needs you

Reply drafted

Ignore

Deals and press sorted to the top.

REPLY OPENINGS

5 drafted for posts from your 20 accounts

Each one adds a pt

t, not “great post’

LAST WEEK
3 posts beat your median
Shared pattern: a number in the first line and a list
below it.
86 97 68
Track Approve
on I post

ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts

OUTPUT
~~~


### OCR — video-frames/animation-08-frame-02.jpg (1.714 s)

~~~text
PERSONAL X ASSISTANT

© BoT 10

WHAT YOU

SAMPLE OUTPUT

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

e today's queue - 3 drafts in your voice

outlier -

most people automate the wrong half of their week. here's the half that

pays back first V

Ly

4.1x that account's median

nothing posts without you

your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

digests. what changed:

angle: trending in your niche

3 prompts i run every morning before i open email. copy them:

HOW IT
WORKS

8 steps Voice Scan
20 accounts

a1 a2

RUNS REPLACES

daily at 08:00

a social media assistant

posts, replies or DMs for you

os

Triage

pits

mentions

DNS + MENTIONS - 56

Needs you e 3
Reply drafted —= 12
Ignore 41

Deals and press sorted to the top.

REPLY OPENINGS

5 drafted for posts from your 20 accounts

Each one adds a ps

t, not “great post’

LAST WEEK
3 posts beat your median

Shared pattern: a number in the first line and a list
below it.

06 07 08

Approve

I post

ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts
~~~


### OCR — video-frames/animation-08-frame-03.jpg (3.429 s)

~~~text
© sot 16 — PERSONAL x ASSISTANT

SAMPLE OUTPUT

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

° today's queve © 3 drafts in your

angle: outlier - 4.1x that account's median

most people automate the wrong half of their week. here's the half that

pays back first V

Ly

nothing posts without you

angle: your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

digests. what changed:

angle: trending in your niche

3 prompts i run every morning before i open email. copy them:

HOW IT
WORKS

8 steps. Voice Scan

a1 02

RUNS REPLACES

daily at 08:00 a social media assistant

20 account:

reply openings

DHS + MENTIONS - 56
Needs you e
Reply drafted

Ignore

Deals and press sorted to the top.

REPLY OPENINGS

Each one adds a pr

t, not “great post’

times, 3 best posts

5 drafted for posts from your 20 accounts

12
41

LAST WEEK
3 posts beat your median
Shared pattern: a number in the first line and a list
below it.
86 97 68
Track Approve
on I post
ASKS ONCE
posts, replies or DMs for you niche, 20 accounts, posting
~~~


### OCR — video-frames/animation-08-frame-04.jpg (5.143 s)

~~~text
PERSONAL X ASSISTANT — WHAT YOU GET

© 207 10

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

° today's queue - 3 drafts in your voice

angle: outlier - 4.1x that account's median

most people automate the wrong half of their week. here's the half that

pays back first V

angle: your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

digests. what changed:

nothing posts without you

angle: trending in your niche

3 prompts i run every morning before i open email. copy them:

HOW IT

WORKS 1 02 83
8 steps. Voice Scan

RUNS REPLACES

daily at 08:00 a social media assistant

04
Draft

3 posts

posts, replies or DMs for you

ER

os

Triage

bits

mentions

SAMPLE OUTPUT
DMS + MENTIONS - 56

Needs you e 3
Reply drafted ——a 12
Ignore a

Deals and press sorted to the top.

5 drafted for posts from your 20 accounts

Each one adds a point, not “great post

LAST
3 posts beat your median

Shared pattern: a number in the first line and a list
below it.

WEEK

06 07 08
Approve

I post

ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts
~~~


### OCR — video-frames/animation-08-frame-05.jpg (6.857 s)

~~~text
© BOT 16 — PERSONAL X ASSISTANT

SAMPLE OUTPUT

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

° today's queve © 3 drafts in your

angle: outlier - 4.1x that account's median

most people automate the wrong half of their week. here's the half that

pays back first V

angle: your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

digests. what changed:

nothing posts without you

Needs you

Ignore

Reply drafted

DNS + MENTIONS - 56

e 3
=> 12
41

Deals and press sorted to the top.

angle: trending in your niche

3 prompts i run every morning before i open email. copy them:

LAST WEEK

5 drafted for posts from your 20 accounts

Each one adds a pt

t, not “great post’

3 posts beat your median

HOW IT
WORKS

8 steps. Voice Scan

20 aci

a1 02

RUNS

daily at 08:00

a social media assistant

below it.
os 06

Triage Track

DMs + mentions

posts, replies or DMs for you

Shared pattern: a number in the first line and a list

07 08

Approve

I post

ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts
~~~


### OCR — video-frames/animation-08-frame-06.jpg (8.571 s)

~~~text
© 80T 16 — PERSONAL x ASSISTANT — WHAT YoU GET 9 SAMPLE OUTPUT

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

° today's queue - 3 drafts in your voice nothing posts without you

DMS + MENTIONS - 56
outlier - 4.1x that account's median Needs you e 3
most people automate the wrong half of their week. here's the half that Reply drafted 2

pays back first V
Ignore 41

Deals and press sorted to the top.

angle: your own winner, new angle
i stopped reading 20 group chats. one bot reads them and sends me 2
digests. what changed:

REPLY OPENINGS

5 drafted for posts from your 20 accounts

Each one adds a pol

not "great post

LAST WEEK

angle: trending in your niche .
E . 7 ys 3 posts beat your median
3 prompts i run every morning before i open email. copy them:
Shared pattern: a number in the first line and a list

@eD Edit kill below it.

HOW IT
WORKS

8 steps Voice Scan Hooks Draft Triage Track Queue Approve

reply openings 3 posts DMs + mentions | what won one list I post

a1 a2 03 04 os 06 07 08

RUNS REPLACES ASKS ONCE

daily at 08:00 a social media assistant posts, replies or DMs for you niche, 20 accounts, posting
times, 3 best posts
~~~


### OCR — video-frames/animation-08-frame-07.jpg (10.286 s)

~~~text
© 207 10

PERSONAL X ASSISTANT — WHAT YOU GET

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

e today's queve

most people automate the wrong half of their week. here's the half that

3 drafts in your voice

outlier + 4.1x that account's median

pays back first V

i stopped reading 20 group chats. one bot reads them and sends me 2

your own winner, new angle

digests. what changed:

nothing posts without you

SAMPLE OUTPUT
DHS + MENTIONS - 56

Needs you e 3
Reply drafted ——a 12
Ignore a

Deals and press sorted to the top.

angle

3 prompts i run every morning before i open email. copy them:

trending in your niche

LAST WEEK

5 drafted for posts from your 20 accounts

Each one adds a pol

not "great post

3 posts beat your median

HOW IT

WORKS 1 02 83

8 steps Voice Scan Hooks

RUNS REPLACES

daily at 08:00 a social media assistant

below it.
0s 96
Triage Track

posts, replies or DMs for you

Shared pattern: a number in the first line and a list

07 68

Queue Approve

one list T post
ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts
~~~


### OCR — video-frames/animation-08-frame-08.jpg (11.880 s)

~~~text
© 207 10

PERSONAL X ASSISTANT

WHAT YOU GET

SAMPLE

OUTPUT

Your queue at 08:00. Approve, edit or kill.

Your researcher, writer and hook specialist for X. It learns your voice from your last 50 posts and hands you one queue a day.

e today's queve

3 drafts in your voice

nothing posts without you

angle: outlier -

most people automate the wrong half of their week. here's the half that

pays back first V

4.1x that account's median

Needs you

Ignore

Reply drafted

DNS + MENTIONS - 56

Deals and press sorted to the top.

Ly

angle: your own winner, new angle

i stopped reading 20 group chats. one bot reads them and sends me 2

digests. what changed:

angle: trending in your niche

3 prompts i run every morning before i open email. copy them:

HOW IT

WORKS e1

8 steps Voice
RUNS

daily at 08:00

02 03
Scan

20 account:

REPLACES

a social media assistant

04
Draft

3 posts

LAST WEEK

5 drafted for posts from your 20 accounts

Each one adds a pt

t, not “great post’

3 posts beat your median
Shared pattern: a number in the first line and a list

below it.

0s 06
Triage

DMs + mentions

NEVER

posts, replies or DMs for you

07 08
Queue Approve
ASKS ONCE

niche, 20 accounts, posting
times, 3 best posts
~~~


## Animation 09 — Bot 8: Lead List Builder

[animated media embedded in X article attached to post] Bot 8: Lead List Builder

File: post-media/animation-09-16_2116558391627689985.mp4. Preview image: post-media/animation-09-preview.jpg. 12 seconds, no audio.

**Bot 08 — Lead List Builder — what you get.** Labeled "SAMPLE OUTPUT". Headline: "50 leads. Each one with proof." The subtitle says every lead comes with a public, dated signal and a link to prove it; no evidence, no row; stops at 50 qualified leads.

A mock funnel goes from 214 found → 87 with a real signal → 63 with the right person → 50 kept. Dropped: 127 with no dated signal, 24 with no public contact, 13 weaker fit.

The leads.csv table shows four sample companies (Fintech, Dev tools, E-commerce, Agency), each with a person, a dated signal and a fit score. A four-line draft opener for the first row is labeled "NEVER SENT" and has an Approve button.

Steps: ICP → Search → Validate → Enrich → Dedupe → Score → Draft → Stop. Runs on demand, stops at 50; replaces hours of manual prospecting; never guesses emails or sends. Asks once for offer, role, size, region and 3 fit signals.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-09-frame-01.jpg (0.000 s)

~~~text
roy BoT 08 LEAD LIST BUILDER — WHAT YOU GET SAMPLE OUTPUT

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL e leads.csv - 59 rows no evidence = dropped
Found 0 COMPANY PERSON SIGNAL + EVIDENCE
match your company profile . a
Fintech - 40 people Head of Growth Hiring 2 SDRs - Oct 21 Link
Real signal 0
Dev tools - 25 people Founder Raised a seed round - Oct 14 =
public, dated, with a Link
Right person ie) E-commerce - 60 people Marketing lead Switched CRM : Oct 9 Link
naned by rote, public contact
Agency - 15 people Owner New service page - Oct 2 Link e
Kept {0}
stops here
dropped: 127 no dated signal
24 no public contact - 13 weaker
Fit
how IT
Pees a1 oz 03 04 0s 06 07 08
8 steps IcP Search Validate Enrich Dedupe Score Draft Stop
who to find natching real signal night person one row each —=«fit + timing ——-Line opener —at. 50
companies
RUNS REPLACES NEVER ASKS ONCE
on demand, stops at 50 hours of manual prospecting guesses emails or sends offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-02.jpg (1.714 s)

~~~text
@ 807 68 — LEAD LIST BUILDER — WHAT YoU GET SAMPLE OUTPUT

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL e leads.csv - 50 rows no evidence = dropped

Found 214

COMPANY PERSON SIGNAL + EVIDENCE

match your company profile

‘intech - 40 people Head of Growth Hiring 2 SDRs - Oct 21 UK
Real signal 87
—— Dev tools - 25 people Founder Raised a seed round « Oct 14 Link
public, dated, with a Link
Right person 63 E-commerce - 60 people Marketing lead Switched CRM : Oct 9 Link
—
naned by rote, public contact

Agency - 15 people Owner New service page - Oct 2 Link e
Kept 50
—
stops here
dropped: 127 no dated signal
24 no public contact - 13 weaker
Fit
wow IT 0 0 0s 0 0s 0 07 os
8 steps Icp Search Validate Enrich Dedupe Score Draft Stop
who to find natching real signal night person one row each —=«fit + timing —-Line opener — at. 50
swonpanies
RUNS REPLACES NEVER ASKS ONCE
on demand, stops at 50 hours of manual prospecting guesses emails or sends offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-03.jpg (3.429 s)

~~~text
© 20T 08 — LEAD LIST BUILDER — WHAT YoU GET SAMPLE OUTPUT

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL e leads.csv - 59 rows no evidence = dropped
Found 214 COMPANY PERSON SIGNAL + EVIDENCE FIT
match your company profile . rat
| Fintech - 40 people Head of Growth Hiring 2 SDRs - Oct 21 Link
Real signal 87
———— | Dev tools - 25 people Founder Raised a seed round : Oct 14 Link
public, dated, with a Link Ly
Right person 63 E-commerce - 60 people Marketing lead Switched CRM : Oct 9 Link
—
naned by rote, public contact
Agency - 15 people Owner New service page - Oct 2 Link e

Kept 50
—
stops here
dropped: 127 no dated signal
24 no public contact - 13 weaker
Fit
wow IT 0 0 03 0 0s 0 07 os
8 steps IcP Search Validate Enrich Dedupe Score Draft Stop

who to find natching real signal night person one row each -—=«fit + timing ——-Line opener — at. 50

companies os

RUNS REPLACES NEVER ASKS ONCE
on demand, stops at 50 hours of manual prospecting guesses emails or sends offer, role, size, region, 3 fit

signals
~~~


### OCR — video-frames/animation-09-frame-04.jpg (5.143 s)

~~~text
© 207 08

LEAD LIST BUILDER

WHAT YOU GET

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL
Found

match your company profile

Real signal
——
public, dated, with a Link

Right person
=
naned by role, public contact

Kept
—
stops here

dropped: 427 no dated signal
24 no public contact
Fit

HOW IT
WORKS:

8 steps IcP

who to find

on

RUNS
on demand, stops at 50

e leads.csv » SO rows

214

COMPANY PERSON

| Fintech - 40 people Head of Growth

87

| Dev tools : 25 people Founder

SAMPLE OUTPUT

no evidence = dropped

SIGNAL + EVIDENCE FIT

Hiring 2 SDRs - Oct 21 Link

Raised a seed round : Oct 14 Link

r

63 E-commerce - 60 people Marketing lead

Switched CRM - Oct 9 Link

Agency - 15 people Owner

50

13 weaker

02 03 04 0s

Search Validate Enrich

matching Peal signal right person
companies

REPLACES NEVER

hours of manual prospecting

Dedupe

one row each

guesses emails or sends

New service page - Oct 2 Link e

06 07 08

Score Draft Stop
fit + timing 4-Line opener at. 50

ASKS ONCE

offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-05.jpg (6.857 s)

~~~text
LEAD LIST BUILDER

© BOT 08

WHAT YOU GET

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL

214

Found

match your company profile

Real signal 87
—
public, dated, with 2 Link

Right person 63
—
naned by role, public contact

e leads.csv

COMPANY

| Fintech - 40 people

| Dev tools: 25 people

+ 5 rows

PERSON

Head of Growth

Founder

SAMPLE OUTPUT

no evidence = dropped

SIGNAL + EVIDENCE

Hiring 2 SDRs - Oct 21 Link

Raised a seed round - Oct 14 Link

( E-commerce - 60 people

Marketing lead

Switched CRM - Oct 9 Link

rk

Agency - 15 people Owner New service page - Oct 2 tink e

Kept 50

—

stops here

dropped: 127 no dated signal

24 no public contact - 13 weaker

fit

How IT gy ce 5 ct & a a ro

Ftens cP Search Validate Enrich Dedupe Score Draft stop
who to find matching real signal right person one row each fit + timing 4-Line opener at 50

companies
RUNS REPLACES NEVER ASKS ONCE

on demand, stops at 50

hours of manual prospecting

guesses emails or sends

offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-06.jpg (8.571 s)

~~~text
© 207 08

LEAD LIST BUILDER

WHAT YOU GET

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL
Found

match your company profile

Real signal
——
public, dated, with a Link

Right person
=
naned by role, public contact

Kept
—
stops here

dropped: 427 no dated signal

214

87

63

50

e leads.csv

COMPANY

| Fintech - 40 people
| Dev tools: 25 people

| E-commerce - 60 people

+ 5 rows

PERSON

Head of Growth

Founder

Marketing lead

SIGNAL + EVIDENCE

Hiring 2 SDRs - Oct 21 Link

Raised a seed round : Oct 14 Link

Switched CRM - Oct 9 Link

SAMPLE OUTPUT

no evidence = dropped

[ Agency - 15 people

Owner

New service page - Oct 2 Link e

Ly

DRAFT OPENER - ROW 01

Saw you're hiring two SDRs this month. We help teams your size get new reps
booking calls in their first two weeks. Worth a look at the 1-page playbook?

24 no public contact - 13 weaker
Fit
how IT
oti o1 02 03 04
8 steps IcP Search Validate
who to find natching real signal
companies
RUNS REPLACES

on demand, stops at 50

hours of manual prospecting

Enrich
right person

0s 06

Dedupe Score
one row each fit « timing

NEVER
guesses emails or sends

4 LINES

NEVER SENT

07 08
Draft

4-Line opener

Stop
at 50

ASKS ONCE

offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-07.jpg (10.286 s)

~~~text
© 207 08

LEAD LIST BUILDER

WHAT YOU GET

5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL
Found

match your company profile

Real signal
——
public, dated, with a Link

Right person
=
naned by role, public contact

Kept
—
stops here

dropped: 427 no dated signal

214

87

63

50

e leads.csv

COMPANY

| Fintech - 40 people
| Dev tools: 25 people

| E-commerce - 60 people

+ 5 rows

PERSON

Head of Growth

Founder

Marketing lead

SIGNAL + EVIDENCE

Hiring 2 SDRs - Oct 21 Link

Raised a seed round - Oct 14 Link

Switched CRM - Oct 9 Link

SAMPLE OUTPUT

no evidence = dropped

| Agency - 15 people

Owner

New service page - Oct 2 Link e

DRAFT OPENER - ROW O1

Saw you're hiring two SDRs this month. We help teams your size get new reps
booking calls in their first two weeks. Worth a look at the 1-page playbook?

24 no public contact - 13 weaker
Fit
how IT
oti o1 02 03 04
8 steps IcP Search Validate
who to find natching real signal
companies
RUNS REPLACES

on demand, stops at 50

hours of manual prospecting

Enrich
right person

0s 06

Dedupe Score
one row each = fit + timing

NEVER
guesses emails or sends

4 LINES

NEVER SENT

07 08
Draft

4-Line opener

Stop
at 50

ASKS ONCE

offer, role, size, region, 3 fit
signals
~~~


### OCR — video-frames/animation-09-frame-08.jpg (11.880 s)

~~~text
5O leads. Each one with proof.

Every lead comes with a public, dated signal and a link to prove it. No evidence, no row. It stops at 50 qualified leads.

THE FUNNEL e leads.csv - 59 rows no evidence = dropped
Found (e) COMPANY PERSON SIGNAL + EVIDENCE
natch your company profile ; _
Fintech - 40 people Head of Growth Hiring 2 SDRs - Oct 21 Link
Real signal ie)
Dev tools - 25 people Founder Raised a seed round - Oct 14 os
public, dated, with a Link
Right person (0) E-commerce - 60 people Marketing lead Switched CRM : Oct 9 Link
naned by rote, public contact
Agency - 15 people Owner New service page - Oct 2 Link e
Kept 10)
stops here
dropped: 127 no dated signal
24 no public contact - 13 weaker
Fit
wow IT 0 0 03 0 0s 0s 07 os
8 steps IcP Search Validate Enrich Dedupe Score Draft Stop
who to find matching real signal right person one row each fit + timing 4-Line opener at 50
companies
RUNS REPLACES NEVER ASKS ONCE
on demand, stops at 50 hours of manual prospecting guesses emails or sends offer, role, size, region, 3 fit
signals
~~~


## Animation 10 — Bot 2: Build-Anything Agent

[animated media embedded in X article attached to post] Bot 2: Build-Anything Agent

File: post-media/animation-10-16_2116559972150497280.mp4. Preview image: post-media/animation-10-preview.jpg. 12 seconds, no audio.

**Bot 02 — Build-Anything Agent — the build loop.** Labeled "SAMPLE OUTPUT". Headline: "It proves it works before it hands it over". The subtitle says to describe a tool in plain words; it asks 5 questions, writes a spec you approve and shows a real run before handing over.

A one-page mock spec.md for invoice_to_sheet lists five questions, input (a folder of PDF invoices), output (a CSV with date, vendor, total, VAT), monthly use, its own cloud machine, and done criteria (48/48 sample invoices parse, 0 errors). Approve spec and Edit buttons appear.

The test panel shows a first run parsing 46/48 invoices with 2 invoices missing a VAT line, a fix that defaults VAT to 0 and flags it, and a second run parsing 48/48 with total $12,480.00. It lists tested and untested data. Handover takes three steps: drop invoices into /invoices, run python invoice_to_sheet.py, open invoices.csv. Some lower handover lines are faint in the viewed frame.

Steps: Describe → Ask → Spec → Build → Test → Prove → Fix → Hand over. Runs on demand; replaces a contract developer for small tools; never deploys or spends without your OK. Rule: max 3 fix loops, then it says what blocks.

The animation keeps the same dark dashboard layout while a cursor moves across it, highlighting successive rows or panels and steps in the bottom workflow.

### OCR — video-frames/animation-10-frame-01.jpg (0.000 s)

~~~text
@ cor 02 — surio-anvrnrns asent — THE BurLD Looe .(SanPe auTeut

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.md - 1 page approved before any code e step 86 - prove Peal input, real output

asked first: inputs? outputs? —_who uses it?

where it runs? what is done?

te aL invoice_to_sheet

rnpur a folder of PDF invoices
OUTPUT one CSV row per invoice: date, vendor, total, VAT HAND OVER HOW TO RUN IT IN 3 STEPS
UseD By you, once a month

its own cloud machine

DONE WHEN 48 / 48 sample invoices parse, 0 errors

How

iT

ome a1 02 03 04 0s 06 07 08
8 steps Describe Ask Spec Build Test Prove Fix Hand over
plain words 5 questions 1 page real input real output max 3 Loops 3-step run
RUNS REPLACES NEVER THE RULE
on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what
blocks
~~~


### OCR — video-frames/animation-10-frame-02.jpg (1.714 s)

~~~text
@ 807 02 — eurLo-anyTwine ASeNT — THE BUILD LooP

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

SAMPLE OUTPUT

e spec.md - 1 page approved before any code e step 86 - prove Peal input, real output

asked first: inputs? outputs? who uses it? $ python invoice_to_sheet.py samples/

where it runs? what is done?

| ool invoice_to_sheet

frveur a folder of PDF invoices

OUTPUT one CSV row per invoice: date, vendor, total, VAT HAND OVER - HOW TO RUN IT IN 3 STEPS
useo By you, once a month

its own cloud machine

DONE WHEN 48 / 48 sample invoices parse, 0 errors

Approve spec JMMEla nothing is built until you approve

How

iT

pone oa 02 03 04 0s 06 07 08

8 steps Describe Ask Spec Build Test Prove Fix Hand over
plain words 5 questions 1 page smallest real input real output max 3 Loops 3-step run

RUNS REPLACES NEVER THE RULE

on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what

blocks
~~~


### OCR — video-frames/animation-10-frame-03.jpg (3.429 s)

~~~text
& cot 02 — surco-anytHrNne agent — THE BUILD Loop | SANPLE OUTPUT

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.md 1 page approved before any code e step 06 - prove real input, real output
asked first: inputs? | outputs? who uses it? $ python invoice_to_sheet.py samples/
waaeeieiruns ey (maki Gane x run 1: 46 / 48 parsed - 2 invoices with no VAT Line
| ool invoice_to_sheet
[reer a folder of PDF invoices
foureur ‘one CSV row per invoice: date, vendor, total, VAT HAND OVER - HOW TO RUN IT IN 3 STEPS
USED BY you, once a month

its own cloud machine

DONE WHEN 48 / 48 sample invoices parse, 0 errors

Approve spec Jama nothing is built until you approve

How IT

pone oa 02 03 04 0s 06 07 08
8 steps Describe Ask Spec Build Test Prove Fix Hand over
plain words 5 questions 1 page snallest real input real output nax 3 Loops 3-step run
RUNS REPLACES NEVER THE RULE
on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what
blocks
~~~


### OCR — video-frames/animation-10-frame-04.jpg (5.143 s)

~~~text
© 807 02

BUILD-ANYTHING AGENT — THE BUILD LooP

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.nd

asked first

where it runs:

foreer

1 page

inputs?

approved before any code

outputs? who uses it?

2 what is done?

invoice_to_sheet

a folder of PDF invoices

‘one CSV row per invoice: date, vendor, total, VAT

fiseo ey

you, once a month

R

on

DONE WHEN

its own cloud machine

48 / 48 sample invoices parse, 0 errors

Approve spec JMMElg

HOW IT
WORKS

8 steps

RUNS

on demand

a1

Describe
plain words

nothing is built until you approve

2 04

Ask Build

5 questions smallest
os

REPLACES

a contract dev for small tools

step 86 - prove

SAMPLE OUTPUT

Peal input, real output

$ python invoice_to_sheet.py samples/
x run 1: 46 / 48 parsed - 2 invoices with no VAT Line

HAND OVER - HOW TO RUN IT IN 3
os 06
Test Prove
real input real output
NEVER

deploys or spends without OK

STEPS

07 08
Fix Hand over
max 3 Loops 3-step run
THE RULE

max 3 fix loops, then it says what
blocks
~~~


### OCR — video-frames/animation-10-frame-05.jpg (6.857 s)

~~~text
© sor o2

BUILD-ANYTHING AGENT — THE BUILD LooP

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.nd

asked first

where it runs:

1 page

inputs?

approved before any code

outputs? who uses it?

2 what is done?

| ool invoice_to_sheet

[reer a folder of PDF invoices

° TPUT ‘one CSV row per invoice: date, vendor, total, VAT
fre By you, once a month

lruns ow its own cloud machine

DONE WHEN

48 / 48 sample invoices parse, 0 errors

Approve spec JMMEa

How IT
WORKS

8 steps

RUNS

on demand

a1
Describe
plain words

nothing is built until you approve

2 03 04

Ask Build

5 questions smallest
REPLACES

a contract dev for small tools

e step 86 - prove

SAMPLE OUTPUT

Peal input, real output

$ python invoice_to_sheet.py samples/
x run 1: 46 / 48 parsed - 2 invoices with no VAT Line

vy run 2: 48 / 48 parsed - 0 errors - total $12,480.00

HAND OVER - HOW TO RUN IT IN 3
01 Drop invoices into /invoices
65 06
Test Prove
real input real output
NEVER

deploys or spends without OK

STEPS

07 08
Fix Hand over
max 3 Loops 3-step run

THE RULE

max 3 fix loops, then it says what
blocks
~~~


### OCR — video-frames/animation-10-frame-06.jpg (8.571 s)

~~~text
G07 02 — eurLo-anyTHiNc AGENT — THE BUILD Loop . SAMPLE ouTPUT

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.md 1 page approved before any code e step 06 - prove real input, real output
asked first: inputs? | outputs? who uses it? $ python invoice_to_sheet.py samples/
Be aS Ie IGE? x run 1: 46 / 48 parsed - 2 invoices with no VAT Line
fore ntcice torenest y run 2: 48 / 48 parsed - @ errors - total $12,480.00
[reer a folder of PDF invoices
foreer ‘one CSV row per invoice: date, vendor, total, VAT HAND OVER - HOW TO RUN IT IN 3 STEPS
1 Drop invoices into
Joro ev you, once a month at Drop invoices inte (UASIEES
62 Run python invoice_to_sheet.py
fons ow its own cloud machine 3 Open invoices.csv , one row per invoice

fo NE WHEN 48 / 48 sample invoices parse, 0 errors

Approve spec Jama nothing is built until you approve

How IT

pone a1 02 03 04 0s 06 07 08

8 steps Describe Ask Build Test Prove Fix Hand over
plain words 5 questions smallest real input real output max 3 Loops 3-step run

RUNS REPLACES NEVER THE RULE

on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what

blocks
~~~


### OCR — video-frames/animation-10-frame-07.jpg (10.286 s)

~~~text
© sor 02 — BvrLo-anyTHING AGENT — THE BUILD LOOP | SAMPLE OUTPUT

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.md 1 page approved before any code e step 66 - prove real input, real output
asked first: inputs? outputs? who uses it? $ python invoice_to_sheet.py samples/
Dherecitrrunes’)( wise is, done? x run 1: 46 / 48 parsed - 2 invoices with no VAT Line
Joo. ‘nvolee to aheat v run 2: 48 / 48 parsed - 0 errors - total $12,480.00
[reer a folder of PDF invoices
fore ‘one CSV row per invoice: date, vendor, total, VAT HAND OVER - HOW TO RUN IT IN 3 STEPS
Joe yauoncaaenn 61 Drop invoices into /invoices
02 Run python invoice to_sheet.py
fons ow its own cloud machine 03 Open invoices.csv , one row per invoice
ffove WHEN 48 / 48 sample invoices parse, 0 errors renner wexr reatuRE
scanned images need OCR first email the CSV on the 1st
Approve spec MEIN nothing is built until you approve
wow tT a 02 0s on 0s 06 ” oe
8 steps Describe Ask Spec Build Test Prove Fix Hand over
plain words 5 questions 1 page smallest real input real output max 3 Loops 3-step run
ve
RUNS REPLACES NEVER THE RULE
on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what

blocks
~~~


### OCR — video-frames/animation-10-frame-08.jpg (11.880 s)

~~~text
© sor 02 — suro-anyturno AseNT — THE euro Loop . (CGaNPLE output

It proves it works before it hands it over

Describe a tool in plain words. It asks 5 questions, writes a spec you approve and shows a real run before it Hands over.

e spec.md 1 page approved before any code e step 86 - prove Peal input, real output

asked first: inputs? outputs? —_who uses it?

where it runs? what is done?

TooL invoice_to_sheet

INPUT a folder of PDF invoices

OUTPUT ‘one CSV row per invoice: date, vendor, total, VAT HAND OVER - HOW TO RUN IT IN 3 STEPS
USED BY you, once a month

RUNS ON its own cloud machine

DONE WHEN 48 / 48 sample invoices parse, 0 errors

Approve spec JMMEla nothing is built until you approve

How IT

pone oa 02 03 04 0s 06 07 08
8 steps Describe Ask Spec Build Test Prove Fix Hand over
plain words 5 questions 1 page snallest real input reat output max 3 loops S-step run
version
RUNS REPLACES NEVER THE RULE
on demand a contract dev for small tools deploys or spends without OK max 3 fix loops, then it says what
blocks
~~~

