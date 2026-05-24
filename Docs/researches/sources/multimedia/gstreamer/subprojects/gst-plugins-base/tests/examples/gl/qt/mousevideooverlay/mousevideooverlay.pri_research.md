# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/mousevideooverlay.pri

Source group: `group-024870-732adb43e971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/gstthread.cpp`
- **Purpose:** Implements `GstThread`, a `QThread` wrapper that owns/runs `Pipeline` and bridges UI-triggered actions to GStreamer/GL thread work.
- **Important symbols/configuration:** `run()` allocates `Pipeline`, connects `showRequested`, starts pipeline, and on non-Windows enters `QThread::exec()`; slots `exposeRequested()`, `onMouseMove()`, `stop()` forward to pipeline.
- **Dependencies:** Qt thread/signals/slots, local `Pipeline` API, `WIN32` conditional behavior.
- **Integration role:** Sits between `QRenderer` and `Pipeline`, separating render/control loop from main Qt UI thread.
- **Risks:** `m_pipeline` is heap-allocated and never deleted; `stop()`/other slots assume `m_pipeline` already initialized; cross-thread direct method calls can race if lifecycle is not synchronized.
- **Study notes:** Platform split is key: Win32 relies on GLib loop inside `Pipeline::start()`, Linux uses Qt event loop in thread.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/gstthread.h`
- **Purpose:** Declares threaded controller class for pipeline execution.
- **Important symbols/configuration:** `GstThread : QThread`, immutable ctor inputs `WId` and `QString`, slots for expose/rotate/show/stop, signal `showRequested`.
- **Dependencies:** `QtGui`, `QThread`, `pipeline.h`.
- **Integration role:** Public interface consumed by `QRenderer`.
- **Risks:** Raw pointer `Pipeline* m_pipeline` without ownership helper (no smart pointer, no null guards in header contract).
- **Study notes:** API is minimal and event-driven; object lifetime correctness depends on call order from `QRenderer`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/main.cpp`
- **Purpose:** App entry point; collects video path and starts renderer widget.
- **Important symbols/configuration:** Forces `GST_GL_API=opengl` via `g_setenv`; opens `QFileDialog`; exits early if no file; creates `QRenderer`.
- **Dependencies:** Qt `QApplication`, `QFileDialog`, local `qrenderer.h`, GLib env helper.
- **Integration role:** Bootstraps Qt event loop and initial user input.
- **Risks:** Hardcoded API override (commented FIXME) may limit modern GL backends; file filter is limited set of extensions.
- **Study notes:** This is an interactive example app, not a headless test harness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/meson.build`
- **Purpose:** Meson build definition for the example executable.
- **Important symbols/configuration:** Sources list, MOC headers preprocessing via `qt5_mod.preprocess`, executable name `mousevideoverlay` (typo vs expected overlay), Qt/GStreamer deps.
- **Dependencies:** Meson Qt5 module, `gst_dep`, `video_dep`, `gstgl_dep`, `gstglproto_dep`, include dirs/args from parent project.
- **Integration role:** Enables building this sample inside gst-plugins-base Meson tree.
- **Risks:** Executable name typo may affect discoverability/scripts; depends on Qt5-era tooling.
- **Study notes:** Parallel qmake files exist, indicating dual legacy build support.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/mousevideooverlay.pri`
- **Purpose:** qmake include fragment listing headers/sources.
- **Important symbols/configuration:** `HEADERS += ...`, `SOURCES += ...` for four core translation units.
- **Dependencies:** qmake project include mechanism.
- **Integration role:** Shared file list consumed by `.pro`.
- **Risks:** Manual list maintenance; mismatch with Meson lists can drift.
- **Study notes:** Pure project wiring; no runtime behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/mousevideooverlay.pro`
- **Purpose:** qmake project for standalone/legacy build.
- **Important symbols/configuration:** `QT += gui widgets opengl`, `CONFIG += debug link_pkgconfig`, `PKGCONFIG = gstreamer-1.0 gstreamer-video-1.0`, OS-specific include/lib blocks.
- **Dependencies:** Qt qmake, pkg-config, platform GL/GStreamer libs; Windows hardcoded `C:/gstreamer` paths.
- **Integration role:** Alternative build path outside Meson.
- **Risks:** Hardcoded Windows paths are brittle; debug-centric settings; legacy Qt/OpenGL module usage.
- **Study notes:** Shows historical cross-platform intent and explicit `WIN32`/`UNIX` defines used by source conditionals.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/pipeline.cpp`
- **Purpose:** Core media/GL pipeline: constructs GStreamer graph, handles bus/messages, embeds sink in Qt window, draws video texture onto rotating cube.
- **Important symbols/configuration:**  
  - Graph: `filesrc -> decodebin -> glimagesink` with dynamic pad link in `cb_new_pad`.  
  - Bus handlers: `bus_call` (EOS/error), `create_window` sync handler for `gst_video_overlay_set_window_handle`.  
  - GL callbacks: `reshapeCallback`, `drawCallback`; `GST_MAP_GL` custom map flag for GL texture extraction from video frame.  
  - Thread bridging: `exposeRequested()`/`rotateRequested()` schedule `g_idle_add` callbacks.  
  - State/lifecycle: `start()`, `stop()`, `unconfigure()`.
