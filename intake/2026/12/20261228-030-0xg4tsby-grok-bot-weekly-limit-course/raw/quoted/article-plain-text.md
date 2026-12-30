You cannot pick a cheaper model in Grok Bot.
The official docs state it in four words: "Grok Bot manages model selection."
That means your setup, not the model, decides whether your weekly limit lasts seven days or dies by Wednesday morning.
When heavy users export their Grok Bot usage, the same pattern shows up every time: 75% to 88% of their weekly pool disappears into invisible noise.
Polling timers waking up 48 to 96 times a day just to report "nothing new."
Group chats where five bots re-read every single reply and ping-pong messages at full cost.
Vague prompts with no stop line that send a bot clicking through 30 browser tabs.
Heavy coding days in Grok Build draining the exact same shared weekly pool.
Old guides telling you to paste rules into a Description field that no longer exists on Personal Bots.
Meanwhile, teams running Grok Bot properly scale without upgrading plans:
Lingxi Li (SpaceXSI) went from manually managing 15 coding agents to 200+ simultaneous Grok Build cloud agents using just five domain bots plus one ops bot.
SpaceXSI's accounting team runs five full-time bots handling end-to-end order-to-cash provisioning.
Four-person businesses run automated Stripe-to-QuickBooks P&Ls, event-driven Shopify order tracking, outbound phone calls from their own Caller ID, and full-stack client web apps straight out of chat.
I went through the official Grok Bot documentation (docs.grok.com), Grok University (learn.grok.com), every @bot release note, and real usage audits from builders running multi-bot setups daily.
Everything below is the complete system for getting 100% out of Grok Bot without burning your weekly pool:
01. How the shared weekly pool works + the 6 silent leaks (Event Triggers + Code Mode)
02. Anatomy of one bot now (why old guides break, Chat Contracts, Memory, Shared Skills)
03. Zero-waste automation: Skills, Event Triggers, and Code Mode (-30% tokens, 2x speed)
04. Scaling to a 5-Bot operating team with shared STATE.md (and why group chats die)
05. Live interactive Pages and full-stack Web Apps with database, hosting, and webhooks
06. The real-world layer: phone calls from your own Caller ID, Meetings, Mac Point & Chat, Finance
07. Security, Vault card traps, Ask first guardrails, and earned autonomy
08. 10 copy-paste prompts, honest limits, and your Pre-Flight Checklist
Bookmark this now. You will come back to the routine rules, security fence, and 10 prompts every time you spin up a new bot or audit your weekly pool.
 
01. How the Shared Weekly Pool Works (And the 6 Silent Leaks)
Grok Bot does not bill you per token on a live meter. It runs on a shared weekly usage pool tied to your X Subscription:
 
Three rules govern that pool:
It is one shared bucket. Grok chat, Grok Bot, and Grok Build (formerly Cursor) draw from one weekly pool. A marathon coding day shrinks your bot budget.
Every message bills the pool. Every bot reply, routine run, bot-to-bot handoff, and group chat reply consumes usage.
Overage uses prepaid credits. At 100%, work pauses until reset unless you enable Additional Usage top-ups. Set a hard monthly dollar cap the same day.
How big is a real pool? One $100 Super user exported his dashboard mid-week: 261 million tokens used, sitting at 51% of his weekly pool.
When builders audit where those hundreds of millions of tokens actually went, the same six silent leaks account for roughly 80% of the burn:
 
Look at the math on Leak #1 alone:
 
Look at the math on Leak #1 alone:
 
A "harmless" 15-minute inbox checker runs 48 times more often than checking twice a day, and re-reads its chat context every single time.
 
The two built-in multipliers that cut your burn overnight
Two platform upgrades eliminate most of that waste automatically once you build around them:
Event-Driven Routines: your bot sleeps at zero cost and wakes the second an event hits Gmail, Outlook, Slack, Teams, GitHub, Linear, Sentry, PagerDuty, or a webhook.
 
Code Mode for Routines: Grok Bot compiles repeatable routines into scripts under the hood. Complex routines run 2x faster and burn 30% fewer tokens.
 
Combine narrow event triggers + Code Mode + a no-data stop line, and the exact same $30 or $100 plan easily stretches through the entire week.
 
