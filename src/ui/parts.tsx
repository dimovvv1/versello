import Ionicons from '@expo/vector-icons/Ionicons';
import type { ReactNode } from 'react';
import { Pressable, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { router } from 'expo-router';
import { useApp } from '../state';
import { Paper, Rule } from './gold';
import { bold, serif } from './theme';

export function Page({ title, action, children }: { title: string; action?: ReactNode; children: ReactNode }) {
  const { top } = useSafeAreaInsets(), { gilded, colors: { ink, soft } } = useApp();
  return (
    <Paper style={{ paddingTop: top + 12 }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingLeft: 20, paddingRight: 8, paddingBottom: 6 }}>
        <Text accessibilityRole="header" style={{ flex: 1, fontFamily: bold, fontSize: 28, color: ink }}>{title}</Text>
        {action}
        <IconButton icon="settings-outline" label="Settings" color={soft} onPress={() => router.push('/settings')} />
      </View>
      {gilded && <View style={{ marginBottom: 10 }}><Rule /></View>}
      {children}
    </Paper>
  );
}
export function IconButton({ icon, label, color, disabled, onPress }: { icon: keyof typeof Ionicons.glyphMap; label: string; color?: string; disabled?: boolean; onPress: () => void }) {
  const { colors } = useApp();
  return (
    <Pressable onPress={onPress} disabled={disabled} accessibilityRole="button" accessibilityLabel={label} android_ripple={{ color: colors.ripple, borderless: true, radius: 24 }} style={{ width: 48, height: 48, alignItems: 'center', justifyContent: 'center', opacity: disabled ? 0.25 : 1 }}>
      <Ionicons name={icon} size={24} color={color ?? colors.accent} />
    </Pressable>
  );
}
export function Hint({ icon, title, text }: { icon: keyof typeof Ionicons.glyphMap; title: string; text: string }) {
  const { colors: { ink, soft } } = useApp();
  return (
    <View style={{ alignItems: 'center', paddingHorizontal: 40, paddingTop: 72, gap: 10 }}>
      <Ionicons name={icon} size={40} color={soft} />
      <Text style={{ fontFamily: bold, fontSize: 19, color: ink, textAlign: 'center' }}>{title}</Text>
      <Text style={{ fontFamily: serif, fontSize: 16, lineHeight: 24, color: soft, textAlign: 'center' }}>{text}</Text>
    </View>
  );
}
