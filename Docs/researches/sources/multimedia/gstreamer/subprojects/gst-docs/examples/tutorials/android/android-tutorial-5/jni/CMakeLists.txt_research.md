# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/CMakeLists.txt

Source group: `group-023837-df0a68b859af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/Android.mk`
- **Purpose:** Legacy `ndk-build` recipe to build JNI shared library `libtutorial-5.so` and bundle selected GStreamer Android plugins.
- **Important symbols/config:**
  - `LOCAL_MODULE := tutorial-5`
  - `LOCAL_SRC_FILES := tutorial-5.c dummy.cpp`
  - `LOCAL_SHARED_LIBRARIES := gstreamer_android`
  - ABI-to-root mapping via `TARGET_ARCH_ABI` → `${GSTREAMER_ROOT_ANDROID}/{arm,armv7,arm64,x86,x86_64}`
  - Plugin set via `GSTREAMER_PLUGINS := $(GSTREAMER_PLUGINS_CORE) ...`
  - `G_IO_MODULES := openssl`, `GSTREAMER_EXTRA_DEPS := gstreamer-video-1.0`
- **Dependencies:** Android NDK make system, GStreamer Android prebuilt tree (`plugins.mk`, `gstreamer-1.0.mk`), system libs `log` and `android`.
- **Integration role:** One of two parallel native build entrypoints (this and CMake) for tutorial JNI layer.
- **Risks:** Hard fail if `GSTREAMER_ROOT_ANDROID` unset; includes `armeabi` (obsolete in modern NDKs); broad plugin set increases binary size/startup cost.
- **Study notes:** Compare plugin policy here vs CMake file; they differ (macro groups here vs explicit list there), so output artifacts may diverge.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/Application.mk`
- **Purpose:** Global `ndk-build` app config for ABI targets and STL.
- **Important symbols/config:**
  - `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies:** NDK STL runtime packaging (`libc++_shared.so`).
- **Integration role:** Controls which per-ABI native libs are produced for tutorial module.
- **Risks:** `armeabi` is legacy/removed in recent NDK; may break modern builds.
- **Study notes:** Align `APP_ABI` with Gradle/CMake ABI filters to avoid mismatched packaging.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/CMakeLists.txt`
- **Purpose:** CMake-based native build for the same tutorial library, using `GStreamerMobile` package.
- **Important symbols/config:**
  - ABI mapping from `ANDROID_ABI` to `${GSTREAMER_ROOT_ANDROID}/...`
  - Loads `${GSTREAMER_ROOT}/share/gst-android/ndk-build/plugins.cmake`
  - Explicit `GSTREAMER_PLUGINS` list (core/playback/media/network/render-related)
  - `set(GStreamer_EXTRA_DEPS gstreamer-video-1.0 openssl)`, `set(G_IO_MODULES openssl)`
  - `find_package(GStreamerMobile COMPONENTS ... fonts ca_certificates REQUIRED)`
  - `add_library(tutorial-5 SHARED tutorial-5.c dummy.cpp)`
- **Dependencies:** CMake 3.18.1+, Android toolchain, GStreamer Android CMake modules, `android`/`log` system libs.
- **Integration role:** Preferred modern build path for Android Studio/Gradle externalNativeBuild.
- **Risks:** Plugin set differs from `Android.mk`; behavior/features can differ by build system. Also includes `armeabi` branch that may be dead in modern environments.
- **Study notes:** `GStreamer::mobile` target centralizes most linking/packaging; inspect `GStreamerMobile` module when debugging missing plugin/runtime assets.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/dummy.cpp`
- **Purpose:** Empty C++ translation unit placeholder.
- **Important symbols/config:** None.
- **Dependencies:** Indirectly forces C++ language participation in build target.
- **Integration role:** Likely retained for template consistency or STL/runtime linkage expectations.
- **Risks:** None functionally; can confuse readers if unexplained.
- **Study notes:** If removed, verify no build-system assumptions require a C++ source file.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/jni/tutorial-5.c`
- **Purpose:** JNI bridge and native playback engine for Android tutorial 5, wrapping a GStreamer `playbin` pipeline with GLib main loop/threading and Java UI callbacks.
- **Important symbols/config:**
  - `CustomData` holds app global ref, pipeline, loop/context, window, state, seek/buffering fields.
  - JNI pointer marshaling macros: `GET_CUSTOM_DATA` / `SET_CUSTOM_DATA` handle 32/64-bit pointer size.
  - Seek throttle: `SEEK_MIN_DELAY` + `execute_seek()` + `delayed_seek_cb()`.
  - Bus callbacks: `error_cb`, `eos_cb`, `duration_cb`, `buffering_cb`, `clock_lost_cb`, `state_changed_cb`.
  - UI bridge methods: `set_ui_message`, `set_current_ui_position`, media size callback via `check_media_size`.
  - Lifecycle JNI methods: `nativeInit/finalize/setUri/play/pause/setPosition/surfaceInit/surfaceFinalize/classInit`.
  - Registration in `JNI_OnLoad` for class `org/freedesktop/gstreamer/tutorials/tutorial_5/Tutorial5`.
- **Dependencies:** JNI/JavaVM, Android NDK (`ANativeWindow`, `__android_log_print`), GStreamer (`gst`, `videooverlay`, `playbin`), GLib main loop/sources, pthread TLS/threading.
- **Integration role:** Core runtime component coordinating Java UI, Android surface lifecycle, and GStreamer state machine.
- **Risks:**
  - Potential null-path crashes if assumptions fail (`data->main_loop` in finalize timing, caps/window nullability paths).
  - `check_media_size()` lacks explicit null checks around `video_sink`, pad caps before use.
  - Static globals (`gst_app_thread`, JNI IDs) imply single-instance bias; multiple Java instances may contend.
  - Log tag typo in `gst_native_class_init` (`"tutorial-4"`), can mislead diagnostics.
  - Uses older JNI version constant `JNI_VERSION_1_4`; generally fine but legacy.
- **Study notes:** This file demonstrates the canonical “native thread + GLib context + bus signals + Java callbacks” pattern. For debugging, trace state transitions (`target_state` vs `state`) and surface init timing (`check_initialization_complete`) first.

