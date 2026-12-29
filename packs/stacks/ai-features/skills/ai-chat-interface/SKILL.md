---
name: ai-chat-interface
description: How to build chat and assistant screens for AI models: streaming, stopping, sources, errors, history, cost and trust. Use when people talk to an AI inside the product.
---

# Chat with an AI in the product

Read `omni-ai-features` first. Is a chat right at all? A button "Summarise" or a filled form is often better than an empty field.

## User decides

What it may answer and do, tone, model and cost, what is saved and for how long, whether data may be used for training, what happens when it does not know.

## Screen

- Start: what it can do, 3 to 4 real examples, what it can not do. Say that it is an AI and can be wrong.
- Text appears while it is made (server-sent events). **Stop** button that really stops the cost on the server too.
- Do not jump: scroll along only when the person is at the end.
- States: waiting, thinking, uses a tool ("Looks in your orders"), writes, stopped, error with "again". The typed text is never lost.
- Sources are real links to the place. The program checks that they exist and were given to the model.
- Copy, try again, change my question, thumbs with a reason.
- Markdown is drawn by a safe library. No raw HTML, **no pictures from foreign addresses** in answers: they can carry data out. Links show their target.
- Half-written tables, code and links must not break the page while streaming.
- Screen reader: announce when finished, not each word.

## Server

- Model key only on the server. Login, limits for each person and in total, maximum length.
- Keep the talk short: old parts are summed up, important facts from the database are loaded fresh.
- Connection breaks: the answer goes on and is there after a reload.
- Time limit, second try, clear message when the provider is down. Second provider only if tested.

## Actions

The model suggests, normal code checks rights and values. Before sending, buying, deleting or changing: show exactly what, with "Yes, do it". See `omni-agents-mcp`.

## Measure

Answers with source, "not helpful", stopped, cost and seconds for each talk, handed over to people. Read 20 real talks a week, if privacy allows it.

## Check

Long talk, two tabs, bad network, stop, question outside the topic, an instruction hidden in a document, other languages, very long input.
