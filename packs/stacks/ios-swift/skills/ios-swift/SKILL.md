---
name: ios-swift
description: Traps and good habits for iOS: SwiftUI state, concurrency, storage, privacy and App Store releases. Use for Swift apps.
---

# iOS with Swift

Official: https://developer.apple.com/documentation

## First

Find the lowest iOS version supported and the Swift language version. They decide which tools you may use. For newer ones use `if #available` and offer another way.

| Lowest iOS | State |
|---|---|
| 13 to 16 | `ObservableObject`, `@Published`, `@StateObject` |
| 17 and newer | `@Observable`, `@State`, `@Bindable` |

## SwiftUI

- The view that creates the object owns it (`@StateObject` or `@State`). Others receive it. Creating it with `@ObservedObject` loses it on redraw.
- `body` stays cheap and has no side effects. Load in `.task`, which stops by itself when the view goes away.
- `ForEach` needs stable ids. Never `id: \.self` for things that can repeat or change.
- Use `NavigationStack` from iOS 16.
- Support Dynamic Type, VoiceOver and dark mode with system fonts and colours.

## Swift

- `async`/`await` with work tied to a view or task. Interface changes on `@MainActor`.
- Actors protect shared data, but its state can change across every `await`. Check again after it.
- Do not silence concurrency warnings with `@unchecked Sendable` without a real lock.
- `[weak self]` in closures that live long. No forced unwrap outside tests.

## Data and privacy

Tokens in the Keychain. Every permission needs a clear text in Info.plist, or the app crashes. Keep the privacy manifest and the App Store privacy answers correct, including libraries. SwiftData and Core Data changes need a migration that was tested with old data.

## Check

Build with no new warnings, run unit tests and UI tests for the main paths, look at the smallest and largest phone with large text, use Instruments for leaks. Read the present App Store rules before sending.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
