---
name: ask-user
description: How to find every doubt early, ask the user once in simple words, wait for real answers and keep unrelated work moving. Use at the start of any project or feature, and whenever a choice belongs to the user.
---

# Ask the user

The user is busy and does not want the same question twice. They also do not want something they never chose. So: ask early, ask together, never guess.

## 1. Collect the doubts

Read the request, `spec.md`, `decisions.md` and, for an old project, `map.md`. Then go through this list. Skip what is already answered.

| Topic | What must be clear |
|---|---|
| Goal | The problem, who has it, what they do today |
| First version | What must be in it, and what is left out |
| Platform | Web, iOS, Android, desktop, API; languages; countries |
| Technology | Anything required, forbidden or already paid for |
| Look | Brand, colours, examples they like or dislike |
| Movement | Calm, rich or showcase; which parts; 3D or not. See skill `omni-motion` when its pack is on |
| Being found | Is it public? Who searches for it, and with which words? |
| Messages | What people are told, and how: in the app, e-mail, push, SMS, WhatsApp |
| People and rights | Kinds of users, and what each may see and do |
| Data | What is stored, which parts are personal, how long it is kept |
| Outside services | Payments, login, email, maps, analytics, and who owns the accounts |
| Money rules | Prices, taxes, refunds, currencies |
| When things go wrong | Failed payment, lost connection, wrong input |
| Industry rules | Country, regulations, who confirms them |
| Limits | Deadline, budget, number of users |
| Permissions | May agents push, release, spend, delete data or send messages? The default is no |
| Finished | How the user will judge it |

Ask each agent that will work on it: "What would you have to guess?" Add those doubts too.

## 2. Sort them

- **Belongs to the user:** anything they would see, pay for, be responsible for or complain about. Ask.
- **Already answered:** follow the answer. Do not ask again.
- **Small internal detail:** decide, then `{{omni}} detail "..." --why "..."`.
- **Not sure which:** ask.

## 3. Write good questions

One decision per question. Simple words, no jargon. Two to four real options, with what each means for the user. One honest suggestion.

```
{{omni}} ask "Should customers be able to pay by cash on delivery?" \
  --why "Your plan only mentions cards, and this changes checkout and refunds." \
  --option "Cards only" --option "Cards and cash" --suggest "Cards and cash" \
  --blocks T-007
```

Use `--blocks` for every task that needs the answer. Use `--affects` for finished work that may change.

## 4. Show them together

Run `{{omni}} questions` and put the result in one message, with the plan. The question that holds the most work comes first. End with: "Answer what you can. Saying **go** accepts the suggestions shown here. Anything skipped stays open."

## 5. Record answers exactly

- One answer: `{{omni}} answer Q-003 "Both, but cash only under 5000"`
- "Go" or "use your suggestions": `{{omni}} answer --accept-suggestions`
- An unclear answer is still a doubt. Ask one short follow-up.
- "You decide" is an answer for that question only. Record it in those words.

## 6. While waiting

Run `{{omni}} next` and continue with work that does not need the answer. Put open questions in every update, in the same words. No reply is not a yes, however long it takes.

## Common mistakes

- Asking about technology in words the user can not judge. Say what it changes for them: cost, speed, looks, risk.
- Hiding a choice inside a statement: "I will use cards only." That is a guess.
- Asking ten small questions that one example screen would have answered.
