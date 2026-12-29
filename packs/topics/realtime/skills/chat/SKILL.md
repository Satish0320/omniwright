---
name: chat
description: How to build messaging between people: conversations, sending, order, read marks, files, blocking, search and privacy. Use for support chat, direct messages and groups.
---

# Chat between people

Read `omni-live-updates` first. Ask the user early: build or use a service (Stream, Sendbird, CometChat, Intercom)? Own chat looks easy and is weeks of work with files, notifications and moderation.

## User decides

Who may write to whom, groups, editing and deleting, how long messages are kept, read marks, who in the company may read, files, reports of abuse, opening hours for support.

## Data

```
conversations(id, kind, last_message_at)
members(conversation_id, user_id, last_read_number, muted, role)
messages(id, conversation_id, number, sender_id, client_id, text, created_at, edited_at, deleted_at)
```

- `number` rises inside a conversation. It gives the order, unread count and what is missing after a reconnect. Clocks of phones are wrong.
- `client_id` is made on the phone before sending, unique with the sender. Sending twice then saves once.
- Unread is `last number - last_read_number`. Do not save a row for each reader and message in large groups.
- Load by number ("before 1200"), not by page.

## Sending

Appears at once as "sending", then "sent", or "not sent, try again" with the text kept. Waiting messages are sent in order after a reconnect.

## Safety

- Check membership for every read, write, file and live channel, on the server.
- Text is shown as text. Links: only http and https. Previews are loaded by the server with protection against internal addresses.
- Files as in `omni-uploads`, with addresses that expire.
- Block, mute, report, limits for new accounts. Children need special rules: ask.
- Deleting: what remains for the other person, in backups and for law?
- Say honestly whether it is encrypted end to end. Usually it is not.

## Reading

Keep the place when older messages load above. Jump down only when the person is already at the end. Screen readers: a polite live region for new messages. Notifications: only when not looking, joined together, see `omni-notifications`.

## Check

Two people, one offline. Both send at the same moment. Send twice by double tap. 10,000 messages. Removed from the group while open.
