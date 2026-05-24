# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/Application.mk

Source group: `group-023793-15d044725fee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/Android.mk`

- **Purpose**: NDK `ndk-build` script to build `libtutorial-1.so` and wire in GStreamer Android packaging helpers.
- **Important symbols/config**
  - `LOCAL_MODULE := tutorial-1`
  - `LOCAL_SRC_FILES := tutorial-1.c dummy.cpp`
  - `LOCAL_SHARED_LIBRARIES := gstreamer_android`
  - ABI→GStreamer root mapping via `TARGET_ARCH_ABI` to subdirs (`arm`, `armv7`, `arm64`, `x86`, `x86_64`)
  - `GSTREAMER_PLUGINS := coreelements`
  - `GSTREAMER_EXTRA_LIBS := -liconv`
- **Dependencies**
  - Requires env var `GSTREAMER_ROOT_ANDROID`.
  - Includes `$(GSTREAMER_NDK_BUILD_PATH)/gstreamer-1.0.mk`.
  - Android log lib (`-llog`), GStreamer Android shared libs.
- **Integration role**: Legacy build path for the tutorial; ensures the native JNI library is built and GStreamer plugin selection is embedded.
- **Risks**
  - Hard fail if `GSTREAMER_ROOT_ANDROID` missing.
  - Fails on unsupported ABIs.
  - `armeabi` branch is legacy and may be unusable on modern NDK toolchains.
- **Study notes**
  - This file and `Application.mk` represent pre-CMake Android NDK flow.
  - Plugin minimization (`coreelements`) indicates “small tutorial footprint” intent.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/Application.mk`

- **Purpose**: Global `ndk-build` app config.
- **Important symbols/config**
  - `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies**: Depends on NDK STL runtime packaging for `c++_shared`.
- **Integration role**: Controls ABI matrix and runtime linkage for the `Android.mk` build.
- **Risks**
  - Includes deprecated `armeabi`; modern NDKs may reject it.
  - Broad ABI list increases CI/build time and artifact size.
- **Study notes**
  - Presence of `APP_STL` plus `dummy.cpp` suggests intentional C++ runtime linkage even though tutorial logic is C.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/CMakeLists.txt`

- **Purpose**: CMake-based alternative to `Android.mk` for building the same tutorial JNI shared library.
- **Important symbols/config**
  - Requires `GSTREAMER_ROOT_ANDROID`.
  - `ANDROID_ABI`→`GSTREAMER_ROOT` mapping mirrors `Android.mk`.
  - `find_package(GStreamerMobile COMPONENTS coreelements fonts REQUIRED)`
  - `add_library(tutorial-1 SHARED tutorial-1.c dummy.cpp)`
  - Visibility hardening: `C_VISIBILITY_PRESET hidden`, `CXX_VISIBILITY_PRESET hidden`.
- **Dependencies**
  - GStreamer CMake modules from `${GSTREAMER_ROOT}/share/cmake`.
  - `log` system lib.
  - `GStreamer::mobile` target from `GStreamerMobile`.
- **Integration role**: Modern build-system path (Android Studio/CMake) for same native JNI surface.
- **Risks**
  - `target_link_libraries` references `${ANDROID_LIB}` but this file never defines it.
  - Same ABI legacy issue (`armeabi`) as `Android.mk`.
  - `GSTREAMER_NDK_BUILD_PATH` is set but unused in this CMake file.
- **Study notes**
  - `fonts` component requirement implies the mobile package may bundle more than minimal core plugin runtime.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/dummy.cpp`

- **Purpose**: Empty translation unit.
- **Important symbols/config**: None.
- **Dependencies**: None directly.
- **Integration role**: Likely present to force mixed C/C++ compilation/link behavior (inference from `APP_STL=c++_shared` and inclusion in both build systems).
- **Risks**
  - If unused by toolchain behavior, it is harmless clutter.
  - Can confuse readers unless documented.
- **Study notes**
  - Candidate for comment or README note to explain why it exists.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/jni/tutorial-1.c`

- **Purpose**: JNI bridge exposing a single native API returning GStreamer version info string.
- **Important symbols/config**
  - Native method: `nativeGetGStreamerInfo()Ljava/lang/String;`
  - Implementation: `gst_native_get_gstreamer_info`
  - JNI registration in `JNI_OnLoad` against class `org/freedesktop/gstreamer/tutorials/tutorial_1/Tutorial1`
  - Uses `gst_version_string()`, `g_free`, and Android log for failure path.
- **Dependencies**
  - JNI (`jni.h`)
  - Android logging (`android/log.h`)
  - GStreamer core (`gst/gst.h`)
- **Integration role**: Runtime glue between Java tutorial app and native GStreamer library init/info path.
- **Risks**
  - Type bug: `jstring *version_jstring` should be `jstring`; current code returns pointer-typed value from function returning `jstring`.
  - `FindClass`/`RegisterNatives` return values are unchecked; failures can silently break JNI binding.
  - `JNI_VERSION_1_4` is old; may still work but is legacy.
  - Unused params (`thiz`, `reserved`) are benign but noisy.
- **Study notes**
  - This is a minimal “JNI wiring + GStreamer presence check” example, not a playback pipeline tutorial yet.

