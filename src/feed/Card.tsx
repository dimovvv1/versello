import Ionicons from '@expo/vector-icons/Ionicons';
import { memo, useRef } from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import type { Verse } from '../db/bible';
import { Backdrop, inkOf } from './Backdrop';
import type { Back, Story } from './choose';
import { fit, fitBetween, LINE, textArea } from './fit';
import type { Mood } from './scenes';
import { Corners, Flourish } from '../ui/gold';
import { isGold } from '../ui/theme';

type Props = { verse: Verse; place: number; back: Back; story: Story; mood: Mood; width: number; height: number; top: number; bottom: number; scale: number; saved: boolean; onSave: (verse: Verse, only?: 'add') => void; onShare: (verse: Verse) => void; onOpen: (verse: Verse) => void };

export const Card = memo(function Card({ verse, place, back, story, mood, width, height, top, bottom, scale, saved, onSave, onShare, onOpen }: Props) {
  const scene = inkOf({ back, story, place, mood }), area = textArea(width, height, top), gold = isGold(mood), tapped = useRef(0);
  const size = fit(verse.text, area.width, area.height, scale);

  // Ornaments only where the words leave room for them.
  const room = (less: number) => gold && fitBetween(verse.text, area.width, area.height - less, size, size) !== undefined, corners = room(160), line = room(24);
  // The first letter is golden, also after a quotation mark.
  const first = verse.text.search(/\p{L}/u) + 1;
  function tap() {
    const now = Date.now();
    if (now - tapped.current < 300) { onSave(verse, 'add'); tapped.current = 0; }
    else tapped.current = now;
  }
  return (
    <Backdrop back={back} story={story} place={place} mood={mood} width={width} height={height}>
      {corners && <Corners size={92} inset={10} top={top + 18} lower={false} />}
      <Pressable onPress={tap} accessible={false} style={{ height: area.end, paddingTop: area.above, paddingHorizontal: area.side, justifyContent: 'center' }}>
        <Text allowFontScaling={false} selectable={false} style={{ fontFamily: 'Lora_500Medium', color: scene.ink, fontSize: size, lineHeight: Math.round(size * LINE) }}>{gold ? <><Text style={{ color: scene.soft }}>{verse.text.slice(0, first)}</Text>{verse.text.slice(first)}</> : verse.text}</Text>
        {line && <Flourish style={{ marginTop: 14, marginLeft: -6, marginBottom: -14 }} />}
        <Text allowFontScaling={false} style={{ fontFamily: 'Lora_600SemiBold', color: scene.soft, fontSize: Math.round(16 * Math.min(scale, 1.4)), marginTop: 20 }}>{verse.reference}</Text>
      </Pressable>

      <View style={[styles.actions, { bottom: bottom + 24 }]}>
        <Action gold={gold} square={back === 'pixel'} icon={saved ? 'heart' : 'heart-outline'} color={saved ? '#FF9A8B' : '#FFFFFF'} label={saved ? 'Remove from saved verses' : 'Save verse'} selected={saved} onPress={() => onSave(verse)} />
        <Action gold={gold} square={back === 'pixel'} icon="book-outline" color="#FFFFFF" label="Read the chapter" onPress={() => onOpen(verse)} />
        <Action gold={gold} square={back === 'pixel'} icon="share-social-outline" color="#FFFFFF" label="Share verse" onPress={() => onShare(verse)} />
      </View>
    </Backdrop>
  );
});

function Action({ icon, color, label, selected, square, gold, onPress }: { gold: boolean; icon: keyof typeof Ionicons.glyphMap; square: boolean; color: string; label: string; selected?: boolean; onPress: () => void }) {
  return (
    <Pressable onPress={onPress} hitSlop={6} accessibilityRole="button" accessibilityLabel={label} accessibilityState={{ selected }} style={({ pressed }) => [styles.action, square && styles.square, gold && styles.gold, pressed && { transform: [{ scale: 0.9 }] }]}>
      <Ionicons name={icon} size={28} color={gold ? '#F4CC5E' : color} />
    </Pressable>
  );
}

const styles = StyleSheet.create({
  actions: { position: 'absolute', right: 18, gap: 14 },
  square: { borderRadius: 0, borderWidth: 3, borderColor: 'rgba(255,253,242,0.8)', backgroundColor: 'rgba(17,20,43,0.8)' },
  gold: { borderWidth: 1.5, borderColor: '#D9A032', backgroundColor: 'rgba(12,8,8,0.8)' },
  action: { width: 54, height: 54, borderRadius: 27, alignItems: 'center', justifyContent: 'center', backgroundColor: 'rgba(12,16,20,0.55)' },
});
