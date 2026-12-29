---
name: desktop-apps
description: Traps and good habits for desktop programs with Electron or Tauri: safety, files, updates, signing and size. Use for Windows, Mac and Linux programs made with web technology.
---

# Desktop programs

First ask whether a website that can be installed is enough (`omni-offline-web`). It has no signing, no installer and no old versions.

| | Electron | Tauri |
|---|---|---|
| Size | About 100 MB and more | A few MB |
| Browser part | Brings its own Chrome: looks the same everywhere | Uses the system's: test each system, older Linux and macOS differ |
| Other code | Node.js | Rust |
| Risk | Must be updated often, because of Chrome | Younger, fewer ready parts |

## Safety in Electron

A web page with access to the computer is dangerous. Keep: `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false`, `webSecurity: true`. Load only own content. Preload script with few exact functions through `contextBridge`, never the whole `ipcRenderer`. Check sender and values of each message in the main process. Outside links open in the normal browser, only http and https. Content-Security-Policy. Stay on a supported version: only the newest three get security fixes.

## Safety in Tauri

Capabilities allow only needed commands and folders, for each window. Check values in every Rust command. Do not allow `shell` or file access to everything.

## Files and data

- Settings in the system's place for them (`app.getPath('userData')`), never beside the program.
- Write to a temporary file, then rename. A crash does not destroy the old one.
- Passwords and tokens in the system's key store.
- Paths: use path functions, test names with spaces and special letters.
- Database changes with a backup. A newer file opened by an old program says so.

## Feel

Menus, short cuts, dark mode, several screens, remembers its window, works offline, second start brings the first window forward, closing with unsaved work asks.

## Release

- **Signing:** Mac needs a developer account and notarising, Windows a certificate, or people see warnings. The user buys and holds the keys, in the pipeline's secret store.
- Updates are signed, optional to delay, tested from the **last three** versions. A broken update function can not be repaired by an update.
- Installers for each processor type.

## Check

Clean computer of each system, without development tools. No network. Second user. Uninstall. Memory after a day.
