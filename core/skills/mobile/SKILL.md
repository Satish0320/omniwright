---
name: mobile
description: How to build and release phone apps: offline use, permissions, storage, speed, stores and old versions. Use for any iOS, Android or cross-platform app, together with the pack for the platform.
---

# Mobile

## Before you start

Find the platform, exact versions and the lowest system version supported. In a new project the platform is the user's decision: one shared code base is cheaper, two native apps give the most control.

## Real life on a phone

- **Network:** slow, lost halfway, or changing. Show saved data first, then refresh. Queue what the user did and send it later, safe to repeat.
- **Stopping:** the system can close the app at any moment. Save drafts and where the user was.
- **Permissions:** ask when the feature is used, explain why first, and work without it when refused.
- **Notifications:** ask for permission only after the user sees the benefit. Never put private data in one.
- **Links into the app:** check them like any input. Another app may have sent them.

## Storage and safety

- Login tokens go in the Keychain (iOS) or protected by the Keystore (Android), never in plain settings.
- Anything inside the app can be read by others, so it holds no secrets. Checks that matter happen on the server.
- Use encrypted connections only. Hide sensitive screens in the app switcher when it matters.
- Collect as little as possible. Store privacy forms must match what the app and its libraries really do.

## Speed and battery

Long lists reuse rows. Pictures are loaded in the size shown. Heavy work leaves the main thread. No constant location or polling. Test on a cheap, older phone, in a release build.

## Look and use

Follow each system's way of navigating and going back. Support large text, screen readers, dark mode, keyboards and small screens.

## Releasing

- Old versions stay in use for months. The server must support them, or the app needs a polite "please update" screen from its first version.
- Raise version and build numbers. Keep signing keys safe and backed up: losing one can block updates.
- Check the present rules of each store before sending, since they change.
- Release to a few people first, watch crashes, then continue. Risky features get a switch on the server.
- Sending to a store needs the user's permission and account.

## Check

- [ ] Works in airplane mode, with a slow network and after being closed halfway.
- [ ] Every permission was refused once, and the app still made sense.
- [ ] Tried on a small and a large screen, with the largest text size.
- [ ] The release build was tested, not only the development build.
- [ ] Updating from the old version keeps the user's data.
