import Ionicons from '@expo/vector-icons/Ionicons';
import { Tabs } from 'expo-router';
import { useApp } from '../../state';
import { bold } from '../../ui/theme';

const icon = (name: 'albums' | 'book' | 'search' | 'heart') => ({ color, focused }: { color: any; focused: boolean }) => <Ionicons name={focused ? name : `${name}-outline`} size={24} color={color} />;

export default function TabLayout() {
  const { colors: { accent, card, line, soft, paper } } = useApp();
  return (
    <Tabs screenOptions={{ headerShown: false, sceneStyle: { backgroundColor: paper }, tabBarActiveTintColor: accent, tabBarInactiveTintColor: soft, tabBarLabelStyle: { fontFamily: bold, fontSize: 12 }, tabBarStyle: { backgroundColor: card, borderTopColor: line }, tabBarHideOnKeyboard: true }}>
      <Tabs.Screen name="index" options={{ title: 'Verses', tabBarIcon: icon('albums') }} />
      <Tabs.Screen name="bible" options={{ title: 'Bible', tabBarIcon: icon('book') }} />
      <Tabs.Screen name="search" options={{ title: 'Search', tabBarIcon: icon('search') }} />
      <Tabs.Screen name="saved" options={{ title: 'Saved', tabBarIcon: icon('heart') }} />
    </Tabs>
  );
}
