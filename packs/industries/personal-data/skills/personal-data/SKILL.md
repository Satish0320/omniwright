---
name: personal-data
description: What to build when software stores information about people: consent, rights, deletion, children, cookies and where to find the rules. Use for almost every app with user accounts.
---

# Personal data and privacy

**This page is preparation, not legal advice.** It names where to look and what is usually needed. It does not contain the rules. Look up the present version at the official source, and let the user and a qualified person confirm. Use skill `omni-compliance` for the steps.

## Ask the user

In which countries do the users live? Which data is really needed, and why? Could children use it? Who else receives the data? Who answers when someone asks for their data?

## Where the rules are

| Place | Official source |
|---|---|
| European Union (GDPR) | https://eur-lex.europa.eu and https://www.edpb.europa.eu |
| India (DPDP Act and Rules) | https://www.meity.gov.in |
| United Kingdom | https://ico.org.uk |
| California | https://cppa.ca.gov |
| Children in the United States (COPPA) | https://www.ftc.gov |
| Elsewhere | The country's data protection authority |

The law usually follows where the **users** are, not only where the company is.

## Build it in

- **A list of all personal data:** what, why, where, who sees it, how long. Keep it next to the schema.
- **Less is safer.** Do not ask for a birth date when "over 18" is enough.
- **Consent** where it is needed: separate for each purpose, not pre-ticked, as easy to take back as to give, and recorded with time and text version.
- **Cookies and trackers** that are not necessary start only after a yes. "No" is as easy as "yes".
- **Rights:** see, correct, export and delete. Build an internal page or command for it early.
- **Deletion** also covers files, search, saved copies, logs and suppliers. Backups run out on a set date. Keep only what a law demands, apart from the rest.
- **Keeping times** are enforced by a job, not by good intentions.
- **Suppliers** need a contract. Know in which country the data is.
- **Children:** highest privacy by default, consent of a parent where required, no tracking for advertising.
- Decisions about people made only by a computer may need a way to reach a person.

## If something leaks

Some laws give only a short time to report, sometimes days or less. The user must know in advance whom to call. See skill `omni-security`.

## Test

Delete a user, then search for them everywhere. Export and read it as a normal person. Say no to everything and check that nothing is sent to others.
