# Research: sources/desktop/qtbase/tests/manual/rhi/texturearray/texturearray.cpp

Source group: `group-017317-5ce1208cb003`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/texturearray/CMakeLists.txt`

**Purpose**
- Defines a Qt manual RHI test executable named `texturearray`.
- Packages precompiled shader binaries (`.qsb`) into app resources for runtime loading.

**Important symbols/configuration**
- `qt_internal_add_manual_test(texturearray ...)`: registers manual test target with `texturearray.cpp`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::GuiPrivate` (private API dependency).
- `set_source_files_properties(... QT_RESOURCE_ALIAS ...)`: remaps shared shader file names to resource aliases.
- `qt_internal_add_resource(texturearray "texturearray" PREFIX "/" FILES ...)`: embeds shaders at root resource paths (`:/texture_arr.vert.qsb`, `:/texture_arr.frag.qsb`).

**Dependencies**
- Qt internal CMake helpers (`qt_internal_add_manual_test`, `qt_internal_add_resource`).
- Shader artifacts located at `../shared/texture_arr.vert.qsb` and `../shared/texture_arr.frag.qsb`.

**Integration role**
- Build-system glue between shared shader assets and the runtime code in `texturearray.cpp` that resolves shaders via Qt resource URLs.

**Risks**
- Uses `Qt::GuiPrivate`; internal/private API coupling can break across Qt revisions.
- Resource alias/path mismatch would cause shader load failure at runtime.

**Study notes**
- This file is minimal but critical: it guarantees shader availability through Qt’s resource system, which the rendering code assumes unconditionally.

---

## FILE: `sources/desktop/qtbase/tests/manual/rhi/texturearray/texturearray.cpp`

**Purpose**
- Manual rendering test validating `QRhi` texture array support and sampling behavior.
- Uploads 4 solid-color images into a 2D texture array, generates mipmaps, and cycles displayed layer every 2 seconds.

**Important symbols/configuration**
- `ARRAY_SIZE = 4`: number of texture layers.
- `UBUF_SIZE = 72`: uniform buffer layout size (64-byte matrix + 4-byte flip + 4-byte array index).
- Global state `d`: owns all GPU resources and frame-state (`arrayIndex`, timer, projection cache).
- Feature gate: `m_r->isFeatureSupported(QRhi::TextureArrays)` with hard fail (`qFatal`) if unsupported.
- Texture creation:
  - `newTextureArray(QRhiTexture::RGBA8, ARRAY_SIZE, QSize(512,512), 1, MipMapped | UsedWithGenerateMips)`
  - Per-layer uploads via `QRhiTextureUploadEntry(layer, level, ...)`.
- SRB bindings:
  - Binding `0`: uniform buffer for vertex+fragment stages.
  - Binding `1`: sampled texture array + sampler for fragment stage.
- Pipeline shaders loaded from resources:
  - `:/texture_arr.vert.qsb`
  - `:/texture_arr.frag.qsb`
- Vertex/index data: fullscreen-ish quad (4 verts, 6 indices), UV included.

**Dependencies**
- `../shared/examplefw.h`: framework-provided `Window` hooks (`customInit/customRender/customRelease`) and RHI objects (`m_r`, `m_sc`, `m_proj`, `m_rp`).
- Qt RHI classes (`QRhiTexture`, `QRhiBuffer`, `QRhiGraphicsPipeline`, etc.).
- Qt math/time/image (`QMatrix4x4`, `QElapsedTimer`, `QImage`).

**Integration role**
- Acts as a focused regression/validation sample within Qt’s manual RHI tests.
- Exercises texture-array upload, mip generation, SRB binding, and dynamic uniform updates in a live render loop.

**Risks**
- Uniform layout is manual/implicit (`64/4/4` offsets); shader-side packing mismatch would break behavior.
- `arrayIndex` update in `customRender()` depends on timer cadence; visual verification is manual, not asserted.
- Hard failure on unsupported backend reduces portability for automated environments.
- Resource lifetime relies on `releasePool` discipline; omissions would leak GPU objects.

**Study notes**
- Good reference for layer-specific texture uploads using `QRhiTextureUploadEntry(layer, mip, ...)`.
- Demonstrates one-time upload batching (`initialUpdates`) merged into first frame’s update batch.
- Shows dynamic uniform patching pattern (`updateDynamicBuffer`) without recreating SRBs/pipeline.

