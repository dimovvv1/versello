import { Lora_500Medium } from '@expo-google-fonts/lora/500Medium';
import { Lora_600SemiBold } from '@expo-google-fonts/lora/600SemiBold';
import { useFonts } from 'expo-font';

/** True when the fonts can be used. Android has a version of its own, fonts.android.ts. */
export function useAppFonts() {
  const [ready, error] = useFonts({ Lora_500Medium, Lora_600SemiBold, icons: require('../../assets/icons.ttf') });
  return ready || !!error;
}
