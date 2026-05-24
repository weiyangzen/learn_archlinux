# Research: sources/desktop/qtbase/tests/manual/rhi/msaatextureresolve/msaatextureresolve.cpp

Source group: `group-017296-2d2db32c9581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/msaatextureresolve/CMakeLists.txt`
- **Purpose:** Declares a Qt manual RHI test target `msaatextureresolve` and packages precompiled shader assets into the test binary as Qt resources.
- **Important symbols/configuration:** Uses `qt_internal_add_manual_test(...)` with `GUI`, source `msaatextureresolve.cpp`, and links `Qt::Gui` plus `Qt::GuiPrivate`. Resource aliases map shared shader binaries to `:/color.vert.qsb`, `:/color.frag.qsb`, `:/texture.vert.qsb`, `:/texture.frag.qsb`.
- **Dependencies:** Requires Qt internal build macros (`Qt6BuildInternals`, `STANDALONE_TEST` component in standalone mode), CMake 3.16+, and shared shader files from `../shared/`.
- **Integration role:** Build-system glue between shared RHI shader artifacts and the runtime shader-loading paths used in the test code (`getShader(":/...")`).
- **Risks:** Tight coupling to relative shader paths; if `../shared/*.qsb` move or aliases change, runtime shader lookup fails. Also depends on internal Qt build APIs (`qt_internal_*`) not intended for external projects.
- **Study notes:** Verify alias names match exact shader URIs used in C++; this file is the source of truth for resource embedding.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/msaatextureresolve/msaatextureresolve.cpp`
- **Purpose:** Manual graphics test validating QRhi multisample texture resolve flow for both color and depth-stencil: render to MSAA textures offscreen, resolve into non-MSAA textures, then sample resolved color for onscreen presentation.
- **Important symbols/configuration:**  
  - Global state struct `d` owns all `QRhiResource*` objects and transient render state.  
  - `customInit()` creates buffers, 4x MSAA color/depth textures, resolve targets (`d.tex`, `d.depthTex`), offscreen RT (`d.rt`) with `setResolveTexture` and `setDepthResolveTexture`, two pipelines (`d.triPs` offscreen, `d.ps` onscreen), SRBs, sampler, and initial upload batch.  
  - Feature gate checks only `QRhi::MultisampleTexture`; intentionally does **not** gate `ResolveDepthStencil`.  
  - `customRender()` updates uniforms, renders rotating triangle to MSAA RT, then renders textured quad to swapchain target.
- **Dependencies:** Relies on `../shared/examplefw.h` framework hooks (`Window::customInit/customRender/customRelease`, `m_r`, `m_sc`, `m_proj`, `m_rp`, `getShader`). Uses Qt RHI classes (`QRhi*`, `QRhiCommandBuffer`, `QMatrix4x4`), and shader resources embedded by CMake.
- **Integration role:** Serves as a backend capability/probing sample in Qt’s manual RHI test suite, especially for uncommon depth-stencil resolve behavior that is primarily validated via GPU capture tools.
- **Risks:**  
  - Depth resolve may be unsupported on some backends; code expects graceful non-functional behavior rather than strict skip, so visual output alone can hide failures.  
  - Hardcoded texture size (512x512) and sample count (4) may mask backend limits/perf issues.  
  - Correctness depends on matching pipeline sample count and render target sample count.  
  - Uses shared global mutable state `d`, so lifecycle/order bugs are possible if framework callbacks change.
- **Study notes:**  
  - Key verification path is frame inspection (e.g., RenderDoc) to confirm non-MSAA depth texture gets produced.  
  - Uniform buffer layout uses 68 bytes (`64` matrix + `4` scalar/flag), with explicit offsets (`0` and `64`), worth checking against shader expectations.

