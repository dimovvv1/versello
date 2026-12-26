# Bible Scroll (working title)

Swipe through Bible verses, one per screen. Free, without ads, accounts or tracking. The whole Bible is in the app, so it works offline.

**State: prototype.** Works: swiping, all 66 books by chapter, search in the whole Bible (words or a place like `John 3:16`), saving and sharing verses, the list of saved verses, continuing where you stopped. Not there yet: settings (text size, dark mode).

## Try it on an Android phone
1. Install **Expo Go** from the Play Store. Phone and computer must be in the same Wi-Fi.
2. Run `./start.sh --no-dev --minify` in this folder and scan the code with Expo Go.

If the phone finds nothing, a firewall or the Wi-Fi blocks the connection.

## Work on it
| Command (after `. ./env.sh`) | |
|---|---|
| `npm run check` | Types and tests |
| `./build-apk.sh` | Builds the app file for Android phones into `build/` |
| `npm run bible` | Downloads the text again and rebuilds the database |
| `node tools/review-feed.mts --all` | Prints every verse of the feed, without `--all` only doubtful ones |

- `data/feed.txt`: which verses appear. Edit it, then run `npm run bible -- --offline`.
- `src/app/`: the screens. `src/feed/`: the swipe page. `src/db/`: Bible and saved verses, in two separate files.

## Sources
- Bible text: [Berean Standard Bible](https://berean.bible/terms.htm), public domain.
- Font: Lora, SIL Open Font License. Icons: Ionicons, MIT. Backgrounds are drawn by the app.
