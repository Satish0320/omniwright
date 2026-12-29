---
name: azure
description: Traps and good habits for Azure: identities, networks, app services, databases, cost and recovery. Use when the project runs on Azure.
---

# Microsoft Azure

Official: https://learn.microsoft.com/azure. Microsoft also publishes skills at https://github.com/microsoft/skills

## Before anything

Which tenant and subscription? Check `az account show`. Separate subscriptions or at least resource groups for test and live. Creating paid things needs the user's yes, with an estimate.

## Rights

- Managed identity instead of connection texts and keys. `DefaultAzureCredential` works on the laptop and in the cloud.
- Small roles on small scopes. Not "Owner" on a subscription.
- Secrets in Key Vault, with deletion protection.

## Common traps

- **App Service:** use a slot, warm it up, then swap. Mark settings that belong to one slot. "Always on" for live systems.
- **Functions:** may run again, so safe to repeat. Know the time limit of the plan. Create clients once.
- **Storage:** no public access to containers. Shared access links are short and small, made with an identity rather than the account key.
- **SQL:** private network, login with Entra ID, retry after short failures, and one tried restore.
- **Service Bus:** set the lock longer than the work, or renew it. Watch the dead letter queue.
- **Cosmos DB:** the partition key can not be changed later. Choose it from the main questions.
- **Networks:** private endpoints also need the right DNS, which is the usual reason they fail.

## Cost

Budget alert on day one, tags on everything. A stopped virtual machine still costs unless it is "deallocated".

## Check

Turn on Defender for Cloud advice and activity logs for live systems. Use Bicep or Terraform, and look at `what-if` or the plan before each change.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
