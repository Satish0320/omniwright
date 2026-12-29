---
name: accounts-login
description: How to build registration, login, passkeys, social login, codes, sessions, recovery and deletion safely with proven parts. Use for everything around accounts of one person.
---

# Accounts and login

**Never build the core yourself.** Use what the framework has, a kept library (Better Auth, Auth.js, Devise, Django, Spring Security), or a service (Auth0, Clerk, Cognito, Supabase, Firebase, Keycloak on own servers). Compare: price at 10,000 and 100,000 people, place of data, how to leave with the password data. The user decides. All of `omni-security` applies.

## User decides

Is an account needed at all? Which ways: passkey, e-mail link or code, password, Google, Apple, company login? Who may register? Second step for whom?

## Good normal choice

1. **Passkeys** first, with e-mail as another way. Proven library, server checks origin and challenge.
2. E-mail code: 6 digits, 10 minutes, one use, 5 tries.
3. Password if wanted: at least 8 letters, better 15, all signs allowed, no rules like "one special sign", no forced change. Refuse known leaked ones. Saved with Argon2id.
4. Apps in Apple's store with social login usually also need an equal private choice such as Sign in with Apple.

## Traps

- **Joining accounts by e-mail** from social login only if the provider says it is confirmed, and after the person logs in the old way. Otherwise accounts are stolen.
- Same answer and same time for "wrong password" and "no such person", also for forgotten and registered.
- Limits by account and by address, growing. Not a full lock that anybody can cause for others.
- New session id after login. Logout ends it on the server. A list of devices with "end all". Password change ends the others.
- Cookies `HttpOnly`, `Secure`, `SameSite=Lax`. Tokens not in `localStorage`.
- The address to go to after login: only own paths.
- Recovery is the weakest door. Links once and short. Changes of e-mail are confirmed at the new address and told to the old one. Backup codes for the second step.
- SMS codes are the weakest second step.

## Delete

Asks for login again, says what is lost and what must be kept by law, short time to change one's mind, then really deletes, also at outside services.

## Check

Expired and used links, two browsers, back after logout, changed cookie, register an existing address, login page with password manager and keyboard only.
