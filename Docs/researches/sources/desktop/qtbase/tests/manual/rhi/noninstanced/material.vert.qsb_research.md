# Research: sources/desktop/qtbase/tests/manual/rhi/noninstanced/material.vert.qsb

Source group: `group-017300-7b2ac619de5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/CMakeLists.txt`
- **Purpose:** Defines the `noninstanced` manual RHI test target and embeds precompiled shader binaries as Qt resources.
- **Important symbols/configuration:**
  - `qt_internal_add_manual_test(noninstanced ...)`
  - Links `Qt::Gui` and `Qt::GuiPrivate`
  - Resource files: `material.vert.qsb`, `material.frag.qsb` under resource prefix `/`
- **Dependencies:** Qt internal CMake APIs, Qt GUI modules, generated `.qsb` shader artifacts.
- **Integration role:** Build-system entry point for CMake-based Qt builds; ensures runtime shader loading via `:/material.*.qsb`.
- **Risks:** Build/runtime break if `.qsb` files are missing or stale relative to `.vert/.frag`.
- **Study notes:** Compare with `.pro/.qrc` path for qmake parity.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/buildshaders.bat`
- **Purpose:** Compiles GLSL shaders into Qt shader pack binaries (`.qsb`) for multiple graphics backends.
- **Important symbols/configuration:**
  - Uses `qsb`
  - Targets: `--glsl "100 es,120,150" --hlsl 50 --msl 12`
- **Dependencies:** `qsb` tool availability; source files `material.vert`, `material.frag`.
- **Integration role:** Manual shader asset generation step (especially for Windows workflow).
- **Risks:** Not automatically invoked by build; artifacts can drift from sources.
- **Study notes:** Verify whether CI or developer docs enforce regeneration.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/material.frag`
- **Purpose:** Fragment shader outputs interpolated RGB color from vertex stage.
- **Important symbols/configuration:**
  - Input `layout(location = 0) in vec3 vColor`
  - Output `layout(location = 0) out vec4 fragColor`
- **Dependencies:** Vertex shader must write matching location/type.
- **Integration role:** Final color stage in the manual test pipeline.
- **Risks:** Minimal; tightly coupled to vertex output contract.
- **Study notes:** Shader is intentionally simple to isolate non-instanced draw overhead.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/material.frag.qsb`
- **Purpose:** Precompiled Qt shader package for fragment stage.
- **Important symbols/configuration:** Binary artifact; not human-reviewable here.
- **Dependencies:** Produced from `material.frag` via `qsb`.
- **Integration role:** Runtime-loaded shader resource (`:/material.frag.qsb`).
- **Risks:** Binary/source mismatch if not regenerated after shader edits.
- **Study notes:** Treat as generated file; audit generation process rather than binary contents.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/material.vert`
- **Purpose:** Vertex shader applies MVP transform plus per-object translation; forwards per-object color.
- **Important symbols/configuration:**
  - Input `layout(location = 0) in vec4 position`
  - UBO (`std140`, binding `0`) with `mat4 mvp`, `vec3 translation`, `vec3 color`
  - Constructs translation matrix `t`, computes `gl_Position = ubuf.mvp * t * position`
- **Dependencies:** CPU-side UBO layout/offsets must match `std140` packing.
- **Integration role:** Core per-draw variation mechanism replacing instancing.
- **Risks:** Manual byte-offset updates in C++ are fragile against layout changes.
- **Study notes:** Validate offsets (`64`, `80`) against std140 alignment expectations.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/material.vert.qsb`
- **Purpose:** Precompiled Qt shader package for vertex stage.
- **Important symbols/configuration:** Binary artifact; opaque in source review.
- **Dependencies:** Generated from `material.vert` with `qsb`.
- **Integration role:** Runtime-loaded shader resource (`:/material.vert.qsb`).
- **Risks:** Staleness relative to source shader; backend compatibility depends on generation flags.
- **Study notes:** Regenerate with `buildshaders.bat` after vertex shader edits.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/noninstanced.cpp`
- **Purpose:** Manual Qt RHI test stressing non-instanced rendering with many per-draw uniform updates (`INSTANCE_COUNT = 25000`).
- **Important symbols/configuration:**
  - Global state `d` holds buffers, SRBs, pipeline, instance data.
  - One shared immutable vertex buffer (`cube` geometry).
  - Per-instance dynamic UBO (`92` bytes) and per-instance SRB.
  - Per-frame: update all UBOs, then issue 25k draw calls (`draw(36)` each).
  - Uses `Qt::GuiPrivate`/example framework (`examplefw.h`, `cube.h`).
- **Dependencies:** QRhi API, example framework window lifecycle (`customInit/customRender/customRelease`), shaders in resources.
- **Integration role:** Bench/behavior test contrasting instanced vs non-instanced strategy; exercises backend command submission and UBO update patterns.
- **Risks:**
  - Heavy CPU/GPU workload (25k resource binds + draws/frame).
  - High memory/resource count (25k UBOs + 25k SRBs).
  - Hardcoded UBO byte offsets rely on shader layout assumptions.
  - Repeated `setGraphicsPipeline` inside loop may add avoidable overhead.
- **Study notes:** Good candidate for profiling bind/update cost, SRB reuse behavior, and backend differences.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/noninstanced.pro`
- **Purpose:** qmake project definition for same manual test.
- **Important symbols/configuration:**
  - `QT += gui-private`
  - Sources: `noninstanced.cpp`
  - Resources: `noninstanced.qrc`
- **Dependencies:** qmake build flow, Qt GUI private module.
- **Integration role:** Legacy/parallel build system path alongside CMake.
- **Risks:** Potential divergence from CMake config over time.
- **Study notes:** Keep shader/resource lists aligned across `.pro`, `.qrc`, and CMake.

## `sources/desktop/qtbase/tests/manual/rhi/noninstanced/noninstanced.qrc`
- **Purpose:** Embeds shader binaries into Qt resource system.
- **Important symbols/configuration:**
  - Includes `material.vert.qsb`, `material.frag.qsb` in default `qresource`.
- **Dependencies:** Generated `.qsb` files must exist at build time.
- **Integration role:** Enables `getShader(":/material.*.qsb")` loading in runtime code.
- **Risks:** Missing/stale artifacts break shader loading or cause outdated behavior.
- **Study notes:** Resource paths match usage in `noninstanced.cpp`; verify both build systems package same files.

