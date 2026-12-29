---
name: uploads
description: How to let people upload files safely and comfortably: direct to storage, large files, checks, private files and cleaning up. Use for documents, pictures, avatars and imports.
---

# Uploads

## User decides

Which kinds and sizes, how many, who may see them, how long they stay, scanning for viruses, where they are stored.

## Way for the file

Small (up to about 5 MB): through the server. Larger: the browser sends directly to storage (S3, R2, Azure, Google).

1. Browser asks the server: name, size, type.
2. The server checks login, right, size and type, makes a **random** name, and returns a signed address that lives a few minutes and allows exactly this size and type.
3. Browser uploads with progress. Over about 100 MB in parts, so that it can continue (multipart or tus).
4. Browser says "done". The server looks at the real file: exists, size, first bytes fit the type. Then it is saved as usable.
5. Files without step 4 are deleted after a day by a storage rule.

## Safety

- Never trust the name, ending or type from the browser. Read the first bytes.
- New name, folder that can not run programs, other domain for showing. `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.
- SVG and HTML can contain scripts: do not show them from your domain.
- Pictures: make them new (removes hidden data and place), limit the number of pixels against tricks.
- Archives: limit unpacked size, number and paths.
- Storage is **private**. Reading through a check of rights and an address that expires. A guessable or public address is the most common leak.
- Virus scan when files go to other people.
- Limits for each person: number, size, speed.

## Comfort

Drag, choose, paste and camera. Show limits before. Check size and type at once. Progress, cancel, try again. Several files: each has its own state. The rest of the form is not lost. Phones: `accept="image/*"`, HEIC from iPhones must be converted or refused with a clear text.

## Delete

Deleting the record deletes the file, also all sizes and copies. Say how long backups keep it.

## Check

Wrong ending, 0 bytes, too large, slow network, cancel, two at once, file of another person by changed id, name with `../` and emoji.