02. Anatomy of One Bot (Why Old Setup Guides Break)
Most older Grok Bot guides tell you to open Bot Settings and paste a 300-line AGENTS.md into the Description field.
That no longer works for Personal Bots.
The current docs are explicit: "Personal Bots no longer have a description or a Bot settings page; to change what a Bot does, tell it in chat."
Only Team Bots still keep an editable Description under About.
When people dump rules, preferences, half-finished tasks, and raw transcripts into one endless chat window, the bot forgets rules and burns tokens re-reading stale history on every reply.
Clean setups separate every piece of context into five layers:
 
 
Notice two massive leverage points in that table:
Private skills are one shared library. Teach a workflow to one bot once, and every other bot on your account can run it immediately.
Memory is a notebook, not a database. A bot decides on its own what to save without asking. Audit it anytime: "List what you remember about your job, sources, and stop line."
Before vs After: your first message to a new Bot
Press + in the sidebar (or Cmd/Ctrl+N), name the bot, and send a crisp 5-part Chat Contract as message one:
 
Tune your Primary Bot's proactive check-ins
One bot gets a star in the sidebar. That is your Primary Bot: it watches your connected apps for work worth offering, checks in proactively, and coordinates the rest of your team.
Without guardrails, proactive check-ins turn noisy fast. Lock them down once in chat:
 
Connectors first, Teach a Task second, Custom MCP third
Every bot runs on a persistent cloud computer with a real browser, terminal, and filesystem that keeps running when your laptop is closed.
To keep speed high and token burn low, follow the 3-tier tool hierarchy:
Tier 1: Native Connectors (cheapest). Grok Bot prefers connectors over its browser automatically. Connect Gmail, Outlook, OneNote, Slack, Teams, GitHub, Linear, Notion, QuickBooks, Stripe, PayPal, and Front first.
Tier 2: Teach a Task (no API). Click through a site once while the bot records up to 10 minutes of steps and saves a draft skill.
Tier 3: Custom MCP Server (private tools). Run an MCP server on a Mac mini or Raspberry Pi over Tailscale so your cloud bot hits internal APIs without browser clicks.
 
03. Skills, Event Routines, and Code Mode
Never automate a task you have not run manually at least once.
Every broken routine comes from skipping the four-step build order:
Run it once together in chat. Correct every edge case until the output is something you would actually ship.
Freeze the method as a Skill. Tell the bot: "Save what we just did as a skill called [Name] with triggers, required connectors, steps, verification check, and stop line."
Attach an Event Trigger (or the widest safe schedule). Never poll every 15 minutes when Gmail, Outlook, Slack, GitHub, Linear, Sentry, PagerDuty, or a webhook can wake the bot instantly.
Press Test ONCE on safe data. Remember: Test executes real actions and spends real weekly usage.
 
Four hard platform limits and three rules that save 50% of runs
Keep these exact platform caps in mind as you scale:
 
Add these three lines to every routine you create:
Narrow the filter: never watch "all messages in #general" or "all new email." Filter to one channel, a specific label, a mention, a keyword, or a sender list.
Attach a No-Data Policy: "If nothing changed since the last run, stop immediately and post nothing." Short silent runs cost a tiny fraction of verbose "all clear!" reports.
Ask for the weekly run estimate first: before switching a routine on, ask "How many times per week will this fire, and can it use an event trigger instead of a timer?"
Once a routine repeats cleanly, Code Mode compiles its repeatable steps into scripts automatically so each run executes 2x faster with 30% fewer tokens.
Reset long chats without losing intelligence
Every reply re-reads the conversation history of that chat thread. A 3-week-old thread costs multiples more per turn than a fresh chat.
Reset long threads regularly. Memory and Skills survive a reset; only stale transcript bloat disappears. Just save active task state into a file on the bot computer first.
 
