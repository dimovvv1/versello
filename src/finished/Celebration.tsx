import Ionicons from '@expo/vector-icons/Ionicons';
import * as Haptics from 'expo-haptics';
import { LinearGradient } from 'expo-linear-gradient';
import * as Sharing from 'expo-sharing';
import { useEffect, useRef, type ReactNode } from 'react';
import { Image, Platform, Pressable, StyleSheet, Text, useWindowDimensions, View, type ViewInstance } from 'react-native';
import Animated, { Easing, interpolate, ReduceMotion, runOnJS, useAnimatedReaction, useAnimatedStyle, useReducedMotion, useSharedValue, withTiming, type SharedValue } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { captureRef } from 'react-native-view-shot';
import { behindOf, Hill, inkOf } from '../feed/Backdrop';
import { sink, type Back } from '../feed/choose';
import { fitBetween, LINE } from '../feed/fit';
import { sceneAt, type Mood } from '../feed/scenes';
import { VELLUM } from '../ui/gold';
import { bold, GOLD, isGold, serif } from '../ui/theme';
import { artOf, dayName, FLASH } from './art';

type Clock = SharedValue<number>;
/** When things happen, in seconds. */
const TIMES = {
  1: { rays: 0.9, title: 1.9, verse: 2.8, dates: 4, seal: 4.7, buttons: 5.5 },
  3: { rays: 3.7, title: 4.5, verse: 5.4, dates: 6.6, seal: 7.3, buttons: 8.1 },
};
const RING = 0.5, FALL = 1.7, SWAP = 3.6, LONG = 90;
const soft = (t: number, from: number, long: number) => { 'worklet'; const x = Math.min(Math.max((t - from) / long, 0), 1); return 1 - (1 - x) ** 3; };

type Props = { reading: 1 | 3; dates: number[]; verse: string; reference: string; back: Back; mood: Mood; onClose: () => void; onAgain: () => void };

