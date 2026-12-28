import Ionicons from '@expo/vector-icons/Ionicons';
import { router, useFocusEffect } from 'expo-router';
import { memo, useCallback, useState } from 'react';
import { Image, Linking, Pressable, ScrollView, Text, View } from 'react-native';
import type { Book } from '../../db/query';
import { readFinished, readLastPlace, readProgress } from '../../db/user';
import { bookLevel, chapterLevel, timesRead, type Level } from '../../progress';
import { artOf, dayName } from '../../finished/art';
import { useApp } from '../../state';
import { openChapter, openScroll } from '../../ui/open';
import { Corners, Leaf } from '../../ui/gold';
import { IconButton, Page } from '../../ui/parts';
import { bold, GOLD, GOLDBLACK, serif, type Colors } from '../../ui/theme';
import { DOWNLOAD } from '../../update';

export default function Bible() {
  const { back, books, user, nameOf, update, hideUpdate, gilded, goldSeen, setGoldSeen, colors } = useApp(), { accent, chosen, ink, soft, tint } = colors;
  const [open, setOpen] = useState<number>(), [last, setLast] = useState(() => readLastPlace(user)), [progress, setProgress] = useState(() => readProgress(user)), [finished, setFinished] = useState(() => readFinished(user));
  useFocusEffect(useCallback(() => { setLast(readLastPlace(user)); setProgress(readProgress(user)); setFinished(readFinished(user)); }, [user]));
  const toggle = useCallback((id: number) => setOpen(old => (old === id ? undefined : id)), []);
  const goOn = () => { if (last) { if (last.scrolling) openScroll(last.verse); else openChapter(Math.floor(last.verse / 1_000_000), Math.floor(last.verse / 1000) % 1000, last.verse % 1000); } };
  return (
    <Page title="Bible" action={
      <Pressable onPress={() => openScroll()} accessibilityRole="button" accessibilityLabel="Scroll through the Bible" style={({ pressed }) => ({ flexDirection: 'row', alignItems: 'center', gap: 7, minHeight: 44, paddingHorizontal: 15, marginRight: 4, borderRadius: 22, overflow: 'hidden', opacity: gilded && pressed ? 0.8 : 1, backgroundColor: pressed ? chosen : tint })}>
        {gilded && <Leaf />}
        <Ionicons name="albums-outline" size={19} color={gilded ? colors.goldInk : accent} />
        <Text style={{ fontFamily: bold, fontSize: 15, color: gilded ? colors.goldInk : accent }}>Scroll</Text>
      </Pressable>
    }>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32 }}>
        {update && !update.hidden && (
          <View style={{ borderWidth: 1, borderColor: colors.line, backgroundColor: colors.card, borderRadius: 14, paddingLeft: 16, marginBottom: 10, minHeight: 56, flexDirection: 'row', alignItems: 'center' }}>
            <Text style={{ flex: 1, fontFamily: serif, fontSize: 15, color: ink }}>Version {update.name} is available</Text>
            <Pressable onPress={() => Linking.openURL(DOWNLOAD).catch(() => {})} accessibilityRole="button" style={{ minHeight: 48, justifyContent: 'center', paddingHorizontal: 8 }}>
              <Text style={{ fontFamily: bold, fontSize: 15, color: accent }}>Download</Text>
            </Pressable>
            <IconButton icon="close" label="Close this notice" color={soft} onPress={hideUpdate} />
          </View>
        )}
        {finished.length > 0 && (
          <Pressable onPress={() => router.push({ pathname: '/finished', params: { reading: finished.length >= 3 ? 3 : 1 } })} accessibilityRole="button" accessibilityLabel={`Whole Bible read ${finished.length === 1 ? 'once' : `${finished.length} times`}: ${finished.map(f => dayName(f.at)).join(', ')}`} style={{ flexDirection: 'row', alignItems: 'center', gap: 14, marginBottom: 10, ...(gilded && { borderWidth: 1.5, borderColor: colors.gold, backgroundColor: colors.card, padding: 20, paddingHorizontal: 26, marginBottom: 14 }) }}>
            {gilded && <Corners size={54} inset={3} />}
            <Image source={finished.length >= 3 ? artOf(back).gold : artOf(back).brown} style={{ width: 64, height: 64 }} />
            <View style={{ flex: 1 }}>
              <Text style={{ fontFamily: bold, fontSize: 16, color: ink }}>{finished.length >= 3 ? 'Whole Bible read three times' : finished.length === 2 ? 'Whole Bible read twice' : 'Whole Bible read'}</Text>
              <Text style={{ fontFamily: serif, fontSize: 13, lineHeight: 19, color: soft }}>{finished.map(f => dayName(f.at).replaceAll(' ', '\u00a0')).join(' · ')}</Text>
            </View>
          </Pressable>
        )}
        {finished.length >= 3 && !goldSeen && (
          <View style={{ borderWidth: 1.5, borderColor: colors.gold, backgroundColor: colors.card, borderRadius: 14, paddingLeft: 16, paddingBottom: 14, marginBottom: 10 }}>
            <View style={{ flexDirection: 'row', alignItems: 'center' }}>
              <Ionicons name="sparkles" size={18} color={accent} />
              <Text style={{ flex: 1, fontFamily: bold, fontSize: 16, color: ink, marginLeft: 10 }}>New: two golden looks</Text>
              <IconButton icon="close" label="Close this hint" color={soft} onPress={() => setGoldSeen(true)} />
            </View>
            <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft, paddingRight: 16 }}>You unlocked them with your third reading: gold and silver ink, on purple parchment or on black.</Text>
            <Pressable onPress={() => router.push({ pathname: '/settings', params: { part: 'look' } })} accessibilityRole="button" style={{ alignSelf: 'flex-start', minHeight: 44, justifyContent: 'center', paddingHorizontal: 18, marginTop: 10, borderRadius: 22, overflow: 'hidden', backgroundColor: colors.gold }}>
              <Leaf /><Text style={{ fontFamily: bold, fontSize: 15, color: GOLD.goldInk }}>Show me</Text>
            </Pressable>
          </View>
        )}
        {last && (
          <Pressable onPress={goOn} accessibilityRole="button" style={{ backgroundColor: tint, borderRadius: 14, padding: 16, marginBottom: 8, flexDirection: 'row', alignItems: 'center', gap: 12, ...(gilded && { borderWidth: 1.5, borderColor: colors.gold }) }}>
            <Ionicons name={last.scrolling ? 'albums' : 'bookmark'} size={20} color={accent} />
            <Text style={{ flex: 1, fontFamily: bold, fontSize: 17, color: ink }}>Continue {last.scrolling ? 'scrolling at' : 'reading'} {nameOf({ first: last.verse, last: last.verse })}</Text>
          </Pressable>
        )}
        {books.map(b => (
          <View key={b.id}>
            {(b.id === 1 || b.id === 40) && <Text accessibilityRole="header" style={{ fontFamily: serif, fontSize: 15, color: soft, marginTop: 20, marginBottom: 4 }}>{b.id === 1 ? 'Old Testament' : 'New Testament'}</Text>}
            <BookRow book={b} open={open === b.id} onToggle={toggle} colors={colors} read={Array.from({ length: b.chapters }, (_, i) => progress.get(b.id * 1000 + i + 1) ?? 0).join()} />
          </View>
        ))}
      </ScrollView>
    </Page>
  );
}

