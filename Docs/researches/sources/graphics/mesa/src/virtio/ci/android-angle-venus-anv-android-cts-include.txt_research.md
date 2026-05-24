# Research: sources/graphics/mesa/src/virtio/ci/android-angle-venus-anv-android-cts-include.txt

Source group: `group-021799-2ed6d694b539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-anv-android-cts-include.txt`
- **Purpose:** CTS allowlist for Android ANGLE+Venus+ANV runs; limits execution to selected CTS packages.
- **Important symbols/config:** Triples of `<arch> <CTS module>` with `x86_64` and three suites: `CtsGraphicsTestCases`, `CtsNativeHardwareTestCases`, `CtsSkQPTestCases`.
- **Dependencies:** Consumed by CTS runner logic used by corresponding CI job (`android-angle-venus-anv-cts` path).
- **Integration role:** Defines test scope before skip filtering; upstream signal quality depends on this list.
- **Risks/study notes:** Narrow include set can miss regressions outside these modules; confirm it is intentionally scoped for runtime cost.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-anv-android-cts-skips.txt`
- **Purpose:** CTS denylist for known failing/invalid/flaky/crashing tests in ANV-on-Venus Android CTS runs.
- **Important symbols/config:** Entries keyed by `x86_64 <suite> <test#method>` plus rationale comments (ABI baseline gaps, Android 16 crashes, timeout, invalid spec test).
- **Dependencies:** Uses CTS test naming stability; references external artifacts/issues for provenance.
- **Integration role:** Stabilizes manual/nightly CTS jobs by suppressing known non-actionable failures.
- **Risks/study notes:** Skip creep can hide real regressions; each skip has cause tags, good for periodic revalidation and pruning.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-anv-fails.txt`
- **Purpose:** Expected-fail list for ANV Android ANGLE Venus deqp cases.
- **Important symbols/config:** Four `timeline_semaphore wait_before_signal` failures, marked “New failures with Android 16”.
- **Dependencies:** Consumed by deqp result classification tooling.
- **Integration role:** Keeps pipelines green while tracking known regressions.
- **Risks/study notes:** Highly specific sync2/timeline patterns suggest synchronization regression area; Android version coupling should be monitored.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-anv-skips.txt`
- **Purpose:** deqp skiplist for ANV Android ANGLE Venus.
- **Important symbols/config:** Pattern skips for AHB import-multiple-times timeouts, robustness/synchronization hang triggers, and long/flaky Android WSI incremental present.
- **Dependencies:** Relies on wildcard matching in deqp runner.
- **Integration role:** Prevents hangs/timeouts that can stall device/CI capacity.
- **Risks/study notes:** Broad wildcards (`robustness.*`) can mask large functional areas; useful to split into finer-grained suppressions later.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-tu-fails.txt`
- **Purpose:** Expected fail list for Turnip-hosted Android ANGLE Venus path.
- **Important symbols/config:** Single failure: `transform_feedback.simple_fast_gpl...draw_indirect_counter_offset_244`.
- **Dependencies:** deqp fail-matching behavior.
- **Integration role:** Isolates one known host-specific regression.
- **Risks/study notes:** Minimal list suggests either stronger stability or under-capture; worth checking if additional intermittent TU-only failures exist.

## FILE: `sources/graphics/mesa/src/virtio/ci/android-angle-venus-tu-skips.txt`
- **Purpose:** Skiplist for Turnip Android ANGLE Venus runs.
- **Important symbols/config:** Skips all `sparse_resources.*` due to host assertion/hang, plus long/flaky Android incremental present WSI tests.
- **Dependencies:** Linked to virgl_render_server assertion path in freedreno Turnip code.
- **Integration role:** Protects Cuttlefish stability and avoids full run deadlocks.
- **Risks/study notes:** Blanket sparse-resources skip removes major coverage domain; root-cause tracking should stay active.

## FILE: `sources/graphics/mesa/src/virtio/ci/deqp-android-angle-venus-anv.toml`
- **Purpose:** deqp suite definition for Android ANGLE Venus with Intel ANV renderer.
- **Important symbols/config:** Four `[[deqp]]` blocks: AHB include (`prefix=ahb-`, `renderer_check=Virtio-GPU Venus.*Intel`), Android WSI include (`prefix=awsi-`), fractioned vkcts (`tests_per_group=10000`, `fraction=100`, `skips=/data/deqp/android-skips.txt`), EGL Android run with pbuffer args.
- **Dependencies:** `/data/deqp` binaries/caselists on test image; runner understands prefixes/fraction/skips.
- **Integration role:** Canonical test matrix for ANV Android guest-angle path.
- **Risks/study notes:** `fraction=100` implies heavy sharding expectations; mismatch with job parallelism can impact duration.

## FILE: `sources/graphics/mesa/src/virtio/ci/deqp-android-angle-venus-tu.toml`
- **Purpose:** Same suite topology as ANV config, targeting Turnip/Adreno renderer.
- **Important symbols/config:** `renderer_check=Virtio-GPU Venus.*Adreno`; same AHB/WSI/fractioned vkcts/EGL blocks.
- **Dependencies:** Turnip-enabled environment and Android image with same deqp assets.
- **Integration role:** TU counterpart to ANV suite for comparable coverage.
- **Risks/study notes:** Structural parity is good for A/B backend comparisons; only renderer check differs, so skip/fail lists carry backend-specific burden.

## FILE: `sources/graphics/mesa/src/virtio/ci/deqp-android-venus-angle.toml`
- **Purpose:** Android Venus guest-angle EGL-only suite definition.
- **Important symbols/config:** Single EGL block with hidden pbuffer, fixed `256x256`, config `rgba8888d24s8ms0`.
- **Dependencies:** `deqp-egl-android` binary and `egl-main.txt`.
- **Integration role:** Lightweight EGL validation for ANGLE path, separate from Vulkan-heavy suites.
- **Risks/study notes:** No Vulkan coverage here by design; should be paired with Vulkan suites in pipeline.

## FILE: `sources/graphics/mesa/src/virtio/ci/deqp-android-venus.toml`
- **Purpose:** Android Venus Vulkan suite (non-ANGLE) with lavapipe renderer guard.
- **Important symbols/config:** `deqp-vk` over `vk-main.txt`, `timeout=30.0`, `renderer_check=Virtio-GPU Venus.*llvmpipe`.
- **Dependencies:** Crosvm startup behavior influences timeout rationale.
- **Integration role:** Baseline Android Vulkan-on-Venus smoke/regression suite.
- **Risks/study notes:** 30s timeout comment indicates startup overhead sensitivity; bursty CI load can still cause false timeouts.

## FILE: `sources/graphics/mesa/src/virtio/ci/deqp-venus.toml`
- **Purpose:** Host-side Venus Vulkan suite (non-Android) for lavapipe path.
- **Important symbols/config:** Uses in-tree CTS path (`/deqp-vk/.../deqp-vk`), `vk-main.txt`, `timeout=30.0`, `tests_per_group=5000`, renderer check for `llvmpipe`.
- **Dependencies:** Container image layout (`/deqp-vk/...`) and sharding executor.
- **Integration role:** Main Venus-lavapipe CI test definition feeding `venus-lavapipe` jobs.
- **Risks/study notes:** Group size tuning (`5000`) affects balance between scheduling overhead and per-shard timeout risk.

## FILE: `sources/graphics/mesa/src/virtio/ci/gitlab-ci-inc.yml`
- **Purpose:** Reusable GitLab CI templates/rules for Venus-related jobs and Android ANGLE job anchors.
- **Important symbols/config:** Rule blocks (`.venus-*rules`) combine `.test`, Vulkan, Collabora farm/manual selectors; test templates set `VK_DRIVER`, `CROSVM_*`, `CUTTLEFISH_GPU_MODE`, and backend-specific drivers (`intel`, `freedreno`).
- **Dependencies:** Extends many externally defined anchors (`.test-vk`, `.lava-*`, `.anv-test`, `.test-angle`, etc.).
- **Integration role:** Central composition layer that gates when Venus pipelines run and with which runtime variables.
- **Risks/study notes:** Heavy anchor indirection increases maintenance complexity; missing upstream anchors breaks expansion silently at config-compile stage.

## FILE: `sources/graphics/mesa/src/virtio/ci/gitlab-ci.yml`
- **Purpose:** Concrete Venus job declarations built from shared templates.
- **Important symbols/config:** Jobs for lavapipe, Android venus/angle variants, ANV device matrix (CML/TGL/ADL), CTS manual job, TU A618 job; key vars include `DEQP_SUITE`, `GPU_VERSION`, `HWCI_KERNEL_MODULES`, `FDO_CI_CONCURRENT`, `parallel: 3`.
- **Dependencies:** Includes `gitlab-ci-inc.yml`; requires LAVA device pools and runner tags.
- **Integration role:** Entry-point job graph wiring test suites to hardware targets and execution modes (auto/manual/nightly).
- **Risks/study notes:** Manual-rule-heavy jobs may reduce continuous coverage; TODO markers for `DEQP_FRACTION` indicate unfinished tuning.

## FILE: `sources/graphics/mesa/src/virtio/ci/venus-fails.txt`
- **Purpose:** Expected failures/crashes for Venus+lvp deqp pipeline.
- **Important symbols/config:** Mix of external memory, maintenance5 crash, timestamp consistency, sparse resources, and mesh shader failures; comments separate “venus-lavapipe-full” and “fails with native lavapipe too”.
- **Dependencies:** Compared against runner output to classify known failures.
- **Integration role:** Prevents known issues from hard-failing CI while retaining visibility.
- **Risks/study notes:** Some failures attributed to native lavapipe imply upstream/toolchain issues vs Venus-only bugs; prioritize uniquely Venus failures for signal.

## FILE: `sources/graphics/mesa/src/virtio/ci/venus-flakes.txt`
- **Purpose:** Flaky-test inventory for Venus runs.
- **Important symbols/config:** Cases in calibrated timestamps, robustness writes, transform feedback query reset, dynamic rendering formats, host image copy; includes one pipeline reference comment.
- **Dependencies:** Flake handling logic in test infra (retry/ignore/report channel).
- **Integration role:** Documents instability hotspots to avoid noisy regressions.
- **Risks/study notes:** Flake list can become stale quickly; coupling to one cited pipeline suggests ad hoc additions and need for periodic flake triage.

## FILE: `sources/graphics/mesa/src/virtio/ci/venus-skips.txt`
- **Purpose:** Broad skiplist for OOM/timeouts/crashes/flaky/broken-CTS cases in Venus suites.
- **Important symbols/config:** Categories include high-memory object-management tests, many timeout-prone synchronization/texture/ray-tracing tests, mutable descriptor crash patterns, intentional alloc-fail tests, broken DRM WSI tests, memory-pressure flakes.
- **Dependencies:** deqp wildcard matcher; comments reference Khronos Gerrit fixes and Mesa MR history.
- **Integration role:** Main stability valve for shared-runner constraints and known upstream CTS problems.
- **Risks/study notes:** Largest suppression surface in this set; risk of coverage loss is high. Comments provide good provenance anchors for cleanup campaigns.

