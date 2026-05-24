# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/Application.mk

Source group: `group-023815-f81ab5a3325f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/Android.mk`

- **Purpose**: NDK `ndk-build` recipe to build `libtutorial-3.so` and bundle GStreamer Android plugins/libs for tutorial 3.
- **Important symbols/config**:
  - `LOCAL_MODULE := tutorial-3`
  - `LOCAL_SRC_FILES := tutorial-3.c dummy.cpp`
  - `LOCAL_SHARED_LIBRARIES := gstreamer_android`
  - ABI-to-root mapping via `TARGET_ARCH_ABI` -> `${GSTREAMER_ROOT_ANDROID}/{arm|armv7|arm64|x86|x86_64}`
  - `GSTREAMER_PLUGINS := $(GSTREAMER_PLUGINS_CORE) $(GSTREAMER_PLUGINS_SYS) $(GSTREAMER_PLUGINS_EFFECTS)`
  - `GSTREAMER_EXTRA_DEPS := gstreamer-video-1.0 gobject-2.0`, `GSTREAMER_EXTRA_LIBS := -liconv`
- **Dependencies**:
  - Android NDK build system (`CLEAR_VARS`, `BUILD_SHARED_LIBRARY`)
  - GStreamer Android SDK files: `plugins.mk`, `gstreamer-1.0.mk`
  - System libs: `log`, `android`, `iconv`
- **Integration role**: Legacy build path for JNI layer; selects plugin sets and links tutorial native code to GStreamer mobile runtime.
- **Risks**:
  - Hard failure if `GSTREAMER_ROOT_ANDROID` unset.
  - Supports deprecated `armeabi` ABI, which may not be available in modern NDK setups.
  - Plugin set breadth can increase binary size.
- **Study notes**:
  - Compare with CMake variant to understand migration from `ndk-build`.
  - Plugin macros (`*_CORE/SYS/EFFECTS`) are key knobs for footprint vs capability.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/Application.mk`

- **Purpose**: Global `ndk-build` app config for ABI targets and C++ runtime.
- **Important symbols/config**:
  - `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies**:
  - Android NDK ABI toolchains
  - Shared libc++ runtime packaging
- **Integration role**: Controls which architectures the `Android.mk` build emits and runtime STL linkage model.
- **Risks**:
  - Inclusion of `armeabi` may break with newer NDKs.
  - Multi-ABI builds increase build time and artifact size.
- **Study notes**:
  - Align ABI list with modern Play/device requirements.
  - Ensure app packaging includes `libc++_shared.so`.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/CMakeLists.txt`

- **Purpose**: CMake/Gradle-native build definition for the same JNI tutorial library.
- **Important symbols/config**:
  - `project("android-tutorial-3" LANGUAGES C CXX)`
  - Fails fast if `GSTREAMER_ROOT_ANDROID` missing.
  - ABI mapping via `ANDROID_ABI` to architecture subdirs.
  - Loads GStreamer helper modules from `${GSTREAMER_ROOT}/share/cmake` and `plugins.cmake`.
  - Explicit plugin list: `coreelements videoconvertscale videotestsrc autodetect effectv opengl`
  - `find_package(GStreamerMobile COMPONENTS ${GSTREAMER_PLUGINS} fonts REQUIRED)`
  - `add_library(tutorial-3 SHARED tutorial-3.c dummy.cpp)`
  - Visibility hardening: hidden C/C++ symbol visibility presets.
- **Dependencies**:
  - CMake 3.18.1+
  - Android NDK CMake toolchain
  - GStreamer Mobile CMake package and selected plugin components
  - Android `log` and `android` system libs
- **Integration role**: Preferred modern build path; resolves/links GStreamer mobile package and emits `libtutorial-3.so`.
- **Risks**:
  - Plugin names must match installed GStreamer package components; mismatch causes configure-time failure.
  - `fonts` component is required; missing fonts package breaks build.
  - ABI guard errors out on unsupported ABI values.
- **Study notes**:
  - Contrast explicit plugin list with broader commented macro-based set for size tuning.
  - `GStreamer::mobile` centralizes many link/include details.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/dummy.cpp`

- **Purpose**: Placeholder C++ translation unit, likely to force C++ toolchain/runtime handling in mixed C/C++ build.
- **Important symbols/config**: None (file is empty).
- **Dependencies**: Indirectly tied to build scripts that list it in `LOCAL_SRC_FILES` / `add_library`.
- **Integration role**: Build-system compatibility shim.
- **Risks**:
  - If removed without adjusting build scripts, build fails due to missing source entry.
- **Study notes**:
  - Check whether current toolchain still needs this placeholder; if not, can simplify build files.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/jni/tutorial-3.c`

- **Purpose**: JNI bridge and native runtime for Android tutorial 3; creates and controls a GStreamer video test pipeline and binds it to Android `Surface`.
- **Important symbols/config**:
  - `CustomData` holds JNI app ref, pipeline, GLib loop/context, video sink, native window, init flag.
  - Pointer marshaling macros `GET_CUSTOM_DATA` / `SET_CUSTOM_DATA` handle 32/64-bit safety through `jlong`.
  - Thread/JNI attach helpers: `attach_current_thread`, `detach_current_thread`, `get_jni_env`, TLS key `current_jni_env`.
  - Bus callbacks: `error_cb`, `state_changed_cb` push status/errors to Java `setMessage`.
  - Initialization gate: `check_initialization_complete` requires both `native_window` and `main_loop`, then sets overlay window handle and calls `onGStreamerInitialized`.
  - Pipeline string: `"videotestsrc ! warptv ! videoconvert ! autovideosink"`.
  - Native lifecycle methods exported via `native_methods[]`: init/finalize/play/pause/surface init/surface finalize/class init.
  - `JNI_OnLoad` registers natives for `org/freedesktop/gstreamer/tutorials/tutorial_3/Tutorial3`.
- **Dependencies**:
  - JNI + Android NDK native window/log APIs
  - GStreamer core/video overlay APIs
  - GLib main context/loop and pthreads
  - Java-side class contract: field `native_custom_data`; methods `setMessage(String)`, `onGStreamerInitialized()`
- **Integration role**: Core native engine behind tutorial app UI; Java invokes lifecycle/state methods while native thread runs GLib main loop and handles pipeline events/rendering.
- **Risks**:
  - Global `gst_app_thread` implies single-instance assumption; multiple Java instances may race or conflict.
  - `gst_native_finalize` calls `g_main_loop_quit(data->main_loop)` without null check; finalize-before-loop-init can crash.
  - No explicit synchronization around shared `CustomData` fields across UI/native threads.
  - `FindClass`/`RegisterNatives` return values are not checked in `JNI_OnLoad`.
  - Pipeline element `warptv` depends on effect plugins; missing plugin causes parse/build failure.
- **Study notes**:
  - Lifecycle ordering is crucial: class init -> native init -> surface init -> play/pause -> surface finalize -> native finalize.
  - Good reference for JNI thread attachment pattern with `pthread_key` destructor auto-detach.
  - Demonstrates VideoOverlay window handoff and rebind behavior on surface recreation.

