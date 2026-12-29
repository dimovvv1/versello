// Only in the test build: build-apk.sh copies it into src/app while it builds with TEST=1.
// "Complete the Bible" changes the progress of the person. Their own is kept in two more tables, until they put it back.
import { useState } from 'react';
import { Pressable, ScrollView, Text, View } from 'react-native';
import { WidgetPreview } from 'react-native-android-widget';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { router } from 'expo-router';
import type { SQLiteDatabase } from 'expo-sqlite';
import { StatusBar } from 'expo-status-bar';
import { readText } from '../db/bible';
import { readFinished } from '../db/user';
import type { Back } from '../feed/choose';
import { Celebration } from '../finished/Celebration';
import { useApp } from '../state';
import { refreshWidgets } from '../widget/refresh';
import { BLACK, bold, DARK, GOLD, GOLDBLACK, isGold, LIGHT, serif } from '../ui/theme';
import { WORDS } from './finished';

const BACK: [Back, string][] = [['story', 'Bible stories'], ['pixel', 'Pixel art'], ['hills', 'Landscapes']], LOOK = [['light', 'Light', LIGHT], ['dark', 'Dark', DARK], ['black', 'Black', BLACK], ['gold', 'Gold', GOLD], ['goldblack', 'Gold on black', GOLDBLACK]] as const;
const DATES = [new Date(2027, 2, 14), new Date(2028, 5, 2), new Date(2029, 8, 21)].map(Number);

const LAST = 66_022;
const hasOwn = (db: SQLiteDatabase) => !!db.getFirstSync("SELECT 1 AS x FROM sqlite_master WHERE name = 'test_chapters'");
/** As if every chapter but the last had been read. The last one is then counted by the app itself, so everything that follows is real. */
function fill(db: SQLiteDatabase, books: { id: number; chapters: number }[], times: 1 | 3) {
  const all = books.flatMap(b => Array.from({ length: b.chapters }, (_, i) => b.id * 1000 + i + 1)), rows = all.filter(c => times > 1 || c !== LAST).map(c => `(${c}, ${c === LAST ? times - 1 : times}, 1)`);
  db.withTransactionSync(() => {
    if (!hasOwn(db)) db.execSync('CREATE TABLE test_chapters AS SELECT * FROM chapters_read; CREATE TABLE test_finished AS SELECT * FROM finished;');
    db.execSync(`DELETE FROM chapters_read; DELETE FROM finished; INSERT INTO chapters_read (chapter, times, at) VALUES ${rows.join()};`);
    if (times === 3) db.execSync(`INSERT INTO finished VALUES (1, ${Date.now() - 700 * 86_400_000}, 1), (2, ${Date.now() - 340 * 86_400_000}, 1);`);
  });
}
const putBack = (db: SQLiteDatabase) => db.withTransactionSync(() => db.execSync('DELETE FROM chapters_read; DELETE FROM finished; INSERT INTO chapters_read SELECT * FROM test_chapters; INSERT INTO finished SELECT * FROM test_finished; DROP TABLE test_chapters; DROP TABLE test_finished;'));