/** The page for finishing the Bible once or three times, in the style and look the person chose. Everything follows one clock, so a tap can jump to the end. */
export function Celebration({ reading, dates, verse, reference, back, mood, onClose, onAgain }: Props) {
  const { width, height } = useWindowDimensions(), inset = useSafeAreaInsets(), calm = useReducedMotion(), at = TIMES[reading], end = at.buttons + 0.6;
  // `grid` is the size of the large pixels in pixel art, 120 on the width of the screen. Nothing turns there, but it moves as smoothly as the rest.
  const t = useSharedValue(calm ? end : 0), whole = useRef<ViewInstance>(null), pixel = back === 'pixel', grid = pixel ? width / 120 : 0;
  const run = (from: number) => { t.value = from; t.value = withTiming(LONG, { duration: (LONG - from) * 1000, easing: Easing.linear, reduceMotion: ReduceMotion.Never }); };
  // Waits until the large picture is there, so that nothing stutters at the start.
  const begun = useRef(false), begin = () => { if (!begun.current && !calm) { begun.current = true; run(0); } };
  useEffect(() => { const timer = setTimeout(begin, back === 'hills' ? 60 : 900); return () => clearTimeout(timer); }, []);
  const pressed = () => { if (Platform.OS !== 'web') Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium).catch(() => {}); };
  useAnimatedReaction(() => t.value >= at.seal + 0.25, (now, before) => { if (now && before === false) runOnJS(pressed)(); });

  const story = reading === 1 ? 'rev-riveroflife' : 'rev-multitude', gold = isGold(mood), place = reading === 1 ? 6 : 2, { ink, soft: second } = inkOf({ back, story, place, mood }), bright = mood === 'all', art = artOf(back);
  const top = inset.top + 52, bottom = height * 0.685, side = Math.max(28, (width - 560) / 2), room = bottom - top;
  const crown = reading === 3 ? Math.min(190, Math.round(room * 0.36)) : 0, sealSize = Math.min(88, Math.round(room * 0.2)), title = reading === 1 ? 'You have read the whole Bible' : 'The crown of life';
  const titleSize = fitBetween(title, width - side * 2, 90, 32, 20) ?? 20, left = room - crown - sealSize - titleSize * LINE * (reading === 1 ? 2 : 1) - 62;
  const size = fitBetween(verse, width - side * 2, left, 21, 12) ?? 12;

  const light = useAnimatedStyle(() => { const s = soft(t.value, at.rays, 1.6); return { opacity: s * (reading === 3 ? 0.85 : bright ? 1 : 0.55), transform: [{ scale: pixel ? 1 : 0.4 + 0.6 * s }, { rotate: pixel ? '0deg' : `${t.value * 5}deg` }] }; });
  const beam = reading === 1 ? width * 2.1 : crown * 3, beamTop = reading === 1 ? -beam / 2 : top + crown / 2 - beam / 2;
  const ending = useAnimatedStyle(() => { const s = soft(t.value, at.buttons, 0.5); return { opacity: s, transform: [{ translateY: (1 - s) * 24 }] }; });
  const share = async () => {
    try { const uri = await captureRef(whole, { format: 'png', quality: 1 }); await Sharing.shareAsync(uri.startsWith('file') ? uri : `file://${uri}`, { mimeType: 'image/png', dialogTitle: title }); } catch { /* Closed again, or nothing on the phone takes pictures. */ }
  };
  return (
    <View style={{ flex: 1 }}>
      <View ref={whole} collapsable={false} style={{ flex: 1, overflow: 'hidden', backgroundColor: '#000000' }}>
        <Ground back={back} story={story} place={place} mood={mood} width={width} height={height} t={t} onReady={begin} />
        <Animated.View pointerEvents="none" style={[{ position: 'absolute', width: beam, height: beam, left: (width - beam) / 2, top: beamTop }, light]}>
          {art.rays.map((file, i) => <Turn key={i} t={t} index={i} count={art.rays.length}><Image source={file} fadeDuration={0} style={StyleSheet.absoluteFill as object} /></Turn>)}
        </Animated.View>
        {!calm && Array.from({ length: reading === 1 ? 14 : 26 }, (_, i) => <Bit key={i} index={i} gold={reading === 3} from={at.rays + 0.4} t={t} grid={grid} width={width} low={height * 0.72} high={top} />)}
        <View style={{ position: 'absolute', top, left: side, right: side, height: room, alignItems: 'center', justifyContent: 'center' }}>
          {reading === 3 && <Crown size={crown} art={art} t={t} grid={grid} />}
          <Rise t={t} from={at.title}><Text accessibilityRole="header" allowFontScaling={false} style={{ fontFamily: bold, fontSize: titleSize, lineHeight: titleSize * 1.3, color: gold ? GOLD.accent : ink, textAlign: 'center' }}>{title}</Text></Rise>
          <Rise t={t} from={at.verse}>
            <Text allowFontScaling={false} style={{ fontFamily: serif, fontSize: size, lineHeight: Math.round(size * LINE), color: ink, textAlign: 'center', marginTop: 14 }}>{verse}</Text>
            <Text allowFontScaling={false} style={{ fontFamily: bold, fontSize: 14, color: second, textAlign: 'center', marginTop: 6 }}>{reference}</Text>
          </Rise>
          <View style={{ flexDirection: 'row', alignItems: 'center', gap: 14, marginTop: 14 }}>
            <Stamp t={t} from={at.seal} grid={grid}><Image source={reading === 3 ? art.gold : art.brown} fadeDuration={0} style={{ width: sealSize, height: sealSize }} /></Stamp>
            <Rise t={t} from={at.dates}>{dates.map((d, i) => <Text key={i} allowFontScaling={false} style={{ fontFamily: bold, fontSize: dates.length > 1 ? 14 : 17, lineHeight: 22, color: ink }}>{dayName(d)}</Text>)}</Rise>
          </View>
        </View>
      </View>
      <Pressable onPress={() => { if (t.value < end) { begun.current = true; run(end); }; }} accessible={false} style={StyleSheet.absoluteFill} />
      <Animated.View style={[{ position: 'absolute', left: 16, right: 16, bottom: inset.bottom + 18, flexDirection: 'row', justifyContent: 'center', gap: 10 }, ending]}>
        <Button icon="share-social-outline" text="Share as a picture" square={pixel} onPress={share} />
        <Button icon="refresh" text="Begin again" square={pixel} onPress={onAgain} />
      </Animated.View>
      <View style={{ position: 'absolute', top: inset.top + 8, left: 12 }}><Button icon="close" label="Close" square={pixel} onPress={onClose} /></View>
    </View>
  );
}

