<p align="center"><img src="assets/icon.png" width="128" alt="Versello icon: a cross inside a crown of thorns"></p>
<h1 align="center">Versello</h1>
<p align="center"><b>Swipe through the Bible, one verse at a time.</b><br>Free, offline, without ads, accounts or tracking.</p>
<p align="center"><a href="https://github.com/dimovvv1/versello/releases/latest"><b>Download for Android</b></a></p>

<p align="center"><img src="docs/screens.webp" alt="Six screens of the app: John 3:16 and Daniel 6:22 with block prints, Genesis 7 in pixel art, Genesis 28 on black, Psalm 23 as text, and the search"></p>

## What it does
- **Verses:** 2,210 chosen verses in mixed order, one per page. Swipe up for the next one. The app continues where you stopped.
- **The whole Bible:** all 66 books, as text by chapter or verse by verse from Genesis to Revelation. The Bible page takes you back to where you were last.
- **Your progress:** a chapter read to its end turns brown, and gold when you have read it three times. The name of a book turns brown when every chapter was read, and gold when every chapter was read three times.
- **Two widgets** for the home screen: a new verse about every hour with a picture that suits it, and your progress with the way back to your place. Their background can be clear, so that only the picture and the words lie on your wallpaper.
- **Finishing the Bible** is worth a celebration: one page after the first full reading and another after the third, which also unlocks two golden looks: gold and silver ink on purple parchment, like the most precious Bibles of the 6th century, or on black. Both match the style you chose.
- **Search:** words in any form ("loving" also finds "loved") or places like `John 3:16`, `ps 23` or `1 cor 13:4`.
- **Save and share:** keep verses in a list, or send them with any app on your phone. Tapping a verse twice saves it too.
- **Reading comfort:** five text sizes, a light, a dark and a black look for AMOLED screens.

## A picture for every story
362 scenes, from the first light in Genesis to the river of life in Revelation. Every book has its own, and a verse gets one that belongs to its chapter, its book or its words. Each scene exists as **block print** and as **pixel art**. If you like it calmer, choose the plain landscapes.

<p align="center"><img src="docs/scenes.webp" alt="Six scenes, above as block print, below as pixel art: Noah's ark, Jacob's ladder, Daniel among the lions, the deer of Psalm 42, Gabriel and Mary, the throne with the rainbow"></p>

No image files were drawn by hand or taken from elsewhere: small Python programs in [`tools/art`](tools/art) draw all of them.

## Install
1. Open the [latest release](https://github.com/dimovvv1/versello/releases/latest) on your Android phone and download the `.apk` file.
2. Open the file. Android asks once whether your browser may install apps. Allow it.
3. Tap **Install**. New versions install over the old one and keep your saved verses.

It needs Android 7.0 or newer. The app is not in the Play Store, so updates don't install by themselves. From version 2.1.0 on, the app tells you when there is a new one. An iPhone version doesn't exist yet.

## Privacy
Versello has no accounts, ads, analytics or servers. Saved verses, settings, your place in the Bible and what you have read stay on your phone. The whole Bible is part of the app, so it works without internet.

The app uses the internet for one thing: once a day it asks GitHub for the number of the newest version. Like every website, GitHub sees your internet address then. The app sends nothing else about you, and you can switch this off under Settings → Updates. Settings → Clear data deletes your progress, your saved verses or everything. Android lists the permissions for internet and for vibration, and four that belong to the widgets: they let the phone draw them again while the app is closed and after a restart.

## Build it yourself
You need Linux or macOS, [Node.js](https://nodejs.org) 26, and for the app file Java 17 and the Android SDK (`JAVA_HOME` and `ANDROID_HOME` must be set).

```bash
git clone https://github.com/dimovvv1/versello.git
cd versello
. ./env.sh
npm ci
npm run bible                         # downloads the Bible text and builds the database
npm run check                         # types and tests
SIGNING_KEY=test ./build-apk.sh       # the app file, in build/
```

`SIGNING_KEY=test` signs with a public test key. Such a file can't be installed over an official release. `./start.sh` starts the app in Expo Go for quick changes.

| Where | What |
|---|---|
| `src/app/` | The screens |
| `src/feed/` | The swipe pages: movement, text size, choice of pictures |
| `src/widget/` | The two widgets |
| `src/finished/` | The pages for finishing the Bible |
| `src/ui/` | Colours, fonts and icons. After using a new icon run `node tools/icons.mts` |
| `src/db/` | The Bible (read only) and your saved verses and progress, in two separate files |
| `data/feed.txt` | The chosen verses. Run `npm run bible -- --offline` after changing it |
| `tools/art/` | The drawings: one function per scene in `scenes_*.py`, drawn in both styles by `kit.py` |
| `tests/` | The tests |

To draw the pictures again you need Python with `numpy` and `pillow`: `python tools/art/make.py`.

The app is made with [Expo](https://expo.dev) and React Native in TypeScript, and was written with the help of [Claude Code](https://claude.com/claude-code).

## Found a mistake?
Please open an [issue](https://github.com/dimovvv1/versello/issues): a verse that makes no sense on its own, a picture that doesn't suit its verse, or something that doesn't work.

## Licence and sources
- **Code and drawings:** [MIT](LICENSE)
- **Bible text:** [Berean Standard Bible](https://berean.bible/terms.htm), public domain
- **Font:** [Lora](https://github.com/cyrealtype/Lora-Cyrillic), SIL Open Font License
- **Icons:** [Ionicons](https://ionic.io/ionicons), MIT

The licences of all parts are in the app under Settings → About → Licences.
