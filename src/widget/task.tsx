import { Asset } from 'expo-asset';
import { importDatabaseFromAssetAsync, openDatabaseSync } from 'expo-sqlite';
import { PixelRatio } from 'react-native';
import { registerWidgetTaskHandler, requestWidgetUpdate, type WidgetInfo, type WidgetRepresentation } from 'react-native-android-widget';
import { feedOf, readBooks, reference, type Verse } from '../db/bible';
import { BIBLE_ASSET, BIBLE_NAME } from '../db/bibleFile';
import { noteVerseDrawn, prepareUser, readLastPlace, readPlace, readProgress, readSetting, readWidgetPlace, verseWidgetDue } from '../db/user';
import { BACKS, groupsFor, pictureOf } from '../feed/choose';
import { CLEAR, PICTURES } from '../feed/pictures';
import { INKS, sceneAt, type Mood } from '../feed/scenes';
import { BLACK, DARK, GOLD, GOLDBLACK, isGold, LIGHT, LOOKS, NORMAL, SIZES } from '../ui/theme';
import { ProgressWidget } from './ProgressWidget';
import { VerseWidget, type Behind } from './VerseWidget';
import { progressOf, verseFor } from './words';

/** The databases of the app. After an installation the widget may be there before the app was opened, then the Bible is put in place here. */
async function open() {
  await importDatabaseFromAssetAsync(BIBLE_NAME, { assetId: BIBLE_ASSET });
  const user = openDatabaseSync('user.db');
  prepareUser(user);
  return { bible: openDatabaseSync(BIBLE_NAME), user };
}
/** Which pictures and colours: one look, or both if the phone decides. */
function inLooks(look: (typeof LOOKS)[number], draw: (mood: Mood) => React.JSX.Element): WidgetRepresentation {
  return look === 'system' ? { light: draw('all'), dark: draw('dark') } : draw(moodOf(look));
}
const moodOf = (look: 'light' | 'dark' | 'black' | 'gold' | 'goldblack'): Mood => (look === 'light' ? 'all' : look === 'dark' ? 'dark' : look);
/** The package would enlarge a picture of the app to four times its memory first. As a file it is read as it is. */
const fileOf = async (file: number) => (await Asset.fromModule(file).downloadAsync()).localUri ?? undefined;

export async function draw({ widgetName, width, height }: Pick<WidgetInfo, 'widgetName' | 'width' | 'height'>, always = false): Promise<WidgetRepresentation> {
  const { bible, user } = await open(), clear = always || readSetting(user, 'clear', 2, 0) === 1, look = LOOKS[readSetting(user, 'look', LOOKS.length, 0)];
  if (widgetName === 'Progress') {
    const books = readBooks(bible), last = readLastPlace(user), progress = progressOf(books, readProgress(user), last?.verse, Math.floor(Date.now() / 86_400_000));
    const chapter = last && Math.floor(last.verse / 1000);
    const place = last && chapter ? { name: reference(books[Math.floor(chapter / 1000) - 1].name, last.verse, last.verse), uri: last.scrolling ? `versello:///scroll?from=${last.verse}` : `versello:///read?book=${Math.floor(chapter / 1000)}&chapter=${chapter % 1000}&at=${last.verse % 1000}` } : undefined;
    return inLooks(look, mood => <ProgressWidget progress={progress} place={place} width={width} height={height} clear={clear} colors={{ all: LIGHT, dark: DARK, black: BLACK, gold: GOLD, goldblack: GOLDBLACK }[mood]} />);
  }
  const place = readWidgetPlace(user), back = BACKS[readSetting(user, 'back', BACKS.length, 0)], scale = PixelRatio.getFontScale() * SIZES[readSetting(user, 'size', SIZES.length, NORMAL)];
  const { verse, size } = verseFor(feedOf(bible), place, readPlace(user).seed + 1, width, height, scale);
  const behind = new Map<Mood, Behind>();
  for (const mood of look === 'system' ? ['all', 'dark'] as const : [moodOf(look)]) behind.set(mood, await behindVerse(back, verse, place, mood, clear));
  if (!always) noteVerseDrawn(user);
  return inLooks(look, mood => <VerseWidget verse={verse} size={size} width={width} height={height} behind={behind.get(mood)!} />);
}
async function behindVerse(back: (typeof BACKS)[number], verse: Verse, place: number, mood: Mood, clear: boolean): Promise<Behind> {
  if (back === 'hills') { const scene = sceneAt(place, mood); return { sky: scene.sky[0], ink: scene.ink, soft: scene.soft, hills: scene, clear }; }
  const stories = groupsFor(verse).find(g => g.length)!, { key, bright } = pictureOf(back, stories[place % stories.length], mood);
  const gold = isGold(mood), cropped = (clear || gold) && back === 'pixel';
  return { sky: mood === 'gold' ? GOLD.paper : mood === 'black' || mood === 'goldblack' ? '#000000' : PICTURES[key].top, ...(gold ? { ink: GOLD.ink, soft: GOLD.accent } : INKS[bright ? 'dark' : 'light']), file: await fileOf((cropped ? CLEAR[`${stories[place % stories.length]}-${bright ? 'day' : 'night'}`] : PICTURES[key].file)()), cropped, clear };
}

export function register() {
  registerWidgetTaskHandler(async ({ widgetInfo, widgetAction, renderWidget }) => {
    if (widgetAction !== 'WIDGET_DELETED') renderWidget(await draw(widgetInfo));
  });
}
export function refresh() {
  for (const widgetName of verseWidgetDue(openDatabaseSync('user.db')) ? ['Verse', 'Progress'] : ['Progress']) requestWidgetUpdate({ widgetName, renderWidget: draw }).catch(() => {});
}
