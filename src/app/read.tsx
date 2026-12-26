import Ionicons from '@expo/vector-icons/Ionicons';
import { router, useLocalSearchParams } from 'expo-router';
import { useEffect, useMemo, useRef, useState } from 'react';
import { Pressable, ScrollView, Text, View, type ScrollViewInstance } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readChapter } from '../db/bible';
import { writeLastChapter } from '../db/user';
import { useApp } from '../state';
import { openScroll } from '../ui/open';
import { IconButton } from '../ui/parts';
import { bold, serif } from '../ui/theme';

export default function Read() {
  const { bible, user, books, saved, save, share, nameOf, scale, colors: { accent, card, ink, line, paper, soft, tint, chosen: strong } } = useApp(), inset = useSafeAreaInsets();
  const params = useLocalSearchParams<{ book: string; chapter: string; first?: string; last?: string }>();
  // A link can hold anything, so everything is brought into range.
  const book = books[Math.min(Math.max(Number(params.book) || 1, 1), books.length) - 1], chapter = Math.min(Math.max(Number(params.chapter) || 1, 1), book.chapters);
  const first = Number(params.first) || 0, last = Number(params.last) || first;
  const verses = useMemo(() => readChapter(bible, book.id, chapter), [bible, book, chapter]);
  const [chosen, setChosen] = useState<number>(), scroll = useRef<ScrollViewInstance>(null), moved = useRef(false);

  useEffect(() => { writeLastChapter(user, book.id * 1000 + chapter); setChosen(undefined); moved.current = false; }, [user, book, chapter, first]);

  const before = chapter > 1 ? [book, chapter - 1] as const : book.id > 1 ? [books[book.id - 2], books[book.id - 2].chapters] as const : undefined;
  const after = chapter < book.chapters ? [book, chapter + 1] as const : book.id < books.length ? [books[book.id], 1] as const : undefined;
  const go = (to: typeof before) => { if (to) router.setParams({ book: to[0].id, chapter: to[1], first: undefined, last: undefined } as any); };
  const savedAs = (id: number) => saved.find(s => s.first <= id && id <= s.last);
  const range = chosen !== undefined ? savedAs(chosen) ?? { first: chosen, last: chosen } : undefined, isSaved = chosen !== undefined && !!savedAs(chosen);

  return (
    <View style={{ flex: 1, backgroundColor: paper, paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6, borderBottomWidth: 1, borderBottomColor: line }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/bible'))} />
        <Text accessibilityRole="header" numberOfLines={1} style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>{book.name} {chapter}</Text>
        <IconButton icon="albums-outline" label="Scroll from here" color={ink} onPress={() => openScroll(book.id * 1_000_000 + chapter * 1000 + ((chosen ?? 0) % 1000 || first || 1))} />
        <IconButton icon="text" label="Text size and look" color={ink} onPress={() => router.push('/settings')} />
      </View>
      <ScrollView key={`${book.id}-${chapter}-${first}`} ref={scroll} contentContainerStyle={{ paddingHorizontal: 14, paddingTop: 16, paddingBottom: 40, width: '100%', maxWidth: 680, alignSelf: 'center' }}>
        {verses.map(({ id, text, heading }) => {
          const n = id % 1000, marked = n >= first && n <= last && first > 0;
          return (
            <View key={id} onLayout={n === first ? e => { if (!moved.current) { moved.current = true; scroll.current?.scrollTo({ y: Math.max(0, e.nativeEvent.layout.y - 90), animated: false }); } } : undefined}>
              {heading && <Text style={{ fontFamily: serif, fontSize: 15 * scale, lineHeight: 23 * scale, color: soft, paddingHorizontal: 8, paddingBottom: 10 }}>{heading}</Text>}
              {text === null
                ? <Text style={{ fontFamily: serif, fontSize: 14 * scale, lineHeight: 22 * scale, color: soft, paddingHorizontal: 8, paddingVertical: 6 }}>{n}  This translation leaves out verse {n}, because the oldest manuscripts do not contain it.</Text>
                : (
                  <Pressable onPress={() => setChosen(old => (old === id ? undefined : id))} accessibilityRole="button" accessibilityState={{ selected: chosen === id }} style={{ paddingHorizontal: 8, paddingVertical: 5, borderRadius: 8, backgroundColor: chosen === id ? strong : marked ? tint : undefined }}>
                    <Text style={{ fontFamily: serif, fontSize: 19 * scale, lineHeight: 30 * scale, color: ink }}>
                      <Text style={{ fontFamily: bold, fontSize: 13 * scale, color: accent }}>{n}  </Text>{text}{savedAs(id) && <Text>  <Ionicons name="heart" size={13} color={accent} /></Text>}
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
    </View>
  );
}

function Step({ to, side, onPress }: { to?: readonly [{ name: string }, number]; side: 'left' | 'right'; onPress: () => void }) {
  const { colors: { accent } } = useApp();
  if (!to) return <View style={{ flex: 1 }} />;
  const arrow = <Ionicons name={side === 'left' ? 'chevron-back' : 'chevron-forward'} size={20} color={accent} />;
  return (
    <Pressable onPress={onPress} accessibilityRole="button" accessibilityLabel={`${side === 'left' ? 'Previous' : 'Next'} chapter, ${to[0].name} ${to[1]}`} style={{ flex: 1, minHeight: 48, flexDirection: 'row', alignItems: 'center', justifyContent: side === 'left' ? 'flex-start' : 'flex-end', gap: 4 }}>
      {side === 'left' && arrow}
      <Text numberOfLines={1} style={{ flexShrink: 1, fontFamily: bold, fontSize: 15, color: accent }}>{to[0].name} {to[1]}</Text>
      {side === 'right' && arrow}
    </Pressable>
  );
}
