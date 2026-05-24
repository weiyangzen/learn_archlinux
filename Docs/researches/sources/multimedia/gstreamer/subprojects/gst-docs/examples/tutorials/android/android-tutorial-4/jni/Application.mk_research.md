# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/jni/Application.mk

Source group: `group-023826-2ca1508881a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `Android.mk`
- **Purpose**: Legacy `ndk-build` recipe for building the JNI shared library `tutorial-4` and bundling GStreamer Android runtime/plugins.
- **Important symbols/config**:
  - `LOCAL_MODULE := tutorial-4`
  - `LOCAL_SRC_FILES := tutorial-4.c dummy.cpp`
  - `LOCAL_SHARED_LIBRARIES := gstreamer_android`
  - ABI-to-root mapping via `TARGET_ARCH_ABI` -> `${GSTREAMER_ROOT_ANDROID}/{arm|armv7|arm64|x86|x86_64}`
  - Plugin selection: broad preset groups (`CORE`, `PLAYBACK`, `CODECS`, `NET`, `SYS`)
  - `G_IO_MODULES := openssl`, `GSTREAMER_EXTRA_DEPS := gstreamer-video-1.0`
- **Dependencies**: Android NDK build system, `gstreamer_android`, `plugins.mk` + `gstreamer-1.0.mk`, Android system libs `log`/`android`.
- **Integration role**: Connects tutorial JNI code to prebuilt GStreamer mobile SDK and controls which plugins ship in APK.
- **Risks**:
  - `armeabi` support is declared; modern NDK/toolchains may no longer support it.
  - Plugin group inclusion can bloat binary size.
  - Hard failure if `GSTREAMER_ROOT_ANDROID` missing/mis-pointed.
- **Study notes**: Compare with `CMakeLists.txt` to track migration from `ndk-build`; ABI mapping logic is duplicated in both.

### `Application.mk`
- **Purpose**: Global `ndk-build` app config.
- **Important symbols/config**:
  - `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies**: NDK STL runtime (`c++_shared`), ABI availability in installed NDK.
- **Integration role**: Defines multi-ABI outputs for the JNI module.
- **Risks**:
  - `armeabi` is obsolete in newer NDKs.
  - Multi-ABI builds increase CI/build time and APK size if not split.
- **Study notes**: If modernizing, validate ABI list against current NDK and app distribution targets.

### `CMakeLists.txt`
- **Purpose**: CMake-based equivalent of JNI build + GStreamer plugin packaging.
- **Important symbols/config**:
  - Requires `GSTREAMER_ROOT_ANDROID`; resolves ABI-specific root from `ANDROID_ABI`.
  - Loads `${GSTREAMER_ROOT}/share/cmake` and `plugins.cmake`.
  - Explicit plugin list (`coreelements`, `playback`, `androidmedia`, `soup`, `opengl`, `opensles`, etc.).
  - `set(GStreamer_EXTRA_DEPS gstreamer-video-1.0 openssl)` and `set(G_IO_MODULES openssl)`.
  - `find_package(GStreamerMobile COMPONENTS ${GSTREAMER_PLUGINS} fonts ca_certificates REQUIRED)`.
  - Builds `add_library(tutorial-4 SHARED tutorial-4.c dummy.cpp)` and links `GStreamer::mobile`, `android`, `log`.
- **Dependencies**: CMake 3.18.1+, Android toolchain, GStreamer mobile CMake modules.
- **Integration role**: Preferred modern build path for Android Studio/CMake projects.
- **Risks**:
  - Plugin names/availability are GStreamer-package-version sensitive.
  - Extra deps variable casing (`GStreamer_EXTRA_DEPS`) must match expected module behavior.
  - Same `armeabi` legacy ABI concern.
- **Study notes**: There is a “minimal explicit plugins” path and a commented “large preset” path; useful for size/functionality tradeoff experiments.

### `dummy.cpp`
- **Purpose**: Empty C++ translation unit.
- **Important symbols/config**: None.
- **Dependencies**: Indirectly enables/justifies C++ language/STL linkage in mixed C/C++ build definitions.
- **Integration role**: Build-system shim so module can compile/link with C++ settings even though main logic is C.
- **Risks**: Can hide unnecessary C++ runtime dependency if no real C++ code exists.
- **Study notes**: Check whether it is still required after build cleanup (especially if dropping `c++_shared`).

### `tutorial-4.c`
- **Purpose**: JNI bridge and playback controller for Android Tutorial 4 using GStreamer `playbin`, UI callbacks, and video overlay surface binding.
- **Important symbols/config**:
  - `CustomData`: central runtime state (`pipeline`, `context`, `main_loop`, `native_window`, `state`, seek/duration cache, live/buffering flags).
  - JNI pointer safety macros: `GET_CUSTOM_DATA` / `SET_CUSTOM_DATA` handle 32/64-bit pointer packing in `jlong`.
  - Seek throttling: `SEEK_MIN_DELAY` and delayed seek scheduling on GLib main context.
  - Thread/JNI management: `pthread_key_t current_jni_env`, `attach_current_thread`, `detach_current_thread`.
  - Bus callbacks: `error_cb`, `eos_cb`, `duration_cb`, `buffering_cb`, `clock_lost_cb`, `state_changed_cb`.
  - Rendering integration: `gst_video_overlay_set_window_handle` with `ANativeWindow`.
  - JNI entrypoints in `native_methods[]` + `JNI_OnLoad` registration.
- **Dependencies**:
  - Android NDK JNI + native window APIs.
  - GStreamer core/video APIs (`gst_parse_launch`, bus/watch, state, seek, overlay).
  - GLib main loop/context and pthreads.
  - Java-side class `org/freedesktop/gstreamer/tutorials/tutorial_4/Tutorial4` with required methods/field.
- **Integration role**:
  - Own native thread runs GLib loop and pipeline lifecycle.
  - Java layer controls URI/play/pause/seek and receives status/media-size/position updates.
  - Surface lifecycle methods coordinate Android view lifecycle with GStreamer sink handle.
- **Risks**:
  - `gst_native_finalize` calls `g_main_loop_quit(data->main_loop)` without null guard; potential race if finalize happens before loop creation.
  - Global `gst_app_thread` suggests single-instance assumption; multiple Java instances could conflict.
  - Surface/window and pipeline state changes occur across JNI/UI/native threads; race potential without explicit locking.
  - No explicit `FindClass`/`RegisterNatives` error handling in `JNI_OnLoad`.
- **Study notes**:
  - Good reference for JNI thread attachment pattern using TLS.
  - Demonstrates practical buffering/live-stream distinction and seek coalescing.
  - Tutorial code prioritizes clarity over hardening; productionization would add lifecycle/race/error guards.

