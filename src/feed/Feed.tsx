import { useMemo, useRef, useState } from 'react';
import { FlatList, useWindowDimensions, View, type ListViewToken } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readFeed } from '../db/bible';
import { readPlace, savedKey, writePosition } from '../db/user';
import { useApp } from '../state';
import { openVerse } from '../ui/open';
import { Card } from './Card';
import { createOrder } from './shuffle';

/** How many places the list knows about at once, before and after the current one. */
const BEHIND = 200, AHEAD = 2000;

export function Feed() {
  const { bible, user, keys, save, share } = useApp();
  const { fontScale } = useWindowDimensions(), inset = useSafeAreaInsets();
  const [page, setPage] = useState<{ width: number; height: number }>();
  const { verses, order, start, first } = useMemo(() => {
    const verses = readFeed(bible), place = readPlace(user);
    return { verses, order: createOrder(verses.length, place.seed), start: place.position, first: Math.max(0, place.position - BEHIND) };
  }, [bible, user]);
  const [places, setPlaces] = useState(() => Array.from({ length: start - first + AHEAD }, (_, i) => first + i));

  // The list wants handlers that never change.
  const seen = useRef(({ viewableItems }: { viewableItems: ListViewToken[] }) => {
    if (viewableItems.length) writePosition(user, viewableItems[0].item);
  }).current;
  const visible = useRef({ itemVisiblePercentThreshold: 60 }).current;

  return (
    <View style={{ flex: 1, backgroundColor: '#14213D' }} onLayout={e => { const { width, height } = e.nativeEvent.layout; setPage({ width, height }); }}>
      {page && page.height > 0 && (
        <FlatList
          key={`${page.width}x${page.height}`}
          data={places}
          extraData={keys}
          keyExtractor={String}
          renderItem={({ item }) => {
            const verse = verses[order(item)];
            return <Card verse={verse} place={item} width={page.width} height={page.height} top={inset.top} bottom={inset.bottom} scale={fontScale} saved={keys.has(savedKey(verse))} onSave={save} onShare={share} onOpen={openVerse} />;
          }}
          getItemLayout={(_, index) => ({ length: page.height, offset: page.height * index, index })}
          initialScrollIndex={start - first}
          initialNumToRender={2}
          maxToRenderPerBatch={3}
          windowSize={7}
          pagingEnabled
          decelerationRate="fast"
          overScrollMode="never"
          showsVerticalScrollIndicator={false}
          onViewableItemsChanged={seen}
          viewabilityConfig={visible}
          onEndReachedThreshold={50}
          onEndReached={() => setPlaces(old => [...old, ...Array.from({ length: AHEAD }, (_, i) => old[old.length - 1] + 1 + i)])}
        />
      )}
    </View>
  );
}
