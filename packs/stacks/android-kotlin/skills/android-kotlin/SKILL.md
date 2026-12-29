---
name: android-kotlin
description: Traps and good habits for native Android: Compose, view models, coroutines, permissions and Play releases. Use for Kotlin or Java Android apps.
---

# Android with Kotlin

Official: https://developer.android.com. Google also publishes skills at https://github.com/android/skills

## Habits

- Look first: Compose, XML views or both? Follow it for each screen.
- One state object per screen in the `ViewModel`, shown as `StateFlow` and read with `collectAsStateWithLifecycle()`.
- `rememberSaveable` or `SavedStateHandle` for what must survive when the system stops the app. Test with "Don't keep activities".
- Compose: no work in the body of a composable. Use `LaunchedEffect` with the right key. Use `derivedStateOf` only for values that change often. Give lazy lists a `key`.
- Coroutines: `viewModelScope`, slow work in the data layer on `Dispatchers.IO` passed in from outside. Never `GlobalScope`. Do not swallow `CancellationException`.
- Room for data, DataStore for settings, WorkManager for work that must finish.
- Every Room schema change has a tested migration. Do not use destructive migration with user data.
- Edge-to-edge screens: handle insets for bars, camera and keyboard.

## Permissions and safety

Ask when needed and work without it. Parts of the app are `exported="false"` unless others need them. Check data from intents and links. Protect secrets with the Keystore, and expect that the app can be read.

## Releases

R8 can remove code used by reflection, so test the release build. Google Play raises the required target version regularly: check the present rule. Keep the upload key safe. Release in steps.

## Check

`./gradlew lint testDebugUnitTest`, tests on a device for the main paths, one small and one large screen, the lowest and the newest Android version supported.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
