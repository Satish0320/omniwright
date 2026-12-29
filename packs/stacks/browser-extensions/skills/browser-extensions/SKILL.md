---
name: browser-extensions
description: Traps and good habits for Chrome, Edge, Firefox and Safari extensions with Manifest V3: background work, page scripts, rights and store review. Use for any browser extension.
---

# Browser extensions

Official: https://developer.chrome.com/docs/extensions. New ones use Manifest V3. WXT or Plasmo help with several browsers. The user owns the store accounts.

## Parts

| Part | Can | Can not |
|---|---|---|
| Service worker (background) | Browser functions, network | Page contents. It **stops after about 30 seconds** without work |
| Content script | Read and change the page | Most browser functions |
| Popup, options, side panel | Own screen | Popup is gone when it closes |

- Keep nothing in variables of the service worker. Use `chrome.storage`. Register all listeners at the top, at once, not after an `await`. `chrome.alarms` instead of `setTimeout`.
- An asynchronous answer to `onMessage` needs `return true`.
- After an update old content scripts still live in open pages, and their messages fail: catch it.

## Rights

Ask for the least: `activeTab` and `scripting` instead of all websites. More later by `optional_host_permissions` at a click. Each right costs trust, users and time in review. A new right in an update switches the extension off until people agree.

## Safety

- The page is foreign. Never trust messages from it: check `sender`, origin and contents. No `innerHTML` with page data.
- No code from outside. All scripts are in the package, no `eval`. The store refuses it.
- Secrets in an extension can be read by everybody. Keys belong on your server.
- Fetch private data in the background, not in the page.

## In the page

Own look in a shadow root. Pages change without loading (single page apps): `MutationObserver`, limited to a part. The site will change its structure: fail quietly, and tell the user in the popup.

## Store

One clear purpose, reason for each right, privacy text that is true, pictures. Review takes days. Collected data only for the purpose. Safari needs a Mac and an Apple developer account.

## Check

Fresh profile, update from the last version, service worker stopped by hand (`chrome://serviceworker-internals`), several windows, private window, without network, Firefox differences (`browser.*`, background).
