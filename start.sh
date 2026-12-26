#!/usr/bin/env bash
# Shows a code. Scan it with Expo Go on a phone in the same Wi-Fi. Stop with Ctrl+C.
#   ./start.sh            the way to work on the app: changes appear at once, but swiping is slower
#   ./start.sh --no-dev --minify   to judge how smooth it is
set -e
cd "$(dirname "$0")"
. ./env.sh
exec npx expo start "$@"
