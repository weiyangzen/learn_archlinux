# Research: sources/graphics/mesa/src/gallium/drivers/lima/ci/deqp-lima-mali450-piglit.toml

Source group: `group-021056-9845bf649bd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/deqp-lima-mali450-deqp.toml`
- Purpose: Defines the dEQP test suite configuration for Lima on Mali450 (GLES2 + EGL on Wayland/X11).
- Important symbols/configuration: Three `[[deqp]]` entries; shared `tests_per_group = 250`; fixed pbuffer surface args (`256x256`, hidden, `rgba8888d24s8ms0`); GLES block enforces `version_check = "GL ES 2.0.*git"` and `renderer_check = "Mali450"`; EGL blocks add `prefix = "wayland-"` / `"x11-"`.
- Dependencies: dEQP binaries and caselist files at `/deqp-gles/...`; CI harness that reads this TOML schema.
- Integration role: This is the suite definition referenced by CI jobs via `DEQP_SUITE=lima-mali450-deqp`.
- Risks: Hard-coded binary/caselist paths and strict renderer/version checks can break after image/layout changes; pbuffer-only config may miss window-system rendering issues except via EGL module coverage.
- Study notes: Prefixing is important because fail/flake lists include `wayland-`/`x11-`-prefixed test IDs.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/deqp-lima-mali450-piglit.toml`
- Purpose: Declares Piglit run settings for the same Lima target.
- Important symbols/configuration: Single `[[piglit]]` entry; `profile = "gpu"`; `process_isolation = true`; root at `/piglit`.
- Dependencies: Piglit checkout/image contents and CI runner support for this TOML schema.
- Integration role: Bound to CI by `DEQP_SUITE=lima-mali450-piglit`.
- Risks: `gpu` profile can be broad/long; process isolation improves stability but increases runtime overhead.
- Study notes: Actual skip/fail shaping happens in `lima-skips.txt` and `lima-fails.txt`, not here.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/gitlab-ci-inc.yml`
- Purpose: Shared GitLab CI fragments for Lima ARM test jobs.
- Important symbols/configuration: `.lima-rules` combines generic `.test`, `.lima-farm-rules`, `.gl-rules` plus `changes:` paths under Lima driver/winsys and `src/lima`; device template `.lava-meson-gxl-s805x-libretech-ac:arm64` sets `DEVICE_TYPE`, `DTB`, `FDO_CI_CONCURRENT: 4`, `GPU_VERSION: lima`, `FARM: lima`, `RUNNER_TAG`.
- Dependencies: External anchors (`.test`, `.lima-farm-rules`, `.gl-rules`, `.lava-arm64-test-gl`) defined elsewhere in Mesa CI; LAVA farm/device availability.
- Integration role: Centralizes trigger policy and hardware runner parameters reused by concrete jobs.
- Risks: Rule interactions can suppress expected runs; hardware template is tightly coupled to one board class and concurrency assumptions.
- Study notes: Comment `# 4 devices (2023-12-16)` documents capacity expectation.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/gitlab-ci.yml`
- Purpose: Declares concrete Lima Mali450 CI jobs.
- Important symbols/configuration: Includes `gitlab-ci-inc.yml`; defines `lima-mali450-deqp:arm64` and `lima-mali450-piglit:arm64`; both extend Lima rules + ARM GL test base + device template; deqp job sets `HWCI_START_WESTON: 1`; piglit job sets `PIGLIT_PLATFORM: gbm` and `parallel: 2`; both set `VISIBILITY_GROUP: "mesa-ci"`.
- Dependencies: Included file plus inherited templates/anchors from broader CI config.
- Integration role: Entry point that wires suite names to execution on real ARM64 Lima hardware.
- Risks: Weston's requirement is explicit only for dEQP job; piglit parallelization may amplify flakes/resource contention.
- Study notes: `DEQP_SUITE` values must match TOML suite files (`...-deqp` / `...-piglit`).

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/lima-fails.txt`
- Purpose: Baseline expected failures/crashes for Lima CI (both dEQP and Piglit), used to avoid red CI on known issues.
- Important symbols/configuration: Line format `test-id,Fail` or `test-id,Crash`; includes prefixed EGL IDs (`wayland-...`, `x11-...`) and unprefixed GLES/Piglit IDs; inline rationale comments for subsets (sRGB bordercolor behavior, known issue links, kernel/bookworm/piglit uprev notes).
- Dependencies: Test naming must match output emitted by configured suites; consumer script that applies expected-fail lists.
- Integration role: Stabilizes CI signal by separating regressions from long-standing Lima limitations/bugs.
- Risks: Very large static list can hide real regressions if patterns overlap evolving tests; stale entries after fixes reduce coverage pressure; mixed provenance notes imply environment-sensitive failures.
- Study notes: Clear failure clusters exist: depth/stencil ops, mipmap/filtering, GLSL variable indexing/maths, legacy OpenGL/PBO/FBO paths, texture formats/compression; a few `Crash` entries are high-priority triage candidates.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/lima-flakes.txt`
- Purpose: Records known flaky tests separate from hard fails.
- Important symbols/configuration: Two EGL sharing-threaded tests (Wayland and X11 variants) plus captured dEQP runtime error signature (`m_requiresRestart` assertion).
- Dependencies: Same test-ID matching and flake-handling logic in CI harness.
- Integration role: Keeps intermittent infrastructure/driver instability from causing deterministic job failure classification.
- Risks: Tiny list may underrepresent true flake surface; if flakes become stable fails, this file can mask trend unless periodically audited.
- Study notes: Both entries are platform-prefixed variants of the same logical test, indicating a common underlying issue.

## `sources/graphics/mesa/src/gallium/drivers/lima/ci/lima-skips.txt`
- Purpose: Regex-based skip list for CI test pruning (performance, unsupported feature levels, known crash/oom/timeout paths).
- Important symbols/configuration: Header warns lines are regex deletions (non-empty, non-`#`); includes broad capability skips (`gles3`, `opengl 3/4`, `glx@`), targeted problematic tests (dmesg-fail/oom/timeout), large extension-family skips, and “uprev Piglit in Mesa” additions.
- Dependencies: Consumer that interprets each line as regex and removes matching tests from generated test lists.
- Integration role: First-line test selection control before execution; reduces noise and runtime on constrained Lima hardware/driver capability.
- Risks: Regex semantics are powerful and dangerous; overbroad patterns can silently drop too much coverage; comments indicate historical accumulation and potential technical debt.
- Study notes: This file governs scope as much as pass/fail baselines do; periodic minimization and regex-audit are critical to keep CI meaningful.

