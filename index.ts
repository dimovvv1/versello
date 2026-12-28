import { Platform } from 'react-native';
import 'expo-router/entry';

// Android also starts this file without a screen, to draw the widgets.
if (Platform.OS === 'android') require('./src/widget/task').register();
