const { withAppBuildGradle } = require('expo/config-plugins');
/** The app is English. Without this, the texts of Android's own parts in about 85 languages come along. */
module.exports = config => withAppBuildGradle(config, c => {
  const from = 'androidResources {', line = 'localeFilters += ["en"]';
  if (!c.modResults.contents.includes(from)) throw new Error('smaller.js: no androidResources in build.gradle');
  if (!c.modResults.contents.includes(line)) c.modResults.contents = c.modResults.contents.replace(from, `${from}\n        ${line}`);
  return c;
});
