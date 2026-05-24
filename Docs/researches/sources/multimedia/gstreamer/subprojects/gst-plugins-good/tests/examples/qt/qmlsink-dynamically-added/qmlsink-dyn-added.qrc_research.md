# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/qmlsink-dyn-added.qrc

Source group: `group-025081-b4e3e0271aaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/.gitignore`
- **Purpose:** Keeps local/Qt-generated artifacts out of VCS for this example app.
- **Important entries:** `deployment.pri`, `play` (built binary from qmake flow), `qrc_qmlsink.cpp` (Qt resource compiler output), `*.o`.
- **Dependencies/config impact:** Tied to qmake/Qt build outputs; no runtime effect.
- **Integration role:** Prevents noisy diffs in example/test subtree.
- **Risks:** If build system output names change, new artifacts may leak into commits.
- **Study notes:** Confirms this directory supports both Meson and qmake workflows.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/main.cpp`
- **Purpose:** Demonstrates dynamically attaching a `qmlglsink` branch to a running GL-heavy GStreamer pipeline and binding it to a QML `GstGLVideoItem`.
- **Important symbols/configuration:**  
  - `on_sync_bus_message`: intercepts `GST_MESSAGE_HAVE_CONTEXT`, forwards `GST_GL_DISPLAY_CONTEXT_TYPE` to pipeline via `gst_element_set_context`.  
  - `connect_tee`: links `tee -> queue` when dynamically adding a branch.  
  - `connect_qmlglsink`: creates `queue` + `qmlglsink`, adds to pipeline, sets `widget` property to QML item, transitions sink state (`PAUSED` then `PLAYING`), then links into tee.  
  - `gst_parse_launch(...)`: complex GL pipeline ending in `tee name=t` with one always-on `fakesink` branch; QML branch added later via `QTimer::singleShot(5000, ...)`.
- **Dependencies:** Qt (`QGuiApplication`, QML engine, QQuickWindow/Item, `QTimer`), GStreamer core + GL (`gst/gst.h`, `gst/gl/gl.h`), runtime availability of `qmlglsink` plugin and multiple GL elements.
- **Integration role:** Validates context propagation and late-attach behavior for Qt scene integration in `gst-plugins-good` examples/tests.
- **Risks:**  
  - Minimal error handling for `gst_element_link`, `gst_bin_add`, `engine.rootObjects()`.  
  - Hardcoded 5s attach delay can be timing-sensitive in CI/slow systems.  
  - Requires GL-capable environment and correct plugin installation; failures are mostly assert/crash style (`g_assert`).
- **Study notes:** Key pattern is “load `qmlglsink` plugin before loading QML” so `org.freedesktop.gstreamer.GLVideoItem` type is registered.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/main.qml`
- **Purpose:** Provides a simple Qt Quick window hosting `GstGLVideoItem` target for `qmlglsink`.
- **Important symbols/configuration:**  
  - Imports `org.freedesktop.gstreamer.GLVideoItem 1.0`.  
  - `GstGLVideoItem { objectName: "videoItem" }` is lookup key used by C++ (`findChild`) for sink binding.  
  - Full-window video item plus translucent rectangle overlay with hover/timer fade behavior.
- **Dependencies:** QtQuick modules + GStreamer GLVideoItem QML module (registered by plugin load path).
- **Integration role:** UI endpoint for the dynamically-added sink; object naming contract is critical.
- **Risks:** If module import fails or `objectName` changes, C++ `g_assert(videoItem)` aborts.
- **Study notes:** Overlay UI is decorative; media path depends entirely on C++ linking `qmlglsink` `widget` property to this item.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/meson.build`
- **Purpose:** Meson build definition for the example binary.
- **Important symbols/configuration:**  
  - `sources = ['main.cpp']`  
  - `qt5_mod.preprocess(qresources : 'qmlsink-dyn-added.qrc')` embeds QML.  
  - `executable('qmlsink-dynamically-added', ..., dependencies : [gst_dep, gstgl_dep, qt5qml_example_deps], override_options : ['cpp_std=c++11'])`.
- **Dependencies:** GStreamer core + GL + Qt example dependency bundle from parent build.
- **Integration role:** Hooks this sample into gst-plugins-good test/examples build graph.
- **Risks:** Assumes Qt5 and dependency variables are correctly defined by parent Meson files.
- **Study notes:** Explicit `gstgl_dep` here aligns with GL-heavy codepath.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/play.pro`
- **Purpose:** qmake project alternative to build/run example outside Meson.
- **Important symbols/configuration:**  
  - `QT += qml quick widgets`  
  - `CONFIG += link_pkgconfig debug` with `PKGCONFIG = gstreamer-1.0 gstreamer-video-1.0`  
  - `DEFINES += GST_USE_UNSTABLE_API`  
  - `RESOURCES += qmlsink-dyn-added.qrc`
- **Dependencies:** Qt qmake toolchain + pkg-config GStreamer packages.
- **Integration role:** Developer convenience path (not primary Meson path).
- **Risks:** `PKGCONFIG` lists `gstreamer-video-1.0` but not explicit `gstreamer-gl-1.0`; may rely on environment/transitive linkage and can fail on stricter setups.
- **Study notes:** Presence of both Meson and qmake files indicates mixed legacy/current build support.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt/qmlsink-dynamically-added/qmlsink-dyn-added.qrc`
- **Purpose:** Qt resource manifest embedding `main.qml` into binary.
- **Important symbols/configuration:** `<qresource prefix="/"> <file>main.qml</file>`.
- **Dependencies:** Qt resource compiler (`rcc`), consumed by both Meson preprocessing and qmake.
- **Integration role:** Enables `engine.load("qrc:/main.qml")` in C++ without filesystem dependency.
- **Risks:** Resource path mismatch would break startup at runtime.
- **Study notes:** Single-file resource bundle keeps sample self-contained and portable.

