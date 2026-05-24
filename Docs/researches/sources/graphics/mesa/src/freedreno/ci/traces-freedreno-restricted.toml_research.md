# Research: sources/graphics/mesa/src/freedreno/ci/traces-freedreno-restricted.toml

Source group: `group-020914-2bf8d161b1ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-flakes.txt`
- **Purpose:** A618 flake quarantine list; each non-comment line is a regex-like filter removing matching tests from strict pass/fail accounting.
- **Important symbols/config:** Plain test IDs plus pattern-style entries (`KHR-.*`, `spec@...`), and prefixed variants (`bypass-`, `gmem-`, `angle-`, `android-`) that target specific CI modes.
- **Dependencies:** Consumed by Mesa CI test-list generation (likely via `deqp-*.toml`/runner); heavily coupled to dEQP, Piglit, GL CTS, VK CTS, SKQP, GLX, and vkd3d test naming.
- **Integration role:** Stabilizes A618 pipelines by classifying intermittent failures instead of hard-failing MRs.
- **Risks:** Over-broad regex can hide real regressions; historical comments show stale entries can persist long after partial fixes.
- **Study notes:** This file is also a defect diary (dates, suspected causes, GPU-fault snippets, upstream MR references); useful for triage clustering (tess/GS instability, SSBO/image load/store, depth/stencil paths).

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-skips.txt`
- **Purpose:** Hard skip list for A618 cases considered too slow or unsuitable for normal CI.
- **Important symbols/config:** Timeout-oriented entries (`KHR-GL46.copy_image.functional`), ASAN WSI exclusions (`asan-dEQP-VK.wsi.*`), `gmem-` and `awsi-` scoped patterns.
- **Dependencies:** Same regex deletion mechanism as flakes; tied to job flavor prefixes.
- **Integration role:** Keeps pre-merge runtime and ASAN leak noise under control.
- **Risks:** Permanent skips reduce coverage in exactly the areas (WSI/memory behavior) where regressions can matter.
- **Study notes:** Distinguishes “passes reliably but too long” from true instability.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-slow-skips.txt`
- **Purpose:** “Slow-but-usually-correct” removals for A618 pre-merge speed.
- **Important symbols/config:** Mix of GL CTS, Piglit `spec@...`, Vulkan subgroup patterns, and full `gmem-dEQP-VK.*` coverage trims.
- **Dependencies:** IR3 compile-time behavior is explicitly referenced (`create_variant` CPU heavy), linking this list to compiler performance constraints.
- **Integration role:** Runtime shaping for merge pipelines while preserving fuller coverage elsewhere (nightly/full jobs).
- **Risks:** Performance-driven pruning can mask correctness regressions in fp64/subgroup-heavy paths.
- **Study notes:** Contains rationale-rich comments; useful for deciding which skips are candidates for re-enabling after compiler/runtime improvements.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a660-fails.txt`
- **Purpose:** Known deterministic failures for A660, formatted as `test,Fail`/`test,Crash`.
- **Important symbols/config:** Covers GL/ES/VK/CL/ANGLE; includes categorized commentary (`rusticl-core`, `freedreno issues`, `Not our problem`).
- **Dependencies:** Depends on stable test naming across CTS/Piglit/OpenCL suites and on CI result parser expecting comma-status format.
- **Integration role:** Baseline expected-fail ledger to keep CI signal meaningful while regressions are outstanding.
- **Risks:** If a listed failure silently starts passing, stale expected-fail can hide regressions in neighboring tests; mixed ownership issues (Piglit assumptions vs driver bugs) need periodic curation.
- **Study notes:** Strong triage value: quickly separates driver bugs, framework bugs, and capability/policy mismatches.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a660-flakes.txt`
- **Purpose:** A660 intermittent-failure list.
- **Important symbols/config:** Heavy emphasis on VK tessellation/geometry instability; includes specific GL46 flaky cases and ci-collate updates.
- **Dependencies:** Shared flake semantics with A618; many overlapping VK regex blocks indicate common a6xx behavior.
- **Integration role:** Prevents flaky tests from destabilizing merge gating.
- **Risks:** Broad Vulkan regexes can suppress new regressions in the same functional area.
- **Study notes:** “Appeared after decreasing the fraction” comment links flake visibility to shard/fraction execution changes, not only driver behavior.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a660-skips.txt`
- **Purpose:** A660 hard skips, primarily timeout-driven.
- **Important symbols/config:** GL46 long-runners plus one VK memory-mapping case after VKCTS uprev.
- **Dependencies:** Works with runner timeout policy (~60s test phase assumptions).
- **Integration role:** Small, targeted runtime safety net.
- **Risks:** Minimal list, but contains high-value fp64 and copy-image coverage.
- **Study notes:** Good candidate list for periodic timeout revalidation when infra/hardware speed changes.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a660-slow-skips.txt`
- **Purpose:** A660 pre-merge slow-test pruning.
- **Important symbols/config:** Specific slow VK tests, subgroup vector-width regex trimming, and `gmem-` broad redundant coverage removals.
- **Dependencies:** Assumes scalar subgroup cases remain representative enough for CI.
- **Integration role:** Balances pre-merge latency with partial functional sampling.
- **Risks:** Under-sampling vector-width paths can miss width-specific compiler/codegen bugs.
- **Study notes:** Mirrors A618 strategy but with narrower scope; suggests reusable policy template across GPUs.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a6xx-skips.txt`
- **Purpose:** Cross-device skip policy for all a6xx GPUs.
- **Important symbols/config:** Global timeouts, slow Piglit/GLSL/fp64 classes, legacy unsupported feature regexes (`edgeflag`, `stipple`), Vulkan video exclusion, built-in-function VS/GS pruning.
- **Dependencies:** Applies broadly through `DRIVER_NAME: freedreno-a6xx` paths in CI job definitions.
- **Integration role:** Common baseline that per-GPU lists layer on top of.
- **Risks:** Very broad regexes can accidentally hide real regressions; strategic policy choices (unsupported legacy behavior) are encoded as hard skips.
- **Study notes:** Encodes product stance (what not to emulate) as much as test runtime management.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a750-fails.txt`
- **Purpose:** A750 expected hard failures (`Fail`) across GL/ES/VK/CL/vkd3d/ANGLE.
- **Important symbols/config:** Includes kernel-version regression notes and external issue links, plus CL classification similar to A660.
- **Dependencies:** Relies on same parser semantics as other `*-fails.txt` files.
- **Integration role:** Stabilizes CI expectations for newer A750 hardware while tracking active regressions.
- **Risks:** Mixed-source failures (driver, kernel, piglit assumptions, external stack) require frequent ownership review.
- **Study notes:** Useful for cross-checking if A750 failures are inherited from A660 or newly introduced.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a750-flakes.txt`
- **Purpose:** A750 intermittent-failure suppressions.
- **Important symbols/config:** Broad VK/VKD3D/GL CTS spread; includes many `custom@...` and vkd3d tests with explicit failure signatures.
- **Dependencies:** Depends on consistent naming in CTS/vkd3d/piglit outputs and any mode prefixes (`dynamic-`).
- **Integration role:** Keeps A750 VK-heavy pipelines actionable despite instability.
- **Risks:** Large and heterogeneous flake surface can dilute signal; unknown-start comments indicate observability gaps.
- **Study notes:** High-priority candidate for clustering by subsystem (sync, transform feedback, tessellation, vkd3d refcount/memory corruption).

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a750-skips.txt`
- **Purpose:** A750 explicit skips.
- **Important symbols/config:** Global `gmem-dEQP-VK.*` redundancy cuts plus a hard vkd3d hang/fault case.
- **Dependencies:** Coupled to force-gmem job mode and vkd3d test suite execution.
- **Integration role:** Prevents known lockups/timeouts from blocking CI.
- **Risks:** Skipping lockup reproducers may delay root-cause fixes in stability-critical paths.
- **Study notes:** Fault log included inline; actionable for kernel/UCHE debugging.

