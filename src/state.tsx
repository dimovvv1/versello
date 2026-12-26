import * as Haptics from 'expo-haptics';
import { openDatabaseSync, useSQLiteContext, type SQLiteDatabase } from 'expo-sqlite';
import { createContext, use, useCallback, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { Appearance, Platform, Share, useColorScheme } from 'react-native';
import { readBooks, readText, reference } from './db/bible';
import type { Book } from './db/query';
import { prepareUser, readSaved, readSetting, savedKey, setSaved, writeSetting, type Range } from './db/user';
import { DARK, LIGHT, LOOKS, NORMAL, SIZES, type Colors, type Look } from './ui/theme';

type State = { bible: SQLiteDatabase; user: SQLiteDatabase; books: Book[]; saved: Range[]; keys: Set<string>; save: (verse: Range, how?: 'add' | 'remove') => void; share: (verse: Range) => void; nameOf: (verse: Range) => string;
  colors: Colors; dark: boolean; look: Look; setLook: (look: Look) => void; size: number; scale: number; setSize: (size: number) => void };
const Context = createContext<State | null>(null);

/** The two databases, the saved verses and the settings, shared by all screens. */
export function StateProvider({ children }: { children: ReactNode }) {
  const bible = useSQLiteContext();
  const user = useMemo(() => { const db = openDatabaseSync('user.db'); prepareUser(db); return db; }, []);
  const books = useMemo(() => readBooks(bible), [bible]);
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

  const [look, chooseLook] = useState<Look>(() => LOOKS[readSetting(user, 'look', LOOKS.length, 0)]), [size, chooseSize] = useState(() => readSetting(user, 'size', SIZES.length, NORMAL));
  const setLook = useCallback((next: Look) => { chooseLook(next); writeSetting(user, 'look', LOOKS.indexOf(next)); }, [user]);
  const setSize = useCallback((next: number) => { chooseSize(next); writeSetting(user, 'size', next); }, [user]);
  // Tells Android and iOS too, so system windows such as sharing match.
  useLayoutEffect(() => { if (Platform.OS !== 'web') Appearance.setColorScheme(look === 'system' ? 'unspecified' : look); }, [look]);
  const phone = useColorScheme(), dark = (look === 'system' ? phone : look) === 'dark', colors = dark ? DARK : LIGHT, scale = SIZES[size];

  const state = useMemo(() => ({ bible, user, books, saved, keys, save, share, nameOf, colors, dark, look, setLook, size, scale, setSize }), [bible, user, books, saved, keys, save, share, nameOf, colors, dark, look, setLook, size, scale, setSize]);
  return <Context value={state}>{children}</Context>;
}
export function useApp() {
  const state = use(Context);
  if (!state) throw new Error('StateProvider is missing');
  return state;
}
