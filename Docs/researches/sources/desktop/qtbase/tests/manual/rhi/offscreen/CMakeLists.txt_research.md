# Research: sources/desktop/qtbase/tests/manual/rhi/offscreen/CMakeLists.txt

Source group: `group-017301-4bdf01a5703c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/offscreen/CMakeLists.txt`

- **Purpose**: Defines the `offscreen` manual test binary for Qt RHI offscreen rendering, and embeds precompiled shader resources (`.qsb`) into the executable.
- **Important symbols/config**
  - `qt_internal_add_manual_test(offscreen ...)`: registers manual test target with source `offscreen.cpp`.
  - Links `Qt::Gui` and `Qt::GuiPrivate` (private RHI APIs are used).
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)`: normalizes runtime resource names to `color.vert.qsb` / `color.frag.qsb`.
  - `qt_internal_add_resource(offscreen "offscreen" PREFIX "/" FILES ...)`: packages shaders under `:/`.
- **Dependencies**: CMake-based Qt internal test macros; shader artifacts in `../shared/`.
- **Integration role**: Build-system entry for Qt’s test infra when using CMake; ensures runtime shader lookup paths match C++ code.
- **Risks**
  - If shared shader paths or aliases change, `:/color.*.qsb` loads fail at runtime.
  - Private module linkage can break across Qt internal refactors.
- **Study notes**: Compare with `offscreen.qrc`/`.pro` for qmake parity; both must keep resource alias semantics identical.

---

## `sources/desktop/qtbase/tests/manual/rhi/offscreen/offscreen.cpp`

- **Purpose**: Multi-backend manual sample/test that renders a rotating triangle into an offscreen texture via `QRhi`, reads pixels back each frame, and writes PNG files.
- **Important symbols/config**
  - `GraphicsApi` enum + `graphicsApiName()`: backend selection and logging (`OpenGL`, `Vulkan`, `D3D11`, `D3D12`, `Metal`, `Null`).
  - CLI overrides via `QCommandLineParser` (`-g/-v/-d/-D/-m/-n`).
  - Backend init branches:
    - `QRhiNullInitParams`
    - Vulkan: `QVulkanInstance`, validation layer, preferred instance extensions.
    - OpenGL: `QRhiGles2InitParams::newFallbackSurface()` + `QOffscreenSurface`.
    - Windows: D3D11/D3D12 debug layer enabled.
    - Metal when available.
  - Render resources:
    - `QRhiTexture` (`RGBA8`, `RenderTarget | UsedAsTransferSource`)
    - `QRhiTextureRenderTarget`, compatible `QRhiRenderPassDescriptor`
    - `QRhiBuffer` vertex + dynamic uniform buffer (`68` bytes: 64-byte MVP + 4-byte opacity)
    - `QRhiShaderResourceBindings` binding ubuf at slot 0 for vertex+fragment
    - `QRhiGraphicsPipeline` with premultiplied alpha blend enabled
  - Shaders loaded from Qt resources: `:/color.vert.qsb`, `:/color.frag.qsb`.
  - Frame loop (`20` iterations): begin offscreen frame, update buffers, draw triangle, read back texture, save `frameN.png`, optionally print GPU timestamps.
- **Dependencies**
  - Qt GUI/private RHI stack: `rhi/qrhi.h`, `QGuiApplication`, matrix/image/file/logging facilities.
  - Runtime support varies by platform and Qt build flags (`QT_CONFIG(vulkan)`, `QT_CONFIG(metal)`, `QT_NO_OPENGL`, `Q_OS_WIN`).
  - Resource-embedded `.qsb` shaders.
- **Integration role**: Exercises cross-API QRhi offscreen path end-to-end (init, pipeline, pass, readback), useful for backend validation and debugging.
- **Risks**
  - Hardcoded output size and frame count limit flexibility.
  - Uses `Qt::GuiPrivate`/private RHI APIs; API stability is not public-contract level.
  - Readback failure path only logs warning; no retry/diagnostic detail.
  - Shader/resource mismatch causes fatal exit.
  - `endOffscreenFrame()` sync behavior is assumed for readback readiness.
- **Study notes**
  - Good reference for minimal QRhi offscreen pipeline wiring.
  - Uniform buffer packing (MVP + scalar) is explicit and instructive.
  - `isYUpInFramebuffer()` handling highlights backend coordinate differences.

---

## `sources/desktop/qtbase/tests/manual/rhi/offscreen/offscreen.pro`

- **Purpose**: qmake build definition for the same manual test app.
- **Important symbols/config**
  - `TEMPLATE = app`, `CONFIG += console`
  - `QT += gui-private` (requires private Qt GUI APIs)
  - `SOURCES = offscreen.cpp`
  - `RESOURCES = offscreen.qrc`
- **Dependencies**: qmake toolchain and `offscreen.qrc`.
- **Integration role**: Legacy/parallel build-system support alongside CMake definition.
- **Risks**
  - Must stay aligned with CMake target (sources/resources/libs); drift can cause backend/resource behavior differences.
- **Study notes**: Presence of both `.pro` and `CMakeLists.txt` indicates dual build support during Qt transition periods.

---

## `sources/desktop/qtbase/tests/manual/rhi/offscreen/offscreen.qrc`

- **Purpose**: Qt resource collection embedding shader packs for runtime lookup.
- **Important symbols/config**
  - Resource aliases:
    - `color.vert.qsb` -> `../shared/color.vert.qsb`
    - `color.frag.qsb` -> `../shared/color.frag.qsb`
  - No custom prefix, so paths resolve as `:/color.vert.qsb` and `:/color.frag.qsb`.
- **Dependencies**: Shared shader binaries under `../shared/`.
- **Integration role**: Supplies shader bytecode expected by `getShader(":/color.*.qsb")` in `offscreen.cpp`.
- **Risks**
  - Relative path breakage if directory layout changes.
  - Alias/name mismatch with C++ lookup causes fatal shader load failure.
- **Study notes**: Mirrors CMake resource aliasing strategy; cross-build consistency is critical.