- **Dependencies:** GStreamer core/video/videooverlay, GLib main loop, OpenGL fixed-function APIs, Qt `qDebug`, local GL compatibility defines.
- **Integration role:** Implements playback + rendering backend used by `GstThread`; emits signals for UI visibility and stop coordination.
- **Risks:**  
  - No cleanup for `m_loop` or potential partial-init failures.  
  - Uses deprecated fixed-function OpenGL (`glBegin`, matrix stack).  
  - Static rotation globals shared across all instances.  
  - `m_bus` is unreffed in `create()` but later used in `start()` error poll path.  
  - Thread-safety explicitly relaxed (“we don't want a thread safe stop”).
- **Study notes:** This is a demonstration of `glimagesink` client draw hooks rather than production rendering architecture.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/pipeline.h`
- **Purpose:** Declares `Pipeline` QObject interface and static callbacks used by GStreamer/GLib.
- **Important symbols/configuration:** Signals `showRequested`, `stopRequested`; methods for start/stop/expose/rotate; static callback set mirrors all C callback entry points.
- **Dependencies:** Qt `QObject`/`QtGui`, `gst/gst.h`.
- **Integration role:** Contract consumed by `GstThread`; callback signatures align with GStreamer APIs.
- **Risks:** Raw pointers for GStreamer objects and mutable static rotation state increase lifetime/shared-state hazards.
- **Study notes:** Header reflects mixed C++/C callback design needed for GObject signal and bus handlers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/qrenderer.cpp`
- **Purpose:** Qt widget front-end that owns `GstThread` and forwards UI events.
- **Important symbols/configuration:** Constructor sets `WA_NoSystemBackground`, hidden initially, fixed size/position; connects paint/mouse/close events to thread slots/signals; starts thread immediately.
- **Dependencies:** Qt widget/event system, local `GstThread`.
- **Integration role:** UI surface bound to native window ID used by video overlay; event bridge for expose and mouse-driven rotation.
- **Risks:** `paintEvent`/`mouseMoveEvent` ignore event payloads; close waits synchronously (`m_gt.wait()`), which can block UI if shutdown stalls.
- **Study notes:** `show()` is deferred until pipeline signals readiness after pad link (`Pipeline::show()`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/qt/mousevideooverlay/qrenderer.h`
- **Purpose:** Declares widget class and event-driven signals for renderer control.
- **Important symbols/configuration:** Overrides `paintEvent`, `mouseMoveEvent`, `closeEvent`; emits `exposeRequested`, `closeRequested`, `mouseMoved`; owns `GstThread m_gt`.
- **Dependencies:** Qt `QWidget`, `QString`; local `gstthread.h`.
- **Integration role:** Public UI component instantiated in `main.cpp`.
- **Risks:** Event handlers are declared non-`override` (style/robustness only); tight coupling to thread object lifetime as direct member.
- **Study notes:** Minimal façade pattern: widget mostly relays events to backend thread.

