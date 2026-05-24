# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/Application.mk

Source group: `group-023804-d151ad6a4ee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/Android.mk`
- **Purpose:** Legacy NDK `ndk-build` recipe to build `tutorial-2` shared library and bundle GStreamer Android bits.
- **Important symbols/configuration:** `LOCAL_MODULE := tutorial-2`; sources `tutorial-2.c dummy.cpp`; `LOCAL_SHARED_LIBRARIES := gstreamer_android`; ABI-to-GStreamer-root mapping via `TARGET_ARCH_ABI`; plugin selection via `GSTREAMER_PLUGINS := $(GSTREAMER_PLUGINS_CORE) $(GSTREAMER_PLUGINS_SYS)`; extra link lib `-liconv`.
- **Dependencies:** Requires `GSTREAMER_ROOT_ANDROID` env var and GStreamer-provided `plugins.mk` + `gstreamer-1.0.mk`; links Android log lib (`-llog`).
- **Integration role:** Bridges app native build to prebuilt GStreamer Android SDK and controls which plugin sets are packaged.
- **Risks:** Hard fail if env var missing or unsupported ABI; includes `armeabi` path (legacy ABI) which may no longer be valid in modern NDK/toolchains.
- **Study notes:** This is the ndk-build counterpart to `CMakeLists.txt`; both encode near-identical ABI routing and plugin packaging decisions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/Application.mk`
- **Purpose:** Global ndk-build app config.
- **Important symbols/configuration:** `APP_ABI = armeabi armeabi-v7a arm64-v8a x86 x86_64`; `APP_STL = c++_shared`.
- **Dependencies:** Relies on NDK STL runtime packaging and ABI availability.
- **Integration role:** Defines binary targets and runtime C++ STL flavor for tutorial native module.
- **Risks:** `armeabi` is obsolete in recent NDKs; can break builds unless old toolchain is used.
- **Study notes:** If migrating fully to CMake/Gradle externalNativeBuild, this file becomes optional/unused.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/CMakeLists.txt`
- **Purpose:** CMake-native build definition for the same tutorial library.
- **Important symbols/configuration:** Validates `GSTREAMER_ROOT_ANDROID`; maps `ANDROID_ABI` to arch-specific GStreamer root; includes GStreamer plugin helper (`plugins.cmake`); plugin list explicitly set to `coreelements audiotestsrc audioconvert audioresample autodetect opensles`; `find_package(GStreamerMobile COMPONENTS ... fonts REQUIRED)`; builds `tutorial-2` shared lib and links `GStreamer::mobile` + `log`.
- **Dependencies:** Android CMake toolchain, GStreamer Android SDK CMake modules, Android `log` system library.
- **Integration role:** Preferred modern build path; controls plugin footprint more tightly than broad `CORE+SYS` defaults.
- **Risks:** ABI list mismatch with Gradle config can fail configure; plugin/component naming must match installed GStreamer SDK; commented alternative plugin line indicates potential binary size tradeoff.
- **Study notes:** Visibility is forced hidden for C and C++; JNI entrypoints still exported via explicit JNI symbols/registration.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/dummy.cpp`
- **Purpose:** Empty placeholder C++ source.
- **Important symbols/configuration:** None.
- **Dependencies:** None directly.
- **Integration role:** Likely ensures mixed C/C++ toolchain/STL linkage path is exercised (`APP_STL`, CMake `LANGUAGES C CXX`).
- **Risks:** Dead file can confuse maintainers; removal may alter linker/toolchain behavior in legacy setups.
- **Study notes:** Safe to treat as scaffolding unless another build script depends on its presence.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/jni/tutorial-2.c`
- **Purpose:** JNI bridge + GStreamer runtime thread managing a simple audio test pipeline on Android.
- **Important symbols/configuration:**  
  - `CustomData` holds Java app ref, pipeline, GLib context/loop, init flag.  
  - JNI pointer storage macros `GET_CUSTOM_DATA`/`SET_CUSTOM_DATA` handle 32/64-bit pointer casts into Java `long`.  
  - Global cached JNI IDs: `custom_data_field_id`, `set_message_method_id`, `on_gstreamer_initialized_method_id`.  
  - Native API table: `nativeInit`, `nativeFinalize`, `nativePlay`, `nativePause`, `nativeClassInit`.  
  - Pipeline string: `"audiotestsrc ! audioconvert ! audioresample ! autoaudiosink"`.
- **Dependencies:** JNI (`jni.h`), Android logging, GStreamer core APIs, GLib main loop/context, pthreads; Java class `org.freedesktop.gstreamer.tutorials.tutorial_2.Tutorial2` with field `native_custom_data` and methods `setMessage(String)`, `onGStreamerInitialized()`.
- **Integration role:** Owns native lifecycle from `JNI_OnLoad` registration through thread attach/detach, pipeline creation, bus message handling, and UI callbacks into Java.
- **Risks:**  
  - `gst_native_finalize` calls `g_main_loop_quit(data->main_loop)` without null-check; if finalize races before loop creation, possible null dereference.  
  - Single global `gst_app_thread` suggests one-instance assumption; multiple Java instances could conflict.  
  - No checks on `FindClass`/`RegisterNatives` return values in `JNI_OnLoad`; failures may go unnoticed until runtime issues.  
  - Threading assumptions around pipeline state calls (`play/pause`) rely on GStreamer thread safety and object lifetime.
- **Study notes:** Demonstrates canonical pattern for Android JNI + GLib main loop isolation: per-thread JNIEnv via TLS key (`pthread_key_t`), callback-driven bus handling, and Java UI updates from native side.

