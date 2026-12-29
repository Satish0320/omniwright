---
name: device-features
description: How to use camera, QR codes, microphone, location, sharing, clipboard, sensors, Bluetooth, USB and printers from web or app, with fallbacks. Use when a product needs hardware.
---

# Camera, scanner and other hardware

## First find out

Which devices do the people really use, which browser, is it installed or on the web? Then test **that** device early. A small trial page before the plan saves weeks.

| Wish | Web | Attention |
|---|---|---|
| Take a photo | `<input type="file" accept="image/*" capture="environment">` | Simplest, works everywhere |
| Live camera, QR code | `getUserMedia` with a scanner library | https, permission, `playsinline` |
| Share | `navigator.share` | Needs a click, fallback: copy link |
| Copy, paste | Clipboard API | Needs a click |
| Shake, tilt | Motion events | iPhone asks for permission |
| Bluetooth, USB, serial | Chrome and Edge only | Not on iPhone or Firefox. Then an app or a small helper program |
| NFC | Chrome on Android only | |
| Receipt printer | Printer in the network, helper program, or its own app | Test early, always surprises |
| Fingerprint, face | Passkeys | `omni-accounts-login` |

Look at the current support table before promising something.

## Rules

- Ask for permission by a click, at the moment of use, after one sentence why. Handle "no" and explain how to change it.
- Always another way: type the code by hand, upload a picture.
- Stop camera and microphone when leaving. The light goes off.
- Pictures and sound are private data. Save only what is needed, say where it goes.

## QR codes

- Make: enough contrast, white edge, at least 2 cm in print, error correction M or higher. Use an own address that you can redirect later, because print can not be changed. Avoid services that end after a trial.
- Read: the content is foreign. Check it, show the address before opening. A ticket code is random or signed, checked on the server, valid once. For offline checking the user decides the risk.

## In apps

Capacitor, Expo or native: the permission text in the store files says the reason, or the app is refused.

## Check

The real device, bad light, gloves, cracked code, no permission, call comes in, battery after an hour.
