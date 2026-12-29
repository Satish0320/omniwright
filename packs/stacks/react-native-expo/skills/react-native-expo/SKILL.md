---
name: react-native-expo
description: Traps and good habits for React Native and Expo: native modules, lists, storage, builds and updates. Use for React Native apps, with the React rules.
---

# React Native and Expo

Official: https://reactnative.dev and https://docs.expo.dev

## First

Is it Expo (`app.json` or `app.config`), Expo with own `ios` and `android` folders, or plain React Native? Those folders may be generated: if they are ignored by git, change the config or a plugin, not the folders.

## Habits

- Install native libraries with `npx expo install`, which picks the version that fits. Then make a new development build. A normal reload is not enough.
- Expo Go has only its built-in modules. Anything else needs a development build.
- Text must be inside `<Text>`. Styles are not CSS: no inheritance, and flex goes down by default.
- Long lists: `FlatList` or FlashList with stable keys, light rows and no functions made in each row when it stutters.
- Animations run on the UI thread (Reanimated or the native driver).
- Tokens in SecureStore or the Keychain, not in AsyncStorage.
- Respect safe areas, the keyboard and Android's back button.
- Everything in the JavaScript bundle and in `EXPO_PUBLIC_` settings can be read by anyone.
- Load only as much as the screen shows, and refresh when the app comes back to the front.

## Builds and updates

- An over-the-air update can change JavaScript and pictures, not native code. Use a runtime version so an update never reaches an app it does not fit.
- Upgrade one Expo SDK at a time and run `npx expo-doctor`.
- Test the release build on both systems. Many problems do not show in development.

## Check

Type check, tests with React Native Testing Library, and the main paths on a real iPhone and a cheap Android phone.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
