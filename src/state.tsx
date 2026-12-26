import * as Haptics from 'expo-haptics';
import { openDatabaseSync, useSQLiteContext, type SQLiteDatabase } from 'expo-sqlite';
import { createContext, use, useCallback, useMemo, useRef, useState, type ReactNode } from 'react';
import { Platform, Share } from 'react-native';
import { readBooks, readText, reference } from './db/bible';
import type { Book } from './db/query';
import { prepareUser, readSaved, savedKey, setSaved, type Range } from './db/user';

type State = { bible: SQLiteDatabase; user: SQLiteDatabase; books: Book[]; saved: Range[]; keys: Set<string>; save: (verse: Range, how?: 'add' | 'remove') => void; share: (verse: Range) => void; nameOf: (verse: Range) => string };
const Context = createContext<State | null>(null);

/** The two databases and the saved verses, shared by all screens. */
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

  const state = useMemo(() => ({ bible, user, books, saved, keys, save, share, nameOf }), [bible, user, books, saved, keys, save, share, nameOf]);
  return <Context value={state}>{children}</Context>;
}
export function useApp() {
  const state = use(Context);
  if (!state) throw new Error('StateProvider is missing');
  return state;
}