04. Scaling to a 5-Bot Operating Team
Most beginners create ten bots on day one: Researcher, Writer, Strategist, Marketer, Analyst, Developer, Designer, Ops, QA, and Chief.
What they actually built is ten disconnected chat windows where context disappears and bills explode.
The one rule for hiring Bot #2
Do not create a second bot because Bot #1 is "busy." Bots do not get tired.
Create a new bot only when its memory starts mixing two separate jobs (different sources, different cadence, or different approval boundaries). Until then, add a new Skill to your existing bot.
Why group chats kill your weekly pool
Putting 4-6 bots into a shared group chat feels like a real team room, and it is one of the fastest ways to empty your weekly limit.
Every bot in the room reads every message.
Every reply and bot-to-bot bounce bills your pool, and there is no kill switch to stop bots replying to each other.
Approval cards, login prompts, and email drafts never show up in group chats anyway.
The Grok Bot team already moved toward phasing group chats into read-only in favor of direct coordinator routing (if you want humans and bots watching together, use a Slack or Teams channel).
The clean 5-Bot Roster + shared STATE.md
Five clearly scoped seats cover 95% of solo founders, creators, and small product teams:
 
 
Two architectural rules make this team run without group-chat bloat:
One shared STATE.md on the bot computer. Lead maintains a 20-line file (Objectives / In Flight / Waiting on Me / Decided / Blocked). Only Lead writes to it. Specialists read 20 lines on wake-up instead of re-reading days of chat logs.
Compact Handoff Cards, never transcripts. Bots message each other directly and wake on arrival. Force every handoff into six lines:
 
How real teams run this in production
This is not theory. Three published real-world blueprints show where the ceiling sits:
SpaceXSI Accounting (5 full-time bots): five specialized bots own the entire order-to-cash workflow from provisioning customer accounts to invoicing, managed with onboarding, training, and reviews like human hires.
 
Engineering Fleet (200+ parallel agents): Lingxi Li runs five domain engineer bots plus one ops bot (Jenny) that writes zero code and runs 5 a.m. playbook reviews. Each engineer bot dispatches Grok Build cloud agents (and you can specify which model those cloud agents use).
Lauren Tan's 5-step auto-ship loop: Slack bug -> Linear ticket -> Grok Build agent reproduces and fixes -> small swarm fuzzes the PR -> auto-merges after 1 hour unless Lauren vetoes.
Four-person businesses: FitManager runs a Stripe + Mercury + QuickBooks Finance-to-Strategy handoff; IodinePure tracks 200+ clinic orders between Slack and Shopify; Blackridge Film A/B-tests four Sales Bot personas on closed deals.
Working with teammates? On Team or Enterprise plans, promote a proven specialist to a Team Bot.
Teammates get private chats with shared skills, collaborator lessons wait for owner approval, and logins live in Team Secrets (never your personal Vault). Always add an /onboarding skill and a daily /help feedback loop.
 
05. Live Pages and Full-Stack Web Apps From Chat
Stop asking your bots to dump 900-word walls of text into chat every morning.
Grok Bot supports three distinct output surfaces, and picking the right one saves both reading time and tokens:
 
 

Live Pages: dashboards that stay fresh without burning routines
A Page lives in your Bot's Library and pulls live data straight from your connected apps (Sheets, Stripe, Linear, Calendar) whenever you open it.
You stop burning routine runs regenerating static daily reports.
To edit a chart or metric, leave a comment directly on that section, and the bot updates it in place. You can even embed buttons that trigger a routine on click.
 
Full-Stack Web Apps + the Webhook Loop
Your bot can build, preview, host, and publish working web apps straight from chat with built-in hosting, a database, and sign-in.
Use the Publish card and App secrets card to ship and manage keys under Library > Apps. Cloud agents can also update and republish live apps later.
 
Two technical rules prevent launch bugs:
Split public forms from private dashboards: built-in sign-in requires Grok Build accounts, so external clients need a public link (or a password from the Secrets card). Because access covers the entire app, keep your public intake form and private admin board as two separate apps.
Wire the App back into a Bot routine: have the server send each saved submission as JSON to a routine webhook (keep the URL and signing secret strictly in App secrets, never in chat). Your Ops Bot wakes on that webhook, treats form text strictly as untrusted data, scores the lead 1-5, logs it to your Admin App, and drafts a Gmail reply.
That single pattern replaces a whole stack of SaaS forms, Zapier zaps, and manual triage.
 
