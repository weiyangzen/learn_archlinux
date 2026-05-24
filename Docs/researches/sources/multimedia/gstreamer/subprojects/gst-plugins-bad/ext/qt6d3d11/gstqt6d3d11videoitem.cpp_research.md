# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/qt6d3d11/gstqt6d3d11videoitem.cpp

Source group: `group-024309-a44d2a7053cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstqml6d3d11sink.cpp`
- **Purpose**: Implements `qml6d3d11sink` (`GstVideoSink`) that feeds video frames into a Qt6 `QQuickItem` (`GstQt6D3D11VideoItem`) using D3D11-backed buffers.
- **Important symbols/config**:
  - Pad template accepts both `GST_CAPS_FEATURE_MEMORY_D3D11_MEMORY` and system-memory video caps.
  - Properties: `widget` (pointer to QQuickItem wrapper), `force-aspect-ratio` (default `TRUE`).
  - Core lifecycle: `start/stop`, `set_caps`, `prepare`, `show_frame`, `propose_allocation`, `query`, `set_context`.
  - Private state: `device`, `adapter_luid`, `pool`, `prepared_buffer`, `GstVideoInfo`, recursive mutex.
- **Dependencies**: GStreamer core/video/base sink APIs, D3D11 helpers (`gstd3d11`), Qt-facing proxy class (`GstQt6D3D11VideoItemProxy`), C++ threading primitives.
- **Integration role**:
  - Bridges pipeline buffers to UI via proxy calls: `SetCaps`, `SetBuffer`, `SetForceAspectRatio`, `AdapterLuid`.
  - Negotiates D3D11 context/device from Qt adapter LUID.
  - Chooses buffer handling path: direct ref for same device/GPU, otherwise system-memory copy into sink-owned D3D11 pool.
  - Implements `GstNavigation` forwarding upstream input/navigation events.
- **Risks / gotchas**:
  - `widget` is required; missing widget hard-fails rendering paths.
  - `prepare` assumes valid memory layout and only inspects first memory for D3D11 type.
  - `do_gpu_copy()` exists but is not used in `prepare`; possible stale/unused path.
  - Cross-thread interactions rely on lock discipline + proxy validity; misuse can race with item teardown.
- **Study notes**:
  - Read with `gstqt6d3d11videoitem.cpp` to understand end-to-end frame handoff.
  - Focus on `set_context` + `start` adapter LUID flow to understand multi-GPU behavior.
  - Track state transition cleanup (`PAUSED->READY`, `stop`) for leak/stale-frame prevention.

## `gstqml6d3d11sink.h`
- **Purpose**: Declares final GObject type `GstQml6D3D11Sink`.
- **Important symbols/config**:
  - `GST_TYPE_QML6_D3D11_SINK`.
  - `G_DECLARE_FINAL_TYPE(..., GstVideoSink)`.
- **Dependencies**: `gst/gst.h`, `gst/video/video.h`.
- **Integration role**: Public type surface used by plugin registration (`plugin.cpp`) and users constructing sink element.
- **Risks**: Minimal; header is thin and stable.
- **Study notes**: Main behavior is entirely in `.cpp`; this file mainly anchors ABI/type identity.

## `gstqsg6d3d11node.cpp`
- **Purpose**: Implements scene-graph texture node that converts/copies incoming GStreamer D3D11 buffers into a Qt `QSGTexture` for rendering.
- **Important symbols/config**:
  - Class `GstQSG6D3D11Node` owns `QSGSimpleTextureNode` texture and provides `QSGTextureProvider::texture()`.
  - `resize()` allocates a D3D11 pool with shared keyed mutex texture flags and creates Qt-native texture via `QNativeInterface::QSGD3D11Texture::fromNative`.
  - `SetCaps()` updates input format info and resets converter/cache.
  - `SetBuffer()` handles:
    - Device switch detection/reset.
    - Fast RGBA copy (`CopySubresourceRegion`) or converter path (`gst_d3d11_converter_convert_buffer_unlocked`).
    - Clear-to-black when buffer becomes null.
- **Dependencies**: Qt Quick scene graph + native D3D11 texture API, GStreamer D3D11 memory/pool/converter APIs, WRL COM helpers.
- **Integration role**: Rendering-thread endpoint that materializes sink-fed buffers into the actual on-screen texture.
- **Risks / gotchas**:
  - Explicit render-thread expectation (`SetCaps`/`SetBuffer` comments); wrong-thread calls are unsafe.
  - Shared-handle wrapping logic is sensitive to D3D11 resource compatibility.
  - Frequent resize/device churn can trigger pool/converter reallocations.
- **Study notes**:
  - Pair with `onBeforeRendering()` in video item to see when this node receives updates.
  - Understand `backbuffer_` vs `sharable_`: Qt texture target vs wrapped shared resource for conversion/copy target.

## `gstqsg6d3d11node.h`
- **Purpose**: Declares render node class used by the video item.
- **Important symbols/config**:
  - Public API: constructor/destructor, `texture()`, `SetCaps`, `SetBuffer`.
  - Private helpers: `resize`, `mapTexture`, `unmapTexture`.
  - Core members: `qt_device_`, current input `device_`, `pool_`, `conv_`, `buffer_`, `backbuffer_`, `sharable_`, video infos/frames.
