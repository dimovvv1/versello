import { LinearGradient } from 'expo-linear-gradient';
import type { ReactNode } from 'react';
import { Image, View } from 'react-native';
import { pictureOf, sink, type Back, type Story } from './choose';
import { GOLD, isGold } from '../ui/theme';
import { CLEAR, PICTURES } from './pictures';
import { INKS, sceneAt, type Mood } from './scenes';

/** The gaps in the ink of the block prints, the same in all of them. They show the sky. */
const GRAIN = require('../../assets/backgrounds/grain.webp'), VELLUM = require('../../assets/gold/vellum.webp');

type Props = { back: Back; story: Story; place: number; mood: Mood; width: number; height: number; children?: ReactNode };

export function inkOf({ back, story, place, mood }: Pick<Props, 'back' | 'story' | 'place' | 'mood'>) {
  return back === 'hills' ? sceneAt(place, mood) : isGold(mood) ? { ink: GOLD.ink, soft: GOLD.accent } : INKS[pictureOf(back, story, mood).bright ? 'dark' : 'light'];
}
/** The picture, its sky and how tall it is for its width. The golden look puts the pixel pictures without their painted sky on the parchment. */
export function behindOf(back: 'story' | 'pixel', story: Story, mood: Mood) {
  const { file, top } = PICTURES[pictureOf(back, story, mood).key], bare = mood === 'gold' && back === 'pixel';
  return { file: bare ? CLEAR[`${story}-night`]() : file(), sky: mood === 'gold' ? GOLD.paper : mood === 'black' || mood === 'goldblack' ? '#000000' : top, tall: bare ? 657 / 1080 : 2 };
}
/** What lies behind a verse: a picture from the Bible or a landscape. */
export function Backdrop({ back, story, place: turn, mood, width, height, children }: Props) {
  if (back !== 'hills') {
    const { file, sky, tall } = behindOf(back, story, mood), place = { position: 'absolute', left: 0, bottom: -sink(width, height), width, height: width * tall } as const;
    return (
      <View style={{ width, height, overflow: 'hidden', backgroundColor: sky }}>
        {mood === 'gold' && <Image source={VELLUM} fadeDuration={0} accessible={false} style={{ position: 'absolute', width, height }} />}
        <Image source={file} fadeDuration={0} accessible={false} style={place} />
        {back === 'story' && <Image source={GRAIN} fadeDuration={0} accessible={false} style={[place, { tintColor: sky }]} />}
        {children}
      </View>
    );
  }
  const scene = sceneAt(turn, mood), left = turn % 2 === 0, sun = Math.min(width * 0.34, 190);
  return (
    <View style={{ width, height, overflow: 'hidden', backgroundColor: scene.hills[2] }}>
      <LinearGradient colors={scene.sky} style={{ position: 'absolute', left: 0, right: 0, top: 0, height: height * 0.88 }} />
      <View style={{ position: 'absolute', width: sun, height: sun, borderRadius: sun / 2, backgroundColor: scene.sun, top: height * 0.735 - sun * 0.3, left: left ? width * 0.12 : width * 0.52 }} />
      <Hill color={scene.hills[0]} width={width} top={height * 0.78} shift={left ? 0.28 : -0.3} />
      <Hill color={scene.hills[1]} width={width} top={height * 0.84} shift={left ? -0.42 : 0.4} />
      <Hill color={scene.hills[2]} width={width} top={height * 0.91} shift={left ? 0.12 : -0.1} />
      {children}
    </View>
  );
}
/** A wide ellipse whose upper edge is the ridge. */
export function Hill({ color, width, top, shift }: { color: string; width: number; top: number; shift: number }) {
  const size = width * 2.2;
  return <View style={{ position: 'absolute', top, left: (width - size) / 2 + width * shift, width: size, height: size, borderRadius: size / 2, backgroundColor: color, transform: [{ scaleX: 1.25 }] }} />;
}
