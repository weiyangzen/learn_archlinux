# Research: sources/desktop/qtbase/tests/manual/rhi/triquadcube/triangleoncuberenderer.cpp

Source group: `group-017319-e55f3593beb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/CMakeLists.txt`
- **Purpose:** Defines the `triquadcube` manual RHI test binary and packages shader/image assets into Qt resources.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(triquadcube ...)` builds the test with GUI + `Qt::GuiPrivate`.
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` normalizes runtime resource names (`:/color.vert.qsb`, etc.).
  - `qt_internal_add_resource(... PREFIX "/" ...)` exposes assets via root resource paths.
- **Dependencies:** Qt internal CMake API, Qt Gui + private API, shared artifacts from `../shared/`.
- **Integration role:** Build-system entrypoint for the CMake path; mirrors `.pro`/`.qrc` resource wiring.
- **Risks:** Reliance on `Qt::GuiPrivate` and internal CMake macros reduces external portability; missing/mis-aliased `.qsb` files breaks runtime shader loading.
- **Study notes:** Compare with `triquadcube.qrc` to confirm resource name parity across CMake/qmake builds.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/quadrenderer.cpp`
- **Purpose:** Renders an indexed quad while reusing another renderer’s graphics pipeline.
- **Important symbols/config:**
  - Static `vertexData` (pos/color/uv) + `indexData` (two triangles).
  - `m_ubuf` size `68` bytes: 64-byte MVP + 4-byte opacity.
  - `setPipeline()` injects external `QRhiGraphicsPipeline*` (from `TriangleRenderer`).
  - `queueDraw()` uses `drawIndexed(6)`.
- **Dependencies:** `QRhi*` object lifecycle, external pipeline compatibility (vertex layout/shaders), `QMatrix4x4`.
- **Integration role:** Secondary primitive in the sample scene; validates SRB override on shared pipeline.
- **Risks:** If injected pipeline layout mismatches quad vertex format, rendering is undefined; viewport set is commented out (assumes pass viewport state is suitable).
- **Study notes:** Key pattern is “shared PSO, distinct SRB/buffers” for pipeline reuse testing.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/quadrenderer.h`
- **Purpose:** Declares the lightweight quad renderer API and resource state.
- **Important symbols/config:** setters for `QRhi`, sample count, translation, and externally provided pipeline.
- **Dependencies:** Qt RHI types (`QRhiBuffer`, `QRhiShaderResourceBindings`, `QRhiGraphicsPipeline`).
- **Integration role:** Plugged into `triquadcube.cpp` only when not in triangle-only mode.
- **Risks:** `m_r`/`m_ps` are raw pointers with ordering assumptions (must be set before use).
- **Study notes:** No ownership abstraction; explicit `initResources/releaseResources` symmetry is required by caller.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/texturedcuberenderer.cpp`
- **Purpose:** Renders a textured cube with optional mipmap generation paths.
- **Important symbols/config:**
  - Feature toggles: `MIPMAP`, `AUTOGENMIPMAP`.
  - Loads `:/qt256.png` into `m_image`, uploads once, then clears `m_image`.
  - Texture flags: `MipMapped` + optional `UsedWithGenerateMips`.
  - Pipeline disables alpha writes (`TargetBlend.colorWrite = RGB`) to keep outputs clean.
  - Vertex input split into two bindings over one buffer: positions then UV block offset.
- **Dependencies:** `../shared/cube.h` vertex data layout, `:/texture.vert.qsb` + `:/texture.frag.qsb`, QRhi texture/sampler support.
- **Integration role:** Main textured geometry path in onscreen pass, exercising texture upload + sampling + depth.
- **Risks:** Hardcoded assumptions about `cube` memory layout; mip path behavior depends on backend support/perf.
- **Study notes:** Useful reference for QRhi mip upload strategies (manual chain vs `generateMips`).

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/texturedcuberenderer.h`
- **Purpose:** Declares textured cube renderer state and rendering lifecycle methods.
- **Important symbols/config:** Tracks image staging (`QImage m_image`), texture/sampler/SRB/pipeline, per-frame rotation.
- **Dependencies:** QRhi + Qt GUI math/image classes.
- **Integration role:** Initialized and driven by `Window::customInit/customRender/customRelease`.
- **Risks:** Raw pointer resource ownership and required call ordering are implicit.
- **Study notes:** Minimal API surface; all behavior is controlled internally except transform/sample count.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/triangleoncuberenderer.cpp`
- **Purpose:** Two-pass renderer: draws a triangle to offscreen texture, then maps it onto a cube.
- **Important symbols/config:**
  - Test toggles: `IMAGE_UNDER_OFFSCREEN_RENDERING`, `UPLOAD_UNDERLAY_ON_EVERY_FRAME`, `DS_ATT`, `DEPTH_TEXTURE`, `MRT`.
  - Offscreen target fixed at `512x512` (`OFFSCREEN_SIZE`).
  - Composes `TriangleRenderer m_offscreenTriangle` for pass-1 drawing.
  - Builds `QRhiTextureRenderTarget` variants (single color, MRT, depth-stencil buffer, or depth texture).
  - `queueOffscreenPass()` records dedicated begin/end pass before main swapchain pass.
- **Dependencies:** Shared cube data/shaders, `TriangleRenderer`, QRhi render-target APIs.
- **Integration role:** Exercises render-to-texture and pass chaining, plus optional attachment configurations.
- **Risks:** Compile-time toggles can enter less-tested paths; comments note possible validation warnings (intentional for testing).
- **Study notes:** Good map of QRhi offscreen setup permutations and compatibility-RP creation.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/triangleoncuberenderer.h`
- **Purpose:** Declares offscreen-to-texture cube renderer and its extra render-target resources.
- **Important symbols/config:** Holds offscreen RT objects (`m_rt`, `m_rp`, optional depth/MRT attachments) plus embedded `TriangleRenderer`.
- **Dependencies:** `trianglerenderer.h`, QRhi render-target/resource types.
- **Integration role:** Optional scene component controlled by `onScreenOnly` runtime flag.
- **Risks:** More complex cleanup ordering; offscreen and onscreen resources are tightly coupled.
- **Study notes:** API separates offscreen pass enqueue (`queueOffscreenPass`) from onscreen draw (`queueDraw`), matching frame graph order.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/trianglerenderer.cpp`
- **Purpose:** Baseline colored triangle renderer; also serves as reusable pipeline source for `QuadRenderer`.
- **Important symbols/config:**
  - Static interleaved `vertexData` (pos2 + color3 + extra uv-like floats).
  - Optional macro `VBUF_IS_DYNAMIC` switches vertex buffer update strategy.
  - Uniform buffer stores MVP + animated opacity (68 bytes).
  - Blending enabled with premultiplied defaults; supports multi-attachment via `m_colorAttCount`.
  - Optional depth-write mode (`m_depthWrite`) used by offscreen test path.
- **Dependencies:** `:/color.vert.qsb`, `:/color.frag.qsb`, QRhi graphics pipeline primitives.
- **Integration role:** Primary primitive; also embedded in `TriangleOnCubeRenderer` for offscreen pass.
- **Risks:** Shader/attribute contract is implicit; animation/state mutation occurs every frame and assumes single-threaded render flow.
- **Study notes:** Demonstrates compact “init once + per-frame update batch + draw” QRhi pattern.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/trianglerenderer.h`
- **Purpose:** Public interface/state for triangle rendering and optional behavior knobs.
- **Important symbols/config:** setters for scale, depth write, color attachment count, sample count; `pipeline()` getter exposes PSO for reuse.
- **Dependencies:** QRhi core classes, Qt math.
- **Integration role:** Central reusable renderer in this manual test.
- **Risks:** Exposed raw pipeline pointer reuse requires caller to ensure render-pass compatibility.
- **Study notes:** `setColorAttCount` + blend array logic specifically supports MRT/offscreen experiments.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/triquadcube.cpp`
- **Purpose:** Main manual test app wiring multiple renderers and optional backend/feature experiments.
- **Important symbols/config:**
  - Compile-time toggles: `USE_MSAA`, `USE_SRGB_SWAPCHAIN`, `READBACK_SWAPCHAIN`, `NO_VSYNC`, etc.
  - Global state struct `d` contains four renderer instances and runtime flags (`onScreenOnly`, `triangleOnly`).
  - `preInit()` mutates framework globals (`sampleCount`, swapchain/begin/end frame flags).
  - `customInit()` initializes resources and prints broad `QRhi::Feature` and `resourceLimit` diagnostics.
  - `customRender()` handles resize, optional offscreen pass, batched resource updates, debug markers, and optional swapchain readback-to-PNG callback.
- **Dependencies:** `examplefw.h` framework contract, all renderer classes, Qt file/timer/image APIs.
- **Integration role:** Orchestrator of frame flow and testing scenarios for RHI backends.
- **Risks:** Heavy compile-time switch matrix means some combinations may be unexercised; async readback callback captures frame index and allocates per readback.
- **Study notes:** Useful reference for end-to-end QRhi frame sequencing: offscreen pass -> resource updates -> onscreen pass -> optional readback.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/triquadcube.pro`
- **Purpose:** qmake build definition equivalent to CMake setup.
- **Important symbols/config:** `QT += gui-private`, explicit source/header lists, `RESOURCES = triquadcube.qrc`.
- **Dependencies:** qmake toolchain, Qt Gui private module.
- **Integration role:** Legacy/alternate build path for the same manual test.
- **Risks:** Needs manual sync with CMake file lists/resource mapping.
- **Study notes:** Confirms dual build-system maintenance burden in this test directory.

## `sources/desktop/qtbase/tests/manual/rhi/triquadcube/triquadcube.qrc`
- **Purpose:** Declares embedded runtime resources for shaders and texture image.
- **Important symbols/config:** Aliases map shared files to root resource names (`color.vert.qsb`, `texture.frag.qsb`, `qt256.png`).
- **Dependencies:** Files in `../shared/`.
- **Integration role:** Supports qmake build path; runtime shader/image loading in renderer code relies on these aliases.
- **Risks:** Alias mismatch with code paths would fail shader/image loads.
- **Study notes:** Resource names are intentionally aligned with CMake aliasing for parity across build systems.

