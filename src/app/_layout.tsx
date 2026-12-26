import { Lora_500Medium } from '@expo-google-fonts/lora/500Medium';
import { Lora_600SemiBold } from '@expo-google-fonts/lora/600SemiBold';
import { useFonts } from 'expo-font';
import { Stack } from 'expo-router';
import { SQLiteProvider } from 'expo-sqlite';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { BIBLE_ASSET, BIBLE_NAME } from '../db/bibleFile';
import { StateProvider } from '../state';
import { paper } from '../ui/theme';

export default function Layout() {
  const [ready, error] = useFonts({ Lora_500Medium, Lora_600SemiBold });
  if (!ready && !error) return null;
  return (
    <SafeAreaProvider>
      <StatusBar style="dark" />
      <SQLiteProvider databaseName={BIBLE_NAME} assetSource={{ assetId: BIBLE_ASSET }}>
        <StateProvider>
          <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: paper } }} />
        </StateProvider>
      </SQLiteProvider>
    </SafeAreaProvider>
  );
}
