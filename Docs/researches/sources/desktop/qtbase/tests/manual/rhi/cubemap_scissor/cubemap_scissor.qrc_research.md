# Research: sources/desktop/qtbase/tests/manual/rhi/cubemap_scissor/cubemap_scissor.qrc

Source group: `group-017284-cbb25224a75e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/cubemap_scissor/CMakeLists.txt`
- **Purpose**: Defines a Qt manual RHI test executable `cubemap_scissor` and embeds shader/image assets as resources.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(cubemap_scissor ...)` with `GUI`, source `cubemap_scissor.cpp`.
  - Links `Qt::Gui` and `Qt::GuiPrivate`.
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` remaps asset names to stable resource paths (`:/c.png`, `:/cubemap.*.qsb`).
  - `qt_internal_add_resource(... PREFIX "/" FILES ...)` packages external files from `../cubemap/`.
- **Dependencies**: Qt internal CMake APIs (`qt_internal_add_manual_test`, `qt_internal_add_resource`), shared cubemap assets in sibling directory.
- **Integration role**: CMake build-system entry for the test in Qt’s manual RHI suite.
- **Risks**:
  - Relative asset paths can break if directory layout changes.
  - Uses private GUI module, so not API-stable for external consumers.
- **Study notes**: Compare with `.pro`/`.qrc` equivalents to understand dual build-system support (CMake + qmake).

### `sources/desktop/qtbase/tests/manual/rhi/cubemap_scissor/cubemap_scissor.cpp`
- **Purpose**: Manual rendering test validating `QRhi` scissor behavior across backends, especially when scissor rect is partially/fully off-screen.
- **Important symbols/config**:
  - Global state `d` holds GPU resources and scissor animation state.
  - `customInit()`:
    - Creates vertex buffer (`cube` geometry), uniform buffer, cubemap texture, sampler, SRB, graphics pipeline.
    - Enables `QRhiGraphicsPipeline::UsesScissor`.
    - Loads shaders from resources (`:/cubemap.vert.qsb`, `:/cubemap.frag.qsb`).
    - Uploads same `c.png` image to all 6 cubemap faces.
  - `customRender()`:
    - Lazily merges `initialUpdates`.
    - Initializes scissor rect to half-screen area.
    - Updates MVP matrix (perspective + scale + rotating X-axis).
    - Sets viewport, then moving scissor via `cb->setScissor(...)`, draws cube.
  - `advanceScissor()`:
    - State machine (1..4) moves scissor up/down/left/right with out-of-bounds traversal.
    - Logs rect each frame via `qDebug()`.
  - `customRelease()` deletes all tracked `QRhiResource*`.
- **Dependencies**:
  - `../shared/examplefw.h` (defines `Window`, RHI frame loop, members like `m_r`, `m_sc`, `m_rp`).
  - `../shared/cube.h` (cube vertex data).
  - Qt RHI classes (`QRhiBuffer`, `QRhiTexture`, `QRhiCommandBuffer`, etc.), Qt math/image/shader types.
- **Integration role**: Backend conformance/regression probe in manual test set; exercises scissor clipping semantics in dynamic motion.
- **Risks**:
  - Global mutable state (`d`) is not thread-safe/reentrant.
  - `qDebug()` per frame can flood logs and affect timing.
  - No explicit runtime checks for failed image load/resource availability.
  - Manual visual test; no automated assertion of correctness.
- **Study notes**:
  - Key behavior target is consistent clipping with negative/off-window scissor coordinates.
  - Pipeline culls front faces because camera is inside cube; useful detail when interpreting expected rendering.

### `sources/desktop/qtbase/tests/manual/rhi/cubemap_scissor/cubemap_scissor.pro`
- **Purpose**: qmake project definition for same manual test.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT += gui-private`
  - `SOURCES = cubemap_scissor.cpp`
  - `RESOURCES = cubemap_scissor.qrc`
- **Dependencies**: qmake toolchain, Qt GUI private module, qrc file for asset embedding.
- **Integration role**: Legacy/alternate build path parallel to CMake.
- **Risks**:
  - Potential drift from CMake config if one side changes assets/libs and the other is not updated.
- **Study notes**: Confirms test is intended to build in both Qt build systems.

### `sources/desktop/qtbase/tests/manual/rhi/cubemap_scissor/cubemap_scissor.qrc`
- **Purpose**: Declares runtime Qt resource bundle for shaders and texture image.
- **Important symbols/config**:
  - Aliases:
    - `cubemap.vert.qsb` -> `../cubemap/cubemap.vert.qsb`
    - `cubemap.frag.qsb` -> `../cubemap/cubemap.frag.qsb`
    - `c.png` -> `../cubemap/c.png`
  - Exposes assets under root resource namespace (used as `:/...` in code).
- **Dependencies**: External files in `../cubemap/`.
- **Integration role**: Ensures shader/image assets are embedded and loadable without filesystem lookup.
- **Risks**:
  - Relative source file references are brittle to directory restructuring.
- **Study notes**: Resource aliases align exactly with hardcoded paths in `cubemap_scissor.cpp`, so alias/name mismatches would be immediate runtime failures.

