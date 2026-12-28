import Ionicons from '@expo/vector-icons/Ionicons';
import { Tabs } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useApp } from '../../state';
import { bold } from '../../ui/theme';

const icon = (name: 'albums' | 'book' | 'search' | 'heart') => ({ color, focused }: { color: any; focused: boolean }) => <Ionicons name={focused ? name : `${name}-outline`} size={24} color={color} />;

export default function TabLayout() {
  const { gilded, colors: { accent, card, gold, line, soft, paper } } = useApp(), { bottom } = useSafeAreaInsets();
  return (
    <Tabs screenOptions={{ headerShown: false, sceneStyle: { backgroundColor: paper }, tabBarActiveTintColor: accent, tabBarInactiveTintColor: soft, tabBarLabelStyle: { fontFamily: bold, fontSize: 12 }, tabBarStyle: { backgroundColor: card, borderTopColor: gilded ? gold : line, ...(gilded && { borderTopWidth: 1.5 }), height: 66 + bottom, paddingTop: 5, paddingBottom: 12 + bottom }, tabBarHideOnKeyboard: true }}>
      <Tabs.Screen name="index" options={{ title: 'Verses', tabBarIcon: icon('albums') }} />
      <Tabs.Screen name="bible" options={{ title: 'Bible', tabBarIcon: icon('book') }} />
      <Tabs.Screen name="search" options={{ title: 'Search', tabBarIcon: icon('search') }} />
      <Tabs.Screen name="saved" options={{ title: 'Saved', tabBarIcon: icon('heart') }} />
    </Tabs>
  );
}
