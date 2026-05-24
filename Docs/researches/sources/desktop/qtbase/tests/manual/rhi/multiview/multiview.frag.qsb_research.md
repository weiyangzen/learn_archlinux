# Research: sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.frag.qsb

Source group: `group-017297-2615bc8d5fe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/multiview/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test target `multiview` and packages precompiled shader assets into Qt resources.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(multiview ...)` builds `multiview.cpp` with `Qt::Gui` and `Qt::GuiPrivate`.
  - `qt_internal_add_resource(... FILES ... .qsb)` embeds four shader binaries.
- **Dependencies:** Qt internal CMake APIs, QRhi-related code in `multiview.cpp`, `.qsb` outputs present in source tree.
- **Integration role:** CMake build path for running this manual RHI multiview sample.
- **Risks:** If `.qsb` files are stale/missing, runtime shader loading via `:/...qsb` fails.
- **Study notes:** Confirms this test is meant for internal/manual validation, not autotest CI coverage.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/buildshaders.bat`
- **Purpose:** Regenerates shader pack (`.qsb`) files from GLSL sources.
- **Important symbols/config:**
  - Uses `qsb` with multi-backend targets: `--glsl "300 es,330" --hlsl 61 --msl 12`.
  - Only `multiview.vert` uses `--view-count 2`, matching multiview pipeline/render target setup.
- **Dependencies:** Qt shader baker tool `qsb`; source `.vert/.frag` shader files.
- **Integration role:** Shader asset production step feeding `.qsb` files consumed by app resources.
- **Risks:** Platform-specific script (`.bat` only); easy to forget re-running after shader edits.
- **Study notes:** `--view-count 2` is a key coupling with runtime `setMultiViewCount(2)`.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.cpp`
- **Purpose:** Manual QRhi sample demonstrating two-view multiview rendering into a 2-layer texture array in one draw, then visualizing both layers onscreen.
- **Important symbols/config:**
  - `MSAA` toggle: optional 4x MSAA multiview target + resolve texture path.
  - Feature gate: `m_r->isFeatureSupported(QRhi::MultiView)` with hard fail on unsupported backends.
  - Global state struct `d`: owns buffers, textures, pipelines, SRBs, and release pool.
  - Multiview coupling:
    - color attachment `setMultiViewCount(2)`
    - pipeline `d.triPs->setMultiViewCount(2)`
    - shader uniform `mat4 mvp[2]` written at offsets `0` and `64`.
  - Instancing path: `INSTANCE_COUNT = 5`, per-instance translation buffer bound as `PerInstance`.
  - Second pass samples `sampler2DArray` and draws two quads with separate SRBs/layer uniforms.
- **Dependencies:** `../shared/examplefw.h` framework window/scaffold, QRhi API, four embedded `.qsb` shaders.
- **Integration role:** Central executable logic tying resource setup, multiview offscreen pass, and onscreen debug visualization.
- **Risks:**
  - Heavy reliance on hardcoded uniform sizes/offsets (`72`, `64`, `68`) can break with layout mismatches.
  - Manual/global mutable state; lifecycle errors could leak if release pool usage diverges.
  - Manual test only; no automated assertions.
