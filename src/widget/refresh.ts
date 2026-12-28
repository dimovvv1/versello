import { Platform } from 'react-native';

/** Draws all widgets again that are on the home screen. Without any it does almost nothing. */
export function refreshWidgets() {
  if (Platform.OS === 'android') require('./task').refresh();
}
