import Ionicons from '@expo/vector-icons/Ionicons';
import { useEffect, useMemo, useState } from 'react';
import { FlatList, Pressable, Text, TextInput, View } from 'react-native';
import { CLOSE, MOST, OPEN, search } from '../../db/bible';
import { findPlace, toSearch } from '../../db/query';
import { useApp } from '../../state';
import { openChapter, openVerse } from '../../ui/open';
import { Hint, IconButton, Page } from '../../ui/parts';
import { bold, serif } from '../../ui/theme';

type Found = Awaited<ReturnType<typeof search>> & { query: string };

export default function Search() {
  const { bible, books, nameOf, dark, colors: { accent, card, ink, line, soft, tint } } = useApp();
  const [text, setText] = useState(''), [found, setFound] = useState<Found>();
  const place = useMemo(() => findPlace(text, books), [text, books]), query = toSearch(text);
  useEffect(() => {
    if (!query) { setFound(undefined); return; }
    let current = true;
    // Waits for a short pause in typing. An answer that comes too late is thrown away.
    const timer = setTimeout(() => search(bible, text).then(r => { if (current) setFound({ ...r, query }); }).catch(() => { if (current) setFound({ hits: [], total: 0, query }); }), 150);
    return () => { current = false; clearTimeout(timer); };
    // Spaces and signs do not change the search, so only `query` counts.
  }, [bible, query]);

  const start = place && place.book.id * 1_000_000 + place.chapter * 1000;
  return (
    <Page title="Search">
      <View style={{ marginHorizontal: 20, marginBottom: 12, flexDirection: 'row', alignItems: 'center', backgroundColor: card, borderWidth: 1, borderColor: line, borderRadius: 14, paddingLeft: 14 }}>
        <Ionicons name="search" size={20} color={soft} />
        <TextInput value={text} onChangeText={setText} placeholder="Words, or a place like John 3:16" placeholderTextColor={soft} accessibilityLabel="Search the Bible" autoCorrect={false} autoCapitalize="none" returnKeyType="search" keyboardAppearance={dark ? 'dark' : 'light'} maxLength={100} style={{ flex: 1, minHeight: 50, paddingHorizontal: 10, fontFamily: serif, fontSize: 17, color: ink }} />
        {text !== '' && <IconButton icon="close" label="Clear search" color={soft} onPress={() => setText('')} />}
      </View>
      <FlatList
        data={found?.hits ?? []}
        keyExtractor={h => String(h.id)}
        keyboardShouldPersistTaps="handled"
        keyboardDismissMode="on-drag"
        contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32 }}
        ListHeaderComponent={<>
          {place && start && (
            <Pressable onPress={() => (place.verse ? openVerse({ first: start + place.verse, last: start + place.verse }) : openChapter(place.book.id, place.chapter))} accessibilityRole="button" style={{ backgroundColor: tint, borderRadius: 14, padding: 16, marginBottom: 8, flexDirection: 'row', alignItems: 'center', gap: 12 }}>
              <Ionicons name="book" size={20} color={accent} />
              <Text style={{ flex: 1, fontFamily: bold, fontSize: 17, color: ink }}>Open {place.book.name} {place.chapter}{place.verse ? ':' + place.verse : ''}</Text>
            </Pressable>
          )}
          {found && found.total > 0 && <Text style={{ fontFamily: serif, fontSize: 14, color: soft, paddingVertical: 6 }}>{found.total > MOST ? `The best ${MOST} of ${found.total.toLocaleString('en')} verses` : found.total === 1 ? '1 verse' : `${found.total} verses`}</Text>}
        </>}
        ListEmptyComponent={!query ? <Hint icon="search-outline" title="Search the whole Bible" text="Type one or more words. Every result contains all of them." />
          : found?.query === query && !place ? <Hint icon="leaf-outline" title="No verse found" text="Try fewer words or another spelling. This translation may word it differently." /> : undefined}
        renderItem={({ item }) => (
          <Pressable onPress={() => openVerse({ first: item.id, last: item.id })} accessibilityRole="button" style={{ paddingVertical: 14, borderBottomWidth: 1, borderBottomColor: line }}>
            <Text style={{ fontFamily: bold, fontSize: 14, color: accent, marginBottom: 4 }}>{nameOf({ first: item.id, last: item.id })}</Text>
            <Marked text={item.text} />
          </Pressable>
        )}
      />
    </Page>
  );
}

function Marked({ text }: { text: string }) {
  const { scale, colors: { ink, tint } } = useApp();
  return (
    <Text style={{ fontFamily: serif, fontSize: 17 * scale, lineHeight: 26 * scale, color: ink }}>
      {text.split(OPEN).map((part, i) => {
        if (i === 0) return part;
        const [word, rest] = part.split(CLOSE);
        return <Text key={i}><Text style={{ fontFamily: bold, backgroundColor: tint }}>{word}</Text>{rest}</Text>;
      })}
    </Text>
  );
}
