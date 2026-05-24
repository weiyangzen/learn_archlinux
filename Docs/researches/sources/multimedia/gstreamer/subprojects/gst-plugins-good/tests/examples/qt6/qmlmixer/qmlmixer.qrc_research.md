# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/qmlmixer.qrc

Source group: `group-025086-dac6aff98d86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/main.cpp`
- **Purpose:** Qt6 + GStreamer integration example that composes two GL video test sources inside a QML scene (`qml6glmixer`) and displays final output via `qml6glsink`.
- **Important symbols/config:**
  - `SetPlaying : QRunnable` defers `gst_element_set_state(..., GST_STATE_PLAYING)` to `QQuickWindow::BeforeSynchronizingStage`, aligning pipeline start with Qt render lifecycle.
  - `on_mixer_scene_initialized(...)` retrieves mixer `"root-item"` and binds mixer pads `sink_0`/`sink_1` `"widget"` props to QML items `inputVideoItem0`/`inputVideoItem1`.
  - Pipeline elements: `videotestsrc` x2, `capsfilter` (`video/x-raw,format=YV12`), `glupload` x2, `qml6glmixer`, `qml6glsink`.
  - `QQuickWindow::setGraphicsApi(QSGRendererInterface::OpenGL)` forces OpenGL scenegraph backend.
  - Mixer scene loaded from resource `:/mixer.qml` and passed via mixer property `"qml-scene"`.
- **Dependencies:** Qt6 (`QGuiApplication`, `QQmlApplicationEngine`, QQuick types), GStreamer core + GL/QML plugins (`qml6glmixer`, `qml6glsink`, `glupload`), resource system (`qrc`).
- **Integration role:** Runtime bridge layer that wires C++ pipeline objects to QML visual nodes by objectName; validates plugin/QML item registration order (mixer created before loading QML).
- **Risks/edge cases:**
  - Limited assertions (`g_assert`) only cover some elements; missing null checks for `capsfilter`, `src1`, `glupload1`, `engine.rootObjects()`.
  - Assumes QML object names exist and mixer pad names remain stable.
  - `overlay_scene.data()` lifetime depends on immediate property consumption; works here but is an implicit contract.
  - Debug prints of qrc tree and raw QML content are noisy for production.
- **Study notes:** Good reference for render-thread-safe startup and bidirectional Qt/QML ↔ GStreamer GL item binding using `"widget"` properties and mixer scene callbacks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/main.qml`
- **Purpose:** Top-level display window hosting the final mixed video sink target.
- **Important symbols/config:**
  - Imports `org.freedesktop.gstreamer.Qt6GLVideoItem 1.0`.
  - `GstGLQt6VideoItem { objectName: "videoItem" }` is the sink binding target from C++ (`g_object_set(sink, "widget", videoItem)`).
  - Simple overlay `Text` (“qmlglsink text”) demonstrates UI compositing atop video.
- **Dependencies:** QtQuick/Controls/Dialogs/Window modules + GStreamer Qt6 GL video item plugin.
- **Integration role:** Primary render surface consumed by `qml6glsink`; objectName is part of hardwired C++ lookup contract.
- **Risks/edge cases:** Unused imports (`Controls`, `Dialogs`) add noise; hardcoded size/position; failure if plugin import unavailable.
- **Study notes:** Minimal pattern for binding `qml6glsink` output into QML with additional Qt Quick overlay content.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/meson.build`
- **Purpose:** Build recipe for the `qml6glmixer` example executable.
- **Important symbols/config:**
  - `qt6_mod.preprocess(qresources : 'qmlmixer.qrc')` embeds QML files into binary.
  - `executable('qml6glmixer', ...)` with dependencies `[gst_dep, qt6qml_example_deps]`.
  - `override_options : ['cpp_std=c++17']`, `c_args : gst_plugins_good_args`, `install: false`.
- **Dependencies:** Meson Qt6 module, GStreamer dependency objects defined elsewhere in parent build.
- **Integration role:** Ensures runtime resource availability (`qrc:/main.qml`, `:/mixer.qml`) and links Qt/GStreamer stacks needed by `main.cpp`.
- **Risks/edge cases:** Hidden reliance on externally defined variables (`qt6_mod`, `gst_dep`, `qt6qml_example_deps`, `configinc`); if parent config changes, this target breaks.
- **Study notes:** Example-only target (non-installed) meant for test/demo runs inside gst-plugins-good tree.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/mixer.qml`
- **Purpose:** Offscreen mixer scene consumed by `qml6glmixer`; combines two input video textures plus animated Qt Quick overlays.
- **Important symbols/config:**
  - Root `Item` applies `Scale { yScale: -1 }` to flip vertically for GStreamer texture orientation expectations.
  - Two `GstGLQt6VideoItem`s with object names `inputVideoItem0` and `inputVideoItem1` mapped from C++ pad widgets.
  - Center `Text` with `RotationAnimator` (infinite 5s rotation) and timer-driven elapsed-time text.
- **Dependencies:** QtQuick + GStreamer Qt6 GL video item import.
- **Integration role:** Defines compositor layout/overlay content injected into mixer via property `"qml-scene"` and initialized callback.
- **Risks/edge cases:** Strong coupling to exact object names used in C++; orientation fix is backend-specific; continuous animation/timer introduce per-frame/per-second UI work.
- **Study notes:** Demonstrates that mixer scene can be fully dynamic QML (animation + timers), not just static layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/qt6/qmlmixer/qmlmixer.qrc`
- **Purpose:** Qt resource manifest embedding `main.qml` and `mixer.qml`.
- **Important symbols/config:** `<qresource prefix="/">` exposes paths as `qrc:/main.qml` and `:/mixer.qml`, matching C++ loaders.
- **Dependencies:** Qt resource compiler path via Meson `qt6_mod.preprocess`.
- **Integration role:** Removes filesystem dependency for QML loading in example runtime.
- **Risks/edge cases:** Path mismatches between qrc entries and C++ literals would fail at runtime; no fallback external file loading.
- **Study notes:** Central linkage point between build system and runtime QML lookup conventions.

