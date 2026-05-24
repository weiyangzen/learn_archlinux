# Research: sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/hellominimalcrossgfxtriangle.qrc

Source group: `group-017290-89d91e190c6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test executable (`hellominimalcrossgfxtriangle`) and embeds precompiled shader binaries as resources.
- **Important symbols/configuration**: `qt_internal_add_manual_test`, `Qt::Gui`, `Qt::GuiPrivate`, `QT_RESOURCE_ALIAS`, `qt_internal_add_resource`, resource prefix `/`.
- **Dependencies**: Qt internal CMake APIs, Qt GUI/private GUI modules, shared shader files `../shared/color.vert.qsb` and `../shared/color.frag.qsb`.
- **Integration role**: CMake-side build path for this test app in QtBase’s manual RHI test suite.
- **Risks**: Hard-coded relative shader paths; if shared shader artifacts are missing/unbuilt, runtime shader loading in app will fail.
- **Study notes**: Mirrors qmake `.pro` + `.qrc` setup; useful for understanding Qt’s dual build-system maintenance during transition.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/hellominimalcrossgfxtriangle.pro`
- **Purpose**: qmake project definition for the same manual test application.
- **Important symbols/configuration**: `TEMPLATE = app`, `CONFIG += console`, `QT += gui-private`, `SOURCES`, `HEADERS`, `RESOURCES`.
- **Dependencies**: qmake toolchain, Qt GUI private APIs, qrc file.
- **Integration role**: Legacy/parallel build entry for environments still using qmake.
- **Risks**: Must stay consistent with CMake file list and resource list to avoid drift.
- **Study notes**: Confirms this sample intentionally depends on private Qt GUI APIs (`gui-private`), not just public `QtGui`.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/hellominimalcrossgfxtriangle.qrc`
- **Purpose**: Packages shader binaries into Qt resources under stable aliases.
- **Important symbols/configuration**: `<file alias="color.vert.qsb">`, `<file alias="color.frag.qsb">`.
- **Dependencies**: Shared compiled shader files in `../shared/`.
- **Integration role**: Provides the `:/color.vert.qsb` and `:/color.frag.qsb` paths consumed by `HelloWindow::getShader`.
- **Risks**: Alias/path mismatch breaks shader loading and triggers fatal startup errors.
- **Study notes**: Resource aliases decouple runtime lookup names from on-disk relative locations.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/hellowindow.cpp`
- **Purpose**: Implements sample rendering logic: one rotating, opacity-animated triangle using QRhi with shared shader pipeline.
- **Important symbols/configuration**:  
  - `vertexData` layout: position (`float2`) + color (`float3`).  
  - `getShader()` loads serialized `QShader` from resource.  
  - `customInit()` creates vertex buffer, uniform buffer (68 bytes), SRB, graphics pipeline, blend state, vertex input layout, shader stages.  
  - `customRender()` uploads static vertex data once, updates MVP + opacity each frame, records draw pass (`draw(3)`).
- **Dependencies**: `Window` base class resources (`m_rhi`, `m_sc`, `m_rp`, `m_proj`), Qt RHI classes, resource shaders.
- **Integration role**: Backend-agnostic draw implementation plugged into the generic frame loop from `Window`.
- **Risks**:  
  - Uniform buffer size/offset contract (64-byte matrix + 4-byte float) must match shader expectations exactly.  
  - Shader load failure is fatal (`qFatal`), so resource packaging is mandatory.  
  - `m_ps->create()` return value not checked; errors surface indirectly.
