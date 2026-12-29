---
name: aws
description: Traps and good habits for AWS: rights, networks, storage, serverless, cost and recovery. Use when the project runs on AWS.
---

# Amazon Web Services

Official: https://docs.aws.amazon.com and the Well-Architected guide

## Before anything

Which account and region? Check with `aws sts get-caller-identity`. Separate accounts for test and live. Creating paid things needs the user's yes, with an estimate.

## Rights

- Roles with short-lived access, no long-lived keys. Root is locked away with a second factor.
- No `"Action": "*"` with `"Resource": "*"`. Start narrow and add what fails.
- Secrets in Secrets Manager or Parameter Store.

## Common traps

- **S3:** keep "block public access" on. Give files out with short signed links or a CDN. Versions and lifecycle rules protect data and cost.
- **Security groups:** nothing open to everyone except the web entry. Never database or SSH ports.
- **NAT gateways** cost by the hour and by data. Use gateway endpoints for S3 and DynamoDB.
- **Lambda:** runs at least once, so safe to repeat. Set time and concurrency limits. Many functions can use up all database connections, so use a proxy. Create clients outside the handler.
- **SQS:** visibility time longer than the work, a dead letter queue and an alert on it.
- **RDS:** several zones for live systems, automatic backups, deletion protection, and one tried restore.
- **DynamoDB:** list the questions first, then design the keys. A busy single key is a limit.
- **CloudWatch logs** are kept forever by default. Set a time.

## Cost

Budget alert on day one, tags on everything, and a look at the bill after the first week.

## Check

Turn on CloudTrail and GuardDuty for live accounts. Look at the present service limits before a launch.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
