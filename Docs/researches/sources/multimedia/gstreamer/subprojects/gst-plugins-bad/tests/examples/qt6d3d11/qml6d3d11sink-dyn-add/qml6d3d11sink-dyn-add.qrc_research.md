# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qt6d3d11/qml6d3d11sink-dyn-add/qml6d3d11sink-dyn-add.qrc

Source group: `group-024668-f54c97da3bad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qt6d3d11/qml6d3d11sink-dyn-add/meson.build`

- **Purpose**: Defines a non-installed Qt6 + GStreamer example executable that demonstrates dynamic addition of `qml6d3d11sink`.
- **Important symbols/config**:
  - `qt6_mod.preprocess(qresources: 'qml6d3d11sink-dyn-add.qrc')`: compiles QML resource bundle into the target.
  - `executable('qml6d3d11sink-dyn-add', ...)` with `override_options : ['cpp_std=c++17']`.
  - Uses shared project args: `gst_plugins_bad_args`, `configinc`.
  - `install: false` indicates test/example-only artifact.
- **Dependencies**:
  - `gst_dep` for GStreamer core.
  - `qt6_example_deps` for Qt6 example runtime/build linkage.
- **Integration role**: Build glue tying C++ entrypoint + embedded QML resource into a runnable test under `gst-plugins-bad` examples.
- **Risks**:
  - Hidden dependency on upstream Meson variables (`qt6_mod`, `gst_dep`, etc.); fails if parent scope changes.
  - C++17 requirement may mismatch older toolchains.
- **Study notes**:
  - Resource preprocessing is essential because C++ loads QML via `qrc:/...`.
  - This target is intentionally excluded from install/package paths.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qt6d3d11/qml6d3d11sink-dyn-add/qml6d3d11sink-dyn-add.cpp`

- **Purpose**: Runs a Qt Quick app and a GStreamer pipeline, then dynamically adds a `qml6d3d11sink` branch to a live `tee` after 5 seconds.
- **Important symbols/config**:
  - `run_application(...)`: creates `QGuiApplication`, loads QML, starts pipeline, schedules dynamic sink insertion via `QTimer::singleShot`.
  - `QQuickWindow::setGraphicsApi(QSGRendererInterface::Direct3D11)`: forces D3D11 scene graph backend.
  - Pipeline string:  
    `d3d11testsrc ! video/x-raw(memory:D3D11Memory),format=RGBA ! tee name=t allow-not-linked=true ! queue ! fakesink sync=true`
  - Preload step:
    - `gst_element_factory_make("qml6d3d11sink", nullptr); gst_object_unref(sink);`
    - Comment explains this registers `GstD3D11Qt6VideoItem` before QML load.
  - Dynamic branch logic:
    - `gst_bin_get_by_name(..., "t")`
    - create `queue` + `qml6d3d11sink`
    - set `widget` property to QML `videoItem`
    - add to bin, sync state, link `tee -> queue -> sink`.
- **Dependencies**:
  - Qt: `QGuiApplication`, `QQmlApplicationEngine`, `QQuickWindow`, `QQuickItem`, `QTimer`.
  - GStreamer: pipeline lifecycle, element factory, bin ops, linking/state APIs.
  - QML type provided by plugin: `org.freedesktop.gstreamer.Qt6D3D11VideoItem`.
- **Integration role**: Core runtime demonstration of Qt6 D3D11 video item interop and live pipeline topology mutation.
- **Risks**:
  - No explicit null checks for `rootObjects().first()`, `tee`, `queue`, `sink`, or `videoItem`; crash risk on setup failures.
  - `gst_object_unref(tee)` occurs only inside timer lambda; if callback never runs, reference may leak.
  - Dynamic linking/state sync return values are not validated.
  - Platform specificity: D3D11 path is Windows-centric.
- **Study notes**:
  - `allow-not-linked=true` on `tee` is key to safe startup before dynamic branch insertion.
  - Ordering dependency (plugin preload before QML engine load) is a critical behavior contract.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qt6d3d11/qml6d3d11sink-dyn-add/qml6d3d11sink-dyn-add.qml`

- **Purpose**: Defines the Qt UI containing the `GstD3D11Qt6VideoItem` target and a transient overlay rectangle.
- **Important symbols/config**:
  - Imports `org.freedesktop.gstreamer.Qt6D3D11VideoItem 1.0`.
  - `GstD3D11Qt6VideoItem { objectName: "videoItem" ... }` is the object found from C++ and bound to sink `widget`.
  - Overlay `Rectangle` with `MouseArea` + `Timer` adjusts opacity after hover-triggered timeout.
- **Dependencies**:
  - QtQuick, Controls, Dialogs, Window modules.
  - GStreamer Qt6 D3D11 QML plugin type registration.
- **Integration role**: Provides the UI object graph C++ depends on for sink rendering target lookup and user-visible output area.
- **Risks**:
  - `QtQuick.Dialogs` is imported but unused in this file.
  - If plugin registration fails, QML type load will fail at startup.
- **Study notes**:
  - `objectName: "videoItem"` is a strict coupling point with C++ `findChild`.
  - Visual overlay behavior is independent of pipeline logic; mainly UI feedback/demo.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qt6d3d11/qml6d3d11sink-dyn-add/qml6d3d11sink-dyn-add.qrc`

- **Purpose**: Embeds the QML file into Qt resource system for runtime `qrc:/` loading.
- **Important symbols/config**:
  - `<qresource prefix="/">` with `<file>qml6d3d11sink-dyn-add.qml</file>`.
- **Dependencies**:
  - Consumed by Meson `qt6_mod.preprocess(...)`.
  - Referenced by C++ URL `qrc:/qml6d3d11sink-dyn-add.qml`.
- **Integration role**: Ensures QML is packaged into executable, removing external file-path dependency.
- **Risks**:
  - Resource path/name mismatch would break `engine.load(...)`.
- **Study notes**:
  - Minimal single-file resource manifest; straightforward but path-sensitive contract with C++ loader.

