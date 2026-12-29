---
name: google-cloud
description: Traps and good habits for Google Cloud and Firebase: rights, Cloud Run, storage rules, cost and recovery. Use when the project runs there.
---

# Google Cloud and Firebase

Official: https://cloud.google.com/docs and https://firebase.google.com/docs

## Before anything

Which project? Check `gcloud config list`. Separate projects for test and live. Creating paid things needs the user's yes, with an estimate.

## Rights

- One service account per service with small roles. Not "Editor" or "Owner", and not the default account.
- No downloaded key files. Use attached accounts or workload identity federation.
- Secrets in Secret Manager.

## Common traps

- **Cloud Run:** decide on purpose whether everyone may call it. Set maximum instances, so a busy day does not break the database or the budget. Work after the answer may be paused unless the processor stays on. Local files are in memory and vanish.
- **Cloud SQL:** use the connector, limit connections per instance, automatic backups, high availability for live systems, and one tried restore.
- **Storage:** uniform access, public access prevention on, signed links for private files.
- **Pub/Sub:** at least once, so safe to repeat. Dead letter topic and an alert.
- **BigQuery:** you pay for what is read. Partition tables, choose columns, look at the estimate first.

## Firebase

- **Security rules are the only wall** between the internet and the data. Start closed. Check owner, fields and types. Test them with the emulator. Never leave test mode on.
- The web key is not a secret, the admin key is. Admin code skips the rules.
- Firestore costs per read. Limit lists, and avoid listeners on large collections.
- A document can take only a limited number of writes per second. Spread counters.

## Cost

Budget alert on day one. It warns, but does not stop spending by itself.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
