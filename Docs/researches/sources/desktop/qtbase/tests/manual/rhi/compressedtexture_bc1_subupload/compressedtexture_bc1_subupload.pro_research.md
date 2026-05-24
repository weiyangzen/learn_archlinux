# Research: sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1_subupload/compressedtexture_bc1_subupload.pro

Source group: `group-017279-8b92a9ea0d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1_subupload/CMakeLists.txt`
- **Purpose:** Defines a Qt manual RHI test executable `compressedtexture_bc1_subupload` and embeds DDS/shader assets into Qt resources.
- **Important symbols/configuration:** `qt_internal_add_manual_test(...)` with `GUI`; links `Qt::Gui` and `Qt::GuiPrivate`; `qt_internal_add_resource(...)` with root `PREFIX "/"`; aliases for four files so runtime paths are `:/...`.
- **Dependencies:** CMake-based Qt internal test macros, shared asset files under `../shared/`, Qt resource system.
- **Integration role:** Build-system path for Qt 6/CMake test flow; ensures `compressedtexture_bc1_subupload.cpp` and resources are packaged consistently for runtime loads in the test.
- **Risks:** Relative paths to `../shared/*` are fragile if directory layout changes; alias/path mismatch would break `loadBC1()`/`getShader()` lookups.
- **Study notes:** Compare with the `.qrc`/`.pro` setup to confirm dual-build-system parity (CMake vs qmake).

### `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1_subupload/compressedtexture_bc1_subupload.cpp`
- **Purpose:** Manual rendering test validating BC1 compressed texture upload and **subupload** into an existing texture via QRhi.
- **Important symbols/configuration:** Global state struct `d` holds GPU objects and upload buffers; `customInit/customRender/customRelease` lifecycle; hard BC1 support gate `isTextureFormatSupported(QRhiTexture::BC1)`; base texture loaded from `:/qt256_bc1_9mips.dds` (256x256), then subimage upload from `:/bwqt224_64_nomips.dds` (224x64) at `(16,32)` with explicit `setSourceSize`; no mipmapping sampler; pipeline uses `texture.vert.qsb` and `texture.frag.qsb`.
- **Dependencies:** `examplefw.h` window/framework scaffolding, `cube.h` geometry data, `dds_bc1.h` loader, Qt RHI (`QRhi*`, command buffers, pipeline, SRB), resource-embedded DDS/QSB files.
- **Integration role:** Acts as a backend capability/regression probe for compressed texture block-aligned subresource upload behavior in Qt RHI across graphics APIs.
- **Risks:** Manual test only (not automated assertions on rendered output); strict assumptions on asset dimensions and BC1 block alignment; fatal exits on unsupported format or shader load failures; global mutable state can hide lifecycle/order issues.
- **Study notes:** Verify how `loadBC1()` structures mip levels and only index `[0]` is used here; inspect backend-specific behavior for partial BC1 uploads and whether undefined regions remain visually/semantically acceptable.

### `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1_subupload/compressedtexture_bc1_subupload.pro`
- **Purpose:** qmake project definition for the same manual test app.
- **Important symbols/configuration:** `TEMPLATE = app`; `QT += gui-private`; single source file; resource file `compressedtexture_bc1_subupload.qrc`.
- **Dependencies:** qmake toolchain; Qt GUI private API exposure (`gui-private`).
- **Integration role:** Legacy/alternate build entry parallel to CMake, enabling this manual test in qmake-based workflows.
- **Risks:** Divergence risk vs CMake config if one side changes sources/resources/libs and the other is not updated.
- **Study notes:** Track whether project still requires qmake parity in current branch policy or is transitional.

### `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1_subupload/compressedtexture_bc1_subupload.qrc`
- **Purpose:** Declares runtime resource bundle for DDS textures and precompiled shaders.
- **Important symbols/configuration:** Four `<file alias="...">` entries matching code lookups (`:/qt256_bc1_9mips.dds`, `:/bwqt224_64_nomips.dds`, `:/texture.vert.qsb`, `:/texture.frag.qsb`).
- **Dependencies:** Files in `../shared/`; Qt RCC resource compiler.
- **Integration role:** qmake-side resource manifest equivalent to CMake `qt_internal_add_resource`, ensuring asset availability at fixed aliases.
- **Risks:** Alias drift vs hardcoded runtime paths; missing/renamed shared files will fail at runtime.
- **Study notes:** Keep aliases synchronized with CMake `QT_RESOURCE_ALIAS` settings to prevent build-system-specific behavior differences.

