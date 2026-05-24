# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/a-complete-media-player.md

Source group: `group-023951-fea3d11b8174`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/a-complete-media-player.md`

- **Purpose:** Final Android tutorial “demo app” note; positions tutorial 5 as a polished media player built on tutorial 4, not as a deep new GStreamer lesson.
- **Important symbols/config:** `AndroidManifest.xml` `intent-filter` entries for `audio/*`, `video/*`, `image/*`; extra extension-based filters for cases where Android omits MIME type; URI-scheme filters (e.g., `http`); `onCreate()` intent URI handling; file chooser trigger button (`media-next` image); Wake Lock acquire on play and release on pause.
- **Dependencies:** Android Intent system, MIME/extension matching behavior, Android File Dialog project, Android `PowerManager.WakeLock`.
- **Integration role:** Productization layer over tutorial 4: source selection + app discoverability + screen-on behavior during playback.
- **Risks:** Extension allowlist maintenance burden; URI handling edge cases for unknown MIME/remote sources; Wake Lock leak/battery drain if lifecycle handling is incomplete; doc includes unresolved `FIXME` about shipping a binary.
- **Study notes:** Treat this as integration guidance; JNI/pipeline mechanics are mostly inherited from prior tutorials.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/a-running-pipeline.md`

- **Purpose:** Tutorial 2 establishes non-blocking Android architecture: run GLib/GStreamer on a dedicated native thread and bridge safely to Java via JNI.
- **Important symbols/config:**  
  `Tutorial2.java` natives: `nativeInit`, `nativeFinalize`, `nativePlay`, `nativePause`, `nativeClassInit`; state persistence via `is_playing_desired`; UI-thread marshaling via `runOnUiThread`; static library load + `nativeClassInit()`.  
  `tutorial-2.c`: `CustomData` (`app`, `pipeline`, `context`, `main_loop`, `initialized`); pointer-width-safe `GET_CUSTOM_DATA`/`SET_CUSTOM_DATA`; TLS key `current_jni_env`; `get_jni_env()` + `attach_current_thread()` + `detach_current_thread()`; `check_initialization_complete()` callback to Java; pipeline string `audiotestsrc ! audioconvert ! audioresample ! autoaudiosink`; `JNI_OnLoad` + `RegisterNatives`.
  `Android.mk`: links `gstreamer_android`, `-llog`; plugins `$(GSTREAMER_PLUGINS_CORE) $(GSTREAMER_PLUGINS_SYS)`.
- **Dependencies:** JNI, pthread TLS APIs, GLib main loop/context, GStreamer bus callbacks, Android logging.
- **Integration role:** Core template reused by later Android tutorials (threading model, Java callback method-ID caching, `CustomData` ownership).
- **Risks:** Lifecycle races if finalize/init overlap; global thread variable design is not multi-instance-friendly; JNI exceptions are cleared after logging (can mask hard failures); tutorial notes missing hard-stop behavior when class interface mismatch is detected.
- **Study notes:** This is the key threading/JNI foundation; later tutorials mostly extend this structure.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/index.md`

- **Purpose:** Entry point and prerequisite map for Android-specific tutorial series.
- **Important symbols/config:** Explicit dependency on prior `tutorials/basic`; progression model leading to `a-complete-media-player.md`; prerequisite install doc `installing/for-android-development.md`.
- **Dependencies:** Android SDK reference docs; local NDK headers (path example given).
- **Integration role:** Navigation and curriculum contract for the whole Android track.
- **Risks:** Some ecosystem references are historically dated (e.g., NDK online-doc gap claim, old header path layout), so modern environments may differ.
- **Study notes:** Read as orientation/meta-doc, not implementation detail.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/link-against-gstreamer.md`

- **Purpose:** Tutorial 1 smoke test for JNI + GStreamer linkage on Android by displaying `gst_version_string()`.
- **Important symbols/config:**  
  Java: `nativeGetGStreamerInfo()`, `System.loadLibrary("gstreamer_android")`, `System.loadLibrary("tutorial-1")`, `GStreamer.init(this)` with exception handling.  
  C: `gst_native_get_gstreamer_info`, `native_methods[]`, `JNI_OnLoad`, `FindClass`, `RegisterNatives`, `NewStringUTF`.  
  `Android.mk`: module `tutorial-1`, shared lib `gstreamer_android`, plugin `coreelements`, `GSTREAMER_ROOT_ANDROID` handling.
- **Dependencies:** JNI runtime registration flow, GStreamer core library/plugin registration, Android `Toast` for init failures.
- **Integration role:** Baseline validation step before adding threading/surface/playback complexity.
- **Risks:** Runtime class/signature mismatch breaks native binding; plugin list intentionally minimal; C snippet appears to show `jstring *version_jstring` (likely doc typo vs expected `jstring`), which is a potential confusion point for readers.
- **Study notes:** Good reference for JNI signature mapping and `JNI_OnLoad` registration pattern.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/media-player.md`

- **Purpose:** Tutorial 4 builds a functional player around `playbin` with seek UI, position/duration updates, media-size callbacks, and buffering behavior.
- **Important symbols/config:**  
  Java: `nativeSetUri`, `nativeSetPosition`, `SurfaceHolder.Callback`, `OnSeekBarChangeListener`, `is_local_media` (`file://` heuristic), `desired_position`, periodic UI updates via native callback `setCurrentPosition`, layout adaptation via `onMediaSizeChanged`.  
  C: expanded `CustomData` (`state`, `target_state`, `duration`, `desired_position`, `last_seek_time`, `is_live`, `native_window`); `SEEK_MIN_DELAY` throttle; `refresh_ui` timer (250ms); `execute_seek`/`delayed_seek_cb`; bus callbacks (`buffering`, `duration`, `clock-lost`, `eos`, `state-changed`, `error`); URI switching through READY state; subtitle disable via `GST_PLAY_FLAG_TEXT`.  
  `Android.mk`: broad plugin sets `CORE`, `PLAYBACK`, `CODECS`, `NET`, `SYS`.
- **Dependencies:** `playbin`, GStreamer timing/query APIs, Android native window interop, JNI callbacks, network buffering semantics.
- **Integration role:** First end-to-end “real media” implementation combining tutorial 2 threading + tutorial 3 surface handling + playback/network resilience patterns.
- **Risks:** Seek-throttling design admits stale delayed-seek execution; live/non-live behavior inferred from state-change return value can be subtle; caps/media-size assumptions may fail on dynamic streams; remote seek UX intentionally degraded for smoothness.
- **Study notes:** Most important logic is `target_state` vs actual `state`, and how buffering/seek scheduling preserves responsive UI.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/android/video.md`

- **Purpose:** Tutorial 3 introduces Android video rendering by wiring `SurfaceView` lifecycle to GStreamer `VideoOverlay`.
- **Important symbols/config:**  
  Java: new natives `nativeSurfaceInit`/`nativeSurfaceFinalize`; `SurfaceHolder.Callback` (`surfaceChanged`, `surfaceDestroyed`) forwarding.  
  C: `CustomData` adds `video_sink` + `native_window`; `check_initialization_complete` now requires both `main_loop` and `native_window`; pipeline `videotestsrc ! warptv ! videoconvert ! autovideosink`; retrieve sink via `gst_bin_get_by_interface(...GST_TYPE_VIDEO_OVERLAY)`; surface replacement logic with `ANativeWindow_fromSurface` and `gst_video_overlay_expose()` double-call; finalize clears handle and forces READY.
  Extra Java class `GStreamerSurfaceView` overrides `onMeasure()` for aspect-ratio-aware sizing.
  `Android.mk`: adds `-landroid`, plugins `CORE/SYS/EFFECTS`, extra dep `gstreamer-video-1.0`.
- **Dependencies:** Android surface/native-window APIs, GStreamer video overlay interface, GLib/JNI thread model from tutorial 2.
- **Integration role:** Critical bridge from audio-only pipeline control to actual video embedding; lifecycle rules here are reused by tutorial 4+.
- **Risks:** Surface lifecycle race complexity (recreate/resize/orientation); pointer-equality heuristic for “same surface” can be fragile; double-expose workaround is platform-pipeline specific; requires careful state transitions to avoid rendering to invalid surfaces.
- **Study notes:** Pair this with tutorial 2 to understand full init gating (`main_loop` + surface) before enabling playback controls.

