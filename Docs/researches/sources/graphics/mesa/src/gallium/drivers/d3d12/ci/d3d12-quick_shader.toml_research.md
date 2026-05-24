# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-quick_shader.toml

Source group: `group-021024-5f7d85b3433c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-flakes.txt`
- **Purpose**: Declares known flaky Piglit tests for D3D12 CI so intermittent failures do not fail pipelines.
- **Important symbols/config**: Plain line-based patterns (`isoline`, `arb_timer_query`, fully-qualified `spec@...` test names). Comments record rationale and one historical failing job URL.
- **Dependencies**: Consumed by CI variable `PIGLIT_FLAKES` in D3D12 piglit jobs.
- **Integration role**: Stabilizes signal quality by separating nondeterministic failures from true regressions.
- **Risks**: Flake list can hide real regressions if entries become stale; wildcard-like short names (e.g., `isoline`) may over-match.
- **Study notes**: Periodically revalidate each entry and prune fixed issues; keep comments tied to reproducible failure evidence.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-quick_gl.toml`
- **Purpose**: Piglit suite definition for the “quick_gl” test profile on Windows.
- **Important symbols/config**: `piglit_folder="C:/piglit"`, `profile="quick_gl"`, `process_isolation=true`, `timeout=240`.
- **Dependencies**: Requires Piglit installed at `C:/piglit`; invoked via CI with `PIGLIT_SUITE`.
- **Integration role**: Runtime config for `test-d3d12-quick_gl` job.
- **Risks**: Hardcoded path and fixed timeout may break across runner images/perf variance.
- **Study notes**: `process_isolation=true` likely chosen to contain crash impact and improve triage.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-quick_gl.txt`
- **Purpose**: Expected-failure/crash/missing baseline for quick GL Piglit run on D3D12.
- **Important symbols/config**: Many `spec@...,(Fail|Crash|Missing)` entries; includes legacy GL, texture integer/texwrap, tessellation/geometry, WGL, multisample, ASTC, etc.
- **Dependencies**: Used as `PIGLIT_BASELINE` by `test-d3d12-quick_gl`.
- **Integration role**: Converts known broken coverage into “expected” outcomes so CI can detect only new deviations.
- **Risks**: Very large baseline can normalize broad functional gaps; high maintenance burden; stale entries reduce regression sensitivity.
- **Study notes**: Failure clusters suggest systemic weak areas (integer texture wrap paths, tessellation/GS primitive-id behavior, legacy fixed-function compatibility).

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-quick_shader.toml`
- **Purpose**: Piglit suite definition for shader-focused quick testing.
- **Important symbols/config**: `profile="quick_shader"` with same isolation/path/timeout pattern as quick_gl.
- **Dependencies**: Piglit runtime + CI `PIGLIT_SUITE`.
- **Integration role**: Config input for `test-d3d12-quick_shader`.
- **Risks**: Same as quick_gl TOML (path rigidity, timeout sensitivity).
- **Study notes**: Separate shader profile enables targeted regression monitoring independent of broader GL surface area.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-quick_shader.txt`
- **Purpose**: Baseline of expected shader-related failures/crashes for D3D12 Piglit quick shader run.
- **Important symbols/config**: Entries concentrated in ARB tessellation, GLSL geometry/primitive-id, variable indexing, barrier semantics; includes inline comment about TCS temporary-output optimization mismatch.
- **Dependencies**: Bound via `PIGLIT_BASELINE` in shader CI job.
- **Integration role**: Keeps shader CI actionable while known backend/compiler issues persist.
- **Risks**: Crash expectations may hide severe instability; comment indicates semantic divergence that may mask correctness bugs.
- **Study notes**: Focus debugging on TCS/TES interface usage, barrier behavior, and GS output indexing paths.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/d3d12-skips.txt`
- **Purpose**: Skiplist for tests not meaningful or not buildable in this Windows D3D12 Piglit environment.
- **Important symbols/config**: Pattern-based skips for EGL/GLES/Vulkan-on-Windows gaps, Linux-only extensions, timeout-heavy tests, logging bug with `>`, and GLUT-dependent `windowoverlap`.
- **Dependencies**: Injected through CI variable `PIGLIT_SKIPS`.
- **Integration role**: Reduces noise/runtime and avoids infrastructure-induced false negatives.
- **Risks**: Overbroad skip tokens (`gles`, `egl`) could suppress unexpected relevant tests if naming changes.
- **Study notes**: Distinguish environment limitations vs product limitations; revisit when runner/test packaging changes.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/gitlab-ci-inc.yml`
- **Purpose**: Shared GitLab CI templates for D3D12 test jobs.
- **Important symbols/config**:
  - `.d3d12-test`: Windows/MSVC test base, `GALLIUM_DRIVER=d3d12`, agility SDK vars, `GIT_STRATEGY=none`.
  - `.d3d12-test-piglit`: Piglit runner script (`_install/piglit_run.ps1`), runner tags, timeout/artifacts, `PIGLIT_SKIPS`/`PIGLIT_FLAKES`.
- **Dependencies**: Upstream templates (`.use-windows_test_msvc`, `.glon12-test-rules`, `.test-piglit`), `windows-msvc` artifacts, PowerShell scripts.
- **Integration role**: Centralizes D3D12 job behavior reused by concrete jobs.
- **Risks**: Runner tag pinning to GStreamer Windows can create capacity bottlenecks; `GIT_STRATEGY=none` assumes all needed artifacts are prebuilt/staged.
- **Study notes**: Agility SDK variables are critical for runtime D3D12 behavior consistency across runners.

### `sources/graphics/mesa/src/gallium/drivers/d3d12/ci/gitlab-ci.yml`
- **Purpose**: Concrete CI job declarations using shared D3D12 templates.
- **Important symbols/config**:
  - `test-d3d12-quick_gl`: suite `d3d12-quick_gl.toml`, baseline `d3d12-quick_gl.txt`.
  - `test-d3d12-quick_shader`: suite `d3d12-quick_shader.toml`, baseline `d3d12-quick_shader.txt`.
  - `test-d3d12-vainfo`: runs `_install/vainfo_run.ps1`.
- **Dependencies**: Includes `gitlab-ci-inc.yml`; depends on template behavior and referenced files/scripts.
- **Integration role**: Entry point wiring D3D12 CI coverage types (GL quick, shader quick, VA info).
- **Risks**: Baseline-heavy model can mask regressions without strict baseline hygiene; limited suite set may miss non-quick regressions.
- **Study notes**: Clean separation of suite config (`.toml`) and expected outcomes (`.txt`) supports incremental tightening over time.

