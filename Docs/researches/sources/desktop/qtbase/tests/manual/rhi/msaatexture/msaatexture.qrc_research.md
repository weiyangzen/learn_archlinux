# Research: sources/desktop/qtbase/tests/manual/rhi/msaatexture/msaatexture.qrc

Source group: `group-017295-ac1dc2876f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/msaatexture/CMakeLists.txt`
- Purpose: Defines a manual Qt RHI test target `msaatexture`, compiles `msaatexture.cpp`, and embeds precompiled shader binaries (`.qsb`) as runtime resources.
- Important symbols/config:
  - `qt_internal_add_manual_test(msaatexture ...)` creates the test executable.
  - Links `Qt::Gui` and `Qt::GuiPrivate` (private RHI APIs are required).
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` normalizes shader resource names used in code (`:/...`).
  - `qt_internal_add_resource(...)` packages shader files into the binary under `/`.
- Dependencies: Qt internal CMake functions, Qt Gui + GuiPrivate, shared shader artifacts in `../shared/`.
- Integration role: CMake-side build path for this manual test (parallel to qmake `.pro` path).
- Risks:
  - Resource alias mismatches break shader loading at runtime.
  - Depends on existence/compatibility of prebuilt `.qsb` shaders.
- Study notes: Compare aliases here with `getShader(":/...")` calls in C++ to verify resource contract.

## `sources/desktop/qtbase/tests/manual/rhi/msaatexture/msaatexture.cpp`
- Purpose: Manual graphics test demonstrating rendering into both single-sample and 4x multisample textures, then sampling both on-screen to compare results; MSAA texture is sampled directly in fragment shader (not resolve-based).
- Important symbols/config:
  - Global state struct `d` owns all QRhi resources and per-frame state.
  - Geometry buffers:
    - `vertexData` + `indexData` for two textured quads.
    - `triangleData` for offscreen rotating triangle source content.
  - Uniform layout:
    - `UBUFSZ = 68` (64-byte matrix + 4-byte scalar like `flip`/opacity).
    - `rightOfs = ubufAligned(UBUFSZ)` ensures second UBO slice alignment.
  - Textures/render targets:
    - `tex` (1 sample), `msaaTex` (4 samples unless `NO_MSAA`).
    - `rt`/`msaaRt` texture render targets with compatible RPs.
  - Pipelines:
    - `triPs` (sampleCount 1) and `msaaTriPs` (sampleCount 4) for offscreen triangle pass.
    - `psLeft` samples `tex` with `texture.frag.qsb`.
    - `psRight` samples `msaaTex` with `texture_ms4.frag.qsb` (or fallback shader if `NO_MSAA`).
  - Feature guard: `isFeatureSupported(QRhi::MultisampleTexture)` hard-fails when unsupported.
- Dependencies:
  - `../shared/examplefw.h` (Window lifecycle/framework glue).
  - QRhi API and backend capabilities.
  - Embedded shaders: `color.vert/frag.qsb`, `texture.vert/frag.qsb`, `texture_ms4.frag.qsb`.
- Integration role:
  - `customInit()` allocates/creates resources and pipelines.
  - `customRender()` updates uniforms, renders offscreen to both textures, then renders two on-screen quads for visual comparison.
  - `customRelease()` central cleanup via `releasePool`.
- Risks:
  - Backend variance: comment notes GL/ES path not supporting this MSAA-texture sampling flow.
  - Tight coupling to shader expectations (binding slots, sample type); shader mismatch causes undefined output.
  - Manual lifetime/state handling in global struct can hide ordering bugs if extended.
- Study notes:
  - Good reference for `QRhiTexture` multisample usage without explicit resolve.
  - Demonstrates aligned dynamic UBO packing and multi-pass command buffer sequencing.
  - `NO_MSAA` compile switch is useful to isolate behavior differences.

## `sources/desktop/qtbase/tests/manual/rhi/msaatexture/msaatexture.pro`
- Purpose: qmake build definition for the same manual test app.
- Important symbols/config:
  - `TEMPLATE = app`.
  - `QT += gui-private` to access private GUI/RHI APIs.
  - `SOURCES = msaatexture.cpp`.
  - `RESOURCES = msaatexture.qrc`.
- Dependencies: qmake toolchain, Qt Gui private module, qrc-listed shader files.
- Integration role: Legacy/alternate build system entry, mirroring CMake target intent.
- Risks:
  - Drift risk vs `CMakeLists.txt` if source/resource lists diverge.
- Study notes: Useful for environments still building qtbase tests with qmake.

## `sources/desktop/qtbase/tests/manual/rhi/msaatexture/msaatexture.qrc`
- Purpose: Qt resource manifest embedding required shader binaries with stable aliases.
- Important symbols/config:
  - Aliases: `color.vert.qsb`, `color.frag.qsb`, `texture.vert.qsb`, `texture.frag.qsb`, `texture_ms4.frag.qsb`.
  - Source paths point to `../shared/`.
- Dependencies: Shader files must exist and match expected bindings/interfaces.
- Integration role: Runtime resource backend for `getShader(":/...")` lookups in `msaatexture.cpp` (qmake path); CMake path reproduces equivalent aliasing.
- Risks:
  - Alias/path mismatch leads to runtime shader load failure.
  - If shader binaries are regenerated incompatibly, pipelines may fail creation or render incorrectly.
- Study notes: Acts as the resource contract; keep alias names synchronized with C++ shader URI strings.

