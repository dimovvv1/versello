import Ionicons from '@expo/vector-icons/Ionicons';
import { LinearGradient } from 'expo-linear-gradient';
import { memo, useRef } from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import type { Verse } from '../db/bible';
import { fit, LINE, textArea } from './fit';
import { sceneAt, type Mood } from './scenes';

type Props = { verse: Verse; place: number; mood: Mood; width: number; height: number; top: number; bottom: number; scale: number; saved: boolean; onSave: (verse: Verse, only?: 'add') => void; onShare: (verse: Verse) => void; onOpen: (verse: Verse) => void };

export const Card = memo(function Card({ verse, place, mood, width, height, top, bottom, scale, saved, onSave, onShare, onOpen }: Props) {
  const scene = sceneAt(place, mood), area = textArea(width, height, top), tapped = useRef(0);
  const size = fit(verse.text, area.width, area.height, scale);
  const left = place % 2 === 0, sun = Math.min(width * 0.34, 190);

  function tap() {
    const now = Date.now();
    if (now - tapped.current < 300) { onSave(verse, 'add'); tapped.current = 0; }
    else tapped.current = now;
  }
  return (
    <View style={{ width, height, overflow: 'hidden', backgroundColor: scene.hills[2] }}>
      <LinearGradient colors={scene.sky} style={{ position: 'absolute', left: 0, right: 0, top: 0, height: height * 0.88 }} />
      <View style={{ position: 'absolute', width: sun, height: sun, borderRadius: sun / 2, backgroundColor: scene.sun, top: height * 0.735 - sun * 0.3, left: left ? width * 0.12 : width * 0.52 }} />
      <Hill color={scene.hills[0]} width={width} top={height * 0.78} shift={left ? 0.28 : -0.3} />
      <Hill color={scene.hills[1]} width={width} top={height * 0.84} shift={left ? -0.42 : 0.4} />
      <Hill color={scene.hills[2]} width={width} top={height * 0.91} shift={left ? 0.12 : -0.1} />

      <Pressable onPress={tap} accessible={false} style={{ height: area.end, paddingTop: area.above, paddingHorizontal: area.side, justifyContent: 'center' }}>
        <Text allowFontScaling={false} selectable={false} style={{ fontFamily: 'Lora_500Medium', color: scene.ink, fontSize: size, lineHeight: Math.round(size * LINE) }}>{verse.text}</Text>
        <Text allowFontScaling={false} style={{ fontFamily: 'Lora_600SemiBold', color: scene.soft, fontSize: Math.round(16 * Math.min(scale, 1.4)), marginTop: 20 }}>{verse.reference}</Text>
      </Pressable>

      <View style={[styles.actions, { bottom: bottom + 24 }]}>
        <Action icon={saved ? 'heart' : 'heart-outline'} color={saved ? '#FF9A8B' : '#FFFFFF'} label={saved ? 'Remove from saved verses' : 'Save verse'} selected={saved} onPress={() => onSave(verse)} />
        <Action icon="book-outline" color="#FFFFFF" label="Read the chapter" onPress={() => onOpen(verse)} />
        <Action icon="share-social-outline" color="#FFFFFF" label="Share verse" onPress={() => onShare(verse)} />
      </View>
    </View>
  );
});

/** A wide ellipse whose upper edge is the ridge. */
function Hill({ color, width, top, shift }: { color: string; width: number; top: number; shift: number }) {
  const size = width * 2.2;
  return <View style={{ position: 'absolute', top, left: (width - size) / 2 + width * shift, width: size, height: size, borderRadius: size / 2, backgroundColor: color, transform: [{ scaleX: 1.25 }] }} />;
}

function Action({ icon, color, label, selected, onPress }: { icon: keyof typeof Ionicons.glyphMap; color: string; label: string; selected?: boolean; onPress: () => void }) {
  return (
    <Pressable onPress={onPress} hitSlop={6} accessibilityRole="button" accessibilityLabel={label} accessibilityState={{ selected }} style={({ pressed }) => [styles.action, pressed && { transform: [{ scale: 0.9 }] }]}>
      <Ionicons name={icon} size={28} color={color} />
    </Pressable>
  );
}

const styles = StyleSheet.create({
  actions: { position: 'absolute', right: 18, gap: 14 },
  action: { width: 54, height: 54, borderRadius: 27, alignItems: 'center', justifyContent: 'center', backgroundColor: 'rgba(12,16,20,0.55)' },
});
