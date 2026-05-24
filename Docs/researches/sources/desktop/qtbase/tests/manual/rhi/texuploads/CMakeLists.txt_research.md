# Research: sources/desktop/qtbase/tests/manual/rhi/texuploads/CMakeLists.txt

Source group: `group-017318-5a78dcbc0bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/texuploads/CMakeLists.txt`

**Purpose**  
Defines the `texuploads` manual RHI test target with CMake, including source file and embedded runtime assets.

**Important symbols/configuration**  
- `qt_internal_add_manual_test(texuploads ...)`: creates a manual GUI test binary.
- Links `Qt::Gui` and `Qt::GuiPrivate` (private API dependency is intentional for RHI test internals).
- `set_source_files_properties(... QT_RESOURCE_ALIAS ...)`: normalizes resource names exposed under `:/`.
- `qt_internal_add_resource(texuploads "texuploads" PREFIX "/" FILES ...)`: embeds image + precompiled shaders into app resources.

**Dependencies**  
- Qt internal CMake API (`qt_internal_*` macros).
- Shared assets from `../shared/` (`qt256.png`, `texture.frag.qsb`, `texture.vert.qsb`).

**Integration role**  
CMake-side build definition for the manual test; keeps runtime resource paths consistent with code (`:/qt256.png`, `:/texture.*.qsb`).

**Risks**  
- Reliance on private Qt APIs/macros reduces portability outside qtbase build environment.
- Resource alias/path mismatch would break shader/image loading at startup.

**Study notes**  
Shows canonical Qt6-internal way to package `.qsb` shader blobs for RHI tests.

---

## `sources/desktop/qtbase/tests/manual/rhi/texuploads/texuploads.cpp`

**Purpose**  
Manual rendering test that exercises QRhi texture upload/copy/import paths over time while rendering a textured rotating cube.

**Important symbols/configuration**  
- Global state struct `d`: owns GPU objects (`QRhiBuffer`, `QRhiTexture`, `QRhiSampler`, `QRhiShaderResourceBindings`, `QRhiGraphicsPipeline`) and test progression state.
- `customInit()`:
  - Creates vertex/uniform buffers and base texture (`UsedAsTransferSource` to permit copy/export scenarios).
  - Prepares `initialUpdates` batch (buffer uploads + initial texture upload).
  - Builds SRB with bindings:
    - binding 0: uniform buffer
    - binding 1: sampled texture + sampler
  - Loads `:/texture.vert.qsb` and `:/texture.frag.qsb`.
  - Configures pipeline depth/cull/front-face and vertex layout (pos + uv in same buffer, different bindings/offset regions).
  - Builds `customImage` via `QPainter` for partial uploads.
- `customRender()`:
  - Merges one-time updates on first frame.
  - Per-frame MVP update and draw call.
  - Every 100 frames increments `testStage` and executes staged texture operations:
    - Stage 1: partial upload into existing texture.
    - Stage 2: create `newTex`, blue fill, region copy from original, then SRB rebinding.
    - Stage 4: full texture copy.
    - Stage 5: partial source-region upload.
    - Stage 6: native texture export/import (`nativeTexture()` + `createFrom(...)`), backend-specific note for Metal.
    - Stage 7: raw byte upload (no `QImage`) with manual RGBA gradient.
- `customRelease()`: deletes all resources in `releasePool`.

**Dependencies**  
- Shared framework headers: `../shared/examplefw.h`, `../shared/cube.h`.
- Qt RHI classes (`QRhi*`), Qt math/image/painting utilities.
- Resource system assets from `.qrc`/CMake resource setup.

**Integration role**  
Acts as a manual regression/behavior probe for texture transfer semantics and SRB rebinding behavior across graphics backends.

**Risks**  
- Manual test only; no assertions, so regressions rely on visual/log inspection.
- Stage gating by frame count can hide timing/backend ordering issues.
- Native texture import/export support is backend-dependent; unsupported paths only warn.
- Recreating SRB in-place depends on backend correctness for live pipeline/SRB relationships.

**Study notes**  
Good reference for:
- `QRhiResourceUpdateBatch` usage patterns (`merge`, upload, copy).
- Partial upload with `QRhiTextureSubresourceUploadDescription`.
- Texture handle interop via `nativeTexture()`/`createFrom()`.

---

## `sources/desktop/qtbase/tests/manual/rhi/texuploads/texuploads.pro`

**Purpose**  
qmake project definition for the same manual test.

**Important symbols/configuration**  
- `TEMPLATE = app`
- `QT += gui-private` (private GUI API usage)
- `SOURCES = texuploads.cpp`
- `RESOURCES = texuploads.qrc`

**Dependencies**  
- qmake toolchain.
- `gui-private` module and the qrc file.

**Integration role**  
Legacy/parallel build-system entrypoint (alongside CMake) for building this manual test in qmake-based workflows.

**Risks**  
- Dual build metadata (`.pro` + `CMakeLists.txt`) can drift if one is updated without the other.

**Study notes**  
Confirms this test is maintained for both modern CMake and older qmake pipelines.

---

## `sources/desktop/qtbase/tests/manual/rhi/texuploads/texuploads.qrc`

**Purpose**  
Declares runtime resources bundled into the binary for this test.

**Important symbols/configuration**  
- `<file alias="qt256.png">../shared/qt256.png</file>`
- `<file alias="texture.vert.qsb">../shared/texture.vert.qsb</file>`
- `<file alias="texture.frag.qsb">../shared/texture.frag.qsb</file>`

**Dependencies**  
- Files under `../shared/`.
- Qt resource system (`:/` paths in code).

**Integration role**  
Ensures texture image and precompiled shaders are available through stable in-app resource URIs consumed by `texuploads.cpp`.

**Risks**  
- Alias/name mismatch with code resource paths breaks shader or texture initialization.
- Shared-file relocation would require synchronized qrc/CMake updates.

**Study notes**  
Mirrors the CMake resource aliasing strategy; resource naming consistency is central to this test’s startup path.

