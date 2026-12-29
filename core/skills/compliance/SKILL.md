---
name: compliance
description: How to draft a rules checklist, turn confirmed rules into requirements and collect evidence for regulated or personal data work. Use for banking, healthcare, payments, children, public services or personal data.
---

# Compliance

You prepare. The user confirms. A qualified person signs off. Never say something "is compliant" or "is certified".

## 1. Find out what may apply

Ask: In which countries are the users and the company? What data, about whom, including children? Which industry? Who are the customers, and what do their contracts demand? Does it move money, give medical advice, or decide about people?

Then set `{{omni}} set regulated yes` when an industry rule may apply. The status shows "Compliance not confirmed" until the user confirms.

## 2. Draft the checklist

Look up each rule **now**, at its official source. Laws change, so do not rely on memory or on a skill's text. Save it as `{{kit}}/project/evidence/rules.md`:

| Rule | Official source and date checked | What it means for this software | Confirmed by |
|---|---|---|---|

Leave "Confirmed by" empty. The user fills it, with their expert. Then: `{{omni}} set rules-confirmed yes`.

## 3. Until it is confirmed

Use made-up data only. Do not release to real users. Continue with parts that do not depend on the rules.

## 4. What most rules need

- **Know the data:** what, why, where, who, how long
- **Collect less** and delete on time
- **Consent and rights** where required: see, correct, delete, export, object
- **Access** by role, checked often, removed quickly
- **Encryption** on the way and at rest
- **Audit log:** who did what to which record and when, protected against change, without the sensitive content itself
- **Suppliers:** which ones receive data, under which contract, in which country
- **Problems:** how they are noticed, handled and reported in time
- **Recovery** that was tried
- **Accessibility**, which is law in many places

## 5. Collect evidence while building

Each confirmed rule becomes a requirement with a test. Keep in `evidence/`: test results, reviews, access lists, decisions, restore tests, supplier list. It is far cheaper than collecting it later.

## 6. Say it clearly

Every report ends with: what was built, what was tested, which rules are confirmed and by whom, what is open, and "This is preparation, not legal advice or certification."
