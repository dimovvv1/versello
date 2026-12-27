# Progress of Versello
Start here in a new session. State of 27 December 2026: **version 1.6.0 (versionCode 10) is built** (`build/Versello-1.6.0.zip`): 350 new scenes in both styles, 362 in all. 1.5.1 brought the own signing key and the licences page. The app was called Eloquia until 1.6.0 was renamed, its package name is now `app.versello`. The owner likes 1.5.0 on their phone ("feels amazing"). The code is at https://github.com/dimovvv1/versello, no app file is published yet.

Versello is a free Bible app without ads, accounts or tracking: swipe through verses, one per page. It works offline. Android first, iPhone maybe later, the code is on GitHub.

## What it can do
- **Verses:** 2,210 chosen verses in mixed order, continues where it stopped. Save, share, open the chapter.
- **Bible:** all 66 books as text. "Scroll" (left of the settings icon) goes through the whole Bible verse by verse and remembers its place, the card icon in a chapter starts there.
- **Search** (words or places like `John 3:16`) and **Saved** verses.
- **Settings:** text size, look (like phone, light, dark, black for AMOLED), background (Bible stories, pixel art, landscapes).

## Next
1. **Feedback on 1.6.0:** do the 350 new scenes suit the verses, which ones should be drawn again?
2. **Signing key:** the owner keeps it, a second copy somewhere else would be good.
3. **Name:** Versello has not been checked yet: TMview (trademarks), Google Play, App Store, web.
4. **App file on GitHub:** a release with the signed APK, only after a yes from the owner.

Ideas for later, not promised: pixel font for the pixel theme, sharing a verse as a picture, daily verse, topics, reading plans, audio, widget, more translations and languages (Bulgarian: rights of the 1940 text are unclear).

## Name and icon
- **Versello**, chosen by the owner on 27 December 2026. Earlier names were Bible Scroll, Scriptura, Evangelium and Eloquia.
- **Icon 20E**, a small cross inside a big crown of thorns: `crownring` in `tools/art/icons.py`. The overviews in `design/icons/` show all drafts in this style. Older drafts (hills and suns, clip-art symbols) were rejected and deleted.

## Working on it
- Always `. ./env.sh` first. `npm run check` runs types and tests, `npm run bible -- --offline` is needed after changing `data/feed.txt`.
- **New version:** raise `version` (`app.json`, `package.json`, the first two places in `package-lock.json`, by hand and not with a search over the file) and `versionCode`. Then `./build-apk.sh small` (about 2.5 minutes, one build at a time) and zip the APK for the chat (limit 30 MB).
- **Virtual phone:** `./build-apk.sh emulator`, the phone file crashes there. Make an AVD in `.cache/avd` (`ANDROID_AVD_HOME`, image `system-images;android-35;google_apis;x86_64`, 1080x2340, density 440) and start `.tools/android/emulator/emulator -avd NAME -no-window -no-audio -no-snapshot -gpu swiftshader_indirect`. `.cache/ui.py` finds and taps things by their text. Pages open directly: `adb shell "am start -a android.intent.action.VIEW -d 'versello:///scroll?from=43003016'"` (book, chapter, verse). Afterwards stop it, delete the AVD and the `~/.android` folder that adb creates, if only adb's own files are in it.
- **Licences page:** `src/licences.ts` is written by `node tools/licences.mts`, which reads the last build. Run it after changing packages, then build again. Android libraries are listed by hand in that script.
- **Drawings:** `.tools/art` is a Python with numpy and pillow. A scene is one function in `tools/art/scenes_law.py` (Genesis to Esther), `scenes_prophets.py` (Job to Malachi) or `scenes_new.py`, with its book, chapters, sky and words. `kit.py` draws it in both styles and has the people, animals and things. `make.py gen-eden psa-deer` shows single ones in `.cache/overview.png`, `make.py` alone writes all files (1.5 minutes), `tools/art/icons.py crownring` the icon.

| Where | What |
|---|---|
| `src/app/` | Screens: tabs, `read.tsx`, `scroll.tsx`, `settings.tsx`, `licences.tsx` |
| `src/feed/` | Swipe pages: `Swiper`, `Feed`, `Card`, `Backdrop`, `choose.ts` (words and pictures), `pager.ts` (movement), `fit.ts` (text size) |
| `src/db/` | Bible (read only) and `user.db` (saved verses, places, settings) |
| `data/feed.txt` | The chosen verses |
| `tests/app.test.mts` | All tests |

