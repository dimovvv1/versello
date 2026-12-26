import Ionicons from '@expo/vector-icons/Ionicons';
import type { ReactNode } from 'react';
import { Pressable, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { accent, bold, ink, paper, serif, soft } from './theme';

export function Page({ title, children }: { title: string; children: ReactNode }) {
  const { top } = useSafeAreaInsets();
  return (
    <View style={{ flex: 1, backgroundColor: paper, paddingTop: top + 12 }}>
      <Text accessibilityRole="header" style={{ fontFamily: bold, fontSize: 28, color: ink, paddingHorizontal: 20, paddingBottom: 12 }}>{title}</Text>
      {children}
    </View>
  );
}
export function IconButton({ icon, label, color = accent, disabled, onPress }: { icon: keyof typeof Ionicons.glyphMap; label: string; color?: string; disabled?: boolean; onPress: () => void }) {
  return (
    <Pressable onPress={onPress} disabled={disabled} accessibilityRole="button" accessibilityLabel={label} android_ripple={{ color: '#00000018', borderless: true, radius: 24 }} style={{ width: 48, height: 48, alignItems: 'center', justifyContent: 'center', opacity: disabled ? 0.25 : 1 }}>
      <Ionicons name={icon} size={24} color={color} />
    </Pressable>
  );
}
export function Hint({ icon, title, text }: { icon: keyof typeof Ionicons.glyphMap; title: string; text: string }) {
  return (
    <View style={{ alignItems: 'center', paddingHorizontal: 40, paddingTop: 72, gap: 10 }}>
      <Ionicons name={icon} size={40} color={soft} />
      <Text style={{ fontFamily: bold, fontSize: 19, color: ink, textAlign: 'center' }}>{title}</Text>
      <Text style={{ fontFamily: serif, fontSize: 16, lineHeight: 24, color: soft, textAlign: 'center' }}>{text}</Text>
    </View>
  );
}
