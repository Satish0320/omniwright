---
name: healthcare
description: What software for patients, clinics or health data needs: privacy, access, audit, safe display, standards and where to find the rules. Use for any health or medical project.
---

# Healthcare

**This page is preparation, not legal advice.** It names where to look and what is usually needed. It does not contain the rules. Look up the present version at the official source, and let the user and a qualified person confirm. Use skill `omni-compliance` for the steps.

## Ask the user

Which countries? Who uses it: patients, staff, insurers? Does it store health data that can be linked to a person? **Does it help to find, treat or calculate anything medical?** Then it may be a medical device, which needs approval before use. Who is the responsible medical person?

## Where the rules are

| Topic | Official source |
|---|---|
| United States, privacy (HIPAA) | https://www.hhs.gov/hipaa |
| United States, medical software | https://www.fda.gov/medical-devices |
| European Union | https://eur-lex.europa.eu (GDPR, medical devices, health data space) |
| India | https://abdm.gov.in and https://www.meity.gov.in |
| Data exchange (FHIR) | https://hl7.org/fhir |

## Data

- Collect only what the task needs. A diagnosis can also be guessed from an appointment, a clinic name or a medicine.
- Never health details in emails, notifications, addresses, logs, error reports or analytics. No outside trackers on pages about health.
- Every supplier that receives the data needs the right contract before the first record.
- Removing names is not enough to make data anonymous.
- **Made-up patients only** in development and tests.

## Access

- By role and by relation: staff see the patients they care for.
- Emergency access exists, needs a reason, and is always checked afterwards.
- The audit log also records **reading**. Patients may have the right to see who looked.
- Automatic logout that fits work in a clinic.

## Safety of patients

- The right patient: show at least two details, such as name and birth date, on every screen where something is entered.
- Always show units, reference ranges and the time of a value. Never change units silently.
- Show clearly when data is missing, old or did not load. An empty list must not look like "no allergies".
- Medical calculations and texts come from a named source and are confirmed by a medical person. Agents never make them up.
- Entries are not overwritten. A correction keeps the old value, who and when.
- Plan how the clinic works when the system is down.

## Standards

Use FHIR for exchange, and the version and country profile the partner uses. Use official codes (SNOMED CT, LOINC, ICD) and check their licences.

## Test

Two patients with the same name, a changed name, unknown birth date, a very old record, lost connection while saving, and every role trying to read a record that is not theirs.
