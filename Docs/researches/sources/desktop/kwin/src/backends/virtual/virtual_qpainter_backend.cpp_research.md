# Research: sources/desktop/kwin/src/backends/virtual/virtual_qpainter_backend.cpp

Source group: `group-011244-9a58926f0c17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/backends/virtual/CMakeLists.txt`
- **Purpose**: Registers the virtual backend implementation units into `kwin` target.
- **Important symbols/config**: `target_sources(kwin PRIVATE ...)` lists five compilation units: backend core, EGL path, logging, output model, and QPainter path.
- **Dependencies/integration**: Build-time wiring only; ensures both GPU (`virtual_egl_backend.cpp`) and CPU (`virtual_qpainter_backend.cpp`) compositing paths are compiled.
- **Risks**: Source-list drift risk (new virtual backend files must be manually added here).

### `sources/desktop/kwin/src/backends/virtual/virtual_backend.cpp`
- **Purpose**: Core virtual output backend implementation; owns outputs and render device selection.
- **Important symbols/config**:
  - `findRenderDevice()` probes DRM devices and prefers `vgem` primary node when needed.
  - Env behavior: `CI` shortcut opens `/dev/dri/card1` under Linux when faux DRM support is absent.
  - `supportedCompositors()` enables OpenGL only if `m_renderDevice` exists; always enables QPainter.
  - Output lifecycle: `createOutput()`, `addOutput()`, `removeOutput()`, `setVirtualOutputs()`.
- **Dependencies**: `RenderDevice`, `DrmDevice`, libdrm (`drmGetDevices2`), virtual EGL/QPainter backends, `VirtualOutput`.
- **Integration role**: Central bridge between KWin output backend API and virtual-output creation/removal signaling (`outputAdded`, `outputRemoved`, `outputsQueried`).
- **Risks**:
  - `sceneEglDisplayObject()` unconditionally dereferences `m_renderDevice`; unsafe if no render device.
  - `setVirtualOutputs()` appends new outputs before removing old ones; transient duplication may affect observers.
  - `virtualOutputsSet(bool)` signal declared in header is not emitted here.
- **Study notes**: Compare call sites of `sceneEglDisplayObject()` and confirm whether null render-device paths are filtered before use.

### `sources/desktop/kwin/src/backends/virtual/virtual_backend.h`
- **Purpose**: Declares `VirtualBackend` API and per-output configuration struct.
- **Important symbols/config**:
  - `OutputInfo` carries runtime virtual-output metadata (size, scale, modes, EDID, connector/mst identifiers, orientation).
  - Backend interface overrides for compositor backends and virtual output management.
  - State: `QList<VirtualOutput *> m_outputs`, `std::unique_ptr<RenderDevice> m_renderDevice`.
- **Dependencies**: `OutputBackend`, `BackendOutput`, output model types (`OutputModeline`, `OutputTransform`), EGL display abstraction.
- **Integration role**: Contract consumed by virtual EGL/QPainter rendering backends and higher-level output management.
- **Risks**: Ownership semantics rely on `unref()` patterns from `BackendOutput`; auditing refcount expectations is important.

### `sources/desktop/kwin/src/backends/virtual/virtual_egl_backend.cpp`
- **Purpose**: OpenGL/EGL rendering path for virtual outputs.
- **Important symbols/config**:
  - `s_bufferAgeEnabled` from env `KWIN_USE_BUFFER_AGE` (disabled only when set to `"0"`).
  - `VirtualEglLayer::doBeginFrame()` creates/acquires `EglSwapchain` slot (XRGB8888) and starts `GLRenderTimeQuery`.
  - `doEndFrame()` ends timing, `glFlush()`, releases slot, updates damage journal.
  - `VirtualEglBackend::init()` initializes EGL/context, binds existing outputs, and listens for `outputAdded`.
- **Dependencies**: `EglBackend`, `EglSwapchain`, `GBM` allocator via DRM device, GL context/query utilities, `VirtualOutput`.
- **Integration role**: Provides output layers consumed by compositor for virtual outputs in GPU path.
- **Risks**:
  - Assumes `m_backend->renderDevice()` exists (`Q_ASSERT`); release builds need upstream guarantees.
  - Buffer-age behavior can alter repaint region correctness if damage tracking assumptions break.
- **Study notes**: Trace `supportedFormats()[DRM_FORMAT_XRGB8888]` source to verify modifier compatibility handling.

### `sources/desktop/kwin/src/backends/virtual/virtual_egl_backend.h`
- **Purpose**: Declarations for EGL backend and per-output EGL layer.
- **Important symbols/config**:
  - `VirtualEglLayer` overrides frame lifecycle, scanout format reporting, and buffer release.
  - Tracks swapchain/current slot/render-time query/damage journal.
  - `VirtualEglBackend` exposes `init()` and `compatibleOutputLayers()`, plus DRM device access.
- **Dependencies**: `OutputLayer`, `EglBackend`, `DamageJournal`, DRM format/modifier map types.
- **Integration role**: Type-level contract pairing virtual backend outputs with EGL renderer infrastructure.
- **Risks**: Lifetime coupling (`VirtualEglLayer` holds raw backend pointer); relies on backend outliving layers.