export default function Test() {
  const app = useApp(), inset = useSafeAreaInsets(), [back, setBack] = useState<Back>(app.back), [look, setLook] = useState<(typeof LOOK)[number][0]>('light'), [play, setPlay] = useState<1 | 3>(), [widgets, setWidgets] = useState<any[]>(), [own, setOwn] = useState(() => hasOwn(app.user));
  const complete = (times: 1 | 3) => { fill(app.user, app.books, times); setOwn(true); if (times === 3) app.setGoldSeen(false); router.replace('/bible'); app.chapterRead(LAST, true); };
  const undo = () => { putBack(app.user); setOwn(false); if (isGold(app.look) && readFinished(app.user).length < 3) app.setLook('system'); refreshWidgets(); };
  const c = LOOK.find(l => l[0] === look)![2], mood = look === 'light' ? 'all' : look;
  if (play) return <><StatusBar hidden /><Celebration reading={play} dates={DATES.slice(0, play)} verse={readText(app.bible, WORDS[play].verse, WORDS[play].verse)} reference={WORDS[play].name} back={back} mood={mood} onClose={() => setPlay(undefined)} onAgain={() => setPlay(undefined)} /></>;
  const pick = (name: string, on: boolean, press: () => void) => <Pressable key={name} onPress={press} accessibilityRole="button" style={{ flexGrow: 1, minHeight: 46, paddingHorizontal: 10, borderRadius: 12, borderWidth: on ? 2 : 1, borderColor: on ? c.accent : c.line, backgroundColor: on ? c.tint : c.card, alignItems: 'center', justifyContent: 'center' }}><Text style={{ fontFamily: on ? bold : serif, fontSize: 15, color: on ? c.accent : c.ink }}>{name}</Text></Pressable>;
  const big = (name: string, press: () => void) => <Pressable key={name} onPress={press} accessibilityRole="button" style={{ minHeight: 60, borderRadius: 30, backgroundColor: c.chosen, alignItems: 'center', justifyContent: 'center' }}><Text style={{ fontFamily: bold, fontSize: 17, color: c.accent }}>{name}</Text></Pressable>;
  const title = (text: string) => <Text style={{ fontFamily: bold, fontSize: 18, color: c.ink, marginTop: 10 }}>{text}</Text>;
  return (
    <ScrollView style={{ flex: 1, backgroundColor: c.paper }} contentContainerStyle={{ padding: 20, paddingTop: inset.top + 20, paddingBottom: inset.bottom + 40, gap: 12 }}>
      <Text style={{ fontFamily: bold, fontSize: 26, color: c.ink }}>Test page</Text>
      <Text style={{ fontFamily: serif, fontSize: 15, lineHeight: 22, color: c.soft }}>Choose a style and a look, then play. Tap the page while it plays to jump to the end.</Text>
      {title('Style')}<View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>{BACK.map(([b, name]) => pick(name, back === b, () => setBack(b)))}</View>
      {title('Look')}<View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>{LOOK.map(([l, name]) => pick(name, look === l, () => setLook(l)))}</View>
      {title('Play')}{big('Bible read once', () => setPlay(1))}{big('Bible read three times', () => setPlay(3))}
      {title('Complete the whole Bible')}
      <Text style={{ fontFamily: serif, fontSize: 15, lineHeight: 22, color: c.soft }}>Reads the last chapter for you and opens the Bible page with the badge. The celebration comes a moment later. Your own progress is kept and comes back with the last button.</Text>
      {big('Complete it once', () => complete(1))}{big('Complete it three times', () => complete(3))}
      {own && big('Put my own progress back', undo)}
      {title('Look of the whole app')}{([['gold', 'Gold'], ['goldblack', 'Gold on black'], ['system', 'Like phone']] as const).filter(([l]) => l !== app.look).map(([l, name]) => big(name, () => app.setLook(l)))}
      {title('Widgets with a clear background')}
      {big('Show them', async () => { const { draw } = require('../widget/task'), one = (r: any) => ('light' in r ? r.light : r); setWidgets([one(await draw({ widgetName: 'Verse', width: 330, height: 200 }, true)), one(await draw({ widgetName: 'Progress', width: 330, height: 200 }, true))]); })}
      {widgets?.flatMap((w, i) => ['#7FA8C9', '#2B1D18'].map(color => <View key={color + i} style={{ backgroundColor: color, borderRadius: 24, alignItems: 'center', padding: 4 }}><WidgetPreview renderWidget={() => w} width={330} height={200} /></View>))}
      <Pressable onPress={() => router.replace('/')} accessibilityRole="button" style={{ minHeight: 56, alignItems: 'center', justifyContent: 'center', marginTop: 10 }}><Text style={{ fontFamily: bold, fontSize: 16, color: c.accent }}>Go to the app</Text></Pressable>
    </ScrollView>
  );
}