- **Dependencies**: Qt Quick SG classes + GStreamer D3D11/video.
- **Integration role**: Type contract between `GstQt6D3D11VideoItem` and rendering implementation.
- **Risks**: Lifetime coupling with `QQuickWindow` and D3D11 resources requires strict destruction ordering.
- **Study notes**: Use with `.cpp`; field naming clearly maps to copy/convert pipeline stages.

## `gstqt6d3d11videoitem.cpp`
- **Purpose**: Implements Qt Quick item + proxy used by sink to deliver frames and by UI to forward input/navigation events into GStreamer.
- **Important symbols/config**:
  - `GstQt6D3D11VideoItemProxy`: thread-safe indirection (`SetSink/SetCaps/SetBuffer/...`) with invalidation on item destruction.
  - `GstQt6D3D11VideoItem`: `QQuickItem` with `ItemHasContents`, mouse/hover/touch enabled.
  - Scene graph lifecycle:
    - `handleWindowChanged` hooks sync/invalidation.
    - `onBeforeSynchronizing` acquires Qt D3D11 device + adapter LUID.
    - `updatePaintNode` creates/updates `GstQSG6D3D11Node` and aspect-ratio rect.
    - `onBeforeRendering` pushes latest caps/buffer to node and updates PAR rectangle.
  - Navigation mapping: hover/mouse/touch/wheel translated into `gst_navigation_event_*`.
- **Dependencies**: Qt Quick input/render lifecycle APIs, GStreamer video/navigation APIs, D3D11 wrapper device utilities.
- **Integration role**:
  - UI-side anchor that sink targets through `widget` property.
  - Maintains aspect-ratio/display geometry and coordinate remapping from item-space to stream-space.
  - Connects user interaction to upstream pipeline/navigation handlers.
- **Risks / gotchas**:
  - Heavy lock usage around UI/event/render state; must avoid deadlocks with Qt signal timing.
  - Depends on `Direct3D11` renderer backend; other Qt graphics APIs log warning and no rendering path.
  - Some header-declared methods (`clearResource`, etc.) are not implemented here (likely legacy declarations).
- **Study notes**:
  - Follow `AdapterLuid()` usage chain into sink start/context handling.
  - Input-event path is crucial for interactive sinks (e.g., overlays, embedded UIs).

## `gstqt6d3d11videoitem.h`
- **Purpose**: Declares QML-facing video item and its proxy.
- **Important symbols/config**:
  - Both classes use `Q_OBJECT` and `QML_ELEMENT`.
  - Proxy offers synchronized forwarding and safe nulling.
  - Item overrides paint node and input handlers; stores sink weak-ref, caps/buffer, D3D11 Qt device, node pointer.
- **Dependencies**: Qt Quick, GStreamer video/D3D11, STL mutex, node header.
- **Integration role**: Public C++/QML interface consumed by app-side QML and sink-side property binding.
- **Risks**:
  - Raw pointers (`node_`, `window_`) + external lifecycle demand careful invalidation (handled in cpp, but fragile if extended).
- **Study notes**: Header reveals responsibilities split: proxy for cross-thread safety, item for rendering and navigation.

## `meson.build`
- **Purpose**: Build definition for `qt6d3d11` plugin shared library.
- **Important symbols/config**:
  - Sources/headers lists, doc source registration into `plugin_sources`.
  - Qt MOC preprocessing on `gstqsg6d3d11node.h` and `gstqt6d3d11videoitem.h`.
  - Feature gates: `qt6d3d11` option, `gstd3d11_dep`, Qt tools (`moc/uic/rcc`), Qt modules (`Core/Gui/Qml/Quick`).
  - Library target `gstqt6d3d11` with `-DGST_USE_UNSTABLE_API`, C++17, installed into plugin dir.
- **Dependencies**: `gst_dep`, `gstvideo_dep`, `gstd3d11_dep`, `qt6qml_dep`, Meson `qt6` module.
- **Integration role**: Ensures plugin is only built when D3D11 + Qt6 toolchain is fully available; exports resulting plugin into GStreamer plugin set.
- **Risks**:
  - Platform/backend specificity can silently `subdir_done()` when optional deps missing.
  - Uses unstable GStreamer API macro, implying potential upgrade churn.
- **Study notes**: Check project options `qt-method` / `qt6d3d11` when diagnosing missing plugin builds.

## `plugin.cpp`
- **Purpose**: GStreamer plugin entry point registering the sink element.
- **Important symbols/config**:
  - Global debug category `gst_qt6_d3d11_debug`.
  - `plugin_init()` registers `"qml6d3d11sink"` with type `GST_TYPE_QML6_D3D11_SINK`.
  - `GST_PLUGIN_DEFINE` metadata: plugin name `qt6d3d11`, description “Qt6 Direct3D11 plugin”.
- **Dependencies**: GStreamer plugin API, sink header/type.
- **Integration role**: Makes the sink discoverable at runtime via plugin loading/registry.
- **Risks**: Minimal; registration failure would make element unavailable.
- **Study notes**: Runtime verification path is `gst-inspect-1.0 qml6d3d11sink` once plugin is built and installed.

