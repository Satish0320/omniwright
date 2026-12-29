---
name: chat-bots
description: How to build bots for WhatsApp, Telegram, Slack, Discord or Teams: webhooks, answers in time, conversation steps, handing over to people and platform rules. Use for any bot in a messaging app.
---

# Bots in messaging apps

## User decides

Which app, what the bot can do, tone, when a person takes over and who that is, opening hours, languages, who owns the business account.

## How it works everywhere

1. The app sends a webhook. **Check its signature** with the raw body.
2. Answer 200 within about 3 seconds. Do the work in a queue, then send the reply. Otherwise the same message comes again.
3. Save the id of the message, so repeats do nothing.
4. Keep the state of the talk in the database: person, step, data, time. It expires, and "start again" always works.

## Differences

| | Important |
|---|---|
| WhatsApp Business | Consent first, templates to start a talk, 24 hour window for free text, cost for each message, approved business. Unofficial libraries get numbers blocked. AI bots have special rules: read the current terms |
| Telegram | Simple and free. The secret goes in the webhook header. Bots can not write first |
| Slack | Answer in 3 seconds, right for each action, install for each workspace |
| Discord | Slash commands, special permission to read messages |
| Teams | Registration in Azure, approval by the company |

## Conversation

- First message: what I can do, with 3 buttons. Buttons are better than free text for steps.
- Not understood: say it, offer choices, after the second time a person.
- "Stop", "help" and "person" always work, in all languages of the bot.
- Say that it is a bot.
- With an AI model: it only gives facts from approved sources, every action (order, cancel, pay) is checked by normal code with the person's rights and confirmed. Messages can contain instructions against the bot. See `omni-agents-mcp`.

## Privacy

The app's company sees the messages. No passwords, card numbers or health data in chat. Link to a page with login. A phone number is not proof who it is.

## Check

Repeated webhook, two quick messages, picture instead of text, old button, server down for ten minutes, wrong signature.
