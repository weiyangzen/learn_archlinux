# Research: sources/desktop/qtbase/tests/manual/rhi/displacement/material_domain.hlsl

Source group: `group-017285-9bcc599daa1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/CMakeLists.txt`
- **Purpose:** Defines a Qt manual RHI test target named `displacement` and bundles shader/texture assets.
- **Important symbols/config:** `qt_internal_add_manual_test`, `qt_internal_add_resource`, resource prefix `/`, `Qt::GuiPrivate` linkage, ImGui include via `../shared/imgui/imgui.cmakeinc`.
- **Dependencies/integration:** Builds `displacement.cpp`; embeds `.qsb` shaders and `heightmap.png`; hooks shared ImGui test UI infra.
- **Risks/study notes:** Depends on prebuilt `.qsb` files being present/current; `GuiPrivate` and internal test macros indicate non-public API/test-only usage.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/buildshaders`
- **Purpose:** Unix helper script to compile GLSL shaders into Qt shader packs (`.qsb`) and extract HLSL tessellation stages.
- **Important symbols/config:** `qsb --glsl 320es,410 --hlsl 50 --msl 12`; `--msltess` for vertex; tess options `--tess-mode triangles`, `--tess-vertex-count 3`; `qsb -r hlsl,50,...` extraction.
- **Dependencies/integration:** Requires `qsb` tool in PATH; outputs assets consumed by CMake resource packaging.
- **Risks/study notes:** No error handling or shebang portability beyond `/bin/sh`; regeneration required after shader edits.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/buildshaders.bat`
- **Purpose:** Windows equivalent shader build script.
- **Important symbols/config:** Same `qsb` targets/options as shell script; includes explicit HLSL extraction for hull/domain.
- **Dependencies/integration:** Used on Windows dev flows to refresh embedded shader binaries.
- **Risks/study notes:** Same stale-artifact risk; assumes `qsb.exe` available in environment.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/displacement.cpp`
- **Purpose:** Manual Qt RHI tessellation/displacement demo with runtime controls (ImGui), supporting wireframe/solid views.
- **Important symbols/config:**
  - Global state `d` holds all `QRhi*` resources.
  - `UBUF_SIZE = 80`; uniform layout written manually by `memcpy` (MVP + displacement/tess/useTex).
  - Feature gate: `QRhi::Tessellation` required.
  - Pipelines: `Patches` topology, `setPatchControlPointCount(3)`, two PSOs (`psWire` line polygon mode, `psSolid` fill).
  - SRB bindings: `b0` uniform buffer in tess control/eval, sampled texture at binding `1` in tess eval.
- **Dependencies/integration:** Uses shared framework (`examplefw.h`, `cube.h`), embedded `material.*.qsb`, and `heightmap.png`.
- **Risks/study notes:**
  - Uniform packing is brittle across shader layout edits; comments note HLSL injection fragility.
  - Hard `qFatal` on unsupported tessellation or missing texture.
  - `uv`/attribute offsets rely on `cube` buffer packing assumptions.
  - Manual release pool cleanup requires strict ownership discipline.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.frag`
