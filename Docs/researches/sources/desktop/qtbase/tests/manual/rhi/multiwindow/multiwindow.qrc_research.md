# Research: sources/desktop/qtbase/tests/manual/rhi/multiwindow/multiwindow.qrc

Source group: `group-017298-faacd5a9e146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/multiwindow/CMakeLists.txt`
- **Purpose**: Defines the `multiwindow` manual RHI test binary in Qt’s CMake build path.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(multiwindow ...)` registers a GUI manual test.
  - Links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets` (private GUI API is intentionally used).
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` maps shared shader artifacts to in-app resource names.
  - `qt_internal_add_resource(...)` embeds `color.vert.qsb` and `color.frag.qsb` under `/`.
- **Dependencies**: Qt internal test macros + precompiled shader binaries from `../shared/`.
- **Integration role**: CMake-side equivalent of `.pro/.qrc` setup; ensures runtime shader lookup via `:/color.*.qsb` succeeds.
- **Risks**:
  - Build/runtime break if shared shader files are missing or not generated.
  - Reliance on `GuiPrivate` can be sensitive to internal API changes.
- **Study notes**: Compare with qmake files (`multiwindow.pro`/`multiwindow.qrc`) to understand dual build-system maintenance.

## `sources/desktop/qtbase/tests/manual/rhi/multiwindow/multiwindow.cpp`
- **Purpose**: Manual test app validating one `QRhi` device/context driving multiple `QWindow` swapchains on one thread, with optional per-window NoVSync behavior.
- **Important symbols/config**:
  - `GraphicsApi` enum + `graphicsApi` global; CLI switches: `-g/-v/-d/-D/-m`.
  - Global RHI state `r`:
    - `QRhi *r`
    - optional `QVulkanInstance *instance`
    - OpenGL fallback `QOffscreenSurface *fallbackSurface`.
  - Shared render resources `d`: `vbuf`, `ubuf`, `srb`, `ps`, `initialUpdates`, plus `windows`.
  - `ensureSharedResources()` creates shared vertex/uniform buffers, SRB, and graphics pipeline from `:/color.vert.qsb` and `:/color.frag.qsb`.
  - `Window` class owns per-window swapchain objects (`QRhiSwapChain`, depth-stencil buffer, compatible render pass descriptor) and render loop/state flags.
  - Render path handles:
    - swapchain resize/expose transitions,
    - `FrameOpSwapChainOutOfDate`,
    - continuous `requestUpdate()` loop,
    - per-frame MVP + opacity updates in a dynamic UBO.
- **Dependencies**:
  - Qt Widgets + Windowing (`QApplication`, `QWindow`, controls UI).
  - Qt RHI private API (`<rhi/qrhi.h>`), backend-specific init structs.
  - Embedded `.qsb` shader resources.
- **Integration role**:
  - Core behavioral test for multiwindow RHI usage across OpenGL/Vulkan/D3D11/D3D12/Metal.
  - Demonstrates shared GPU resources with per-window swapchains and render pass compatibility assumptions.
- **Risks**:
  - Uses private/low-level APIs and backend-specific behavior; portability/perf differences expected.
  - Shared pipeline assumes compatible render pass settings across windows; future config divergence could invalidate reuse.
  - Continuous update loop may consume high CPU/GPU when many windows are open.
  - Manual memory/resource lifecycle is complex (swapchain teardown timing, release pools, globals), so regressions can cause leaks/crashes.
- **Study notes**:
  - Good reference for `QPlatformSurfaceEvent::SurfaceAboutToBeDestroyed` handling.
  - Useful pattern for handling expose/minimize + swapchain out-of-date recovery.
  - Observe Vulkan fallback-to-OpenGL path when instance creation fails.

## `sources/desktop/qtbase/tests/manual/rhi/multiwindow/multiwindow.pro`
- **Purpose**: qmake build definition for the same manual test app.
- **Important symbols/config**:
  - `QT += gui-private widgets` mirrors CMake linkage including private GUI usage.
  - `SOURCES = multiwindow.cpp`
  - `RESOURCES = multiwindow.qrc`
- **Dependencies**: qmake toolchain, Qt GUI private module, widgets module.
- **Integration role**: Legacy/parallel build-system support (qmake) for the manual test.
- **Risks**:
  - Potential drift versus CMake definition (module/resource mismatch).
- **Study notes**: Compare with CMake file to detect maintenance divergence in Qt test infrastructure.

## `sources/desktop/qtbase/tests/manual/rhi/multiwindow/multiwindow.qrc`
- **Purpose**: Declares shader resources embedded into the executable.
- **Important symbols/config**:
  - Aliases `../shared/color.vert.qsb` and `../shared/color.frag.qsb` to `:/color.vert.qsb` and `:/color.frag.qsb`.
- **Dependencies**: Prebuilt `.qsb` shader files in `../shared/`.
- **Integration role**: Matches `getShader(":/color.*.qsb")` calls in `multiwindow.cpp`; required for pipeline creation.
- **Risks**:
  - Resource alias/path mismatch causes shader load failure and `qFatal`.
- **Study notes**: Confirms shader packaging contract used by both qmake and CMake variants.

