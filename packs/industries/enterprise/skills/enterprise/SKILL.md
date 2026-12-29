---
name: enterprise
description: What large companies expect: single sign-on, roles, tenants, audit logs, integrations, controlled releases and proof. Use for business software sold to or used in companies.
---

# Enterprise software

**This page is preparation, not legal advice.** It names where to look and what is usually needed. It does not contain the rules. Look up the present version at the official source, and let the user and a qualified person confirm. Use skill `omni-compliance` for the steps.

## Ask the user

Who buys it, who uses it, who runs it? One company or many (tenants)? In which country must data stay? Which systems must it work with? Which proofs do customers ask for, for example SOC 2 or ISO 27001? What does the contract promise about uptime and support?

## Usually expected

- **Login:** single sign-on with SAML or OpenID Connect, second factor, automatic adding and removing of users (SCIM). When someone leaves, access ends at once, open sessions included.
- **Roles:** small rights grouped into roles, own roles per customer, an administrator of the customer who manages them.
- **Tenants:** every query, saved copy, file, search, job and export is limited to one tenant. Write a test that tries to cross over, for every new feature.
- **Audit log** customers can read and export.
- **Data:** import, export, keeping times, deletion at the end of the contract.
- **Limits** per customer, so one can not slow down all.

## Working with other systems

They are slow, old and sometimes down. Put a layer in between, use queues, keep what was sent and received (without secrets), and give people a page to see and repeat failed messages. Agree who owns each field.

## Changes

- Versions of interfaces with long notice. Release notes before the change.
- Features behind switches per customer.
- Maintenance times and a status page.
- Separate environments, with nobody changing live systems alone.

## Proof

Large customers send long security forms. Collect answers while building: reviews, test results, access lists, supplier list, restore tests, how incidents are handled.

## Old company systems

There is often a hidden rule behind strange code. Ask before "cleaning up". Look for reports, night jobs and spreadsheets that read the database directly, since they break without warning.

## Test

A user in two tenants, a removed user with an open session, a role change during work, import of a file with errors, and the largest customer's real amount of data.
