---
name: documentation
description: How to write READMEs, guides, API descriptions, decision records and release notes that are true and easy to follow. Use when behaviour changed or people need instructions.
---

# Documentation

## Pick the kind

| The reader wants to | Write |
|---|---|
| Try it for the first time | A short tour that surely works |
| Do one thing | A guide with numbered steps |
| Look up a detail | A complete list, generated from code when possible |
| Understand why | An explanation or decision record |
| Know what changed | Release notes |
| Handle a problem at night | A runbook: sign, check, action, who to call |

Do not mix them on one page.

## README, in this order

What it is, in two sentences. How to start it, with commands that can be copied. How to test it. Settings by name, with an example value and never a real one. Folder overview. Where to find more. Who to ask.

## Rules

- **Check it.** Run every command, follow every step on a clean copy, open every link.
- Say what the reader should see after each step.
- Simple words, short sentences, the same word for the same thing.
- One place per fact. Link to it instead of copying it.
- In code comments explain why, traps and limits. Not what the line already says.
- Follow the project's style and place for documents.

## Decision record

Situation, options, choice, reason, consequences, date. Never rewrite an old one. Add a new one that replaces it.

## Release notes

For users: what is new, what changed, what they must do. Breaking changes first. Not a list of commits.

## When code changes

Search the documents for the old name, option or behaviour, and fix or delete it. Wrong documentation is worse than none. If the code and the document disagree, report it. One of them is a bug.
