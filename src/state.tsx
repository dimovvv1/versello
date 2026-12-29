import * as Haptics from 'expo-haptics';
import Constants from 'expo-constants';
import { Directory, File } from 'expo-file-system';
import { defaultDatabaseDirectory, openDatabaseSync, useSQLiteContext, type SQLiteDatabase } from 'expo-sqlite';
import { createContext, use, useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { router } from 'expo-router';
import { Appearance, AppState, Platform, Share, useColorScheme } from 'react-native';
import { readBooks, readText, reference } from './db/bible';
import { BIBLE_NAME } from './db/bibleFile';
import type { Book } from './db/query';
import { clearEverything, clearReading, clearSaved, countChapter, noteFinished, prepareUser, readFinished, waitingPage, readSaved, readSetting, readUpdate, savedKey, setSaved, writeSetting, writeUpdate, type Range } from './db/user';
import { BACKS, type Back } from './feed/choose';
import type { Mood } from './feed/scenes';
import { BLACK, DARK, GOLD, GOLDBLACK, isGold, LIGHT, LOOKS, NORMAL, SIZES, type Colors, type Look } from './ui/theme';
import { refreshWidgets } from './widget/refresh';
import { askForUpdate, isDue, newerThan } from './update';

type State = { bible: SQLiteDatabase; user: SQLiteDatabase; books: Book[]; saved: Range[]; keys: Set<string>; save: (verse: Range, how?: 'add' | 'remove') => void; share: (verse: Range) => void; nameOf: (verse: Range) => string;
  colors: Colors; dark: boolean; mood: Mood; gilded: boolean; goldSeen: boolean; setGoldSeen: (seen: boolean) => void; look: Look; setLook: (look: Look) => void; back: Back; setBack: (back: Back) => void; size: number; scale: number; setSize: (size: number) => void;
  update: ReturnType<typeof newerThan>; hideUpdate: () => void; updates: boolean; setUpdates: (on: boolean) => void; checkUpdate: () => Promise<boolean>;
  chapterRead: (chapter: number, whole: boolean) => void; clearWidgets: boolean; setClearWidgets: (on: boolean) => void; clear: (what: 'reading' | 'saved' | 'everything') => void };
const Context = createContext<State | null>(null);

/** The two databases, the saved verses and the settings, shared by all screens. */
export function StateProvider({ children, onFresh }: { children: ReactNode; onFresh: () => void }) {
  const bible = useSQLiteContext();
  const user = useMemo(() => { const db = openDatabaseSync('user.db'); prepareUser(db); return db; }, []);
  const books = useMemo(() => readBooks(bible), [bible]);
  useEffect(removeOldBibles, []);
  const [saved, setList] = useState(() => readSaved(user)), latest = useRef(saved);
  const keys = useMemo(() => new Set(saved.map(savedKey)), [saved]);

  const save = useCallback((verse: Range, how?: 'add' | 'remove') => {
    const key = savedKey(verse), has = latest.current.some(v => savedKey(v) === key), add = how ? how === 'add' : !has;
    if (Platform.OS !== 'web') Haptics.selectionAsync();
    if (add === has) return;
    latest.current = add ? [{ first: verse.first, last: verse.last }, ...latest.current] : latest.current.filter(v => savedKey(v) !== key);
    setList(latest.current);
    setSaved(user, verse, add);
  }, [user]);
  const nameOf = useCallback((v: Range) => reference(books[Math.floor(v.first / 1_000_000) - 1].name, v.first, v.last), [books]);
  const share = useCallback((v: Range) => { Share.share({ message: `${readText(bible, v.first, v.last)}\n\n${nameOf(v)} (BSB)` }).catch(() => {}); }, [bible, nameOf]);

  const [look, chooseLook] = useState<Look>(() => { const saved = LOOKS[readSetting(user, 'look', LOOKS.length, 0)]; return isGold(saved) && readFinished(user).length < 3 ? 'system' : saved; }), [size, chooseSize] = useState(() => readSetting(user, 'size', SIZES.length, NORMAL));
  // A hint leads to the golden looks until one was chosen or the hint was closed.
  const [goldSeen, chooseSeen] = useState(() => isGold(look) || readSetting(user, 'goldSeen', 2, 0) === 1), setGoldSeen = useCallback((seen: boolean) => { chooseSeen(seen); writeSetting(user, 'goldSeen', seen ? 1 : 0); }, [user]);
  const setLook = useCallback((next: Look) => { if (isGold(next)) setGoldSeen(true); chooseLook(next); writeSetting(user, 'look', LOOKS.indexOf(next)); }, [user, setGoldSeen]);
  const [back, chooseBack] = useState<Back>(() => BACKS[readSetting(user, 'back', BACKS.length, 0)]), setBack = useCallback((next: Back) => { chooseBack(next); writeSetting(user, 'back', BACKS.indexOf(next)); }, [user]);
  const setSize = useCallback((next: number) => { chooseSize(next); writeSetting(user, 'size', next); }, [user]);
  // Tells Android and iOS too, so system windows such as sharing match.
  useLayoutEffect(() => { if (Platform.OS !== 'web') Appearance.setColorScheme(look === 'system' ? 'unspecified' : look === 'light' ? 'light' : 'dark'); }, [look]);
  const phone = useColorScheme(), gilded = isGold(look), dark = look === 'black' || gilded || (look === 'system' ? phone : look) === 'dark', colors = look === 'gold' ? GOLD : look === 'goldblack' ? GOLDBLACK : look === 'black' ? BLACK : dark ? DARK : LIGHT, scale = SIZES[size], mood: Mood = look === 'gold' || look === 'goldblack' || look === 'black' ? look : dark ? 'dark' : 'all';

  const version = Constants.expoConfig?.version, [update, setUpdate] = useState(() => newerThan(version, user)), [updates, chooseUpdates] = useState(() => readSetting(user, 'updates', 2, 1) === 1);
  const setUpdates = useCallback((on: boolean) => { chooseUpdates(on); writeSetting(user, 'updates', on ? 1 : 0); }, [user]);
  const checkUpdate = useCallback(async () => { const answered = await askForUpdate(user); if (answered) setUpdate(newerThan(version, user)); return answered; }, [user, version]);
  const hideUpdate = useCallback(() => { if (update) { setUpdate({ ...update, hidden: true }); writeUpdate(user, { hidden: update.number }); } }, [user, update]);
  // Once a day, a moment after the app was opened, so the start stays quick.
  useEffect(() => {
    if (!updates || Platform.OS === 'web') return;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const look = () => { clearTimeout(timer); if (isDue(readUpdate(user).checked, Date.now())) timer = setTimeout(checkUpdate, 3000); };
    look();
    const active = AppState.addEventListener('change', state => { if (state === 'active') look(); else clearTimeout(timer); });
    return () => { clearTimeout(timer); active.remove(); };
  }, [updates, user, checkUpdate]);

  // The home screen shows how far the person is, so it is drawn again when they go back to it.
  useEffect(() => { const active = AppState.addEventListener('change', state => { if (state === 'background') refreshWidgets(); }); return () => active.remove(); }, []);

  /** Somebody reached the end of a chapter. If it was the last one missing, the page for it opens a moment later. */
  const chapterRead = useCallback(async (chapter: number, whole: boolean) => {
    await countChapter(user, chapter, Date.now(), whole);
    noteFinished(user, books.reduce((sum, b) => sum + b.chapters, 0));
    if (waitingPage(user)) setTimeout(() => router.push('/finished'), 1200);
  }, [user, books]);
  const [clearWidgets, chooseClear] = useState(() => readSetting(user, 'clear', 2, 0) === 1), setClearWidgets = useCallback((on: boolean) => { chooseClear(on); writeSetting(user, 'clear', on ? 1 : 0).then(refreshWidgets); }, [user]);
  const clear = useCallback((what: 'reading' | 'saved' | 'everything') => {
    if (what === 'everything') { clearEverything(user); router.dismissAll(); router.replace('/'); refreshWidgets(); onFresh(); return; }
    if (what === 'saved') { clearSaved(user); latest.current = []; setList([]); }
    else { clearReading(user); chooseSeen(false); chooseLook(old => (isGold(old) ? 'system' : old)); }
    refreshWidgets();
  }, [user, onFresh]);

  const state = useMemo(() => ({ bible, user, books, saved, keys, save, share, nameOf, colors, dark, mood, gilded, goldSeen, setGoldSeen, look, setLook, back, setBack, size, scale, setSize, update, hideUpdate, updates, setUpdates, checkUpdate, chapterRead, clearWidgets, setClearWidgets, clear }), [bible, user, books, saved, keys, save, share, nameOf, colors, dark, mood, gilded, goldSeen, setGoldSeen, look, setLook, back, setBack, size, scale, setSize, update, hideUpdate, updates, setUpdates, checkUpdate, chapterRead, clearWidgets, setClearWidgets, clear]);
  return <Context value={state}>{children}</Context>;
}
/** An app update can bring a new Bible file. The one before would stay on the phone, 7 MB each time. The file with the saved verses has another name. */
function removeOldBibles() {
  if (Platform.OS === 'web') return;
  try {
    const folder = new Directory(Platform.OS === 'android' ? `file://${defaultDatabaseDirectory}` : defaultDatabaseDirectory);
    for (const f of folder.list()) if (f instanceof File && f.name.startsWith('bible-') && !f.name.startsWith(BIBLE_NAME)) f.delete();
  } catch { /* Only tidying up, the app works without it. */ }
}
export function useApp() {
  const state = use(Context);
  if (!state) throw new Error('StateProvider is missing');
  return state;
}
