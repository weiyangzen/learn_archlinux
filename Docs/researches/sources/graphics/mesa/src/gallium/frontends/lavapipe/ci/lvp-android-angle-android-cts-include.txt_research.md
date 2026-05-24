# Research: sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-android-angle-android-cts-include.txt

Source group: `group-021185-cae86ceb4fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/deqp-android-angle-lavapipe.toml`
- Purpose: Defines Android/ANGLE + lavapipe dEQP suites (GLES sanity check, Vulkan AHB subset, Vulkan WSI subset, EGL set).
- Important symbols/config: `[[deqp]]` blocks, `include`, `deqp_args` (pbuffer/hidden 256x256), `version_check = "GL ES 3.1.*ANGLE 2.1.1 git"`, `renderer_check` (`ANGLE.*llvmpipe` / `llvmpipe`).
- Dependencies: `/data/deqp/*` binaries and caselists (`gles2-main.txt`, `vk-main.txt`, `egl-main.txt`) in Android test image.
- Integration role: Selected by `DEQP_SUITE=android-angle-lavapipe` in CI job.
- Risks: Hardcoded ANGLE version string is brittle; GLES coverage is only one probe test; WSI block has no explicit renderer check.
- Study notes: This file is a smoke/regression gate for guest ANGLE-on-lavapipe behavior, not full conformance.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/deqp-lvp-asan.toml`
- Purpose: ASAN-oriented Vulkan CTS config for lavapipe.
- Important symbols/config: `tests_per_group = 1` (max isolation), `renderer_check = "llvmpipe"`.
- Dependencies: VK CTS binary/caselist under `/deqp-vk/...`.
- Integration role: Used by `DEQP_SUITE=lvp-asan` CI jobs.
- Risks: Extremely slow without heavy fractioning; broad test surface can expose intermittent sanitizer-only failures.
- Study notes: Per-test grouping is intentional for cleaner ASAN crash attribution.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/deqp-lvp.toml`
- Purpose: Main lavapipe Vulkan CTS run plus secondary NIR stress pass.
- Important symbols/config: main block uses `tests_per_group = 5000`, `fraction = 3`; stress block uses `fraction = 100`, `prefix = "nir-stress="`, env `NIR_DEBUG = "clone,serialize"`.
- Dependencies: Same VK CTS paths as ASAN.
- Integration role: Baseline CI throughput run + periodic shader IR clone/serialize validation.
- Risks: Fractional runs can miss regressions until full/manual jobs; stress-only failures require prefixed expectation entries.
- Study notes: `nir-stress=` prefix ties directly to prefixed fail/flake entries in allowlists.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/gitlab-ci-inc.yml`
- Purpose: Reusable lavapipe GitLab CI templates/rules.
- Important symbols/config: `.lavapipe-rules`, `.lavapipe-manual-rules`, `.lavapipe-test`; `lavapipe_file_list` change triggers; vars `VK_DRIVER=lvp`, `LVP_POISON_MEMORY=1`, `HWCI_START_WESTON=1`.
- Dependencies: External template anchors (`.test`, `.vulkan-rules`, `.test-vk`, etc.) defined elsewhere in Mesa CI.
- Integration role: Shared base for vkcts, asan, vkd3d, traces, and Android jobs.
- Risks: Change-list gating can miss relevant regressions outside listed paths; poisoned memory can increase runtime and flake probability.
- Study notes: This file controls when lavapipe jobs appear at all, not just how they execute.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/gitlab-ci.yml`
- Purpose: Declares concrete lavapipe jobs (VK CTS, ASAN, vkd3d, traces, Android ANGLE/CTS).
- Important symbols/config: `DEQP_SUITE`, `GPU_VERSION`, `DEQP_FRACTION`, `DEQP_FORCE_ASAN`, `S3_ARTIFACT_NAME`, `CUTTLEFISH_GPU_MODE`; manual/full variants increase coverage and timeout.
- Dependencies: Includes `gitlab-ci-inc.yml`, plus shared CI jobs/artifacts (`debian-x86_64-asan`, weston helpers, vkd3d runner).
- Integration role: Main orchestration layer mapping suite config files to runner jobs.
- Risks: Short default timeouts can force aggressive skips/fractioning; optional `needs` can hide dependency issues.
- Study notes: `lavapipe-traces` explicitly prepares weston and driver env paths before replay.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-android-angle-android-cts-include.txt`
- Purpose: Allowlist of Android CTS modules/patterns to run for this target.
- Important symbols/config: Lines are `arch module [pattern]`, currently `CtsGraphicsTestCases`, `CtsNativeHardwareTestCases`, `CtsSkQPTestCases`.
- Dependencies: CTS module availability in Android CTS image build scripts.
- Integration role: Narrows Android CTS scope to manageable/high-value modules.
- Risks: Undercoverage if modules/patterns are not expanded; drift if module list changes upstream.
- Study notes: Inline comments document required follow-up edits in Android CTS build/tag files when expanding scope.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-android-angle-android-cts-skips.txt`
- Purpose: Known-fail/flake suppressions for selected Android CTS modules.
- Important symbols/config: Test IDs by module with comments marking Android-version-specific regressions (`Android 16`) and flaky race suspicion.
- Dependencies: CTS harness interprets these as exclusions.
- Integration role: Keeps CTS signal useful while known issues remain unresolved.
- Risks: Stale suppressions can mask fixes; “new with Android 16” indicates platform-version coupling.
- Study notes: Skipped SkQP cases suggest synchronization/threading fragility in queue/app interaction path.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-android-angle-fails.txt`
- Purpose: Expected dEQP failures/crashes for Android ANGLE + lavapipe path.
- Important symbols/config: `test,Fail` / `test,Crash` records; dominated by `dEQP-EGL.functional.buffer_age.*`, `partial_update.*`, and robustness reset-context crashes.
- Dependencies: Consumed by CI result filtering for this suite.
- Integration role: Prevents known EGL/ANGLE incompatibilities from failing the pipeline.
- Risks: Very broad fail surface can hide regressions/improvements; crash entries indicate possible stability bugs, not just spec mismatches.
- Study notes: Failure clustering suggests systemic issues around buffer age/partial update semantics.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-asan-fails.txt`
- Purpose: Expected failures for ASAN lavapipe VK CTS runs, tracked across CTS uprevs.
- Important symbols/config: Grouped by CTS versions (`1.3.5.0` ... `1.4.5.3`), includes both `Fail` and `Crash`.
- Dependencies: ASAN job (`DEQP_SUITE=lvp-asan`) and CTS version used in CI image.
- Integration role: Maintains a moving baseline for sanitizer-enabled runs.
- Risks: Version-step accumulation can become stale quickly; crashes in image/subresource tests indicate deeper memory/stability defects.
- Study notes: Strong concentration in dynamic state/pipeline-library/shader-object areas.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-asan-skips.txt`
- Purpose: Skip patterns for ASAN-only pathological runtime/memory cases.
- Important symbols/config: Regex-style wildcards for timeout-heavy areas and `dEQP-VK.video.*` marked “Leaky”.
- Dependencies: CTS list filter logic (regex match removal).
- Integration role: Keeps ASAN runtime bounded and avoids known leak-heavy domains.
- Risks: Wildcard skips can suppress too much coverage; may lag behind leak fixes.
- Study notes: ASAN profile is tuned for signal quality over breadth.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-fails.txt`
- Purpose: Main lavapipe VK CTS expected-fail/crash baseline (including `nir-stress=` prefixed subset).
- Important symbols/config: Massive cluster in dynamic rendering + graphics pipeline library format/state permutations; includes sparse resources, mesh shader, reconvergence crash, and prefixed NIR stress failures.
- Dependencies: Consumed by standard `lvp` suite filtering.
- Integration role: Defines pass/fail contract for non-ASAN lavapipe CI.
- Risks: Large baseline can normalize regressions; dual normal/prefixed entries increase maintenance burden.
- Study notes: Failure density implies core weakness in dynamic rendering interactions across many formats and allocation modes.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-flakes.txt`
- Purpose: Known nondeterministic test list for lavapipe.
- Important symbols/config: Plain test IDs plus regex-like patterns (including escaped forms), and `nir-stress=` variant.
- Dependencies: Flake handling in CI parser.
- Integration role: Separates unstable tests from deterministic fail/pass signal.
- Risks: Broad regex (for synchronization/timeline semaphore families) can hide real regressions.
- Study notes: Flake hotspots include dynamic rendering, sparse resources, synchronization, tessellation, and ray tracing paths.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-skips.txt`
- Purpose: Skip regex list for deterministic timeout/resource-heavy cases in normal lavapipe runs.
- Important symbols/config: Comments explain rationale (LLVM JIT timeouts, specific commit-range regressions, shared-runner memory pressure); includes one `nir-stress=` skip.
- Dependencies: dEQP list-pruning behavior (“non-comment non-empty line regex-matches tests to delete”).
- Integration role: Runtime control guardrail for CI SLA.
- Risks: Skip debt reduces coverage in advanced areas (ray query/tracing, synchronization2, tessellation, graphicsfuzz).
- Study notes: Header warning is critical: entries are regex, not literal names.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-vkd3d-fails.txt`
- Purpose: Expected failures/crashes for lavapipe running vkd3d-proton test suite.
- Important symbols/config: Test-name list with rationale comments (subgroup-size assumptions, unsupported multiplanar RT, LOD behavior, null descriptor semantics).
- Dependencies: `install/vkd3d-runner.sh` job and vkd3d test naming.
- Integration role: Baseline for Direct3D-over-Vulkan compatibility testing.
- Risks: Expectations may become stale as feature support improves; one crash (`test_uav_clear_exhaustive_descriptors`) indicates robustness issue.
- Study notes: Comments provide valuable triage hints linking failures to capability gaps vs correctness bugs.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/lvp-vkd3d-skips.txt`
- Purpose: Small skip list for vkd3d tests.
- Important symbols/config: Two test IDs only.
- Dependencies: vkd3d test runner’s skip handling.
- Integration role: Removes specific unstable/unsuitable tests from otherwise expected-fail-managed set.
- Risks: Minimal, but undocumented rationale makes future cleanup harder.
- Study notes: Candidate for adding explanatory comments like in `lvp-vkd3d-fails.txt`.

## FILE: `sources/graphics/mesa/src/gallium/frontends/lavapipe/ci/traces-lavapipe.toml`
- Purpose: Trace-replay test manifest for lavapipe (Tracie-style).
- Important symbols/config: `[traces_db].download_url`, `[[traces]].path`, `nonloopable = true`, per-device checksums under `devices.lvp.checksum`.
- Dependencies: Public trace storage at `s3.freedesktop.org`, replay infra, lavapipe device ID `lvp`.
- Integration role: Used by `lavapipe-traces` job via `REPLAY_CONFIG=traces-lavapipe.toml`.
- Risks: Checksum churn with legitimate rendering changes causes expected-update overhead; long untrimmed traces can hurt runtime.
- Study notes: `nonloopable` is explicitly required for heaven traces due to loop-related crashes, indicating replay stability edge cases.

