# Research: sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1/compressedtexture_bc1.pro

Source group: `group-017278-aebe028ddb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1/CMakeLists.txt`

**Purpose**
Defines a Qt manual RHI test executable `compressedtexture_bc1`, links required GUI modules, and embeds BC1 texture + precompiled shaders as resources.

**Important symbols / configuration**
- `qt_internal_add_manual_test(compressedtexture_bc1 ...)`: registers a manual (non-auto) test app.
- `LIBRARIES`: `Qt::Gui`, `Qt::GuiPrivate` (uses private RHI APIs).
- `set_source_files_properties(... QT_RESOURCE_ALIAS ...)`: normalizes runtime resource names.
- `qt_internal_add_resource(... PREFIX "/" FILES ...)`: packs DDS + `.qsb` shaders into `:/...` paths.

**Dependencies**
- Shared assets under `../shared/`: `qt256_bc1_9mips.dds`, `texture.vert.qsb`, `texture.frag.qsb`.
- Qt internal CMake functions/macros and private GUI module.

**Integration role**
Build-system entry for Qt’s CMake path; ensures runtime resource lookup in code (`:/qt256_bc1_9mips.dds`, etc.) matches packaged aliases.

**Risks**
- Resource alias/path drift breaks shader/texture loading at runtime.
- Private module dependency (`GuiPrivate`) is less stable across Qt internals.

**Study notes**
- Compare with `.qrc`/`.pro` equivalents to verify consistent resource names across build systems.
- Confirms test is intentionally manual and backend-capability dependent.

---

### FILE: `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1/compressedtexture_bc1.cpp`

**Purpose**
Implements a manual QRhi rendering sample that uploads and renders a BC1-compressed mipmapped texture on a rotating cube.

**Important symbols / configuration**
- Global state struct `d`: owns GPU objects (`QRhiBuffer`, `QRhiTexture`, `QRhiSampler`, `QRhiShaderResourceBindings`, `QRhiGraphicsPipeline`) and upload data.
- `Window::customInit()`:
  - Hard gate: `isTextureFormatSupported(QRhiTexture::BC1)` or `qFatal`.
  - Creates immutable vertex buffer, dynamic uniform buffer (68 bytes: 64-byte matrix + 4-byte flip flag).
  - Loads BC1 mip chain via `loadBC1(":/qt256_bc1_9mips.dds", &imageSize)`.
  - Creates BC1 mipmapped texture and linear/clamp sampler.
  - Binds resources: binding `0` UBO (VS+FS), binding `1` sampled texture (FS).
  - Loads shaders from `:/texture.vert.qsb` and `:/texture.frag.qsb`.
  - Vertex layout uses one buffer split into two bindings (positions then UVs).
- `Window::customRender()`:
  - One-time static vertex upload + one-time texture mip uploads.
  - Per-frame MVP update and Y-axis rotation increment.
  - Draw path: begin pass, set pipeline/viewport/resources/vertex input, `draw(36)`, end pass.
- `Window::customRelease()`: explicit deletion/nulling of created RHI objects.

**Dependencies**
- `../shared/examplefw.h`: likely supplies `Window`, swapchain/projection framework.
- `../shared/cube.h`: vertex data layout and cube geometry.
- `../shared/dds_bc1.h`: BC1 DDS loader returning per-mip compressed blobs.
- QRhi private rendering stack (`Qt::GuiPrivate`).

**Integration role**
Core behavior file for the manual test; validates BC1 support path, compressed mip uploads, shader sampling, and pipeline setup on active RHI backend.

**Risks**
- Uses global mutable state (`d`), not instance-scoped; fragile if multiple windows/instances are introduced.
- Fatal exits on unsupported format or invalid shaders; suitable for manual test, not robust app behavior.
- Assumes DDS mip count and texture size align with created texture; limited runtime validation shown.
- Dynamic UBO size/offset usage is hardcoded (`68`, `64`, `4`), easy to break if shader uniform layout changes.

**Study notes**
- Good reference for QRhi compressed texture upload API (`QRhiTextureUploadEntry` per mip level).
- Inspect `texture.vert/frag` shader interfaces when tracing UBO packing expectations.
- Useful pattern for one-shot resource upload via `QRhiResourceUpdateBatch`.

---

### FILE: `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1/compressedtexture_bc1.pro`

**Purpose**
Legacy qmake project definition for the same manual test app.

**Important symbols / configuration**
- `TEMPLATE = app`
- `QT += gui-private`: enables private GUI/RHI APIs.
- `SOURCES = compressedtexture_bc1.cpp`
- `RESOURCES = compressedtexture_bc1.qrc`

**Dependencies**
- qmake toolchain and the `.qrc` file for embedding shared assets.

**Integration role**
Parallel build-system support (qmake) alongside CMake; maintains compatibility with older Qt build workflows.

**Risks**
- Dual build metadata (`.pro` + CMake) can diverge (resource names, linked modules) if not maintained together.

**Study notes**
- Verify `.pro` resource aliases match CMake aliases to avoid runtime path mismatch between build systems.

---

### FILE: `sources/desktop/qtbase/tests/manual/rhi/compressedtexture_bc1/compressedtexture_bc1.qrc`

**Purpose**
Embeds required runtime assets into Qt resource system for qmake builds.

**Important symbols / configuration**
- `<file alias="qt256_bc1_9mips.dds">../shared/qt256_bc1_9mips.dds</file>`
- `<file alias="texture.vert.qsb">...</file>`
- `<file alias="texture.frag.qsb">...</file>`
- Default `<qresource>` prefix (root), so code accesses via `:/<alias>`.

**Dependencies**
- External shared files under `../shared/`.

**Integration role**
Provides resource packaging equivalent to `qt_internal_add_resource` in CMake; required by runtime texture/shader loading paths in `compressedtexture_bc1.cpp`.

**Risks**
- Any alias rename breaks hardcoded runtime lookups.
- Relative shared-path dependency can fail if directory layout changes.

**Study notes**
- Resource aliasing here intentionally mirrors CMake `QT_RESOURCE_ALIAS`; this parity is essential for cross-build consistency.

