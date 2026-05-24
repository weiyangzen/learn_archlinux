# Research: sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/Application.mk

Source group: `group-024039-27511a9afe9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/Android.mk`

- **Purpose**: NDK `ndk-build` recipe to build JNI shared library `vulkan-1` and bundle required GStreamer Android plugins/libs.
- **Important symbols/config**
  - `LOCAL_MODULE := vulkan-1`
  - `LOCAL_SRC_FILES := vulkan-1.c dummy.cpp`
  - `LOCAL_SHARED_LIBRARIES := gstreamer_android`
  - ABI-to-GStreamer root mapping via `TARGET_ARCH_ABI` (`arm`, `armv7`, `arm64`, `x86`, `x86_64`)
  - `GSTREAMER_PLUGINS := CORE SYS EFFECTS vulkan androidmedia`
  - `GSTREAMER_EXTRA_DEPS := gstreamer-video-1.0 gobject-2.0`
  - `GSTREAMER_EXTRA_LIBS := -liconv`
- **Dependencies**
  - Android system libs: `log`, `android`
  - GStreamer Android SDK structure (`share/gst-android/ndk-build/plugins.mk`, `gstreamer-1.0.mk`)
- **Integration role**: Legacy/parallel build path (ndk-build) for the Vulkan Android sample; ensures plugin set includes Vulkan rendering and Android media integration.
- **Risks**
  - Fails hard if `GSTREAMER_ROOT_ANDROID` unset.
  - Includes deprecated `armeabi` ABI path (modern NDKs typically dropped it).
  - Plugin selection is broad (CORE/SYS/EFFECTS), increasing binary size.
- **Study notes**: Compare with `CMakeLists.txt`; both encode ABI mapping and plugin set, so drift between build systems is possible.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/Application.mk`

- **Purpose**: Global `ndk-build` app config.
- **Important symbols/config**
  - `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies**: NDK toolchain behavior for ABI packaging and C++ runtime.
- **Integration role**: Controls which ABI variants are built for this JNI module.
- **Risks**
  - `armeabi` inclusion may break on newer toolchains.
  - Multi-ABI builds increase CI/build time and artifact size.
- **Study notes**: ABI list should be kept consistent with Android.mk/CMake ABI mapping logic.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/CMakeLists.txt`

- **Purpose**: CMake-based alternative to `Android.mk` for building `vulkan-1` JNI library and linking GStreamer mobile package.
- **Important symbols/config**
  - Project: `android-vulkan-1` with `C CXX`
  - Enforces `GSTREAMER_ROOT_ANDROID` presence.
  - ABI mapping from `ANDROID_ABI` to `GSTREAMER_ROOT` subdirs.
  - Loads `plugins.cmake`; defines `GSTREAMER_PLUGINS` including `vulkan` + `androidmedia`.
  - `find_package(GStreamerMobile COMPONENTS ... fonts ca_certificates REQUIRED)`
  - `add_library(vulkan-1 SHARED vulkan-1.c dummy.cpp)`
  - Visibility hardened: `C_VISIBILITY_PRESET hidden`, `CXX_VISIBILITY_PRESET hidden`.
- **Dependencies**
  - CMake module path under GStreamer SDK
  - Android NDK libs: `android`, `log`
  - Imported target: `GStreamer::mobile`
- **Integration role**: Modern Android Studio/Gradle-native build path for same sample behavior as ndk-build.
- **Risks**
  - Possible typo/unused var: `set(GStreamer_EXTRA_DEPS ...)` (case differs from `GSTREAMER_*` convention); may be inert.
  - Same `armeabi` legacy ABI issue if used.
  - Requires exact SDK layout; path mismatch causes configure-time failure.
- **Study notes**: Good place to validate plugin/component minimization and whether `fonts`/`ca_certificates` are actually needed for this sample.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/dummy.cpp`

- **Purpose**: Empty C++ translation unit, likely to force C++ linkage/runtime setup in mixed C/C++ Android builds.
- **Important symbols/config**: None (file is empty).
- **Dependencies**: Indirectly tied to `APP_STL = c++_shared` and inclusion in build source lists.
- **Integration role**: Build-system compatibility shim.
- **Risks**: Minimal; could confuse maintainers if undocumented.
- **Study notes**: Confirm whether still necessary with current toolchain; if not, can simplify source list.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/jni/vulkan-1.c`

- **Purpose**: JNI bridge and native runtime for Android GStreamer Vulkan sample; manages pipeline lifecycle, UI callbacks, and surface binding.
- **Important symbols/config**
  - `CustomData` holds Java app ref, pipeline, GLib context/loop, video sink, `ANativeWindow`, init flag.
  - Pointer marshalling macros `GET_CUSTOM_DATA`/`SET_CUSTOM_DATA` handle 32/64-bit pointer storage in Java `long`.
  - Thread/JNI glue: `java_vm`, `current_jni_env` TLS key, `attach_current_thread`, `detach_current_thread`, `get_jni_env`.
  - Pipeline string:
    - `videotestsrc ! warptv ! videoconvert ! vulkanupload ! vulkancolorconvert ! vulkansink`
  - Bus handlers: `error_cb`, `state_changed_cb`.
  - Java-facing natives: init/finalize/play/pause/surface init/finalize/class init.
  - `JNI_OnLoad` registers natives for `org/freedesktop/gstreamer/vulkan/Vulkan1`.
- **Dependencies**
  - JNI + Android NDK (`native_window`, logging)
  - GLib/GStreamer core + video overlay APIs
  - POSIX threads
  - Java class contract:
    - Field: `native_custom_data` (`J`)
    - Methods: `setMessage(String)`, `onGStreamerInitialized()`
- **Integration role**: Core execution layer connecting Android app lifecycle/surface lifecycle to a GLib-threaded GStreamer Vulkan rendering pipeline.
- **Risks**
  - `gst_native_finalize` calls `g_main_loop_quit(data->main_loop)` without null check; potential crash if finalize races before loop creation.
  - Global `gst_app_thread` implies single-instance assumption; multiple Java instances would conflict.
  - Surface handling does double `gst_video_overlay_expose` on same window; intentional workaround or redundant draw trigger should be verified.
  - No explicit `RegisterNatives`/`FindClass` error checks in `JNI_OnLoad`.
  - Pipeline/plugin availability failures only surfaced at runtime via parse errors.
- **Study notes**
  - Initialization is gated by both `native_window` and `main_loop`, then sets overlay handle and calls Java callback.
  - Lifecycle transitions intentionally use `READY` during surface loss/rebind to keep pipeline reusable.
  - Debug verbosity is explicitly raised for Vulkan categories: useful when diagnosing rendering/plugin issues.