/** `read` says how often each chapter was read, "1,0,2". As a text it is equal when nothing changed, and the row is not drawn again. */
const BookRow = memo(function BookRow({ book, open, onToggle, colors, read }: { book: Book; open: boolean; onToggle: (id: number) => void; colors: Colors; read: string }) {
  const { ink, line, soft } = colors, times = read.split(',').map(Number), level = bookLevel(times), done = times.filter(Boolean).length;
  return (
    <View style={{ borderBottomWidth: 1, borderBottomColor: line }}>
      <Pressable onPress={() => (book.chapters === 1 ? openChapter(book.id, 1) : onToggle(book.id))} accessibilityRole="button" accessibilityState={{ expanded: open }} accessibilityLabel={`${book.name}, ${book.chapters === 1 ? '1 chapter' : `${book.chapters} chapters`}${level ? timesRead(Math.min(...times)) : done ? `, ${done} read` : ''}`} style={{ minHeight: 52, flexDirection: 'row', alignItems: 'center' }}>
        <View style={{ flex: 1, flexDirection: 'row' }}>
          <Text style={{ flexShrink: 1, fontFamily: open || level ? bold : serif, fontSize: 18, color: look(level, colors).color, ...(level > 0 && { backgroundColor: look(level, colors).backgroundColor, borderRadius: 16, overflow: 'hidden', paddingHorizontal: 12, paddingVertical: 4, marginLeft: -4 }) }}>{book.name}</Text>
        </View>
        <Text style={{ fontFamily: serif, fontSize: 14, color: soft }}>{book.chapters}</Text>
      </Pressable>
      {open && (
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8, paddingBottom: 16 }}>
          {times.map((t, i) => {
            const { color, backgroundColor } = look(chapterLevel(t), colors);
            return (
              <Pressable key={i} onPress={() => openChapter(book.id, i + 1)} accessibilityRole="button" accessibilityLabel={`${book.name} chapter ${i + 1}${timesRead(t)}`} style={({ pressed }) => ({ width: 50, height: 48, borderRadius: 10, borderWidth: 1, borderColor: t ? backgroundColor : line, alignItems: 'center', justifyContent: 'center', backgroundColor, overflow: 'hidden', opacity: pressed ? 0.6 : 1 })}>
                {(colors === GOLD || colors === GOLDBLACK) && chapterLevel(t) === 2 && <Leaf />}
                <Text style={{ fontFamily: t ? bold : serif, fontSize: 17, color }}>{i + 1}</Text>
              </Pressable>
            );
          })}
        </View>
      )}
    </View>
  );
});
/** Brown like the buttons, or gold. The golden look has silver and gold. */
const look = (level: Level, { card, gold, goldInk, ink, read, readInk }: Colors) => (level === 2 ? { backgroundColor: gold, color: goldInk } : level === 1 ? { backgroundColor: read, color: readInk } : { backgroundColor: card, color: ink });
