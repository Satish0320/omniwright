---
name: teams-roles
description: How to let several people share a workspace with invitations, roles and strict separation of customers, and check rights in one place. Use for business apps, teams, organisations and permissions.
---

# Teams and roles

## User decides

Can a person belong to several teams? Which roles? A table: action by role, yes or no. Who pays, who may delete? What happens to the work when someone leaves?

## Data

```
teams(id, name)   memberships(team_id, user_id, role)   invites(team_id, email, role, token_hash, expires_at)
projects(id, team_id, ...)   -- every row that belongs to a customer has team_id
```

Role belongs to the **membership**, not to the person. Start with 3 roles (owner, admin, member). Add single rights when a real customer needs them.

## Check rights in one place

```
can(person, "invoice.delete", invoice) -> yes or no
```

- Called on the **server** for every read, write, list, export, search, file and live channel. The screen only hides buttons for comfort.
- Lists are filtered in the query by team.
- The team comes from the membership of the logged-in person, never only from the address or body.
- Second wall: row level security in Postgres, or a query layer that always adds the team. Test that forgetting the filter fails.
- "Not found" for things of others, not "forbidden".

## Separation is lost most often here

Caches without team in the key, background jobs, admin tools, search index, exports, file addresses, unique names over all customers, error reports.

## Invitations

Token random, saved as a hash, expires, one use, for this e-mail. Existing people log in first. Nobody can give a role above their own. The last owner can not leave. Changing a role works at once, also in open sessions.

## Support access

Staff who look into a customer's account: only with reason, limited time, visible to the customer if promised, all written down. Never by using their password.

## Company login

Large customers ask for SAML or OIDC and SCIM. See the `enterprise` pack. A library or service, never own code.

## Check

Automatic test for the whole table: each role, each action, own and foreign team. Change every id in the address to one of another team.
