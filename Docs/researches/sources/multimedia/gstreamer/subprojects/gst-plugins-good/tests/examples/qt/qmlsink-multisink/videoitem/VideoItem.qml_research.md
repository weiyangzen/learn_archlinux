# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-multisink/videoitem/VideoItem.qml

Source group: `group-025083-7812a268b7ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `VideoItem.qml`
**Purpose**
- Defines the QML-facing visual wrapper: an `ACME.VideoItem` root containing a `GstGLVideoItem` child that fills it.

**Important symbols/configuration**
- Imports:
  - `ACME.VideoItem 1.0` (custom C++ type registered in `videoitem.cpp`)
  - `org.freedesktop.gstreamer.GLVideoItem 1.0` (GStreamer Qt GL video item)
- `GstGLVideoItem { objectName: "videoItem"; anchors.fill: parent }` is critical; C++ searches this object by name.

**Dependencies**
- Qt Quick 2.0 QML runtime.
- GStreamer QML GL plugin module (`GLVideoItem`).

**Integration role**
- Provides the `videoItem` widget target used by `qmlglsink` in C++ (`g_object_set(glsink, "widget", videoItem, ...)`).

**Risks**
- Renaming/removing `objectName: "videoItem"` breaks `findChild` assertion in `componentComplete()`.
- Missing/failed `org.freedesktop.gstreamer.GLVideoItem` import prevents rendering path setup.

**Study notes**
- This file is intentionally minimal; most behavior/lifecycle is in C++ `VideoItem`.

---

### `videoitem.cpp`
**Purpose**
- Implements a `QQuickItem`-derived bridge between QML and a GStreamer test pipeline (`videotestsrc -> glsinkbin`), including runtime switch to `qmlglsink` for Qt scenegraph rendering.

**Important symbols/configuration**
- `registerMetatypes()` + `Q_CONSTRUCTOR_FUNCTION`: registers `VideoItem` as `ACME.VideoItem 1.0` and enum metatype.
- `patterns` list: maps source strings to `videotestsrc` `pattern` index via `std::distance`.
- `VideoItemPrivate`: holds pipeline elements, bus, render pad, state, geometry/resolution, timeout.
- `messageHandler` (bus sync handler):
  - `ERROR` -> emits `errorOccurred`.
  - `STATE_CHANGED` from pipeline -> updates `VideoItem::State`.
  - `HAVE_CONTEXT` with GL display context -> forwards context to pipeline, drops message.
- Lifecycle:
  - Constructor builds pipeline with temporary `fakesink` under `glsinkbin`, sets `READY`.
  - `componentComplete()` finds QML child `"videoItem"`, creates `qmlglsink`, schedules render-thread job to bind widget and swap sink.
  - `releaseResources()` detaches widget and clears GL sink/pad refs.
- Geometry update:
  - `updateRect()` reads caps from render pad (`width`/`height`) and computes letterboxed display rect.

**Dependencies**
- Qt: `QQuickItem`, `QQuickWindow`, QML registration APIs, render jobs.
- GStreamer core + GL (`gst/gst.h`, `gst/gl/gl.h`).
- Requires plugins/elements: `videotestsrc`, `glsinkbin`, `qmlglsink`, `fakesink`.

**Integration role**
- Core executable logic for the example: exposes QML properties (`source`, `state`, `hasVideo`, `rect`, `resolution`) and controls GStreamer playback from UI.

**Risks**
- Tight enum coupling: assumes `VideoItem::State` numeric values match `GstState`; conversion is direct cast.
- `updateRect()` lacks defensive checks for null caps/structure and zero heights; potential runtime issues if caps unavailable.
- Bus sync handler emits Qt signals from GStreamer bus thread; thread-affinity assumptions may be delicate.
- Uses assertions heavily (`Q_ASSERT`) in sample code; production code would need graceful failure handling.
- Sink replacement during state transitions is complex; race/lifecycle edge cases around window changes possible.

**Study notes**
- Key design pattern: initialize with non-Qt sink (`fakesink`) then late-bind `qmlglsink` once `QQuickWindow` exists.
- Render-thread scheduling (`BeforeSynchronizingStage`) is central to correct GL context integration.

---

### `videoitem.h`
**Purpose**
- Declares the QML-exposed `VideoItem` API and lifecycle hooks.

**Important symbols/configuration**
- QML properties:
  - `hasVideo` (derived from render pad + playing state)
  - `state` (`State` enum mirroring GStreamer state levels)
  - `source` (pattern name)
  - `rect` (content rect preserving aspect ratio)
  - `resolution` (current frame size)
- Invokables: `play()`, `stop()`.
- Signals include property notifiers plus `errorOccurred`.

**Dependencies**
- Qt Quick `QQuickItem`.
- Private implementation pointer: `QSharedPointer<VideoItemPrivate>`.

**Integration role**
- Public contract consumed by QML (`ACME.VideoItem` import) and by test UI logic to control source/pipeline state and observe video geometry.

**Risks**
- `State` values are manually encoded; if GStreamer state enum semantics shift, implicit mapping could break.
- `rect`/`resolution` are read-only externally; callers must rely on internal update triggers (state/size/caps timing).

**Study notes**
- API is intentionally small and test-oriented; useful reference for exposing GStreamer pipeline controls into QML with minimal surface area.

