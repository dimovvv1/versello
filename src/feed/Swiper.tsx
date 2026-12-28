import { useMemo, useRef, useState } from 'react';
import { Platform, useWindowDimensions, View, type FlatList, type ListViewToken } from 'react-native';
import Animated, { cancelAnimation, scrollTo, useAnimatedReaction, useAnimatedRef, useAnimatedScrollHandler, useSharedValue, withSpring } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { scheduleOnRN } from 'react-native-worklets';
import type { Verse } from '../db/bible';
import { savedKey } from '../db/user';
import { useApp } from '../state';
import { openVerse } from '../ui/open';
import { GOLD } from '../ui/theme';
import { Card } from './Card';
import type { Story } from './choose';
import { AHEAD, release, speedOf, SPRING, windowAt } from './pager';

/** iOS pages smoothly by itself. Android forgets the speed of the finger, so there the app moves the pages. */
const OWN = Platform.OS === 'android';

type Props = {
  /** The place to begin with. Only read once. */
  start: number;
  /** How many places there are. */
  total: number;
  /** Must return the same object for the same place, otherwise cards are drawn again. */
  verseAt: (place: number) => Verse;
  storyAt: (place: number) => Story;
  onPlace: (place: number) => void;
  /** Free space above the text, for buttons. */
  above?: number;
};

/** One verse per page, swiped up and down. */
export function Swiper({ start, total, verseAt, storyAt, onPlace, above = 0 }: Props) {
  const { keys, save, share, mood, back, scale } = useApp();
  const { fontScale } = useWindowDimensions(), inset = useSafeAreaInsets();
  const [page, setPage] = useState<{ width: number; height: number }>();
  // The list only knows the places around the current one: a list of the whole Bible would be too long for exact positions.
  const [range, setRange] = useState(() => windowAt(start, total));
  const places = useMemo(() => Array.from({ length: range.end - range.first }, (_, i) => range.first + i), [range]);
  const here = useRef(start), height = page?.height ?? 0, count = places.length;

  const list = useAnimatedRef<FlatList<number>>(), goal = useSharedValue(start - range.first), offset = useSharedValue(-1), moving = useSharedValue(false), began = useSharedValue({ y: 0, at: 0 });
  useAnimatedReaction(() => offset.value, y => { if (moving.value && y >= 0) scrollTo(list, 0, y, false); });
  /** At the upper end of the window the list starts again around this place. */
  const rested = (index: number) => {
    if (index > 1 || range.first === 0) return;
    const place = range.first + index, next = windowAt(place, total);
    here.current = place;
    goal.value = place - next.first;
    setRange(next);
  };
  const settle = (y: number, speed: number) => {
    'worklet';
    const { page: next, velocity } = release(goal.value, y, speed, height, count);
    goal.value = next;
    // One frame ahead, otherwise the page stands still for a moment when the finger lets go.
    offset.value = y + velocity / 60;
    moving.value = true;
    offset.value = withSpring(next * height, { ...SPRING, velocity }, done => { if (done) { moving.value = false; if (next <= 1) scheduleOnRN(rested, next); } });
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
  }, [height, count, range]);

  // The list wants handlers that never change.
  const tell = useRef(onPlace);
  tell.current = onPlace;
  const seen = useRef(({ viewableItems }: { viewableItems: ListViewToken[] }) => {
    if (viewableItems.length) { here.current = viewableItems[0].item; tell.current(here.current); }
  }).current;
  const visible = useRef({ itemVisiblePercentThreshold: 60 }).current;

  return (
    <View style={{ flex: 1, backgroundColor: mood === 'black' || mood === 'goldblack' ? '#000000' : mood === 'gold' ? GOLD.paper : '#14213D' }} onLayout={e => { const { width, height } = e.nativeEvent.layout; setPage({ width, height }); }}>
      {page && page.height > 0 && (
        <Animated.FlatList
          ref={list}
          key={`${page.width}x${page.height}-${range.first}`}
          data={places}
          extraData={[keys, mood, back, scale]}
          keyExtractor={String}
          renderItem={({ item }) => {
            const verse = verseAt(item);
            return <Card verse={verse} place={item} back={back} story={storyAt(item)} mood={mood} width={page.width} height={page.height} top={inset.top + above} bottom={inset.bottom} scale={fontScale * scale} saved={keys.has(savedKey(verse))} onSave={save} onShare={share} onOpen={openVerse} />;
          }}
          getItemLayout={(_, index) => ({ length: page.height, offset: page.height * index, index })}
          initialScrollIndex={here.current - range.first}
          initialNumToRender={2}
          maxToRenderPerBatch={3}
          windowSize={5}
          // The tiny snap distance keeps Android from sliding on by itself.
          {...(OWN ? { onScroll, snapToInterval: 1, disableIntervalMomentum: true, scrollEventThrottle: 16 } : { pagingEnabled: true, decelerationRate: 'fast' as const, onMomentumScrollEnd: (e: { nativeEvent: { contentOffset: { y: number } } }) => rested(Math.round(e.nativeEvent.contentOffset.y / page.height)) })}
          overScrollMode="never"
          showsVerticalScrollIndicator={false}
          onViewableItemsChanged={seen}
          viewabilityConfig={visible}
          onEndReachedThreshold={50}
          onEndReached={() => setRange(old => (old.end < total ? { first: old.first, end: Math.min(total, old.end + AHEAD) } : old))}
        />
      )}
    </View>
  );
}
