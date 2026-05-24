# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/a-complete-media-player.md

Source group: `group-023953-5af0c48dab79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/a-basic-media-player.md`
- **Purpose**: Tutorial 4 upgrades prior iOS examples into a usable network-capable media player using `playbin`, with seek UI, time display, and dynamic video sizing.
- **Important symbols/configuration**:
  - UI state vars: `is_local_media`, `dragging_slider`, `is_playing_desired`, `media_width/media_height`.
  - Backend timing: `SEEK_MIN_DELAY` (`500 * GST_MSECOND`), periodic UI refresh via `g_timeout_source_new(250)`.
  - Seek coordination: `desired_position`, `last_seek_time`, `execute_seek()`, `delayed_seek_cb()`.
  - Bus handlers: `error_cb`, `buffering_cb`, `duration_cb`, `state_changed_cb`, `eos_cb`, `clock_lost_cb`.
- **Dependencies**:
  - iOS UIKit (`UIViewController`, `UISlider`, constraints, main-thread UI updates via `dispatch_async`).
  - GStreamer core/video (`gst_parse_launch("playbin")`, bus watch, `GMainLoop`, `GstVideoInfo`, `VideoOverlay` sink handle).
  - GLib sources/timers and custom `GMainContext`.
- **Integration role**:
  - Defines the core architecture reused by final tutorial: Objective-C UI delegates to a background GStreamer backend thread; backend pushes state/progress back to UI delegate callbacks.
  - Bridges local/remote URI behavior into seek UX policy (scrub local, deferred remote).
- **Risks / caveats**:
  - Some snippets appear doc-imperfect (e.g., missing semicolon in `info.width = ...`, odd selector text in `respondsToSelector` for `mediaSizeChanged`), so readers should validate against actual example project.
  - Throttled seek logic intentionally allows stale delayed seeks in some races (documented tradeoff).
  - Threading correctness depends on strict main-thread UI access.
- **Study notes**:
  - This is the most implementation-dense iOS tutorial page; treat it as reference for state machine + UI synchronization patterns.
  - Compare with tutorial 2/3 to see incremental additions: same loop/bus skeleton, plus media-size and time/seek layers.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/a-complete-media-player.md`
- **Purpose**: Tutorial 5 is a demo-app finishing layer, not a deep GStreamer lesson; it wraps tutorial 4 with media selection UX and screen-sleep handling.
- **Important symbols/configuration**:
  - Media source aggregation concept: photo library, app `Documents` (iTunes sharing), hardcoded internet URIs (including invalid ones for error demo).
  - iOS screen behavior: `UIApplication.idleTimerDisabled` toggled during playback/pause.
- **Dependencies**:
  - UIKit navigation and `UITableViewController` for clip selection.
  - iOS app lifecycle/screen lock APIs.
  - Reuses tutorial 4 backend and playback mechanics.
- **Integration role**:
  - End-of-series assembly point showing how prior tutorials combine into a practical player shell.
- **Risks / caveats**:
  - Explicitly “not App Store complete”; gaps likely include productization concerns (permissions UX, robustness, polish).
  - Hardcoded/bogus URIs are useful for demos but fragile in long-term tests.
- **Study notes**:
  - Best read after tutorial 4; little new GStreamer internals, mostly app-level composition guidance.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/a-running-pipeline.md`
- **Purpose**: Tutorial 2 establishes the core threading and delegation model: run GStreamer/GLib loop off main thread while UI remains responsive.
- **Important symbols/configuration**:
  - `GStreamerBackend` fields: `pipeline`, `context`, `main_loop`, `initialized`, `ui_delegate`.
  - Worker dispatch: `dispatch_async(... global queue ...)` launching `app_function`.
  - Pipeline: `audiotestsrc ! audioconvert ! audioresample ! autoaudiosink`.
  - Bus integration: explicit `gst_bus_create_watch` + custom context, `message::error`, `message::state-changed`.
- **Dependencies**:
  - GStreamer core + GLib main loop.
  - Objective-C bridge casts (`__bridge`) for callback userdata.
  - UIKit delegate callbacks marshaled to main queue.
- **Integration role**:
  - Foundational pattern reused by tutorials 3–5 with minimal structural changes.
- **Risks / caveats**:
  - If UI updates are not re-dispatched to main queue, threading bugs are likely.
  - Lifecycle cleanup (`dealloc`/loop quit timing) is critical to avoid leaks or stale callbacks.
- **Study notes**:
  - This is the key architectural tutorial; later iOS tutorials mostly layer features onto this scaffold.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/index.md`
- **Purpose**: Entry page for iOS track; sets prerequisites and tutorial progression.
- **Important symbols/configuration**:
  - Defines three recurring abstractions: `GStreamerBackend`, `ViewController`, `GStreamerBackendDelegate`.
  - Points to dependency ordering: basic tutorials first, iOS install docs first.
- **Dependencies**:
  - Cross-links to Android tutorial structure and iOS install docs.
- **Integration role**:
  - Documentation map that frames how the series builds stepwise to tutorial 5 complete player.
- **Risks / caveats**:
  - Assumes reader already understands core GStreamer concepts and iOS basics; skipping prerequisites may cause confusion.
- **Study notes**:
  - Useful as a mental model index; not implementation-heavy.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/link-against-gstreamer.md`
- **Purpose**: Tutorial 1 validates build/link setup by fetching and displaying GStreamer version in a minimal app.
- **Important symbols/configuration**:
  - `GStreamerBackend.getGStreamerVersion()` wraps `gst_version_string()`.
  - C/ObjC string bridge and ownership: `char*` -> `NSString*`, then `g_free`.
  - Simple UI outlet/property wiring for one `UILabel`.
- **Dependencies**:
  - Xcode Single View app template.
  - GStreamer framework linkage in Objective-C.
- **Integration role**:
  - Bootstraps toolchain confidence before introducing threading, bus handling, and video overlay complexity.
- **Risks / caveats**:
  - Memory ownership discipline is introduced early; forgetting `g_free` would leak.
  - Page has minor typo-level docs noise (`GStremerBackend`) but intent is clear.
- **Study notes**:
  - Treat as environment sanity check, not architecture reference.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/tutorials/ios/video.md`
- **Purpose**: Tutorial 3 adds video rendering to the tutorial-2 architecture by providing an iOS `UIView` surface to GStreamer `VideoOverlay`.
- **Important symbols/configuration**:
  - UI outlets for `video_view`, container view, width/height constraints.
  - Backend additions: `video_sink`, `ui_video_view`; constructor now `init:videoView:`.
  - Pipeline: `videotestsrc ! warptv ! videoconvert ! autovideosink`.
  - Overlay binding: set pipeline `READY`, find sink via `gst_bin_get_by_interface(... GST_TYPE_VIDEO_OVERLAY)`, then `gst_video_overlay_set_window_handle(...)`.
  - `EaglUIView` override of `+layerClass` returning `CAEAGLLayer`.
- **Dependencies**:
  - GStreamer video library/interfaces.
  - QuartzCore for `CAEAGLLayer`.
  - Auto Layout runtime constraint adjustments.
- **Integration role**:
  - Introduces the rendering surface contract required before tutorial 4 can play real remote media with `playbin`.
- **Risks / caveats**:
  - Storyboard must set custom class correctly (`EaglUIView`) or rendering can fail.
  - Aspect-ratio sizing logic depends on reliable media dimensions; tutorial initially hardcodes values.
- **Study notes**:
  - Key conceptual jump is “sink cannot create window on iOS”; host app must supply drawable view + compatible layer class.