## `sources/graphics/mesa/src/freedreno/ci/freedreno-a750-slow-skips.txt`
- **Purpose:** Minimal A750 slow-skip list.
- **Important symbols/config:** Regex removes expensive subgroup clustered vector-width tests (`vec[34]`) while retaining lighter cases.
- **Dependencies:** Same pre-merge timeout budget assumptions as other GPUs.
- **Integration role:** Fine-grained runtime tuning with limited coverage impact.
- **Risks:** Narrow but still excludes high-dimensional subgroup coverage where codegen bugs can hide.
- **Study notes:** Cleaner than A618/A660; indicates A750 test policy is still evolving.

## `sources/graphics/mesa/src/freedreno/ci/gitlab-ci-inc.yml`
- **Purpose:** Reusable GitLab CI rule sets and device templates for freedreno/turnip jobs.
- **Important symbols/config:** Anchors/lists (`&freedreno_core_file_list`, `&freedreno_file_list`, `&turnip_file_list`), rule composition (`!reference`), and device variable blocks (`GPU_VERSION`, `DRIVER_NAME`, `VK_DRIVER`, farm/boot settings).
- **Dependencies:** Depends on root/shared CI templates (`.test`, `.-rules` families), LAVA and CI-tron infrastructure, kernel/firmware artifacts, and variables consumed by job scripts.
- **Integration role:** Central policy hub mapping source changes to which jobs auto-run/manual-run, plus hardware targeting metadata.
- **Risks:** Rule layering is complex; small rule-order mistakes can silently drop coverage or over-trigger expensive jobs.
- **Study notes:** Critical file for “why did/didn’t this job run?” investigations and for onboarding new GPU targets.

