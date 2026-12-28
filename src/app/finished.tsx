import { router, useLocalSearchParams } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { useEffect, useMemo } from 'react';
import { readText } from '../db/bible';
import { pageSeen, readFinished, waitingPage } from '../db/user';
import { Celebration } from '../finished/Celebration';
import { useApp } from '../state';
import { openChapter } from '../ui/open';

/** 2 Timothy 4:7 and James 1:12. */
export const WORDS = { 1: { verse: 55_004_007, name: '2 Timothy 4:7' }, 3: { verse: 59_001_012, name: 'James 1:12' } };

/** Opens by itself after the last chapter, and from the seal on the Bible page. */
export default function Finished() {
  const { bible, user, back, mood } = useApp(), { reading } = useLocalSearchParams<{ reading?: string }>();
  const { which, dates } = useMemo(() => { const all = readFinished(user), which: 1 | 3 = (Number(reading) || waitingPage(user) || all.length) >= 3 ? 3 : 1; return { which, dates: all.slice(0, which === 3 ? 3 : Math.max(1, all.length)).map(f => f.at) }; }, [user, reading]);
  useEffect(() => { pageSeen(user, which); }, [user, which]);
  const close = () => (router.canGoBack() ? router.back() : router.replace('/bible'));
  return <><StatusBar hidden /><Celebration reading={which} dates={dates} verse={readText(bible, WORDS[which].verse, WORDS[which].verse)} reference={WORDS[which].name} back={back} mood={mood} onClose={close} onAgain={() => { router.dismissTo('/bible'); openChapter(1, 1); }} /></>;
}
