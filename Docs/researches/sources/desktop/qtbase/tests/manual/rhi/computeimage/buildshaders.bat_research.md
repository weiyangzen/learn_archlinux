# Research: sources/desktop/qtbase/tests/manual/rhi/computeimage/buildshaders.bat

Source group: `group-017281-d3dab6592773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/CMakeLists.txt`
- **Purpose:** Defines the `computeimage` manual RHI test target and embeds runtime resources.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(computeimage ...)`
  - Links `Qt::Gui` and `Qt::GuiPrivate`
  - Resource aliases for shared assets (`qt256.png`, `texture.frag.qsb`, `texture.vert.qsb`)
  - `qt_internal_add_resource(... PREFIX "/" ...)` packs shader/image files into Qt resource system.
- **Dependencies:** Qt internal CMake API, `computeimage.cpp`, shared shader/image files, `image.comp.qsb`.
- **Integration role:** Build-system entry for Qt’s CMake flow; ensures `:/...` paths used in C++ resolve at runtime.
- **Risks:** Alias/path drift between shared assets and code; missing `image.comp.qsb` generation can break runtime shader load.
- **Study notes:** Confirms this test is resource-driven (no filesystem shader lookup at runtime).

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/buildshaders.bat`
- **Purpose:** Compiles GLSL compute shader into Qt shader pack format (`.qsb`).
- **Important symbols/config:**
  - `qsb --glsl "310 es,430" --hlsl 50 --msl 12 image.comp -o image.comp.qsb`
- **Dependencies:** `qsb` tool from Qt shader pipeline; source `image.comp`.
- **Integration role:** Produces portable shader package consumed by `getShader(":/image.comp.qsb")`.
- **Risks:** Manual script implies potential stale artifact if not re-run after shader edits; platform/profile targets must match backend needs.
- **Study notes:** Target profiles indicate cross-API intent (GL ES/GL, HLSL, MSL).

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/computeimage.cpp`
- **Purpose:** Manual QRhi sample showing compute image load/store, then rendering the computed texture in a graphics pass.
- **Important symbols/config:**
  - Global state struct `d` holds all GPU resources and animation state (`factor`).
  - `customInit()` creates:
    - Compute resources: `texIn`, `texOut`, `computeUBuf`, compute SRB, `QRhiComputePipeline`.
    - Graphics resources: quad vertex/index buffers, `ubuf` (MVP + flip flag), sampler, graphics SRB, `QRhiGraphicsPipeline`.
  - Compute bindings:
    - `binding 0`: uniform buffer (`factor`)
    - `binding 1`: `imageLoad` from `texIn`
    - `binding 2`: `imageStore` to `texOut`
  - `customRender()`:
    - Updates uniforms (`factor`, MVP)
    - Dispatches compute with `imageSize/16`
    - Draws fullscreen-ish quad sampling `texOut`.
  - `customRelease()` deletes pooled resources.
- **Dependencies:** `../shared/examplefw.h` framework, QRhi feature `Compute`, resource shaders/images via `:/...`.
- **Integration role:** Core executable logic validating compute+graphics interop in Qt RHI abstraction.
- **Risks:**
  - Dispatch uses integer division by 16; assumes dimensions map cleanly to local size.
  - Shader samples `pos ± ivec2(1,1)` without explicit boundary guard in shader.
  - Uses `Qt::GuiPrivate`/internal RHI APIs; not stable public API surface.
- **Study notes:** Good reference for dual-pass command buffer sequencing (`beginComputePass` then render `beginPass`) and SRB binding parity with shader layout.

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/computeimage.pro`
- **Purpose:** Legacy qmake project definition for the same manual test.
- **Important symbols/config:**
  - `TEMPLATE = app`
  - `QT += gui-private`
  - `SOURCES = computeimage.cpp`
  - `RESOURCES = computeimage.qrc`
- **Dependencies:** qmake build flow, Qt Gui private module.
- **Integration role:** Alternate build entry alongside CMake.
- **Risks:** Dual build metadata (qmake + CMake) can diverge over time.
- **Study notes:** Confirms private API reliance (`gui-private`).

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/computeimage.qrc`
- **Purpose:** Qt resource manifest for shader/image assets.
- **Important symbols/config:**
  - Includes `image.comp.qsb`
  - Aliases shared files to names expected by code (`texture.vert.qsb`, `texture.frag.qsb`, `qt256.png`).
- **Dependencies:** Generated `image.comp.qsb`, shared assets under `../shared/`.
- **Integration role:** Enables `QLatin1String(":/...")` lookups in runtime.
- **Risks:** Alias mismatch would break shader/image load paths.
- **Study notes:** Resource names mirror CMake aliasing scheme; consistent runtime contract.

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/image.comp`
- **Purpose:** GLSL compute shader that derives grayscale output from neighbor differences of input image.
- **Important symbols/config:**
  - `#version 440`
  - `layout(local_size_x = 16, local_size_y = 16)`
  - `UniformBuffer` binding `0` with `float factor`
  - `texIn` readonly image2D at binding `1`, `texOut` writeonly image2D at binding `2`
  - Core math: `diff = imageLoad(pos+d) - imageLoad(pos-d)`, grayscale from channel sum scaled by `factor`.
- **Dependencies:** Binding layout must match C++ `QRhiShaderResourceBinding` setup.
- **Integration role:** Compute stage producing texture used in fragment sampling pass.
- **Risks:** No bounds checks for edge pixels on `pos ± d`; behavior depends on image load rules/backend robustness.
- **Study notes:** Demonstrates minimal image load/store pipeline and uniform-driven temporal effect (`factor` updates each frame).

### `sources/desktop/qtbase/tests/manual/rhi/computeimage/image.comp.qsb`
- **Purpose:** Compiled Qt shader bundle artifact consumed at runtime.
- **Important symbols/config:** Binary payload; human-readable inspection is not practical from this view.
- **Dependencies:** Generated from `image.comp` via `qsb` (`buildshaders.bat`).
- **Integration role:** Runtime shader source for compute pipeline (`getShader(":/image.comp.qsb")`).
- **Risks:** Can become stale relative to `image.comp`; binary diffs are opaque in review.
- **Study notes:** Treat as build artifact; source-of-truth logic is in `image.comp` plus shader build command.

