import Ionicons from '@expo/vector-icons/Ionicons';
import { useFocusEffect } from 'expo-router';
import { useCallback, useState } from 'react';
import { Pressable, ScrollView, Text, View } from 'react-native';
import type { Book } from '../../db/query';
import { readLastChapter } from '../../db/user';
import { useApp } from '../../state';
import { openChapter, openScroll } from '../../ui/open';
import { Page } from '../../ui/parts';
import { bold, serif } from '../../ui/theme';

export default function Bible() {
  const { books, user, colors: { accent, chosen, ink, soft, tint } } = useApp();
  const [open, setOpen] = useState<number>(), [last, setLast] = useState<number>();
  useFocusEffect(useCallback(() => setLast(readLastChapter(user)), [user]));
  const book = last ? books[Math.floor(last / 1000) - 1] : undefined, toggle = (id: number) => setOpen(old => (old === id ? undefined : id));
  return (
    <Page title="Bible" action={
      <Pressable onPress={() => openScroll()} accessibilityRole="button" accessibilityLabel="Scroll through the Bible" style={({ pressed }) => ({ flexDirection: 'row', alignItems: 'center', gap: 7, minHeight: 44, paddingHorizontal: 15, marginRight: 4, borderRadius: 22, backgroundColor: pressed ? chosen : tint })}>
        <Ionicons name="albums-outline" size={19} color={accent} />
        <Text style={{ fontFamily: bold, fontSize: 15, color: accent }}>Scroll</Text>
      </Pressable>
    }>
      <ScrollView contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32 }}>
        {book && last && (
          <Pressable onPress={() => openChapter(book.id, last % 1000)} accessibilityRole="button" style={{ backgroundColor: tint, borderRadius: 14, padding: 16, marginBottom: 8, flexDirection: 'row', alignItems: 'center', gap: 12 }}>
            <Ionicons name="bookmark" size={20} color={accent} />
            <Text style={{ flex: 1, fontFamily: bold, fontSize: 17, color: ink }}>Continue with {book.name} {last % 1000}</Text>
          </Pressable>
        )}
        {books.map(b => (
          <View key={b.id}>
            {(b.id === 1 || b.id === 40) && <Text accessibilityRole="header" style={{ fontFamily: serif, fontSize: 15, color: soft, marginTop: 20, marginBottom: 4 }}>{b.id === 1 ? 'Old Testament' : 'New Testament'}</Text>}
            <BookRow book={b} open={open === b.id} onToggle={toggle} />
          </View>
        ))}
      </ScrollView>
    </Page>
  );
}

function BookRow({ book, open, onToggle }: { book: Book; open: boolean; onToggle: (id: number) => void }) {
  const { colors: { accent, card, ink, line, soft, tint } } = useApp();
  return (
    <View style={{ borderBottomWidth: 1, borderBottomColor: line }}>
      <Pressable onPress={() => (book.chapters === 1 ? openChapter(book.id, 1) : onToggle(book.id))} accessibilityRole="button" accessibilityState={{ expanded: open }} style={{ minHeight: 52, flexDirection: 'row', alignItems: 'center' }}>
        <Text style={{ flex: 1, fontFamily: open ? bold : serif, fontSize: 18, color: open ? accent : ink }}>{book.name}</Text>
        <Text style={{ fontFamily: serif, fontSize: 14, color: soft }}>{book.chapters}</Text>
      </Pressable>
      {open && (
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8, paddingBottom: 16 }}>
          {Array.from({ length: book.chapters }, (_, i) => i + 1).map(n => (
            <Pressable key={n} onPress={() => openChapter(book.id, n)} accessibilityRole="button" accessibilityLabel={`${book.name} chapter ${n}`} style={({ pressed }) => ({ width: 50, height: 48, borderRadius: 10, borderWidth: 1, borderColor: line, alignItems: 'center', justifyContent: 'center', backgroundColor: pressed ? tint : card })}>
              <Text style={{ fontFamily: serif, fontSize: 17, color: ink }}>{n}</Text>
            </Pressable>
          ))}
        </View>
      )}
    </View>
  );
}
