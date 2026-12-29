---
name: bookings
description: How to build appointments and reservations without double bookings: time zones, free times, holding, changes, reminders and calendars. Use for services, rooms, tables, classes and rentals.
---

# Bookings and calendars

## User decides

Length, breaks between, earliest and latest time to book, cancel until when and at what cost, deposit, several people or rooms, waiting list, who may move it, what happens at no-show.

## Time, done right

- Save a moment as UTC **and** the zone name of the place (`Asia/Kolkata`), never only "+05:30".
- Opening hours and repeating dates are local: "every Monday 9:00 in Berlin". Calculate moments from it. If you save only UTC, all of them move by an hour when the clocks change.
- Say which zone is shown when people can be in different ones.
- Days when clocks change: a time that does not exist, a time that comes twice. Use a proven library (Temporal, Luxon, `zoneinfo`, java.time).
- End is not included: 9 to 10 and 10 to 11 do not overlap.

## No double booking

Checking first and saving later is not enough: two people click at once. Let the **database** forbid it:

```sql
CREATE EXTENSION IF NOT EXISTS btree_gist;
ALTER TABLE bookings ADD CONSTRAINT no_overlap
  EXCLUDE USING gist (room_id WITH =, tstzrange(starts_at, ends_at) WITH &&) WHERE (status <> 'cancelled');
```

For places in a class: lower the number in one statement with `WHERE free > 0`. Turn the error into "This time was just taken" with near free times.

With payment: hold the time for some minutes with an end time, confirm by the payment webhook. Money after the hold ended: rule from the user (book if free, else give back).

## Free times

Opening hours minus holidays, bookings, breaks and blocked times, calculated on the server. Show it fresh, check again when saving.

## After it

Confirmation at once, reminder, link to change or cancel (random, long), calendar file (`.ics` with a fixed `UID` and rising `SEQUENCE`, so a change replaces the old entry). Google or Outlook connection: only the rights needed, their changes come by webhook, avoid loops.

## Check

Two clicks at the same moment, change of clocks, person in another zone, cancel and book again, payment after the end, moved opening hours with existing bookings.
