# Usage: . ./env.sh   All caches stay inside this folder. Tools in .tools/ are used if they are there, otherwise the ones of the computer.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH="$ROOT/.tools/node/bin:$PATH" npm_config_cache="$ROOT/.cache/npm" EXPO_NO_TELEMETRY=1 DO_NOT_TRACK=1
export __UNSAFE_EXPO_HOME_DIRECTORY="$ROOT/.cache/expo"
# Android build tools. JAVA_TOOL_OPTIONS keeps them from writing into the real home folder.
if [ -d "$ROOT/.tools/jdk" ]; then export JAVA_HOME="$ROOT/.tools/jdk"; fi
if [ -d "$ROOT/.tools/android" ]; then export ANDROID_HOME="$ROOT/.tools/android"; fi
export ANDROID_USER_HOME="$ROOT/.cache/android-user" GRADLE_USER_HOME="$ROOT/.cache/gradle"
export JAVA_TOOL_OPTIONS="-Duser.home=$ROOT/.cache/java-home" PATH="${JAVA_HOME:+$JAVA_HOME/bin:}${ANDROID_HOME:+$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:}$PATH"
mkdir -p "$ANDROID_USER_HOME" "$ROOT/.cache/java-home"
