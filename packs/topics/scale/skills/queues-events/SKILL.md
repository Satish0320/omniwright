---
name: queues-events
description: How to move work to the background and connect parts by events without losing or doubling anything: queues, outbox, retries, order, schedules. Use for mails, imports, webhooks, long work and nightly jobs.
---

# Queues, events and schedules

## When

Work over about one second, outside services, things that may be repeated, peaks. Not for something the person needs right now.

Simplest first: a queue in the existing database (pg-boss, Solid Queue, River, Hangfire) is enough for most. Then Redis-based (BullMQ, Sidekiq), then SQS, RabbitMQ, or Kafka for large streams. A new system is the user's decision.

## Four truths

1. **Every job can run twice.** So running it twice must do the same as once: unique key, state check, "insert if not there".
2. **Saving and sending are not one step.** Write the event in an outbox table in the same transaction. A worker sends it. Otherwise mails go out for orders that were rolled back, or never.
3. **Order is not guaranteed.** Load the current state, or use a version number. If order is needed: one key, one lane.
4. **Something always fails for ever.** After some tries it goes to a separate place, with an alarm, a reason and a button "again".

## Job

- Contents: ids and version, not whole objects. No passwords or private data.
- Small. A thousand things are a thousand jobs, not one of an hour.
- Time limit shorter than the time after which the queue gives it to someone else.
- Growing random pauses. Errors that never get better (wrong address) are not repeated.
- Stopping the worker finishes the current job, or gives it back.
- New code understands old jobs, because they wait during a release.

## Schedules

One runs it, not every server: lock in the database or the platform's scheduler. Time zone and change of clocks. What if the last run still goes, or one was missed? Write last success and raise an alarm when it did **not** run.

## See it

Length of the queue, age of the oldest job, failures, duration. Alarm by age, not by length. Own lane for urgent things, or 50,000 newsletters stop the password mails.

People see: "is being made", done, failed. Not an endless spinner.

## Check

Run each job twice. Kill the worker in the middle. Outside service down for an hour. 10,000 jobs at once. One poisoned job.
