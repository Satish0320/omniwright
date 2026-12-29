---
name: data-migration
description: How to move data from an old system, another provider or spreadsheets to a new one completely, provably and with a way back. Use for replacing software, merging companies or changing databases.
---

# Moving data

The code is a small part. Finding out what the old data means is the large one.

## 1. Understand

- Where is the truth? Which systems, files and people's own lists?
- Look at the real contents of each field: empty, strange, 1900-01-01, "n/a", two meanings in one field, codes nobody knows. Count them.
- The user decides: what comes, what stays in an archive, how far back, what happens to broken rows.

Personal data: only on allowed systems, encrypted on the way, copies deleted afterwards with a date.

## 2. Map

| Old | New | Rule | Exceptions | Decided by |
|---|---|---|---|---|

Keep the old id in the new table. You will need it for years.

## 3. Program

- Can run again from the start and gives the same result.
- Reads the old system without changing it, not at busy hours.
- Broken rows go to a list with a reason, never silently away.
- Encoding (old files in Latin-1 or MacRoman), time zones, decimals, rounding.
- Passwords: move the hashes if the method is known and renew at login. Otherwise people set a new one.
- Triggers, mails and webhooks are **off** during loading. Else 40,000 customers get a welcome mail.

## 4. Prove

Number of rows, sums of money, by year and kind, old and new. 50 random things compared by people who know the business. Reports from both systems. Differences explained in writing.

## 5. Practise

The whole thing on a copy with real size, at least twice, with a clock. Write the plan by minutes, with names.

## 6. The day

Old system read only, last changes, checks, **decision point** with the user: go or back. The way back is practised and has an end time. Support knows. Not on a Friday or at the end of the month.

If it can not stop: both run for a while, changes copied from the old to the new, moved group by group.

## 7. After

Keep the old one readable for an agreed time, then archive and delete it as law and contract say. Watch corrections in the first weeks.