- **Study notes**: Good minimal example of “same render code across APIs” with only backend choice externalized.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/hellowindow.h`
- **Purpose**: Declares `HelloWindow`, a `Window` subclass implementing custom RHI initialization/rendering.
- **Important symbols/configuration**: Overrides `customInit()` and `customRender()`, owns RHI resources (`m_vbuf`, `m_ubuf`, `m_srb`, `m_ps`), animation state (`m_rotation`, `m_opacity`, `m_opacityDir`).
- **Dependencies**: Inherits from `Window`; uses `QShader`, `QRhi*` classes.
- **Integration role**: Specializes generic window/render lifecycle with sample-specific pipeline and draw logic.
- **Risks**: State variables are frame-driven; behavior tied to continuous update cadence from base class.
- **Study notes**: Resource ownership via `std::unique_ptr` keeps teardown aligned with base-class destruction ordering.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/main.cpp`
- **Purpose**: Application entry point selecting graphics backend at runtime, configuring surface/Vulkan instance, launching `HelloWindow`.
- **Important symbols/configuration**:  
  - `graphicsApiName()` mapping for logs/title.  
  - Default backend by platform/config macros (`D3D11` on Windows, else Metal/Vulkan/OpenGL).  
  - CLI overrides: `--null`, `--opengl`, `--vulkan`, `--d3d11`, `--d3d12`, `--metal`.  
  - Default `QSurfaceFormat` depth/stencil (24/8).  
  - Vulkan setup with validation layer and preferred instance extensions; fallback to OpenGL if creation fails.
- **Dependencies**: Qt GUI app stack, QRhi enums/init params, optional Vulkan support.
- **Integration role**: Runtime backend policy and lifecycle glue around the rendering window.
- **Risks**:  
  - CLI options are applied sequentially; if multiple are passed, last matching assignment wins implicitly.  
  - Vulkan validation layer may be unavailable; code handles by fallback.  
  - Explicit swapchain release after `app.exec()` is required for clean teardown timing.
- **Study notes**: Demonstrates robust shutdown edge case (`PlatformSurfaceAboutToBeDestroyed` may not be delivered on app quit path).

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/window.cpp`
- **Purpose**: Provides backend-agnostic window/render loop and swapchain lifecycle management for QRhi.
- **Important symbols/configuration**:  
  - Constructor maps `QRhi::Implementation` to `QWindow` surface type.  
  - `exposeEvent()` drives init/start/paused-state transitions and immediate resize redraw.  
  - `event()` handles `UpdateRequest` and `PlatformSurfaceAboutToBeDestroyed`.  
  - `init()` creates backend-specific `QRhi` with debug markers and backend init params, then swapchain/depth/rp objects.  
  - `resizeSwapChain()` updates projection using `clipSpaceCorrMatrix()` + perspective.  
  - `render()` handles resize/out-of-date recovery, frame begin/end, and continuous `requestUpdate()` scheduling.
- **Dependencies**: Qt window/event system, platform-configured QRhi backends (OpenGL/Vulkan/D3D11/D3D12/Metal/Null), subclass hooks (`customInit/customRender`).
- **Integration role**: Core infrastructure reused by sample-specific subclasses like `HelloWindow`.
- **Risks**:  
  - Backend creation depends on compile-time feature flags and platform availability; missing support leads to fatal init failure.  
  - Resize handling depends on `surfacePixelSize()` (correctly) but can still fail if swapchain recreation repeatedly fails.  
  - Continuous update loop can consume resources if left running while exposed (expected for real-time sample).
- **Study notes**: Encapsulates many Qt RHI best practices: surface-lifetime teardown timing, swapchain out-of-date retry, and frame pacing through `requestUpdate()`.

### `sources/desktop/qtbase/tests/manual/rhi/hellominimalcrossgfxtriangle/window.h`
- **Purpose**: Declares the reusable QRhi-based `Window` base class.
- **Important symbols/configuration**:  
  - Public `releaseSwapChain()`.  
  - Protected extension points `customInit()` / `customRender()`.  
  - Owned core resources: optional `m_fallbackSurface` (OpenGL), `m_rhi`, `m_sc`, `m_ds`, `m_rp`.  
  - State flags: `m_hasSwapChain`, `m_running`, `m_notExposed`, `m_newlyExposed`.
- **Dependencies**: `QWindow`, `QOffscreenSurface`, `rhi/qrhi.h`.
- **Integration role**: Base abstraction separating platform/backend lifecycle from demo rendering content.
- **Risks**: Correct destruction ordering is critical and explicitly documented in comments.
- **Study notes**: Header comments capture subtle lifetime constraints that are easy to miss when writing custom QRhi window classes.