/** The picture rises from below over the colour of its sky. In a landscape the sun rises. */
function Ground({ back, story, place, mood, width, height, t, onReady }: { back: Back; story: string; place: number; mood: Mood; width: number; height: number; t: Clock; onReady: () => void }) {
  const sun = Math.min(width * 0.34, 190);
  const rising = useAnimatedStyle(() => ({ transform: [{ translateY: (1 - soft(t.value, 0, 1.7)) * width * 0.75 }] })), sunrise = useAnimatedStyle(() => ({ transform: [{ translateY: (1 - soft(t.value, 0.3, 3.2)) * height * 0.24 }] }));
  if (back === 'hills') {
    const scene = sceneAt(place, mood);
    return (
      <View style={[StyleSheet.absoluteFill, { backgroundColor: scene.hills[2], overflow: 'hidden' }]}>
        <LinearGradient colors={scene.sky} style={{ position: 'absolute', left: 0, right: 0, top: 0, height: height * 0.88 }} />
        <Animated.View style={[{ position: 'absolute', width: sun, height: sun, borderRadius: sun / 2, backgroundColor: scene.sun, top: height * 0.705 - sun * 0.1, left: width * 0.33 }, sunrise]} />
        <Hill color={scene.hills[0]} width={width} top={height * 0.78} shift={0.28} />
        <Hill color={scene.hills[1]} width={width} top={height * 0.84} shift={-0.42} />
        <Hill color={scene.hills[2]} width={width} top={height * 0.91} shift={0.12} />
      </View>
    );
  }
  const { file, sky, tall } = behindOf(back, story, mood);
  return (
    <View style={[StyleSheet.absoluteFill, { backgroundColor: sky, overflow: 'hidden' }]}>
      {mood === 'gold' && <Image source={VELLUM} fadeDuration={0} style={{ position: 'absolute', width, height }} />}
      <Animated.View style={[{ position: 'absolute', left: 0, bottom: -sink(width, height), width, height: width * tall }, rising]}><Image source={file} fadeDuration={0} onLoad={onReady} onError={onReady} style={{ width, height: width * tall }} /></Animated.View>
    </View>
  );
}
/** Several pictures that melt into each other, so the beams seem to turn slowly. */
function Turn({ t, index, count, children }: { t: Clock; index: number; count: number; children: ReactNode }) {
  const style = useAnimatedStyle(() => ({ opacity: count === 1 ? 1 : Math.max(0, 1 - Math.abs(((t.value * 1.5 - index + count * 1.5) % count) - count / 2)) }));
  return <Animated.View style={[StyleSheet.absoluteFill, style]}>{children}</Animated.View>;
}
function Rise({ t, from, children }: { t: Clock; from: number; children: ReactNode }) {
  const style = useAnimatedStyle(() => { const s = soft(t.value, from, 0.9); return { opacity: s, transform: [{ translateY: (1 - s) * 18 }] }; });
  return <Animated.View style={style}>{children}</Animated.View>;
}
/** The seal comes down large and fast, and gives a little when it hits the page. */
function Stamp({ t, from, grid, children }: { t: Clock; from: number; grid: number; children: ReactNode }) {
  const style = useAnimatedStyle(() => {
    const x = t.value - from, scale = interpolate(x, [0, 0.25, 0.34, 0.5], [2.6, 0.9, 1.06, 1], 'clamp');
    return { opacity: interpolate(x, [0, 0.12], [0, 1], 'clamp'), transform: [{ scale }, { rotate: grid ? '0deg' : `${interpolate(x, [0, 0.25], [-24, -7], 'clamp')}deg` }] };
  });
  return <Animated.View style={style}>{children}</Animated.View>;
}
/** Thorns fall from the ring, then light turns it into a golden crown. */
function Crown({ size, art, t, grid }: { size: number; art: ReturnType<typeof artOf>; t: Clock; grid: number }) {
  const whole = { position: 'absolute', width: size, height: size } as const, picture = { width: size, height: size };
  const ring = useAnimatedStyle(() => { const s = soft(t.value, RING, 0.9), gone = t.value >= SWAP; return { opacity: gone ? 0 : s, transform: [{ scale: 0.8 + 0.2 * s }] }; });
  const gold = useAnimatedStyle(() => { const x = t.value - SWAP; return { opacity: x >= 0 ? 1 : 0, transform: [{ scale: interpolate(x, [0, 0.22, 0.42], [0.55, 1.14, 1], 'clamp') }, { translateY: x > 0.6 ? Math.sin((x - 0.6) * 1.7) * 3 : 0 }] }; });
  const flash = useAnimatedStyle(() => { const x = t.value - SWAP; return { opacity: interpolate(x, [-0.45, 0, 0.7], [0, 0.95, 0], 'clamp'), transform: [{ scale: interpolate(x, [-0.45, 0, 0.7], [0.2, 1, 1.5], 'clamp') }] }; });
  return (
    <View style={{ width: size, height: size, marginBottom: 6 }}>
      <Animated.View style={[whole, ring]}><Image source={art.ring} fadeDuration={0} style={picture} /></Animated.View>
      {art.thorns.map((file, i) => <Thorns key={i} index={i} t={t} grid={grid} size={size}><Image source={file} fadeDuration={0} style={picture} /></Thorns>)}
      <Animated.View style={[whole, !grid && { borderRadius: size / 2, backgroundColor: '#FFF3B8' }, flash]}>{grid > 0 && <Image source={FLASH} fadeDuration={0} style={picture} />}</Animated.View>
      <Animated.View style={[whole, gold]}><Image source={art.crown} fadeDuration={0} style={picture} /></Animated.View>
    </View>
  );
}
function Thorns({ index, t, grid, size, children }: { index: number; t: Clock; grid: number; size: number; children: ReactNode }) {
  const style = useAnimatedStyle(() => {
    const x = Math.max(0, t.value - FALL - index * 0.2), shown = soft(t.value, RING, 0.9);
    return { opacity: shown * interpolate(x, [0.25, 0.95], [1, 0], 'clamp'), transform: [{ translateY: x * x * size * 1.5 }, { translateX: x * (index % 2 ? 9 : -9) }, { rotate: grid ? '0deg' : `${x * (index % 2 ? 9 : -9)}deg` }] };
  });
  return <Animated.View style={[{ position: 'absolute', width: size, height: size }, style]}>{children}</Animated.View>;
}
/** Gold sparks rise, or leaves of the tree of life come down (Revelation 22:2). */
function Bit({ index, gold, from, t, grid, width, low, high }: { index: number; gold: boolean; from: number; t: Clock; grid: number; width: number; low: number; high: number }) {
  const luck = (n: number) => { const x = Math.sin((index + 1) * 12.9898 + n * 78.233) * 43758.5453; return x - Math.floor(x); };
  const x0 = luck(1) * width, pace = 5 + luck(2) * 4, start = from + luck(3) * 5, sway = 8 + luck(4) * 16, turn = luck(5) * 360, size = grid ? grid * (gold ? 1 + Math.round(luck(6)) : 2) : gold ? 3 + luck(6) * 4 : 12 + luck(6) * 7;
  // Two round and two pointed corners make a leaf.
  const shape = grid ? {} : gold ? { borderRadius: size } : { borderTopLeftRadius: size, borderBottomRightRadius: size, borderTopRightRadius: 1, borderBottomLeftRadius: 1 };
  const color = gold ? ['#FFD968', '#F2A83B', '#FFF3B8'][index % 3] : ['#5A9440', '#8DB255', '#D9A62E'][index % 3];
  const style = useAnimatedStyle(() => {
    const x = t.value - start, part = x < 0 ? 0 : (x % pace) / pace, way = gold ? low + (high - low) * part : high - 40 + (low - high + 40) * part;
    return { opacity: x < 0 ? 0 : interpolate(part, [0, 0.12, 0.75, 1], [0, 0.9, 0.7, 0]), transform: [{ translateX: x0 + Math.sin(part * 9 + turn) * sway }, { translateY: way }, { rotate: gold || grid ? '0deg' : `${turn + part * 300}deg` }] };
  });
  return <Animated.View pointerEvents="none" style={[{ position: 'absolute', left: 0, top: 0, width: size, height: grid || gold ? size : size * 0.62, ...shape, backgroundColor: color }, style]} />;
}
function Button({ icon, text, label, square, onPress }: { icon: keyof typeof Ionicons.glyphMap; text?: string; label?: string; square: boolean; onPress: () => void }) {
  return (
    <Pressable onPress={onPress} accessibilityRole="button" accessibilityLabel={label ?? text} style={({ pressed }) => ({ minWidth: 48, height: 48, paddingHorizontal: text ? 16 : 0, flexDirection: 'row', gap: 8, alignItems: 'center', justifyContent: 'center', borderRadius: square ? 0 : 24, borderWidth: square ? 3 : 0, borderColor: 'rgba(255,253,242,0.8)', backgroundColor: square ? 'rgba(17,20,43,0.85)' : 'rgba(12,16,20,0.68)', opacity: pressed ? 0.7 : 1 })}>
      <Ionicons name={icon} size={20} color="#FFFFFF" />
      {text && <Text allowFontScaling={false} style={{ fontFamily: bold, fontSize: 14, color: '#FFFFFF' }}>{text}</Text>}
    </Pressable>
  );
}