- **Study notes:** Good reference for correct QRhi multiview setup sequence, including depth texture array requirement and MSAA resolve strategy.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.frag`
- **Purpose:** Fragment shader for multiview pass; encodes view index into color.
- **Important symbols/config:**
  - Inputs: `v_color`, flat `v_viewIndex`.
  - Output: `fragColor = vec4(v_color + v_viewIndex * 0.5, 1.0)`.
- **Dependencies:** Vertex shader must provide matching locations/types.
- **Integration role:** Visually differentiates left/right views when sampled later.
- **Risks:** Color boost can exceed 1.0 and clamp depending on backend/format.
- **Study notes:** Simple diagnostic shader, not physically meaningful shading.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.frag.qsb`
- **Purpose:** Precompiled shader bundle for `multiview.frag`.
- **Important symbols/config:** Binary artifact; source-level semantics not inspectable here.
- **Dependencies:** Produced by `qsb`, loaded via `:/multiview.frag.qsb`.
- **Integration role:** Runtime-consumable shader package across graphics APIs.
- **Risks:** Drift from `.frag` source if not regenerated.
- **Study notes:** Treat as generated output; review source shader + build script for intent.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.pro`
- **Purpose:** qmake project definition for the same manual test.
- **Important symbols/config:**
  - `QT += gui-private`
  - `SOURCES = multiview.cpp`
  - `RESOURCES = multiview.qrc`
- **Dependencies:** qmake toolchain, Qt GUI private module APIs.
- **Integration role:** Legacy/parallel build path alongside CMake.
- **Risks:** Dual build-system metadata can drift.
- **Study notes:** Confirms compatibility with both build ecosystems in Qt tree.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.qrc`
- **Purpose:** Qt resource manifest embedding all `.qsb` shaders.
- **Important symbols/config:** Four `<file>` entries for multiview and texture pass shaders.
- **Dependencies:** Shader binary files existing at build time.
- **Integration role:** Enables `getShader(":/...qsb")` lookups in `multiview.cpp`.
- **Risks:** Missing/renamed files cause runtime shader load failure.
- **Study notes:** Resource layer mirrors CMake resource declaration.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.vert`
- **Purpose:** Multiview vertex shader applying per-view MVP and per-instance translation.
- **Important symbols/config:**
  - Requires `GL_EXT_multiview`.
  - Inputs: `pos`, `color`, instance `translation`.
  - Uniform block: `mat4 mvp[2]` at binding `0`.
  - Uses `gl_ViewIndex` to pick transform and output `v_viewIndex`.
- **Dependencies:** Runtime must set multiview count to 2 and upload two matrices.
- **Integration role:** Core shader demonstrating multiview draw semantics.
- **Risks:** Hardcoded `mvp[2]` ties to exactly two views.
- **Study notes:** Canonical example of `gl_ViewIndex` usage with instancing.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/multiview.vert.qsb`
- **Purpose:** Precompiled shader bundle for `multiview.vert`.
- **Important symbols/config:** Binary, generated; includes multiview-capable variants.
- **Dependencies:** Generated via `qsb --view-count 2`.
- **Integration role:** Cross-backend runtime shader asset.
- **Risks:** Must be regenerated if GLSL changes or target profiles change.
- **Study notes:** Key generated artifact for multiview support portability.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/texture.frag`
- **Purpose:** Fragment shader for onscreen visualization pass sampling one layer from texture array.
- **Important symbols/config:**
  - `uniform sampler2DArray tex` at binding `1`.
  - UBO includes `mat4 mvp; int flip; float layer;` (only `layer` used here).
  - Premultiplies RGB by alpha in output.
- **Dependencies:** SRB must bind texture array + UBO correctly.
- **Integration role:** Displays offscreen multiview results per layer.
- **Risks:** UBO packing expectations must match host updates.
- **Study notes:** Layer-select visualization is controlled from CPU (`layer = 0/1`).

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/texture.frag.qsb`
- **Purpose:** Precompiled shader bundle for `texture.frag`.
- **Important symbols/config:** Opaque binary generated by `qsb`.
- **Dependencies:** Built from GLSL source and loaded from resources.
- **Integration role:** Runtime shader in onscreen pass.
- **Risks:** Source/binary mismatch if regeneration skipped.
- **Study notes:** Generated artifact; inspect source for behavior.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/texture.vert`
- **Purpose:** Vertex shader for fullscreen-ish quad rendering with optional Y flip.
- **Important symbols/config:**
  - Inputs: `position`, `texcoord`.
  - UBO fields: `mvp`, `flip`, `layer`; `flip` controls vertical texcoord inversion.
  - `gl_Position = mvp * position`.
- **Dependencies:** Host code writes `flip` based on `isYUpInFramebuffer()` and per-quad `mvp`.
- **Integration role:** Makes onscreen preview portable across backend coordinate conventions.
- **Risks:** Depends on exact UBO layout/offset discipline in host.
- **Study notes:** `layer` is present in block for layout compatibility with fragment shader UBO.

---

### `sources/desktop/qtbase/tests/manual/rhi/multiview/texture.vert.qsb`
- **Purpose:** Precompiled shader bundle for `texture.vert`.
- **Important symbols/config:** Binary output, not human-readable in this form.
- **Dependencies:** Produced by `qsb` from `texture.vert`.
- **Integration role:** Onscreen pass vertex stage asset.
- **Risks:** Stale generated file risk same as other `.qsb` artifacts.
- **Study notes:** Part of the four-file shader package required by this manual sample.

