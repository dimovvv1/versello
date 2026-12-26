# Progress
Plan: approved 26 December 2026. Steps 1 to 3 are done (setup, Bible database, swipe prototype), the owner confirmed that 1.0.0 works on their phone. Step 4 and the longer verse list (step 5) are done.

**Now: the owner tries 1.5.0** (scrolling through the whole Bible, higher bottom bar, new app icon). Everything up to it is committed. Build with `./build-apk.sh small`, then zip it for the chat (limit 30 MB). Raise `version` and `versionCode` in `app.json` for each new file.

The owner chose the app icon: number 20E, a small cross inside a big crown of thorns (`crownring` in `tools/art/icons.py`, all drafts in `design/icons/`). The name is **Eloquia** (Latin for "words", Psalm 119:103), chosen by the owner on 27 December 2026. No app with this name was found in Google Play or the App Store. Scriptura and Evangelium were dropped because many Bible apps use them. eloquia.com is a language school in Frankfurt, a few unrelated GitHub projects use the word too. Check TMview (trademarks) before a store release. The package name stays until the final key, a change deletes saved verses. Earlier icon drafts were rejected and deleted (hills and suns, clip-art symbols, block-print icons), don't offer those again. Then GitHub (own signing key first).

## Decisions
- Expo SDK 58, TypeScript. Bible text BSB (public domain). Android first, free, no ads, published on GitHub later. Nothing is published or committed without the owner's yes.
- One database file per translation instead of a translation column: smaller downloads, same verse numbers everywhere.
- Psalm headings ("A Psalm of David.") are separated from verse 1. 16 verse numbers are empty on purpose, this translation leaves them out.
- The search index knows word stems ("loving" finds "loved"). A half-typed last word is shortened until something fits (`search` in `src/db/bible.ts`).
- Swiping on Android uses its own spring (`src/feed/pager.ts`): Android's paging forgets the speed of the finger and froze for 50 ms at every release (measured: 3 frames, now 1 missed frame). iOS keeps its own paging. Android sometimes reports speed 0 after a quick swipe, `speedOf` covers that (before 1.3.0 such a swipe slid back). Drawing each page into a hardware layer was tried and brought nothing.
- Backgrounds: 12 Bible scenes, each as block print and as pixel art (120 x 240 large pixels, 32 colours, important things about 32 pixels large), day and night versions plus one with a black sky. `make.py` refuses pictures on which the text is hard to read. `src/feed/choose.ts` picks by the words of the verse, never the same scene within 3 places, about 80% of the verses get a scene that suits them. Figures stay in the lowest 73 of 120 parts of the width, buttons cover the right edge.
- Scrolling the whole Bible (`src/app/scroll.tsx`) keeps its own place as a verse number, apart from "Continue with" of the reading page. The list (`src/feed/Swiper.tsx`, shared with the Verses page) only knows the places around the current one and starts again when somebody reaches its upper end. Chapters that tell one of the 12 stories keep its picture (`TOLD` in `choose.ts`).
- With the landscapes, dark mode shows only the six dark landscapes on the swipe page, the black look the same ones with a black sky.
- The verses were chosen by reading each text. Left out: repeats between the Gospels and psalms, verses that need their context, harsh ones. A test refuses repeats.
- A new list means a new Bible file (its name holds a checksum). The app deletes the old one at start. The order of the verses changes once with it.
- `react-native-worklets` and `react-native-reanimated` are needed by `expo-router` and the swiping. Keep them at the versions `npx expo install` picks: newer ones break the Android build.
- Letter widths come from the font (`tools/letters.mts`), so text size is worked out before drawing. Run it again if the font or text changes.

## Tested
19 tests (whole Bible as pages, backgrounds, page movement, settings, text letter by letter, shuffle, fit on 5 screen sizes, contrast, saving, places, search, every chapter), 20 of 20 Expo checks, Android bundle, use in Firefox. In an Android 15 emulator without internet: start, swipe, books and chapters (first, last, left-out verse, Psalm 119:176), search with the keyboard, save, share sheet, saved list, back button, restart, text size 130%. The emulator needs `./build-apk.sh emulator`, the file for phones only holds ARM code and crashes there. text size and look (kept after restart, follows the phone). **Not tested: 1.5.0 on a real phone, scrolling speed, vibration, screen reader, tablets.**

## Watch
- `npm audit`: 3 moderate findings in Expo's own build tools (minimatch), not in the app. Don't "fix --force", it downgrades Expo.
- The browser version needs special headers and is only for tests.

## Before a public release
- The APK is signed with Expo's public test key. Make an own key, back it up, and change the package name `app.biblescroll.prototype`. Installed test versions must then be removed once, which deletes their saved verses.
- Android tools (Java 17, SDK, emulator) are in `.tools/`, their Google licence was accepted for the build.