### `sources/desktop/kwin/src/backends/virtual/virtual_logging.cpp`
- **Purpose**: Defines logging category for virtual platform backend.
- **Important symbols/config**: `Q_LOGGING_CATEGORY(KWIN_VIRTUAL, "kwin_platform_virtual", QtWarningMsg)`.
- **Dependencies**: Qt logging framework.
- **Integration role**: Central category used by virtual backend warnings/debug output.
- **Risks**: Default threshold `QtWarningMsg` may hide lower-level diagnostics unless runtime rules override.

### `sources/desktop/kwin/src/backends/virtual/virtual_logging.h`
- **Purpose**: Declares external logging category symbol.
- **Important symbols/config**: `Q_DECLARE_LOGGING_CATEGORY(KWIN_VIRTUAL)`.
- **Dependencies**: `<QLoggingCategory>`.
- **Integration role**: Shared include for consistent category use across virtual backend units.
- **Risks**: None notable; standard Qt pattern.

### `sources/desktop/kwin/src/backends/virtual/virtual_output.cpp`
- **Purpose**: Virtual output object implementing presentation, mode/state changes, and synthetic vblank.
- **Important symbols/config**:
  - Constructor sets `Information` (name, EDID, capabilities, orientation, internal/mst flags) and unique identifier.
  - Uses `RenderLoop` + `SoftwareVsyncMonitor`; `present()` stores frame and arms monitor.
  - `init()` builds mode list; defaults to preferred 60Hz mode if none provided.
  - `applyChanges()` applies `OutputConfiguration` change set, including custom mode merging and fallback current-mode logic.
  - `vblank()` completes pending frame with `PresentationMode::VSync`.
- **Dependencies**: `BackendOutput` state model, `OutputConfiguration`, render loop, software vsync monitor, compositor pipeline frame types.
- **Integration role**: Endpoint object representing each virtual connector/output in KWin’s output graph.
- **Risks**:
  - `present()` ignores `layersToUpdate`; may limit multi-layer validation behavior.
  - Static identifier increment is process-global and non-persistent.
  - Complex mode mutation in `applyChanges()` is a regression-prone area.
- **Study notes**: Good target for tests around custom mode updates, current-mode preservation, and refresh-rate propagation.

### `sources/desktop/kwin/src/backends/virtual/virtual_output.h`
- **Purpose**: Declares `VirtualOutput` behavior and owned runtime components.
- **Important symbols/config**:
  - Overrides: `renderLoop()`, `testPresentation()`, `present()`, `applyChanges()`.
  - Layer attachment API: `setOutputLayer()` / `outputLayer()`.
  - Members include render loop, vsync monitor, pending frame, and output layer.
- **Dependencies**: `BackendOutput`, `OutputLayer`, `OutputFrame`, `VirtualBackend`.
- **Integration role**: Interface consumed by both virtual rendering backends to attach per-output layer implementations.
- **Risks**: Raw `VirtualBackend *m_backend` non-owning pointer requires strict parent/lifetime ordering.

### `sources/desktop/kwin/src/backends/virtual/virtual_qpainter_backend.cpp`
- **Purpose**: Software (QPainter) rendering path for virtual outputs.
- **Important symbols/config**:
  - `VirtualQPainterLayer::doBeginFrame()` allocates/acquires SHM-backed swapchain slot (XRGB8888) and starts CPU render timing.
  - `doEndFrame()` finalizes CPU render query and records it into `OutputFrame`.
  - `supportedDrmFormats()` reports `ARGB8888` linear modifier map for scanout compatibility metadata.
  - Backend constructor sets `ShmGraphicsBufferAllocator`, connects to `outputAdded`, and initializes existing outputs.
- **Dependencies**: `QPainterBackend`, `QPainterSwapchain`, SHM allocator, DRM format constants, `VirtualOutput`.
- **Integration role**: Fallback/always-available compositor path when OpenGL is unavailable.
- **Risks**:
  - Format mismatch potential (`doBeginFrame` XRGB8888 vs reported ARGB8888 support) should be validated.
  - No explicit damage tracking; always repaints infinite region.
- **Study notes**: Confirm if reported DRM formats are advisory only for this backend or used for hard compatibility checks.

### `sources/desktop/kwin/src/backends/virtual/virtual_qpainter_backend.h`
- **Purpose**: Declarations for QPainter virtual backend and layer.
- **Important symbols/config**:
  - `VirtualQPainterLayer` implements begin/end frame, scanout format reporting, and buffer release.
  - `VirtualQPainterBackend` exposes allocator access and output-layer compatibility list.
  - Holds `std::unique_ptr<GraphicsBufferAllocator>`.
- **Dependencies**: `OutputLayer`, `QPainterBackend`, render backend timing/query types.
- **Integration role**: Type contract enabling software-rendered virtual outputs in compositor backend selection.
- **Risks**: Same lifetime coupling pattern as EGL path (raw backend pointer in layer).