06. The Real-World Layer: Phone Calls, Meetings, and Your Screen
This is where Grok Bot separates from standard chatbots. It interacts with phones, live calls, your desktop screen, your wrist, and your finances.
Outbound phone calls from your own Caller ID
Powered by Grok Voice 3.0 (speech-to-speech with sub-second latency), Grok Bot dials businesses, presses IVR menu keys, waits on hold, and handles routine requests naturally.
Availability: works from desktop and mobile apps in the US, Canada, and the UK.
Your own Caller ID: verify your personal number via an in-app text code (renews every 30 days) so businesses see your real number instead of a random spam ID.
Full control: you confirm before it dials, watch a live text transcript, jump in and take over the call manually at any second, and receive the recording plus a written summary afterward.
Golden rule: always include explicit stop lines in every call brief ("Never agree to a payment, contract, or fee. If they ask something not in my brief, ask me live during the call.").
(For developers building production phone lines: xAI's Voice Agent API and no-code Voice Agent Builder run on the same Grok Voice engine at roughly $0.08/min.)
 
Live Meetings (Super, Ultra, Team, Enterprise)
Paste any Google Meet, Zoom, or Microsoft Teams link and send a bot into the call.
Do not treat it like a passive note-taker.
It acts as an active teammate that hears decisions firsthand, updates docs during the call, answers when addressed in meeting chat, and posts action items right after.
Multiple bots joining the same call collapse cleanly into a single tile, and anyone in the meeting chat can control them with /bot list, /bot help, and /bot kick.
 
Mac Point & Chat, Watch, Finance, Bookings, and @bot on X
Five everyday surfaces turn Grok Bot from an app you visit into an ambient layer across your devices:
Mac Point & Chat + Native Mac Apps: highlight any Slack thread, sheet table, or calendar day on screen and ask Bot without switching apps. On macOS it also connects natively to Messages, Mail, Notes, Reminders, Calendar, Location, and Contacts.
 
Finance Dashboard: view linked balances, spending trends, and recurring subscriptions in chat or the Finance view. It is read-only (great for subscription audits; it cannot move money).
 
Live Restaurants & Shopping: sees real-time restaurant availability with photos and open times for one-click booking; tracks promo codes and restock alerts inside chat carts.
Apple Watch, iOS Widgets & Health: reply from your wrist or Lock Screen, share links straight via iOS Share Sheet, and pull read-only metrics from Apple Health or Eight Sleep.
Tag @bot on X: reply @bot under any post to send the post and its photos to your bot privately. Your answer lands inside the app (not yet live for EU, UK, Norway, or Australia accounts).
 
07. Security, Vault Traps, and Earned Autonomy
Treating a Grok Bot like a smart employee is the right way to brief and train it.
It is the wrong mental model for security.
A human employee uses their own laptop and their own accounts. Your Grok Bot acts as you.
The official docs are blunt: "Browser cookies and signed-in sessions are shared" and "The screens are separate work surfaces, not separate security boundaries."
Every personal bot shares one cloud computer. Sign one bot into a site, and every other bot is signed in too.
 
Lock down Auto Review with Ask first rules
Grok Bot runs built-in Auto Review on actions, and you can layer up to 20 Ask first rules and 20 Allow rules on top. Whenever two rules conflict, Ask first always wins.
Set these six starter rules before enabling any autonomous routine:
 
Five real traps that catch people off guard
A saved card in Vault can pay without asking again. Once stored, a bot can auto-fill checkout without a fresh approval each time. Leave cards out of Vault until you trust the workflow.
Overnight approvals expire in 30 minutes. A 3 a.m. routine card times out before you wake up. End every overnight routine in drafts or staged PRs.
Typing a new message closes open approval cards. If a bot is waiting for your click and you send another message in that chat, the card expires.
Never type passwords into chat. Grok Bot checks Vault, then 1Password/your manager, then pops a blind Secure Form filled straight into the page without exposing your password to the model.
Deleting a bot does not wipe its computer. Files, cookies, and signed-in sessions stay on your shared cloud computer until you clear them.
Promote bots on evidence, not demo vibes
Autonomy is a runtime privilege, not a permanent switch. Move every new workflow up four clean rungs:
 
Promote only after 5 clean runs in a row, zero unresolved side effects, and at least one verified stop-line catch.
If you manually fix a bot's output two weeks in a row, demote it one rung and repair the Skill, never just the finished report.
 
08. The 10 Copy-Paste Prompts, Honest Limits, and Pre-Flight Checklist
Every prompt below is built for the current Grok Bot architecture (Chat Contracts, Shared Skills, Event Triggers, Code Mode, STATE.md, Live Pages, Web Apps, Phone Calls, and Weekly Pool Audits).
1. First Bot Chat Contract (paste as message #1 on any new Personal Bot)
 
2. Primary Bot proactive check-in rules (stops noisy pings)
 
3. Save a verified run as a reusable Skill (shared across all your bots)
 
4. Zero-waste Event Routine (with No-Data Policy)
 
5. Weekly Usage Audit & Routine Diet (run the day before weekly reset)
 
6. Build a 5-Bot Operating Team + shared STATE.md (send to Primary Bot)
 
7. Live Morning Dashboard Page (zero polling tokens)
 
8. Public Intake Web App + Secure Webhook Loop
 
9. Outbound Phone Call Brief (with hard stop lines)
 
10. Weekly Friction Review (self-improving team loop)
 
 
Where Grok Bot Still Breaks
No model picker for bots: Grok Bot picks per task. You control spend through scope, triggers, and connectors (though you can set the model for its Grok Build cloud agents).
Shared pool cannibalization: heavy Grok Build coding sessions eat the exact same weekly pool as your bots. Track the split under Settings > Usage & billing.
Regional feature gaps: outbound phone calls currently cover the US, Canada, and the UK; tagging @bot directly on X is not yet live in the EU, UK, Norway, or Australia.
Shared cloud computer security: all personal bots share cookies, files, and browser logins. Never mix sensitive personal banking logins with broad untrusted-web browsing bots.
Silent checkout on saved cards: storing a card in Vault lets bots auto-fill checkout without re-asking every time. Keep cards out of Vault unless you explicitly want auto-buy within a strict limit.
No per-bot hard spend cap: monthly caps apply to paid Additional Usage top-ups, not individual bots inside your included weekly pool. Your architecture is the budget cap.
 
Pre-Flight Checklist
Verified X Subscription tier (Premium $30 minimum; Super/Ultra/Team for Meetings).
Opened Settings > Usage & billing and set a hard monthly cap if Additional Usage auto top-up is enabled.
Sent a 5-line Chat Contract to your Primary Bot and verified its saved memory.
Set standing instructions for Primary Bot proactive check-ins (max 2/day, short format).
Converted every polling timer possible to an Event Trigger with a narrow filter and No-Data Policy.
Connected native Connectors before letting any bot touch the cloud browser.
Replaced daily bot group chats with one Lead router + shared STATE.md + 6-line handoff cards.
Locked six Ask first rules in Auto Review and removed payment cards from Vault (or capped spend).
Separated public client Web Apps from private admin dashboards, with webhook secrets stored strictly in App secrets.
Scheduled a 5-minute Weekly Usage Audit Page the day before your pool resets.
 
Bottom Line
Grok Bot is no longer a chatbot with a browser.
It is a persistent cloud operating team that answers live events, compiles routines into Code Mode scripts, ships full-stack web apps, joins meetings, and dials businesses from your own number.
None of that matters if 80% of your weekly pool goes to empty 15-minute timers and chatty group rooms.
Switch timers to events. Keep rules in Chat Contracts and shared Skills. Route through one Lead bot with STATE.md. Fence Vault and Ask first before scaling. Audit the pool once a week.
Bookmark this course for your next bot setup, repost to save someone's weekly limit, and follow @0xg4tsby for independent AI teardowns, systems math, and production setups.
Drop your best Grok Bot routine or biggest limit leak in the replies.
 
Primary Sources
xAI / Grok Bot Official Documentation: https://docs.grok.com
Grok University (Free Official Courses): https://learn.grok.com
Grok Bot Product & Changelog: https://grok.com/product/bot
Official @bot & @SpaceXSI feature releases (Event-Driven Routines, Code Mode, Full-Stack Web Apps, Live Pages, Outbound Caller ID Phone Calls, Meetings, Mac Point & Chat, Finance Dashboard, Apple Watch & Apple Health)
Engineering & production case studies referenced: @poteto (Lauren Tan), Lingxi Li, @ericzakariasson, SpaceXSI Accounting Bots, FitManager, Blackridge Film, and IodinePure
