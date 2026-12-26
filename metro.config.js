const { getDefaultConfig } = require('expo/metro-config');
const config = getDefaultConfig(__dirname);
// The Bible is a database file that ships with the app. wasm and the headers are for the browser version, used for testing.
if (!config.resolver.assetExts.includes('db')) config.resolver.assetExts.push('db');
if (!config.resolver.assetExts.includes('wasm')) config.resolver.assetExts.push('wasm');
config.resolver.blockList = [/\/\.(cache|tools)\/.*/];
config.server.enhanceMiddleware = middleware => (req, res, next) => {
  res.setHeader('Cross-Origin-Embedder-Policy', 'credentialless');
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  middleware(req, res, next);
};
module.exports = config;
