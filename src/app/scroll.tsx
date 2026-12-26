import Ionicons from '@expo/vector-icons/Ionicons';
import { router, useIsFocused, useLocalSearchParams } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { useMemo } from 'react';
import { Pressable, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { createPages } from '../db/bible';
import { readLastChapter, readScroll, writeScroll } from '../db/user';
import { createChooser, storyOfChapter } from '../feed/choose';
import { Swiper } from '../feed/Swiper';
import { useApp } from '../state';

/** The whole Bible in its own order, one verse per page. Starts at `from` (a verse number) or where it was left. */
export default function Scroll() {
  const { bible, user, books, back } = useApp(), inset = useSafeAreaInsets(), focused = useIsFocused();
  const { from } = useLocalSearchParams<{ from?: string }>();
  const { pages, start, storyAt } = useMemo(() => {
    const pages = createPages(bible, books);
    const choose = createChooser(p => (p < pages.total ? pages.verseAt(p).text : ''));
    return { pages, start: pages.placeOf(Number(from) || readScroll(user) || (readLastChapter(user) ?? 1001) * 1000 + 1), storyAt: (p: number) => storyOfChapter(pages.verseAt(p).first) ?? choose(p) };
  }, [bible, user, books, from]);
  return (
    <View style={{ flex: 1 }}>
      {focused && <StatusBar hidden />}
      <Swiper key={from} start={start} total={pages.total} verseAt={pages.verseAt} storyAt={storyAt} onPlace={place => writeScroll(user, pages.verseAt(place).first)} above={36} />
      <Pressable onPress={() => (router.canGoBack() ? router.back() : router.replace('/bible'))} hitSlop={8} accessibilityRole="button" accessibilityLabel="Back"
        style={({ pressed }) => ({ position: 'absolute', top: inset.top + 10, left: 14, width: 48, height: 48, borderRadius: back === 'pixel' ? 0 : 24, borderWidth: back === 'pixel' ? 3 : 0, borderColor: 'rgba(255,253,242,0.8)', alignItems: 'center', justifyContent: 'center', backgroundColor: back === 'pixel' ? 'rgba(17,20,43,0.8)' : 'rgba(12,16,20,0.55)', transform: [{ scale: pressed ? 0.9 : 1 }] })}>
        <Ionicons name="arrow-back" size={24} color="#FFFFFF" />
      </Pressable>
    </View>
  );
}
