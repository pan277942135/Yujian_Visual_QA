#!/usr/bin/env bash
set -euo pipefail
: "${ANDROID_SERIAL:?Specify one disposable emulator}"
[[ $ANDROID_SERIAL == emulator-* && $(adb shell getprop ro.kernel.qemu | tr -d '\r') == 1 ]]
: "${DISPOSABLE_DETAIL_AVD:?Isolated new AVD only}"
[[ $DISPOSABLE_DETAIL_AVD == YES && $(adb shell getprop ro.build.version.sdk | tr -d '\r') == 36 ]]
result=$(realpath -m "$1")
mkdir -p "$result"
app=com.yujian.ai.uiv2
[[ -z $(adb shell pm path "$app" 2>/dev/null || true) ]] || { echo "Existing installation, choose a fresh AVD"; exit 2; }
adb shell wm size "${SIZE:-786x1744}"
adb shell wm density "${DENSITY:-320}"
adb shell settings put system font_scale "${FONT:-1.0}"
adb shell settings put secure show_ime_with_hard_keyboard 1
for k in animator_duration_scale transition_animation_scale window_animation_scale; do adb shell settings put global "$k" 1; done
sleep 3
apk=app/build/outputs/apk
adb install -t "$apk/debug/app-debug.apk"
adb install -t "$apk/androidTest/debug/app-debug-androidTest.apk"
sha256sum "$apk/debug/app-debug.apk" "$apk/androidTest/debug/app-debug-androidTest.apk" > "$result/build.sha256"
adb shell 'wm size; wm density; settings get system font_scale; getprop ro.build.version.sdk; settings get secure default_input_method' > "$result/config.txt"
set +e
adb shell screenrecord --bit-rate 5000000 --time-limit 90 /sdcard/d1229.mp4 >"$result/recorder.log" 2>&1 &
rec=$!
sleep 1
timeout 240 adb shell am instrument -w -r -e class com.yujian.ai.ui.recorddetail.DetailWindowProbeTest "$app.test/androidx.test.runner.AndroidJUnitRunner" | tee "$result/instrument.txt"
rc=${PIPESTATUS[0]}
if kill -0 "$rec" 2>/dev/null; then
  adb shell pkill -INT -x screenrecord
  wait "$rec"
fi
adb pull /sdcard/d1229.mp4 "$result/states.mp4" 2>/dev/null
set -e
adb exec-out run-as "$app" tar cf - -C files/detail_probe . | tar xf - -C "$result"
[[ $rc == 0 ]] && grep -Fq 'OK (2 tests)' "$result/instrument.txt" && [[ $(find "$result" -name '*.png' | wc -l) == 9 ]]
