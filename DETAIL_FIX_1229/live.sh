#!/usr/bin/env bash
set -euo pipefail
echo "Detail 1229 API ${API:?} • isolated probe on ${ANDROID_SERIAL:-unset}, ${SIZE:-default}"
: "${ANDROID_SERIAL:?Specify one disposable emulator}"
[[ $ANDROID_SERIAL == emulator-* && $(adb shell getprop ro.kernel.qemu | tr -d '\r') == 1 ]]
: "${DISPOSABLE_DETAIL_AVD:?Isolated new AVD only}"
[[ $DISPOSABLE_DETAIL_AVD == YES && $(adb shell getprop ro.build.version.sdk | tr -d '\r') == "${API:?}" ]]
result=$(realpath -m "$1")
mkdir -p "$result"
app=com.yujian.ai.uiv2
[[ -z $(adb shell pm path "$app" 2>/dev/null || true) ]] || { echo "Existing installation, choose a fresh AVD"; exit 2; }
adb shell getprop ro.build.version.release
adb shell input keyevent KEYCODE_WAKEUP
adb shell wm dismiss-keyguard || true
adb shell wm size "${SIZE:-786x1744}"
adb shell wm density "${DENSITY:-320}"
adb shell settings put system font_scale "${FONT:-1.0}"
adb shell settings put secure show_ime_with_hard_keyboard 1
for k in animator_duration_scale transition_animation_scale window_animation_scale; do adb shell settings put global "$k" 1; done
sleep 3
adb shell input keyevent KEYCODE_WAKEUP
adb shell wm dismiss-keyguard || true
apk=app/build/outputs/apk
adb install -t "$apk/debug/app-debug.apk"
adb install -t "$apk/androidTest/debug/app-debug-androidTest.apk"
sha256sum "$apk/debug/app-debug.apk" "$apk/androidTest/debug/app-debug-androidTest.apk" > "$result/build.sha256"
adb shell 'wm size; wm density; settings get system font_scale; getprop ro.build.version.sdk; settings get secure default_input_method' > "$result/config.txt"
here=$(cd "$(dirname "$0")" && pwd)
for mode in cold warm numeric; do
  test=story
  if [[ $mode == numeric ]]; then test=numeric; fi
  timeout 110 adb shell am instrument -w -r -e class "com.yujian.ai.ui.recorddetail.DetailWindowProbeTest#$test" "$app.test/androidx.test.runner.AndroidJUnitRunner" | python3 -u "$here/live_stream.py" "$result" "$mode"
  adb shell am force-stop "$app"
  sleep 1
done
