---
name: flutter
description: Traps and good habits for Flutter and Dart: widgets, state, async work, layouts and releases. Use for Flutter apps.
---

# Flutter

Official: https://docs.flutter.dev. The Flutter team also publishes skills at https://github.com/flutter/skills

## Habits

- Follow the state solution in the project (Provider, Riverpod, Bloc or other). Never add a second one.
- `build` can run at any time, many times. No requests, no saving, no creating controllers in it.
- Do not create the future inside `FutureBuilder`. Make it in `initState` or in the state class.
- After an `await`, check `if (!context.mounted) return;` before using `context`.
- Close what you open in `dispose`: controllers, focus nodes, subscriptions, timers.
- Use `const` widgets where possible, and split large widgets into classes instead of helper methods.
- `ListView.builder` for long lists, with keys when the order can change.
- "Overflow" or "unbounded height": understand that sizes go down and parents decide the place. `Expanded` belongs in a row or column. Avoid `shrinkWrap` for long lists.
- Heavy work goes to an isolate with `compute` or `Isolate.run`.
- Avoid `!`. Handle null, and keep `dynamic` at the edge where JSON is read.
- Do not edit generated files (`*.g.dart`). Run the generator.

## Platform

Tokens in secure storage. Texts through the localization files. Test Android back, text at large size and dark mode. Use Material or Cupertino as designed.

## Check

`dart format`, `flutter analyze`, `flutter test`, and an integration test for the main path. Check speed in profile mode on a real phone, never in debug mode.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