## Decisions
- Expo SDK 58, TypeScript. Bible text BSB (public domain). Android first, free, no ads, code on GitHub. Nothing is pushed, published or committed without the owner's yes.
- One database file per translation instead of a translation column: smaller downloads, same verse numbers everywhere.
- Psalm headings ("A Psalm of David.") are separated from verse 1. 16 verse numbers are empty on purpose, this translation leaves them out.
- The search index knows word stems ("loving" finds "loved"). A half-typed last word is shortened until something fits (`search` in `src/db/bible.ts`).
- Swiping on Android uses its own spring (`src/feed/pager.ts`): Android's paging forgets the speed of the finger and froze for 50 ms at every release (measured: 3 frames, now 1 missed frame). iOS keeps its own paging. Android sometimes reports speed 0 after a quick swipe, `speedOf` covers that (before 1.3.0 such a swipe slid back). Drawing each page into a hardware layer was tried and brought nothing.
- Backgrounds: 12 hand-made scenes for many books and 350 for single books (2 for the shortest, 18 for Genesis with the shared ones), each as block print and as pixel art (120 x 240 large pixels, 32 colours, important things about 32 pixels large), day and night versions plus one with a black sky. `make.py` refuses pictures on which the text is hard to read. `src/feed/choose.ts` picks a scene that tells the chapter, then one of the same book, then by words, never the same within 3 places on the Verses page.
- Block prints are stored without sky and without the gaps in the ink. The app lays `grain.webp` over them in the colour of the sky. That made them a third as large (18 instead of 55 KB) and lets dark and black share a file: all 362 scenes in both styles are 8 MB. Figures stay in the lowest 73 of 120 parts of the width, buttons cover the right edge.
- Scrolling the whole Bible (`src/app/scroll.tsx`) keeps its own place as a verse number, apart from "Continue with" of the reading page. The list (`src/feed/Swiper.tsx`, shared with the Verses page) only knows the places around the current one and starts again when somebody reaches its upper end. In books that tell a story, a chapter keeps the pictures that tell it. In Psalms, wisdom books, prophets and letters the picture changes with every verse.
- With the landscapes, dark mode shows only the six dark landscapes on the swipe page, the black look the same ones with a black sky.
- The verses were chosen by reading each text. Left out: repeats between the Gospels and psalms, verses that need their context, harsh ones. A test refuses repeats.
- A new list means a new Bible file (its name holds a checksum). The app deletes the old one at start. The order of the verses changes once with it.
- `react-native-worklets` and `react-native-reanimated` are needed by `expo-router` and the swiping. Keep them at the versions `npx expo install` picks: newer ones break the Android build.
- Letter widths come from the font (`tools/letters.mts`), so text size is worked out before drawing. Run it again if the font or text changes.

## Tested
20 automatic tests. On an Android 15 emulator without internet: all pages, search, saving, sharing, restart, text size, looks, all three backgrounds, scrolling the Bible from both ends, about 3% late frames when swiping fast (as before the pictures). 1.6.0 on the emulator: both styles, light and black, no crash. Late frames when swiping fast: block prints 5.7 to 6.8%, landscapes 3.7 to 5.8%, pixel art about 4%. Tested again as Versello, also saving, restart, search and licences. **Not tested: 1.4.0 and later on a real phone, vibration, screen reader, tablets, iPhone.**

## Watch
- `npm audit`: 3 moderate findings in Expo's own build tools (minimatch), not in the app. Don't "fix --force", it downgrades Expo.
- **Signing key:** a folder `Eloquia-key` (it keeps the old name, Android only compares the key; `eloquia.p12`, `password.txt`) that the owner keeps, never into the repository. Build with `SIGNING_KEY="/path/to/Eloquia-key" ./build-apk.sh small`, `SIGNING_KEY=test` takes the public test key. If it is lost, no update can be installed over an older version. Certificate SHA-256 starts with `C2:72:8A:9C`.
- 1.5.0 and older (`app.biblescroll.prototype`) and files named Eloquia (`app.eloquia`) have another package name: they stay on the phone next to Versello, saved verses are not carried over.
- The browser version needs special headers and is only for tests.
- Android tools (Java 17, SDK, emulator) are in `.tools/`, their Google licence was accepted for the build. `.tools`, `.cache`, `build` and `android` are not in Git.
