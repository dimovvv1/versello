import { useIsFocused } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { Feed } from '../../feed/Feed';

export default function Verses() {
  return <>{useIsFocused() && <StatusBar hidden />}<Feed /></>;
}
