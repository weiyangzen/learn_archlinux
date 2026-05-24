# Research: sources/desktop/qtbase/tests/manual/rhi/hdr/hdrtexture.frag.qsb

Source group: `group-017289-dbb185340667`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/hdr/CMakeLists.txt`
- **Purpose:** Declares a Qt manual test executable `hdr`, links required GUI/RHI internals, embeds precompiled shader assets, and wires shared ImGui test harness support.
- **Important symbols/config:**  
  - `qt_internal_add_manual_test(hdr ...)` creates manual test target.  
  - `Qt::Gui`, `Qt::GuiPrivate` indicate use of public + private Qt GUI/RHI APIs.  
  - `qt_internal_add_resource(... hdrtexture.vert.qsb, hdrtexture.frag.qsb)` packages shader binaries into `:/` resource path.  
  - `imgui_base` + `include(imgui.cmakeinc)` inject shared ImGui setup for this test.
- **Dependencies:** Qt internal build macros, Qt GUI modules, `../shared/imgui` support files, generated `.qsb` shader files.
- **Integration role:** Build-system entry point that makes runtime resource lookups like `:/hdrtexture.vert.qsb` succeed in `hdr.cpp`.
- **Risks:** Tight coupling to Qt internal APIs/macros and relative shared-path layout; missing `.qsb` artifacts breaks runtime shader loading.
- **Study notes:** This file is minimal but critical for resource packaging; shader source edits require regenerating `.qsb`.

## `sources/desktop/qtbase/tests/manual/rhi/hdr/buildshaders.bat`
- **Purpose:** Regenerates shader binaries from GLSL source using Qt Shader Baker (`qsb`).
- **Important symbols/config:**  
  - `qsb --qt6 hdrtexture.vert -o hdrtexture.vert.qsb`  
  - `qsb --qt6 hdrtexture.frag -o hdrtexture.frag.qsb`
- **Dependencies:** `qsb` tool available in PATH, shader source files in same directory.
- **Integration role:** Produces the exact `.qsb` files embedded by CMake and consumed at runtime by `getShader(":/...qsb")`.
- **Risks:** Batch script is Windows-specific; stale binaries can silently mismatch edited GLSL if script is not rerun.
- **Study notes:** Treat as asset-generation step, not runtime logic.

## `sources/desktop/qtbase/tests/manual/rhi/hdr/hdr.cpp`
- **Purpose:** Manual HDR/scRGB/P3 test app using QRhi + ImGui, rendering a textured cube from `.hdr` image data and exposing SDR/HDR controls.
- **Important symbols/config:**  
  - `loadHdr(...)`: custom Radiance `.hdr` decoder supporting `FORMAT=32-bit_rle_rgbe`, output `RGBA32F`.  
  - Global state struct `d`: owns GPU resources, HDR toggles, tonemapping params, UI state, rotation, input file.  
  - `preInit()`: CLI contract (`scrgb|p3|sdr` and `file <path>`), sets `swapchainFormat`.  
  - `customInit()`: allocates buffers/texture/sampler/SRB/pipeline; uploads cube geometry and HDR texture; sets uniform flags (`flip`, `sdr`).  
  - `customRender()`: late-reads `hdrInfo()`, updates MVP + tonemap uniforms, scales SDR clear color in HDR mode, draws cube + ImGui.  
  - `customGui()`: interactive controls and platform HDR diagnostics (`luminance limits`, `scene/display referred`, SDR white level).
- **Dependencies:** `examplefw.h` framework hooks/macros, `cube.h` vertex data, Qt RHI types (`QRhi*`), ImGui, resource shaders `:/hdrtexture.*.qsb`.
- **Integration role:** Core runtime of the manual test; bridges command-line mode selection, HDR asset decode, QRhi pipeline, and diagnostic UI.
- **Risks:**  
  - Minimal argument validation (`args[index+1]` can overrun if `file` has no value).  
  - Decoder robustness: malformed RLE paths may produce partial/undefined scanline handling.  
  - Potential leak on early failure paths after resource creation (depends on framework lifecycle).  
  - Uses `Qt::GuiPrivate`/manual test infrastructure, not production-stable API surface.
- **Study notes:** Key offsets in UBO must match GLSL std140 layout and field order; color-management behavior differs by platform (`SceneReferred` Windows vs `DisplayReferred` macOS).

## `sources/desktop/qtbase/tests/manual/rhi/hdr/hdrtexture.frag`
- **Purpose:** Fragment shader for HDR texture sampling, optional tonemapping, and SDR fallback gamma conversion.
- **Important symbols/config:**  
  - UBO fields: `mvp`, `flip`, `sdr`, `tonemapInMax`, `tonemapOutMax` (only some used in fragment stage).  
  - `linearToSRGB(...)`: polynomial approximation for linear→sRGB.  
  - `simpleReinhardTonemapper(...)`: scales by input max, Reinhard compresses, scales to output max.  
  - Main branch logic: tonemap if `tonemapInMax != 0`, else apply linear→sRGB if `sdr != 0`.
- **Dependencies:** Matching UBO layout/offsets from CPU (`hdr.cpp`), sampled HDR texture bound at `binding=1`.
- **Integration role:** Encodes the test’s key color pipeline behavior differences between HDR and SDR windows.
- **Risks:**  
  - `tonemapInMax != 0` as toggle is implicit and fragile if tiny nonzero values appear.  
  - Tonemapper is intentionally simple; may not represent high-quality HDR tone mapping behavior.
- **Study notes:** Premultiplies output (`c.rgb * c.a`) before write; alpha is fixed to 1.0 for decoded HDR texture in current CPU path.

## `sources/desktop/qtbase/tests/manual/rhi/hdr/hdrtexture.frag.qsb`
- **Purpose:** Precompiled Qt shader package artifact for `hdrtexture.frag`.
- **Important symbols/config:** Binary container generated by `qsb --qt6`; not intended for manual edits/diffs.
- **Dependencies:** Produced from `hdrtexture.frag`; consumed via Qt resource system.
- **Integration role:** Runtime-loadable shader bytecode bundle compatible with Qt RHI backends.
- **Risks:** Binary drift if source changes without regeneration; opaque in reviews.
- **Study notes:** Verify provenance by regenerating with `buildshaders.bat` (or equivalent qsb command on host OS).

## `sources/desktop/qtbase/tests/manual/rhi/hdr/hdrtexture.vert`
- **Purpose:** Vertex shader transforming cube vertices and conditionally flipping V texture coordinate.
- **Important symbols/config:**  
  - Inputs: `position` (loc 0), `texcoord` (loc 1).  
  - Outputs: `v_texcoord`.  
  - UBO includes `mvp`, `flip`, plus extra fields to keep layout aligned with fragment UBO block.
  - `gl_Position = mvp * position`.
- **Dependencies:** Vertex input layout in `hdr.cpp` must match attribute locations/types/strides.
- **Integration role:** Geometry transform stage paired with fragment shader; `flip` supports texture origin differences.
- **Risks:** UBO field naming mismatch (`tonemapInMaxNits`/`OutMaxNits` vs fragment names) is harmless structurally but can confuse maintenance.
- **Study notes:** Shared block layout across stages is what matters; semantics come from CPU-side offsets.

## `sources/desktop/qtbase/tests/manual/rhi/hdr/hdrtexture.vert.qsb`
- **Purpose:** Precompiled Qt shader package artifact for `hdrtexture.vert`.
- **Important symbols/config:** Binary `.qsb` generated by `qsb`; embedded as Qt resource.
- **Dependencies:** Generated from `hdrtexture.vert`; loaded by `getShader(":/hdrtexture.vert.qsb")`.
- **Integration role:** Backend-portable vertex shader package used by the graphics pipeline.
- **Risks:** Source/binary mismatch if regeneration step is skipped.
- **Study notes:** Treat as build output; inspect/modify the GLSL source instead.

