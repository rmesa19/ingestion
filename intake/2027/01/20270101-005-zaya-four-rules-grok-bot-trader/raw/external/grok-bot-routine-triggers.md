# https://docs.grok.com/grok-bot/routine-triggers

- Source: https://docs.grok.com/grok-bot/routine-triggers
- Relationship: [link within article quoted in post]
- Retrieved: January 1, 2027, ET

## Page content

Page image: https://docs.grok.com/api/og?t=eyJ0aXRsZSI6IlJvdXRpbmUgdHJpZ2dlcnMiLCJ2IjoiMTMiLCJzY29wZSI6Imdyb2stYm90Iiwic2VjdGlvbiI6IlJlZmVyZW5jZSJ9.009KaDN-Ump-E5hKxgw_Wre0Wdq4UIfy66bpC6nGPBc

Routine triggers | SpaceXSI Docs

# Routine triggers

A trigger decides when a routine runs: at a set time, or when something happens in an app you use. You don't pick one from a list. Tell the Bot what should start the routine, and it chooses the trigger; open the routine and check When to run (Schedule on the phone) to see it in words. To set one up, see Trigger work from an event.

headphone-launch

KI

Kenny Ito 10:20 AM

Retail page copy is ready for review. It’s in the launch folder.

Launch Bot

Launch Bot

Open computer

A message in Slack matches the routine’s trigger, so the Bot runs it and reports in its chat.

## Triggers

| Trigger | Starts a run when | You can narrow it by |
| --- | --- | --- |
| Schedule Schedules and time zones, in Skills and routines | The time you set comes | None |
| Slack Add Slack to Grok Bot, in a new tab | The Bot is mentioned, a word or phrase is posted, someone (or only you) reacts with any emoji or ones you choose, or any message is posted | Channel, sender, text, and emoji |
| GitHub Add GitHub to Grok Bot, in a new tab | A pull request is opened, updated, merged, or closed; a review is requested, approved, or asks for changes; a comment is posted; a review thread is resolved or reopened; an issue is assigned; or CI passes or fails | Repository, one pull request, or selected users. Updates and comments need one pull request or selected users, and CI needs one pull request or one branch |
| Teams Add Teams to Grok Bot, in a new tab | A message is posted | Team, channel, and text |
| Linear Add Linear to Grok Bot, in a new tab | An issue is created or changes status, or a cycle ends | Team, project, title, status, cycle, and assignee |
| Sentry Add Sentry to Grok Bot, in a new tab | An issue is created, resolved, assigned, archived, unresolved, or changed | Project, title, and status |
| PagerDuty Add PagerDuty to Grok Bot, in a new tab | An incident is triggered, acknowledged, resolved, escalated, or changed | Service, title, and status |
| Bot email Your Bot's email address, on this page | Mail arrives from senders you allow | Sender, subject, replies, authentication, and attachments |
| Gmail Add Gmail to Grok Bot, in a new tab | New mail reaches any Gmail account you connected | Sender, subject, and account |
| Webhook Webhooks, on this page | Another service sends a request to the routine's URL | The request's body and headers |
| Watch an app Watch an app or web page, on this page | A check finds the change you asked about, such as a new item, a changed value, or a new status | The fields of each item |

To narrow a trigger, tell the Bot, such as “only Linear issues in the Payments team” or “only email whose subject includes invoice.” Events that don't match don't start a run. For a judgment a field can't capture, such as “a customer complaint,” the Bot can describe which events count, and each event is checked against that description first. Schedules and GitHub triggers can't be narrowed this way.

## Before you add a trigger

- Slack, GitHub, Microsoft Teams, Linear, Sentry, and PagerDuty triggers use apps connected to your Grok Build account, which are separate from the apps a Bot uses to read and post. When Slack or GitHub isn't connected, the Bot shows a card to connect it. Gmail triggers and watched apps use the Bot's apps.
- For Slack, invite the Grok Build app to the channel, or the Bot itself if it has its own Slack app; without it, the trigger never runs. Slack triggers can't hear direct messages, so for those the Bot checks your Slack on an interval instead.
- Triggers start runs only for new activity, not for anything from before they existed.
- A routine runs whenever any of its triggers fires. A Gmail trigger, or one that watches an app, must be the routine's only trigger.
- Keep triggers narrow. One that fires on every message in a busy channel runs often and spends usage on messages that don't need the Bot.

## Your Bot's email address

A routine can run when mail reaches your Bot's address from senders you list, as addresses or whole domains such as 

*@example.

com

, or from anyone. By default it skips senders that fail standard email authentication; if you ask the Bot to include them, When to run adds “including unauthenticated senders.” Use this for mail sent to the Bot on purpose, and a Gmail trigger for mail that lands in your own inbox.

## Webhooks

Ask the Bot for a webhook trigger, then open the routine. Its Webhook section has the URL (POST to on desktop, URL on the phone), the key, and the full `Authorization: Bearer <key>` header, each one click or tap to copy.

Send an HTTP POST with that header and, optionally, a JSON body, which the Bot receives with the routine's instruction. A `200` response means the routine accepted the request: a run started, unless the routine narrows its webhook and the request didn't match. It doesn't mean the run finished; check the Bot's chat for the result. Any other response means no run started, so check that the routine isn't paused, that the request uses the current key, and that the routine is under its hourly limits.

## Watch an app or web page

For an app with no trigger of its own, the Bot can check it on an interval instead, such as for “new rows in our pipeline tracker” or “a price change on this page.” Before it saves the routine, the Bot runs one check to make sure it works, and whatever is there then counts as already seen. It checks every 10 minutes unless you ask for another interval, so a run starts at the first check after a change. It checks a web page no more often than every 15 minutes, and you can watch up to 5 web pages across all your routines.

You can set this up only in your own chat with a personal Bot, and it reads only apps you connected yourself, because each check reads them as you.

## Limits

| Limit | Value |
| --- | --- |
| Routines per Bot | 50 |
| Run records kept per routine | 20 |
| Time between scheduled runs | At least 5 minutes |
| Triggers per routine | 8 |
| Apps or web pages one routine watches | 3 |
| Runs per hour, all your routines together | 300 |
| Runs per hour, one routine | 200 |
| Senders on an email trigger | 50 |
| Users on a GitHub trigger | 50 |
| Emoji on a Slack reaction trigger | 8 |

A run past either hourly limit fails with `Automation run rate limit exceeded` and isn't retried; rerun it yourself, or resend the webhook call. If a routine keeps hitting the limit, ask the Bot to narrow its trigger. When Grok Bot as a whole is busy, a scheduled run waits and tries again, so it can start a little late.

Last updated December 8, 2026
