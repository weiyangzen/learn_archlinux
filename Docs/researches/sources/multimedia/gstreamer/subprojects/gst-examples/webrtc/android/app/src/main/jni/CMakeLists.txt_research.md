# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/CMakeLists.txt

Source group: `group-024049-018a809f589c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/Android.mk`

- **Purpose:** NDK `ndk-build` recipe to build `libgstwebrtc.so` from `webrtc.c` + `dummy.cpp`, then wire in GStreamer Android plugin packaging.
- **Important symbols/config:**
  - `LOCAL_MODULE := gstwebrtc`
  - ABI-to-root mapping via `TARGET_ARCH_ABI` and `GSTREAMER_ROOT_ANDROID`
  - Custom plugin sets: `GSTREAMER_PLUGINS_CORE_CUSTOM`, `..._CODECS_CUSTOM`, `..._NET_CUSTOM`
  - Extra deps: `GSTREAMER_EXTRA_DEPS` includes `gstreamer-webrtc-1.0`, `libsoup-3.0`, `json-glib-1.0`, etc.
  - `G_IO_MODULES = openssl`
- **Dependencies:** `gstreamer_android` shared lib, Android system libs (`log`, `android`), GStreamer ndk-build includes (`plugins.mk`, `gstreamer-1.0.mk`), OpenSSL GI/O module.
- **Integration role:** Defines the runtime plugin footprint needed by `webrtc.c` pipeline/signaling; ensures required media/net plugins are bundled into app artifacts.
- **Risks:** ABI mapping includes legacy `armeabi` branch (unsupported in modern NDKs), plugin list drift can cause runtime `gst_element_factory_make` failures, hard fail if `GSTREAMER_ROOT_ANDROID` unset.
- **Study notes:** Compare this file against `CMakeLists.txt` for parity; mismatched plugin/dependency lists can cause build-system-specific behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/Application.mk`

- **Purpose:** Global `ndk-build` app config.
- **Important symbols/config:**
  - `APP_PLATFORM = 15` (very old Android API baseline)
  - `APP_ABI = armeabi-v7a arm64-v8a x86 x86_64`
  - `APP_STL = c++_shared`
- **Dependencies:** Relies on shared libc++ runtime packaging (`c++_shared`), and ABI compatibility with prebuilt GStreamer binaries.
- **Integration role:** Controls ABI matrix and API floor for the native module built by `Android.mk`.
- **Risks:** API 15 baseline may conflict with current Android policy/toolchain expectations; x86/x86_64 increase build size if not needed.
- **Study notes:** `dummy.cpp` exists specifically to force C++ runtime linking consistent with `APP_STL`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/CMakeLists.txt`

- **Purpose:** CMake equivalent build path for the same native library (`gstwebrtc`) and GStreamer mobile package discovery.
- **Important symbols/config:**
  - ABI-to-`GSTREAMER_ROOT` mapping via `ANDROID_ABI`
  - Imports `plugins.cmake` and sets plugin bundles (`GSTREAMER_PLUGINS_*`)
  - `set(GStreamer_EXTRA_DEPS ...)` and `set(G_IO_MODULES openssl)`
  - `find_package(GStreamerMobile COMPONENTS ... fonts ca_certificates REQUIRED)`
  - Visibility hardening: `C_VISIBILITY_PRESET hidden`, `CXX_VISIBILITY_PRESET hidden`
- **Dependencies:** Android NDK CMake toolchain, GStreamerMobile CMake package, Android `log`/`android` libs, same source files as ndk-build path.
- **Integration role:** Modern Gradle/CMake-native path replacing or paralleling `Android.mk`; should produce functionally equivalent runtime to ndk-build.
- **Risks:** Potential parity mismatch vs `Android.mk` (notably plugin list differs: CMake includes `soup` in net plugins); missing env/root causes fatal configure failure.
- **Study notes:** Audit plugin/dependency parity between build systems before shipping both; dual-maintenance is a common regression source.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/dummy.cpp`

- **Purpose:** Non-functional translation unit to force linker inclusion of `libc++_shared`.
- **Important symbols/config:** No symbols; comment documents intent.
- **Dependencies:** Tied to `APP_STL = c++_shared` and mixed C/C++ link behavior in NDK.
- **Integration role:** Stabilizes runtime linkage when main logic is C but build must pull C++ shared STL transitively.
- **Risks:** Easy to delete as “dead code,” which can reintroduce runtime missing-STL issues.
- **Study notes:** Keep this file referenced by both build systems unless STL linkage strategy changes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/jni/webrtc.c`

- **Purpose:** JNI bridge + native call engine for Android WebRTC demo using GStreamer (`webrtcbin`) and libsoup websocket signaling.
- **Important symbols/config:**
  - `WebRTC` state container (JNI refs, pipeline, GLib loop/thread, websocket, app state, sink/window)
  - `enum AppState` state machine for server/peer/call lifecycle
  - Signaling URL default: `wss://webrtc.gstreamer.net:8443`
  - JNI entrypoints (`nativeNew`, `nativeCallOtherParty`, `nativeSetSurface`, etc.) registered in `JNI_OnLoad`
  - Pipeline in `start_pipeline`: camera (`ahcsrc`) + VP8 RTP + OpenSL ES audio + Opus RTP into `webrtcbin`
- **Dependencies:** GStreamer core/video/webrtc/sdp, libsoup3 websocket APIs, json-glib, GLib threading/mainloop, Android JNI + `ANativeWindow`.
- **Integration role:** Core runtime logic consumed by Java class `org.freedesktop.gstreamer.WebRTC`; handles signaling protocol (`HELLO`, `SESSION`, JSON SDP/ICE), media negotiation, rendering to Android surface.
- **Risks:**
  - Heavy use of `g_assert` for runtime conditions can abort process in production.
  - Concurrency around loop/thread/window is manually synchronized; fragile under lifecycle churn.
  - Hardcoded signaling protocol/server and VP8/Opus pipeline reduce interoperability/flexibility.
  - Plugin availability is assumed at runtime; missing elements fail late during pipeline creation.
  - Uses unstable WebRTC API (`GST_USE_UNSTABLE_API`), implying upgrade churn risk.
- **Study notes:** Good reference for minimal offerer-side flow (create-offer, set-local, send SDP, add ICE, set-remote answer). For production hardening, replace asserts with recoverable error paths and externalize signaling/media config.

