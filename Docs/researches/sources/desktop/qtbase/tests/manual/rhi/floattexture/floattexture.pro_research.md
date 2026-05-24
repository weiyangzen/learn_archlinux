# Research: sources/desktop/qtbase/tests/manual/rhi/floattexture/floattexture.pro

Source group: `group-017287-ce5656bf891d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/floattexture/CMakeLists.txt`
- **Purpose**: Defines a Qt manual RHI test executable `floattexture` and embeds required shader/HDR assets into Qt resources.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(floattexture ...)` with `GUI`, source `floattexture.cpp`.
  - Links `Qt::Gui` and `Qt::GuiPrivate` (private API dependency).
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` normalizes runtime resource names.
  - `qt_internal_add_resource(floattexture "floattexture" PREFIX "/" FILES ...)` exposes assets at `:/...`.
- **Dependencies**: CMake-based Qt internal build macros; shared assets from `../shared/`.
- **Integration role**: Build-system path for Qt’s CMake workflow; keeps resource paths aligned with code (`:/texture.vert.qsb`, etc.).
- **Risks**:
  - Uses private module (`GuiPrivate`) which is less API-stable.
  - Relative asset paths are fragile if directory layout changes.
- **Study notes**: Compare with `.pro/.qrc` to see dual build support (CMake + qmake).

### `sources/desktop/qtbase/tests/manual/rhi/floattexture/floattexture.cpp`
- **Purpose**: Manual rendering test that loads an HDR Radiance texture, converts it to `RGBA32F`, uploads to `QRhiTexture`, and renders a textured quad through Qt RHI.
- **Important symbols/config**:
  - `loadHdr(...)`: custom parser for Radiance HDR (`#?RADIANCE`, `FORMAT=32-bit_rle_rgbe`, `-Y ... +X ...`), supports old/new RLE, outputs float RGBA.
  - Geometry: `vertexData` (pos+uv), `indexData` (two triangles).
  - Global state `d`: owns RHI resources (`vbuf`, `ibuf`, `ubuf`, `tex`, `sampler`, `srb`, `ps`, `initialUpdates`, `winProj`).
  - `customInit()`:
    - Warns if `QRhiTexture::RGBA32F` unsupported.
    - Loads `:/OpenfootageNET_fieldairport-512.hdr`.
    - Creates buffers/texture/sampler/SRB/pipeline.
    - Binds shaders `:/texture.vert.qsb`, `:/texture.frag.qsb`.
    - Uploads geometry, uniform flip flag, and float texture data.
  - `customRender()`:
    - Merges one-time uploads.
    - Updates MVP when projection changes (`scale(2.5f)`).
    - Issues indexed draw in a pass.
  - `customRelease()`: deletes pooled RHI resources.
- **Dependencies**:
  - `../shared/examplefw.h` framework types (`Window`, `m_r`, `m_sc`, `m_proj`, `m_rp`, etc.).
  - Qt math/core/GUI/RHI private APIs.
  - Precompiled `.qsb` shaders and HDR resource file.
- **Integration role**: Exercises float texture upload/sampling path in backend-agnostic RHI manual test infrastructure.
- **Risks**:
  - `Q_ASSERT(!floatData.isEmpty())` may abort in debug when resource/parse fails.
  - Manual HDR parser has limited format/orientation support and minimal bounds-hardening.
  - Global mutable state `d` is not thread-safe/reentrant (acceptable for test app).
  - `RGBA32F` unsupported path only warns; behavior may degrade depending on backend.
- **Study notes**:
  - Good reference for `QRhiTextureUploadDescription` with raw float payload.
  - Uniform buffer layout is implicit (`64` bytes matrix + `4` bytes flip at offset `64`); shader-side packing must match exactly.

### `sources/desktop/qtbase/tests/manual/rhi/floattexture/floattexture.pro`
- **Purpose**: qmake project definition for the same manual app.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT += gui-private`
  - `SOURCES = floattexture.cpp`
  - `RESOURCES = floattexture.qrc`
- **Dependencies**: qmake toolchain; `gui-private` module; local `.qrc`.
- **Integration role**: Legacy/alternate build entrypoint alongside CMake.
- **Risks**:
  - Private Qt module dependency (`gui-private`) reduces forward compatibility.
  - Dual build files can drift from CMake config.
- **Study notes**: Confirms intentional support for both build systems in test tree.

### `sources/desktop/qtbase/tests/manual/rhi/floattexture/floattexture.qrc`
- **Purpose**: Declares embedded runtime resources for shaders and HDR input image.
- **Important symbols/config**:
  - Aliases:
    - `texture.vert.qsb`
    - `texture.frag.qsb`
    - `OpenfootageNET_fieldairport-512.hdr`
- **Dependencies**: Files in `../shared/`.
- **Integration role**: Provides stable `:/...` lookup names used directly by `floattexture.cpp`.
- **Risks**:
  - Relative resource file paths break if shared asset location changes.
  - Shader binary compatibility depends on how `.qsb` files were generated.
- **Study notes**: Resource aliases mirror CMake `QT_RESOURCE_ALIAS` values, helping parity between qmake and CMake builds.