- **Purpose:** Fragment shader visualizes interpolated normal as RGB.
- **Important symbols/config:** `layout(location=1) in vec3 in_normal`; output `fragColor = (normalize(in_normal)+1)/2`.
- **Dependencies/integration:** Final stage after tessellation evaluation; no lighting/material model.
- **Risks/study notes:** Diagnostic coloring only; useful for geometry/tessellation validation, not realistic shading.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.frag.qsb`
- **Purpose:** Compiled Qt shader bundle for fragment stage.
- **Important symbols/config:** Binary artifact; source-level details not inspectable here.
- **Dependencies/integration:** Loaded at runtime via `getShader(":/material.frag.qsb")`.
- **Risks/study notes:** Treat as generated file; regenerate from `material.frag` with `buildshaders*` when source changes.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.tesc`
- **Purpose:** GLSL tessellation control shader sets inner/outer tess factors and forwards per-vertex attrs.
- **Important symbols/config:** `layout(vertices=3) out`; std140 UBO (`mvp`, `displacementAmount`, `tessInner`, `tessOuter`, `useTex`); writes `gl_TessLevelOuter[0..2]` and `gl_TessLevelInner[0]`.
- **Dependencies/integration:** Consumed by patch pipeline in `displacement.cpp`; UBO must match CPU-side packing.
- **Risks/study notes:** Tess factors come directly from UI without clamping in shader; behavior at 0 relies on API rules.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.tesc.qsb`
- **Purpose:** Compiled Qt shader bundle for tessellation control stage.
- **Important symbols/config:** Binary generated artifact.
- **Dependencies/integration:** Runtime-loaded by QRhi; also used as input for extracted `material_hull.hlsl`.
- **Risks/study notes:** Keep synchronized with `material.tesc`; stale binary can mask source edits.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.tese`
- **Purpose:** GLSL tessellation evaluation shader computes displaced position from heightmap and normal.
- **Important symbols/config:**
  - `layout(triangles, fractional_odd_spacing, ccw) in`.
  - UBO + `sampler2D displacementMap` at binding `1`.
  - Luma-based displacement factor (`Rec.709` coefficients); `useTex` toggle fallback to `1.0`.
- **Dependencies/integration:** Uses tess factors from TCS and texture/sampler bound by SRB.
- **Risks/study notes:**
  - UV interpolation uses only `x`/`y` contributions (no `z * in_uv[2]`), same as HLSL domain shader; could be intentional but is atypical barycentric interpolation.
  - Displacement direction is vertex normal; may exaggerate seams depending on mesh normals.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.tese.qsb`
- **Purpose:** Compiled Qt shader bundle for tessellation evaluation stage.
- **Important symbols/config:** Binary generated artifact.
- **Dependencies/integration:** Runtime-loaded and also source for extracted `material_domain.hlsl`.
- **Risks/study notes:** Regenerate after TE shader edits to avoid cross-stage/API mismatches.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.vert`
- **Purpose:** Minimal vertex shader passing through position, UV, normal to tessellation pipeline.
- **Important symbols/config:** Inputs at locations `0/1/2`; outputs UV/normal at `0/1`; sets `gl_Position = vec4(position,1)`.
- **Dependencies/integration:** Expects vertex buffer layout defined in C++ (`position`, `uv`, `normal` streams).
- **Risks/study notes:** No transform here by design; all displacement and MVP transform happen in tess eval stage.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material.vert.qsb`
- **Purpose:** Compiled Qt shader bundle for vertex stage.
- **Important symbols/config:** Binary generated artifact.
- **Dependencies/integration:** Loaded by pipeline setup in `displacement.cpp`.
- **Risks/study notes:** Must be rebuilt when `material.vert` changes.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material_domain.hlsl`
- **Purpose:** Hand-written D3D domain shader equivalent of `material.tese`, enabling tessellation on HLSL backend.
- **Important symbols/config:** `cbuffer buf : register(b0)` with explicit `packoffset`; texture/sampler at `t1/s1`; `SampleLevel(..., 0.0)` required for `ds_5_0`; displacement logic mirrors GLSL.
- **Dependencies/integration:** Injected/extracted workflow via `qsb -r`; depends on exact register/layout compatibility with generated pipeline expectations.
- **Risks/study notes:** Very brittle to GLSL/UBO/register changes; same UV interpolation caveat (missing `z` term) as GLSL.

### FILE: `sources/desktop/qtbase/tests/manual/rhi/displacement/material_hull.hlsl`
- **Purpose:** Hand-written D3D hull shader equivalent of `material.tesc`.
- **Important symbols/config:** Patch constant function sets tess levels from UBO; attributes include `[domain("tri")]`, `[partitioning("integer")]`, `[outputtopology("triangle_cw")]`, `[outputcontrolpoints(3)]`.
- **Dependencies/integration:** Paired with domain shader for D3D tessellation path; UBO/register layout aligned with C++ buffer writes.
- **Risks/study notes:**
  - Partitioning/topology choices differ from GLSL TE declaration (`fractional_odd_spacing`, `ccw`), so backend output may not match exactly.
  - Manual semantic/layout mapping increases maintenance risk when upstream shader IO changes.

