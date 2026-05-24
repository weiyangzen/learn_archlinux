# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/qmloverlay.qrc

Source group: `group-025087-4360a868df2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/main.cpp`
- **Purpose:** Qt6 + GStreamer example app that renders a test video into a `GstGLQt6VideoItem`, then applies two sequential `qml6gloverlay` stages driven by QML scene text loaded from resources.
- **Important symbols/configuration:** `SetPlaying` (`QRunnable`) defers pipeline `GST_STATE_PLAYING`; `on_overlay_scene_initialized()` fetches overlay `root-item`, finds `"inputVideoItem"`, and sets overlay `"widget"`; pipeline chain is `videotestsrc -> capsfilter(video/x-raw,format=YV12) -> glupload -> qml6gloverlay -> qml6gloverlay -> qml6glsink`; QSG backend forced to OpenGL.
- **Dependencies:** Qt (`QGuiApplication`, `QQmlApplicationEngine`, `QQuickWindow`, QML scene graph), GStreamer core/GL plugins, `qml6gloverlay` and `qml6glsink` elements, Qt resource system (`:/main.qml`, `:/overlay.qml`, `:/overlay2.qml`).
- **Integration role:** Entry point coordinating lifecycle across Qt event loop and GStreamer state machine; binds sink/overlay plugin properties to QML objects by `objectName`.
- **Risks/edge cases:** Minimal null-checking beyond `g_assert`; assumes `engine.rootObjects().first()` exists and is a `QQuickWindow`; hard dependency on OpenGL and specific plugin availability; callback doesn’t validate `root-item`/child lookup; debug resource dumps (`QDirIterator`, raw QML prints) are noisy for production.
- **Study notes:** Key pattern is “load plugin before QML” to register `GstGLQt6VideoItem`; render-job scheduling at `BeforeSynchronizingStage` is used to avoid starting playback before scene graph setup.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/main.qml`
- **Purpose:** Main UI surface containing the sink target item and static overlay text.
- **Important symbols/configuration:** `ApplicationWindow` 640x480, black background; `GstGLQt6VideoItem` named `"videoItem"` for C++ lookup and `qml6glsink` `"widget"` binding.
- **Dependencies:** QtQuick 6 modules and `org.freedesktop.gstreamer.Qt6GLVideoItem 1.0`.
- **Integration role:** Provides the final on-screen render target for pipeline output (`qml6glsink`).
- **Risks/edge cases:** If plugin type import fails, QML load fails and C++ lookup path breaks.
- **Study notes:** `objectName` contract (`"videoItem"`) is critical; C++ side depends on this exact string.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/meson.build`
- **Purpose:** Build recipe for the `qml6gloverlay` example executable.
- **Important symbols/configuration:** `qt6_mod.preprocess(qresources : 'qmloverlay.qrc')`; executable `qml6gloverlay`; `cpp_std=c++17`; `install: false`.
- **Dependencies:** `gst_dep`, `qt6qml_example_deps`, `gst_plugins_good_args`, `configinc`.
- **Integration role:** Ensures QML files are compiled into resources and linked with Qt/GStreamer example dependencies.
- **Risks/edge cases:** Build succeeds only when Qt6 QML tooling and required gst plugin dev deps are present.
- **Study notes:** Resource preprocessing is essential because runtime code loads `:/...` paths, not filesystem files.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/overlay.qml`
- **Purpose:** First overlay scene rendered into texture by `qml6gloverlay`.
- **Important symbols/configuration:** Root `Item` uses `Scale` (`yScale: -1`) to vertically flip for GStreamer texture orientation; `GstGLQt6VideoItem` named `"inputVideoItem"` is overlay input binding target; rotating center text (`duration: 5000`); timer text increments every second.
- **Dependencies:** QtQuick 6 and GStreamer Qt6 GL video item QML type.
- **Integration role:** Consumes previous pipeline frame and composites animated text before passing downstream.
- **Risks/edge cases:** Missing `"inputVideoItem"` breaks C++ callback’s `g_object_set(overlay, "widget", ...)`; continuous animation/timer incur steady render updates.
- **Study notes:** Orientation correction is explicit per-overlay; this is a reusable pattern for QML-to-GL texture composition.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/overlay2.qml`
- **Purpose:** Second overlay stage variant to demonstrate stacked overlays with different animation/styling.
- **Important symbols/configuration:** Same flip and `"inputVideoItem"` contract as `overlay.qml`; rotation duration `10000` (slower); timer text positioned above rotating text with different colors (`styleColor: red`, `color: black`).
- **Dependencies:** Same as `overlay.qml`.
- **Integration role:** Second compositor layer in pipeline (`overlay2`) applied after first overlay.
- **Risks/edge cases:** Same object-name coupling risk; visual contrast choices may reduce readability depending on underlying frame colors.
- **Study notes:** Demonstrates that multiple `qml6gloverlay` elements can each load independent QML scenes from resource strings.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmloverlay/qmloverlay.qrc`
- **Purpose:** Qt resource manifest embedding all QML assets.
- **Important symbols/configuration:** Prefix `/`; includes `main.qml`, `overlay.qml`, `overlay2.qml`.
- **Dependencies:** Qt RCC preprocessing in Meson.
- **Integration role:** Enables runtime loads via `qrc:/main.qml` and `:/overlay*.qml` used in C++.
- **Risks/edge cases:** Any filename/path mismatch immediately causes runtime file-open failures.
- **Study notes:** This file is the single source of truth for resource availability in this example.

