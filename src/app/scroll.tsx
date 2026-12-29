import { Icon } from '../ui/Icon';
import { router, useFocusEffect, useIsFocused, useLocalSearchParams } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { useCallback, useMemo, useRef } from 'react';
import { Pressable, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { createPages } from '../db/bible';
import { readLastChapter, readScroll, writeScroll } from '../db/user';
import { createChooser } from '../feed/choose';
import { Swiper } from '../feed/Swiper';
import { createReader } from '../progress';
import { useApp } from '../state';

/** The whole Bible in its own order, one verse per page. Starts at `from` (a verse number) or where it was left. */
export default function Scroll() {
  const { bible, user, books, back, chapterRead } = useApp(), inset = useSafeAreaInsets(), focused = useIsFocused();
  const { from } = useLocalSearchParams<{ from?: string }>();
  const { pages, start, storyAt } = useMemo(() => {
    const pages = createPages(bible, books);
    return { pages, start: pages.placeOf(Number(from) || readScroll(user) || (readLastChapter(user) ?? 1001) * 1000 + 1), storyAt: createChooser(p => (p < pages.total ? pages.verseAt(p) : undefined), true) };
  }, [bible, user, books, from]);
  const begin = () => ({ start, place: start, pass: createReader(start, pages.total, p => Math.floor(pages.verseAt(p).first / 1000)) });
  const now = useRef<ReturnType<typeof begin>>(undefined);
  if (now.current?.start !== start) now.current = begin();
  const here = now as { current: ReturnType<typeof begin> };
  const onPlace = (place: number) => {
    for (const { chapter, whole } of here.current.pass(here.current.place, place)) chapterRead(chapter, whole);
    here.current.place = place;
    writeScroll(user, pages.verseAt(place).first);
  };
  // Also when coming back from a chapter: the last place is the one looked at last.
  useFocusEffect(useCallback(() => { writeScroll(user, pages.verseAt(here.current.place).first); }, [user, pages]));
  return (
    <View style={{ flex: 1 }}>
      {focused && <StatusBar hidden />}
      <Swiper key={from} start={start} total={pages.total} verseAt={pages.verseAt} storyAt={storyAt} onPlace={onPlace} above={36} />
      <Pressable onPress={() => (router.canGoBack() ? router.back() : router.replace('/bible'))} hitSlop={8} accessibilityRole="button" accessibilityLabel="Back"
        style={({ pressed }) => ({ position: 'absolute', top: inset.top + 10, left: 14, width: 48, height: 48, borderRadius: back === 'pixel' ? 0 : 24, borderWidth: back === 'pixel' ? 3 : 0, borderColor: 'rgba(255,253,242,0.8)', alignItems: 'center', justifyContent: 'center', backgroundColor: back === 'pixel' ? 'rgba(17,20,43,0.8)' : 'rgba(12,16,20,0.55)', transform: [{ scale: pressed ? 0.9 : 1 }] })}>
        <Icon name="arrow-back" size={24} color="#FFFFFF" />
      </Pressable>
    </View>
  );
}
