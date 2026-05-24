# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/cocoa/multiple-glsinks-start-stop.m

Source group: `group-024857-9b7ed4a1b4b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/cocoa/cocoa-videooverlay.m`

- **Purpose**: Minimal macOS Cocoa + GStreamer example showing how `glimagesink` implements `GstVideoOverlay` and binds rendering to an `NSWindow` content view.
- **Important symbols/configuration**:
  - `MainWindow` (`NSWindow` + `NSApplicationDelegate`) stores `GMainLoop*`, `GstElement* pipeline`, and close state.
  - `create_window(...)`: bus sync handler for `prepare-window-handle`; calls `gst_video_overlay_set_window_handle(...)`.
  - `end_stream_cb(...)`: on `error`, `warning`, or `eos`, tears pipeline down and exits main loop.
  - Pipeline: `videotestsrc ! glimagesink` with filtered caps `video/x-raw` (`640x480`, `25/1`, `I420`), `num-buffers=500`.
  - Compatibility macros map older pre-10.12 Cocoa names; `GL_SILENCE_DEPRECATION` suppresses newer macOS GL deprecation warnings.
- **Dependencies**: Cocoa/AppKit, GStreamer core (`gst/gst.h`), video overlay API (`gst/video/videooverlay.h`), GLib threading/main loop.
- **Integration role**: Test/example app under `gst-plugins-base` GL examples; validates window-handle negotiation path between Cocoa window and GL sink.
- **Risks/quirks**:
  - `message::warning` and `message::error` both route to `end_stream_cb`, so warnings cause hard shutdown.
  - Manual event loop + separate GLib loop thread can hide threading/lifecycle issues in real apps.
  - Uses deprecated OpenGL-based sink path (expected for legacy sample).
- **Study notes**: Key learning point is bus sync handling of `prepare-window-handle` before sink realizes windowing resources.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/cocoa/meson.build`

- **Purpose**: Build wiring for Cocoa GL example binaries on macOS only.
- **Important symbols/configuration**:
  - Guard: `if host_system == 'darwin' and subsystem == 'macos'`.
  - Adds `AppKit` via `dependency('appleframeworks', modules : ['AppKit'])`.
  - Builds `cocoa-videooverlay` and `multiple-glsinks-start-stop` as Objective-C executables.
  - Shared deps: `gstgl_dep`, `corefoundation_dep`, `appkit_dep`; includes `configinc`; `install: false` (test/example only).
- **Dependencies**: Meson, Apple frameworks, gst-plugins-base GL dependency set.
- **Integration role**: Enables these examples in test/example build graph without installing them as end-user binaries.
- **Risks/quirks**:
  - macOS-only path; no cross-platform fallback.
  - Depends on correct availability of `gstgl_dep` and CoreFoundation/AppKit in the configured environment.
- **Study notes**: Confirms examples are intentionally non-installed developer artifacts.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/cocoa/multiple-glsinks-start-stop.m`

- **Purpose**: Stress-style example that creates multiple `videotestsrc -> glimagesink` pairs and repeatedly starts/stops them against one Cocoa window.
- **Important symbols/configuration**:
  - `MainWindow` class pattern mirrors the single-sink sample.
  - `Src2Sink` struct tracks one source/sink pair plus window pointer.
  - `_src2sink_create`, `_start_src2sink`, `_stop_src2sink` manage per-pair lifecycle and overlay handle assignment.
  - `_start_and_stop_thread(...)` performs timed start/stop cycles (`g_usleep` in 2s phases) across all pairs.
  - `num_srcsinks = 10`; caps match prior sample (`640x480`, `25/1`, `I420`).
  - `need_context(...)` implements `GST_MESSAGE_NEED_CONTEXT` handling for GL display/context, but usage is disabled (`#if 0` and commented bus sync handler).
- **Dependencies**: Cocoa/AppKit, GStreamer core/videooverlay, GStreamer GL (`gst/gl/gl.h`), GLib arrays/threads.
- **Integration role**: Example/test to exercise repeated GL sink state transitions and overlay rebinding behavior.
- **Risks/quirks**:
  - Pipeline set to `PLAYING` before adding/starting all elements; dynamic behavior may be timing-sensitive.
  - Start/stop from a worker thread plus UI/main-loop split increases race potential.
  - GL context-sharing path is present but inactive, so behavior relies on default context management.
  - No explicit cleanup of created elements/array beyond process teardown (acceptable in sample, weak for production patterns).
- **Study notes**: Valuable for studying sink lifecycle churn and overlay handle reattachment under repeated state transitions.

