import { useMemo } from 'react';
import { readFeed } from '../db/bible';
import { readPlace, writePosition } from '../db/user';
import { useApp } from '../state';
import { createChooser } from './choose';
import { createOrder } from './shuffle';
import { Swiper } from './Swiper';

/** The chosen verses in mixed order, without an end. */
export function Feed() {
  const { bible, user } = useApp();
  const { start, verseAt, storyAt } = useMemo(() => {
    const verses = readFeed(bible), place = readPlace(user), order = createOrder(verses.length, place.seed), verseAt = (p: number) => verses[order(p)];
    return { start: place.position, verseAt, storyAt: createChooser(p => verseAt(p).text) };
  }, [bible, user]);
  return <Swiper start={start} total={Infinity} verseAt={verseAt} storyAt={storyAt} onPlace={place => writePosition(user, place)} />;
}
