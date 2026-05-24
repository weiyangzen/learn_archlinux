# Research: sources/desktop/qtbase/tests/manual/rhi/tex3d/texture3d.frag.qsb

Source group: `group-017316-e8523b0152a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/CMakeLists.txt`
- **Purpose:** Defines a Qt manual RHI test executable `tex3d` and embeds precompiled shader assets.
- **Important symbols/config:** `qt_internal_add_manual_test(tex3d ...)`, links `Qt::Gui` and `Qt::GuiPrivate`; resource list `texture3d.vert.qsb`, `texture3d.frag.qsb`; resource prefix `/`.
- **Dependencies:** Qt internal CMake API and Qt RHI test infrastructure.
- **Integration role:** Build-system entry for CMake-based Qt builds; ensures shaders are available at runtime via `:/texture3d.*.qsb`.
- **Risks:** Uses internal Qt build macros (`qt_internal_*`), so portability outside Qt source tree is low; missing `.qsb` files breaks runtime shader loading.
- **Study notes:** Confirms this test expects offline shader compilation artifacts, not raw GLSL at runtime.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/buildshaders.bat`
- **Purpose:** Compiles GLSL vertex/fragment shaders into `.qsb` packages.
- **Important symbols/config:** `qsb --glsl "300 es,150" --hlsl 50 --msl 12 -c ... -o ...`; targets multiple graphics backends.
- **Dependencies:** Qt Shader Baker tool (`qsb`) in PATH.
- **Integration role:** Developer utility to refresh shader binaries consumed by `.qrc`/CMake resources.
- **Risks:** Windows batch only; stale `.qsb` can diverge from `.vert`/`.frag` sources.
- **Study notes:** Cross-backend targets indicate test is intended to run across OpenGL/ES, D3D (HLSL), and Metal.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/tex3d.cpp`
- **Purpose:** Manual RHI sample/test for 3D textures: upload slice data, render into one slice, optionally generate mipmaps, then sample 3 slices onto screen quads.
- **Important symbols/config:**
  - `TEXTURE_DEPTH = 3`, `MIPMAP = true`.
  - Global state struct `d` holding `QRhi*` resources and per-frame data.
  - `customInit()`: creates 3D texture (`RGBA8`, render-target capable, optional mip flags), uploads slices 0/2 from `QImage`, binds slice 1 as render target.
  - Uniform layout uses 72-byte stride (`mat4 + int flip + int idx`) with dynamic offsets.
  - `customRender()`: renders clear color into slice 1 each frame, regenerates mips, then draws three indexed quads with different `idx` offsets.
- **Dependencies:** `examplefw.h` test harness (`Window`, `m_r`, `m_sc`, `m_rp`), Qt GUI/image/painter, QRhi classes.
- **Integration role:** Core behavioral test logic validating 3D texture layer addressing, render-to-layer, coordinate flipping differences, and mipmap behavior.
- **Risks:**
  - No hard fail when `ThreeDimensionalTextures` unsupported (warning only), so later resource creation may fail depending on backend behavior.
  - Magic constants (`72`, offset `64/68`) depend on std140 packing assumptions; fragile if struct changes.
  - Manual resource pool cleanup must stay in sync with allocations.
- **Study notes:** Good reference for QRhi `QRhiTextureUploadEntry(layer, level, ...)`, `QRhiColorAttachment::setLayer()`, and dynamic UBO offset usage across multiple draws.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/tex3d.pro`
- **Purpose:** qmake project definition for the same manual test.
- **Important symbols/config:** `TEMPLATE = app`, `QT += gui-private`, `SOURCES = tex3d.cpp`, `RESOURCES = tex3d.qrc`.
- **Dependencies:** qmake toolchain and private Qt GUI module APIs.
- **Integration role:** Legacy/alternative build path alongside CMake.
- **Risks:** Requires private module (`gui-private`), unsuitable for stable external API expectations.
- **Study notes:** Confirms dual build-system support in Qt test tree.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/tex3d.qrc`
- **Purpose:** Qt resource manifest embedding precompiled shader binaries.
- **Important symbols/config:** `<file>texture3d.vert.qsb</file>`, `<file>texture3d.frag.qsb</file>`.
- **Dependencies:** `.qsb` files must exist in project directory.
- **Integration role:** Enables runtime shader fetch via `:/texture3d.vert.qsb` and `:/texture3d.frag.qsb`.
- **Risks:** Resource/runtime mismatch if filenames or paths change without code updates.
- **Study notes:** Mirrors CMake resource setup; both build paths depend on same shader artifacts.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/texture3d.frag`
- **Purpose:** Fragment shader sampling a 3D texture slice selected by uniform index.
- **Important symbols/config:** UBO `buf { mat4 mvp; int flip; int idx; }`; `sampler3D tex`; maps `idx` 0/1/2 to `w` 0.0/0.5/1.0.
- **Dependencies:** Matching UBO layout/offsets from C++ and bound texture/sampler at binding 1.
- **Integration role:** Verifies slice addressing in shader sampling and alpha-premultiplied output (`vec4(c.rgb * c.a, c.a)`).
- **Risks:** Hardcoded index-to-depth mapping assumes exactly 3 slices and normalized depth coordinates.
- **Study notes:** `flip`/`mvp` are present but unused in fragment stage (shared UBO with vertex shader).

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/texture3d.frag.qsb`
- **Purpose:** Precompiled Qt shader package for fragment stage.
- **Important symbols/config:** Binary artifact; human-readable source is `texture3d.frag`.
- **Dependencies:** Generated by `qsb` (see `buildshaders.bat`).
- **Integration role:** Runtime-consumable shader blob loaded by `getShader(":/texture3d.frag.qsb")`.
- **Risks:** Opaque binary in source control; hard to review diffs; can become stale if source GLSL changes.
- **Study notes:** Treat as derived file; inspect/update generation pipeline rather than blob contents.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/texture3d.vert`
- **Purpose:** Vertex shader applying MVP transform and optional Y flip for texture coordinates.
- **Important symbols/config:** Inputs `position` (loc 0), `texcoord` (loc 1); UBO with `mvp`, `flip`, `idx`; flips `v_texcoord.y` when `flip != 0`.
- **Dependencies:** Vertex input layout in C++ (`Float2` position + `Float2` texcoord packed into vec4 input), dynamic UBO updates.
- **Integration role:** Handles backend/framebuffer orientation differences for rendered-to-texture slice display.
- **Risks:** Input declaration `vec4 position` relies on implicit `z/w` defaults when only 2 floats are supplied by vertex buffer.
- **Study notes:** Shared UBO with fragment shader keeps bindings simple across stages.

### `sources/desktop/qtbase/tests/manual/rhi/tex3d/texture3d.vert.qsb`
- **Purpose:** Precompiled Qt shader package for vertex stage.
- **Important symbols/config:** Binary artifact corresponding to `texture3d.vert`.
- **Dependencies:** `qsb` generation and resource embedding.
- **Integration role:** Loaded by pipeline creation through `getShader(":/texture3d.vert.qsb")`.
- **Risks:** Same derived-binary maintenance risk as fragment `.qsb`.
- **Study notes:** Validation should focus on source GLSL and generation command, not binary internals.

