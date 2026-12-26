# Progress of Eloquia
Start here in a new session. State of 27 December 2026: **version 1.5.0 (versionCode 8) is finished, committed on `main` and was sent to the owner** (`build/Eloquia-1.5.0.zip`). Nothing is published, the repository has no remote.

Eloquia is a free Bible app without ads, accounts or tracking: swipe through verses, one per page. It works offline. Android first, iPhone maybe later, publishing on GitHub is the goal.

## What it can do
- **Verses:** 2,210 chosen verses in mixed order, continues where it stopped. Save, share, open the chapter.
- **Bible:** all 66 books as text. "Scroll" (left of the settings icon) goes through the whole Bible verse by verse and remembers its place, the card icon in a chapter starts there.
- **Search** (words or places like `John 3:16`) and **Saved** verses.
- **Settings:** text size, look (like phone, light, dark, black for AMOLED), background (Bible stories, pixel art, landscapes).

## Next
1. **Feedback from the owner's phone on 1.5.0:** is the bottom bar high enough, does scrolling the Bible feel right, do the pictures suit the verses? Only 1.0.0 to 1.3.0 are known to have been used there.
2. **Own signing key**, kept out of the repository and backed up. In the same step change the package name `app.biblescroll.prototype`. Test versions must then be removed once, which deletes their saved verses, so tell the owner before.
3. **Licence:** `LICENSE` (MIT, holder "The Eloquia authors", the owner can still change the name) and the README are written. Still missing: a licences page in the app, because Lora (SIL Open Font License) and the MIT parts ask for their text to go with every copy, also the APK.
4. **Name:** check Eloquia in TMview (trademarks). No app with this name in Google Play or the App Store in nine countries. eloquia.com is a language school in Frankfurt.
5. **GitHub**, only after a separate yes: the owner makes the public repository, a workflow builds the signed APK. The name and email in the old commits become visible, so ask first.

Ideas for later, not promised: pixel font for the pixel theme, sharing a verse as a picture, daily verse, topics, reading plans, audio, widget, more translations and languages (Bulgarian: rights of the 1940 text are unclear).

## Name and icon
- **Eloquia**, Latin for "words" (Psalm 119:103), chosen on 27 December 2026. Scriptura and Evangelium were dropped, many Bible apps use them.
- **Icon 20E**, a small cross inside a big crown of thorns: `crownring` in `tools/art/icons.py`. The overviews in `design/icons/` show all drafts in this style. Older drafts (hills and suns, clip-art symbols) were rejected and deleted.

## Working on it
- Always `. ./env.sh` first. `npm run check` runs types and tests, `npm run bible -- --offline` is needed after changing `data/feed.txt`.
- **New version:** raise `version` (`app.json`, `package.json`, the first two places in `package-lock.json`, by hand and not with a search over the file) and `versionCode`. Then `./build-apk.sh small` (about 2.5 minutes, one build at a time) and zip the APK for the chat (limit 30 MB).
- **Virtual phone:** `./build-apk.sh emulator`, the phone file crashes there. Make an AVD in `.cache/avd` (`ANDROID_AVD_HOME`, image `system-images;android-35;google_apis;x86_64`, 1080x2340, density 440) and start `.tools/android/emulator/emulator -avd NAME -no-window -no-audio -no-snapshot -gpu swiftshader_indirect`. `.cache/ui.py` finds and taps things by their text. Pages open directly: `adb shell "am start -a android.intent.action.VIEW -d 'eloquia:///scroll?from=43003016'"` (book, chapter, verse). Afterwards stop it, delete the AVD and the `~/.android` folder that adb creates, if only adb's own files are in it.
- **Drawings:** `.tools/art` is a Python with numpy and pillow. `tools/art/make.py` draws the backgrounds, `tools/art/icons.py crownring` the icon.

| Where | What |
|---|---|
| `src/app/` | Screens: tabs, `read.tsx`, `scroll.tsx`, `settings.tsx` |
| `src/feed/` | Swipe pages: `Swiper`, `Feed`, `Card`, `Backdrop`, `choose.ts` (words and pictures), `pager.ts` (movement), `fit.ts` (text size) |
| `src/db/` | Bible (read only) and `user.db` (saved verses, places, settings) |
| `data/feed.txt` | The chosen verses |
| `tests/app.test.mts` | All tests |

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
19 automatic tests. On an Android 15 emulator without internet: all pages, search, saving, sharing, restart, text size, looks, all three backgrounds, scrolling the Bible from both ends, about 3% late frames when swiping fast (as before the pictures). The renamed 1.5.0 was started on the emulator on 27 December: swiping, saving, restart, search, book list, chapter, scrolling from John 3:16 and settings work, no crash. **Not tested: 1.4.0 and later on a real phone, vibration, screen reader, tablets, iPhone.**

## Watch
- `npm audit`: 3 moderate findings in Expo's own build tools (minimatch), not in the app. Don't "fix --force", it downgrades Expo.
- The APK is signed with Expo's public test key.
- The browser version needs special headers and is only for tests.
- Android tools (Java 17, SDK, emulator) are in `.tools/`, their Google licence was accepted for the build. `.tools`, `.cache`, `build` and `android` are not in Git.
