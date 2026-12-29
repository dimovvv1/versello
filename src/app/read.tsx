import { Icon } from '../ui/Icon';
import { router, useFocusEffect, useLocalSearchParams } from 'expo-router';
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Pressable, ScrollView, Text, View, type NativeScrollEvent, type NativeSyntheticEvent, type ScrollViewInstance } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readChapter } from '../db/bible';
import { writeReading } from '../db/user';
import { useApp } from '../state';
import { openScroll } from '../ui/open';
import { ChapterHead, Paper, Rule } from '../ui/gold';
import { IconButton } from '../ui/parts';
import { bold, serif } from '../ui/theme';

/** A chapter that fits on the screen cannot be scrolled to its end. It counts as read after this time. One that is hardly longer needs as much time before it counts again. */
const SHORT = 10_000;

export default function Read() {
  const { bible, user, books, chapterRead, saved, save, share, nameOf, scale, colors: { accent, card, ink, line, soft, tint, chosen: strong } } = useApp(), inset = useSafeAreaInsets();
  const params = useLocalSearchParams<{ book: string; chapter: string; first?: string; last?: string; at?: string }>();
  // A link can hold anything, so everything is brought into range.
  const book = books[Math.min(Math.max(Number(params.book) || 1, 1), books.length) - 1], chapter = Math.min(Math.max(Number(params.chapter) || 1, 1), book.chapters);
  const first = Number(params.first) || 0, last = Number(params.last) || first, wanted = first || Number(params.at) || 1;
  const verses = useMemo(() => readChapter(bible, book.id, chapter), [bible, book, chapter]), start = Math.min(Math.max(Math.trunc(wanted), 1), verses[verses.length - 1].id % 1000);
  const [chosen, setChosen] = useState<number>(), scroll = useRef<ScrollViewInstance>(null), moved = useRef(false);

  const key = book.id * 1000 + chapter, opened = `${key}-${first}-${start}`;
  // Where each verse ends on the page, how high the window is, the verse at the top, whether and when it was counted, and whether it was read from the beginning (`whole`).
  // Back at its first verse, a chapter can be read and counted again.
  // A verse that was only looked up is not the place to go on from, until the person reads on there (`read`).
  const page = useRef({ spots: new Map<number, number>(), height: 0, top: start, counted: false, at: 0, whole: start === 1, read: !first });
  const shown = useRef('');
  if (shown.current !== opened) { shown.current = opened; page.current = { spots: new Map(), height: page.current.height, top: start, counted: false, at: 0, whole: start === 1, read: !first }; moved.current = false; }
  useEffect(() => setChosen(undefined), [opened]);

  const reached = useCallback((bottom: number) => {
    const { spots, counted, at, height, whole } = page.current, end = spots.get(verses[verses.length - 1].id % 1000), now = Date.now();
    if (counted || end === undefined || bottom < end - 4 || (end < height * 1.5 && Math.abs(now - at) < SHORT)) return;
    page.current.counted = true;
    page.current.at = now;
    chapterRead(key, whole);
  }, [chapterRead, key, verses]);
  // Also when coming back from another page: the last place is the one looked at last.
  useFocusEffect(useCallback(() => {
    if (page.current.read) writeReading(user, key * 1000 + page.current.top);
    const timer = setTimeout(() => reached(page.current.height), SHORT);
    return () => clearTimeout(timer);
    // `opened` is not used inside, but every opening starts the clock again.
  }, [user, key, reached, opened]));
  /** Only after a finger moved the page. Jumping to a verse that was searched for reads nothing. */
  const rested = ({ nativeEvent: { contentOffset: { y }, layoutMeasurement } }: NativeSyntheticEvent<NativeScrollEvent>) => {
    const top = verses.find(v => (page.current.spots.get(v.id % 1000) ?? 0) > y + 24);
    if (top && (top.id % 1000 !== page.current.top || !page.current.read)) { page.current.read = true; page.current.top = top.id % 1000; writeReading(user, top.id); }
    const { spots, height } = page.current;
    if (y < (spots.get(verses[0].id % 1000) ?? 0) && (spots.get(verses[verses.length - 1].id % 1000) ?? 0) > height) { page.current.counted = false; page.current.whole = true; }
    reached(y + layoutMeasurement.height);
  };

  const before = chapter > 1 ? [book, chapter - 1] as const : book.id > 1 ? [books[book.id - 2], books[book.id - 2].chapters] as const : undefined;
  const after = chapter < book.chapters ? [book, chapter + 1] as const : book.id < books.length ? [books[book.id], 1] as const : undefined;
  const go = (to: typeof before) => { if (to) router.setParams({ book: to[0].id, chapter: to[1], first: undefined, last: undefined, at: undefined } as any); };
  const savedAs = (id: number) => saved.find(s => s.first <= id && id <= s.last);
  const range = chosen !== undefined ? savedAs(chosen) ?? { first: chosen, last: chosen } : undefined, isSaved = chosen !== undefined && !!savedAs(chosen);

  return (
    <Paper style={{ paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6 }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/bible'))} />
        <Text accessibilityRole="header" numberOfLines={1} style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>{book.name} {chapter}</Text>
        <IconButton icon="albums-outline" label="Scroll from here" color={ink} onPress={() => openScroll(book.id * 1_000_000 + chapter * 1000 + ((chosen ?? 0) % 1000 || page.current.top))} />
        <IconButton icon="text" label="Text size and look" color={ink} onPress={() => router.push('/settings')} />
      </View>
      <Rule />
      <ScrollView key={opened} ref={scroll} onLayout={e => { page.current.height = e.nativeEvent.layout.height; }} onScrollEndDrag={rested} onMomentumScrollEnd={rested} contentContainerStyle={{ paddingHorizontal: 14, paddingTop: 16, paddingBottom: 40, width: '100%', maxWidth: 680, alignSelf: 'center' }}>
        <ChapterHead chapter={chapter} />
        {verses.map(({ id, text, heading }) => {
          const n = id % 1000, marked = n >= first && n <= last && first > 0;
          return (
            <View key={id} onLayout={({ nativeEvent: { layout: { y, height } } }) => {
              page.current.spots.set(n, y + height);
              if (n !== start || moved.current) return;
              moved.current = true;
              // A verse that was searched for shows a little of what comes before it.
              if (n > 1) scroll.current?.scrollTo({ y: Math.max(0, y - (first ? 90 : 12)), animated: false });
            }}>
              {heading && <Text style={{ fontFamily: serif, fontSize: 15 * scale, lineHeight: 23 * scale, color: soft, paddingHorizontal: 8, paddingBottom: 10 }}>{heading}</Text>}
              {text === null
                ? <Text style={{ fontFamily: serif, fontSize: 14 * scale, lineHeight: 22 * scale, color: soft, paddingHorizontal: 8, paddingVertical: 6 }}>{n}  This translation leaves out verse {n}, because the oldest manuscripts do not contain it.</Text>
                : (
                  <Pressable onPress={() => setChosen(old => (old === id ? undefined : id))} accessibilityRole="button" accessibilityState={{ selected: chosen === id }} style={{ paddingHorizontal: 8, paddingVertical: 5, borderRadius: 8, backgroundColor: chosen === id ? strong : marked ? tint : undefined }}>
                    <Text style={{ fontFamily: serif, fontSize: 19 * scale, lineHeight: 30 * scale, color: ink }}>
                      <Text style={{ fontFamily: bold, fontSize: 13 * scale, color: accent }}>{n}  </Text>{text}{savedAs(id) && <Text>  <Icon name="heart" size={13} color={accent} /></Text>}
                    </Text>
                  </Pressable>
                )}
            </View>
          );
        })}
        <Text style={{ fontFamily: serif, fontSize: 13, color: soft, textAlign: 'center', paddingTop: 24 }}>Berean Standard Bible</Text>
      </ScrollView>
      <View style={{ flexDirection: 'row', alignItems: 'center', minHeight: 56 + inset.bottom, paddingBottom: inset.bottom, paddingHorizontal: 10, backgroundColor: card, borderTopWidth: 1, borderTopColor: line }}>
        {range ? <>
          <Text style={{ flex: 1, fontFamily: bold, fontSize: 16, color: ink, paddingLeft: 10 }}>{nameOf(range)}</Text>
          <IconButton icon="share-social-outline" label="Share verse" onPress={() => share(range)} />
          <IconButton icon={isSaved ? 'heart' : 'heart-outline'} label={isSaved ? 'Remove from saved verses' : 'Save verse'} onPress={() => save(range)} />
          <IconButton icon="close" label="Cancel selection" color={soft} onPress={() => setChosen(undefined)} />
        </> : <>
          <Step to={before} side="left" onPress={() => go(before)} />
          <Step to={after} side="right" onPress={() => go(after)} />
        </>}
      </View>
    </Paper>
  );
}

function Step({ to, side, onPress }: { to?: readonly [{ name: string }, number]; side: 'left' | 'right'; onPress: () => void }) {
  const { colors: { accent } } = useApp();
  if (!to) return <View style={{ flex: 1 }} />;
  const arrow = <Icon name={side === 'left' ? 'chevron-back' : 'chevron-forward'} size={20} color={accent} />;
  return (
    <Pressable onPress={onPress} accessibilityRole="button" accessibilityLabel={`${side === 'left' ? 'Previous' : 'Next'} chapter, ${to[0].name} ${to[1]}`} style={{ flex: 1, minHeight: 48, flexDirection: 'row', alignItems: 'center', justifyContent: side === 'left' ? 'flex-start' : 'flex-end', gap: 4 }}>
      {side === 'left' && arrow}
      <Text numberOfLines={1} style={{ flexShrink: 1, fontFamily: bold, fontSize: 15, color: accent }}>{to[0].name} {to[1]}</Text>
      {side === 'right' && arrow}
    </Pressable>
  );
}
