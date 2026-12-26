import { useMemo, useRef, useState } from 'react';
import { Platform, useWindowDimensions, View, type FlatList, type ListViewToken } from 'react-native';
import Animated, { cancelAnimation, scrollTo, useAnimatedReaction, useAnimatedRef, useAnimatedScrollHandler, useSharedValue, withSpring } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readFeed } from '../db/bible';
import { readPlace, savedKey, writePosition } from '../db/user';
import { useApp } from '../state';
import { openVerse } from '../ui/open';
import { Card } from './Card';
import { createChooser } from './choose';
import { release, speedOf, SPRING } from './pager';
import { createOrder } from './shuffle';

/** How many places the list knows about at once, before and after the current one. */
const BEHIND = 200, AHEAD = 2000;
/** iOS pages smoothly by itself. Android forgets the speed of the finger, so there the app moves the pages. */
const OWN = Platform.OS === 'android';

export function Feed() {
  const { bible, user, keys, save, share, dark, look, back, scale } = useApp(), mood = look === 'black' ? 'black' : dark ? 'dark' : 'all';
  const { fontScale } = useWindowDimensions(), inset = useSafeAreaInsets();
  const [page, setPage] = useState<{ width: number; height: number }>();
  const { verses, order, start, first, storyAt } = useMemo(() => {
    const verses = readFeed(bible), place = readPlace(user);
    const order = createOrder(verses.length, place.seed);
    return { verses, order, storyAt: createChooser(p => verses[order(p)].text), start: place.position, first: Math.max(0, place.position - BEHIND) };
  }, [bible, user]);
  const [places, setPlaces] = useState(() => Array.from({ length: start - first + AHEAD }, (_, i) => first + i));

  const here = useRef(start), height = page?.height ?? 0, count = places.length;

  const list = useAnimatedRef<FlatList<number>>(), goal = useSharedValue(start - first), offset = useSharedValue(-1), moving = useSharedValue(false), began = useSharedValue({ y: 0, at: 0 });
  useAnimatedReaction(() => offset.value, y => { if (moving.value && y >= 0) scrollTo(list, 0, y, false); });
  const settle = (y: number, speed: number) => {
    'worklet';
    const { page: next, velocity } = release(goal.value, y, speed, height, count);
    goal.value = next;
    // One frame ahead, otherwise the page stands still for a moment when the finger lets go.
    offset.value = y + velocity / 60;
    moving.value = true;
    offset.value = withSpring(next * height, { ...SPRING, velocity }, done => { if (done) moving.value = false; });
  };
  const onScroll = useAnimatedScrollHandler({
    onBeginDrag: e => { cancelAnimation(offset); moving.value = false; began.value = { y: e.contentOffset.y, at: Date.now() }; },
    onEndDrag: e => {
      const y = e.contentOffset.y;
      settle(y, speedOf(-(e.velocity?.y ?? 0) * 1000, y - began.value.y, Date.now() - began.value.at));
    },
    // After a mouse wheel or a screen reader: the nearest page.
    onMomentumEnd: e => {
      if (moving.value) return;
      const nearest = Math.round(e.contentOffset.y / height);
      goal.value = nearest;
      if (Math.abs(e.contentOffset.y - nearest * height) > 1) settle(e.contentOffset.y, 0);
    },
  }, [height, count]);

  // The list wants handlers that never change.
  const seen = useRef(({ viewableItems }: { viewableItems: ListViewToken[] }) => {
    if (viewableItems.length) { here.current = viewableItems[0].item; writePosition(user, here.current); }
  }).current;
  const visible = useRef({ itemVisiblePercentThreshold: 60 }).current;

  return (
    <View style={{ flex: 1, backgroundColor: mood === 'black' ? '#000000' : '#14213D' }} onLayout={e => { const { width, height } = e.nativeEvent.layout; setPage({ width, height }); }}>
      {page && page.height > 0 && (
        <Animated.FlatList
          ref={list}
          key={`${page.width}x${page.height}`}
          data={places}
          extraData={[keys, mood, back, scale]}
          keyExtractor={String}
          renderItem={({ item }) => {
            const verse = verses[order(item)];
            return <Card verse={verse} place={item} back={back} story={storyAt(item)} mood={mood} width={page.width} height={page.height} top={inset.top} bottom={inset.bottom} scale={fontScale * scale} saved={keys.has(savedKey(verse))} onSave={save} onShare={share} onOpen={openVerse} />;
          }}
          getItemLayout={(_, index) => ({ length: page.height, offset: page.height * index, index })}
          initialScrollIndex={here.current - first}
          initialNumToRender={2}
          maxToRenderPerBatch={3}
          windowSize={5}
          // The tiny snap distance keeps Android from sliding on by itself.
          {...(OWN ? { onScroll, snapToInterval: 1, disableIntervalMomentum: true, scrollEventThrottle: 16 } : { pagingEnabled: true, decelerationRate: 'fast' as const })}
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