## `sources/graphics/mesa/src/freedreno/ci/gitlab-ci.yml`
- **Purpose:** Concrete freedreno/turnip job matrix (a200/a306/a530/a618/a660/a750) and per-job runtime/config tuning.
- **Important symbols/config:** Extensive `extends`, `DEQP_SUITE`, `DEQP_FRACTION`, `FDO_CI_CONCURRENT`, timeout overrides, `HWCI_START_WESTON/XORG`, manual/full variants, and trace/VKD3D jobs.
- **Dependencies:** Inherits rules/device templates from `gitlab-ci-inc.yml` and shared top-level CI templates.
- **Integration role:** Actual execution plan binding suites to hardware pools and pipeline stages.
- **Risks:** Concurrency/timeout knobs are fragile (OOM, hangcheck, under-testing); manual/full split can create blind spots if manual jobs are rarely run.
- **Study notes:** Comments capture operational knowledge (known lockups, disabled trace classes, branch-specific tuning).

## `sources/graphics/mesa/src/freedreno/ci/restricted-traces-freedreno.yml`
- **Purpose:** YAML manifest of private/restricted traces (mainly A618 entries) with labels and checksums.
- **Important symbols/config:** `traces-db.download-url` points to private S3; per-trace per-device metadata includes `label` (`skip/slow/crash/fail/unsupported`) and optional `text`.
- **Dependencies:** Consumed by trace replay tooling in CI; checksum enforcement ties outputs to expected images/results.
- **Integration role:** Curates higher-risk or proprietary trace coverage separate from public trace set.
- **Risks:** Many `skip`/`broken` labels reduce active signal; missing checksum on some broken entries limits strict validation.
- **Study notes:** Includes issue links and runner-vs-phone behavior notes, useful for environment-specific triage.

## `sources/graphics/mesa/src/freedreno/ci/traces-freedreno-restricted.toml`
- **Purpose:** Large restricted trace list for A660/A750 (ANGLE + Steam D3D8/9 style workloads) using TOML format.
- **Important symbols/config:** `[[traces]]`, per-device `checksum`, occasional `nonloopable=true`, and inline comments documenting per-device setup/assertion failures.
- **Dependencies:** Used by restricted trace jobs (`REPLAY_CONFIG: traces-freedreno-restricted.toml` in CI); tied to Wine/vkd3d/ANGLE replay stack.
- **Integration role:** Expands real-world app coverage beyond CTS while allowing per-device expected-output divergence.
- **Risks:** Very large curated list is high-maintenance; checksum drift and duplicated/near-duplicate trace names can create churn/confusion.
- **Study notes:** Comment blocks are valuable forensic breadcrumbs for device-specific failures and replay-tool limitations.

## `sources/graphics/mesa/src/freedreno/ci/traces-freedreno.yml`
- **Purpose:** Public trace replay manifest for freedreno (and zink-on-a618) across older/newer GPUs.
- **Important symbols/config:** Global runtime-ordering note, per-trace per-device checksums/labels, and extensive contextual `text` for known anomalies.
- **Dependencies:** Consumed by trace replay CI jobs; references public S3 trace DB.
- **Integration role:** Regression detection on real workloads, including rendering correctness and stability characteristics not covered by CTS.
- **Risks:** Label-heavy curation (`skip/broken/crash/unsupported/no-perf`) can gradually erode effective coverage if not pruned.
- **Study notes:** Good source for historical behavior across GPU generations and for identifying candidates to graduate from `skip` to active gating.

