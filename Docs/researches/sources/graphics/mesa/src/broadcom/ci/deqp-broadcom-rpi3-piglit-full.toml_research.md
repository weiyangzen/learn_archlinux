# Research: sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-piglit-full.toml

Source group: `group-020812-eadd2d66ac07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi5-skips.txt`
- **Purpose:** Central skiplist for RPi5 Broadcom CI to keep Vulkan/GL conformance runs within job time and avoid known-noise failures.
- **Important symbols/config:** `spec@...` patterns skip unsupported GL/GLSL/API versions/extensions; explicit `dEQP-VK...` cases skip slow CTS, flaky WSI, unsupported Vulkan features, and intentional OOM tests.
- **Dependencies:** Consumed by Mesa CI test runner/deqp-runner logic that applies skip patterns for the `broadcom-rpi5` suite.
- **Integration role:** Complements `deqp-broadcom-rpi5-*.toml` by filtering test space after case list selection.
- **Risks:** Over-skipping can hide regressions; stale skip entries may remain after feature support improves.
- **Study notes:** Clear split between “unsupported,” “slow,” “flaky,” and “intentional failure” categories is useful for future cleanup automation.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi-skqp.toml`
- **Purpose:** Minimal SKQP suite definition.
- **Important symbols/config:** `skqp` binary path and `skqp_assets` path.
- **Dependencies:** Requires SKQP container layout (`/skqp/skqp`, `/skqp/assets`).
- **Integration role:** Referenced by `DEQP_SUITE=broadcom-rpi-skqp` jobs in GitLab CI.
- **Risks:** Path coupling to image filesystem; no renderer/version guard here.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-gl-arm32.toml`
- **Purpose:** RPi3 32-bit GLES2-focused conformance config.
- **Important symbols/config:** Two `[[deqp]]` blocks: `deqp-gles2` main mustpass and `glcts` KHR mustpass; `tests_per_group=250`; hidden 256x256 pbuffer args; `version_check="GL ES 2.0.*git"`; `renderer_check="VC4 V3D 2.1"`; `prefix="arm32-"`.
- **Dependencies:** dEQP GLES binaries and case lists mounted at `/deqp-gles/...`.
- **Integration role:** Selected by `DEQP_SUITE: broadcom-rpi3-gl-arm32` in manual arm32 pipeline.
- **Risks:** GLES2-only coverage may miss higher-level regressions; strict renderer string can break if naming changes.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-gl-asan.toml`
- **Purpose:** ASan variant of RPi3 GLES2 conformance.
- **Important symbols/config:** Same two GLES2/KHR `[[deqp]]` blocks as arm32, with `prefix="asan-"`, same version/renderer checks, `tests_per_group=250`.
- **Dependencies:** ASan-enabled test image/runtime.
- **Integration role:** Used by ASan job definition (currently disabled/commented in CI file for RPi3).
- **Risks:** Sanitizer slowness and instability on RPi3 are explicitly noted elsewhere; results may be noisy.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-gl-ubsan.toml`
- **Purpose:** UBSan variant of RPi3 GLES2 conformance.
- **Important symbols/config:** Mirrors ASan file but `prefix="ubsan-"`.
- **Dependencies:** UBSan-enabled runtime, same dEQP assets.
- **Integration role:** Bound to `DEQP_SUITE: broadcom-rpi3-gl-ubsan`.
- **Risks:** UBSan overhead is high; CI compensates with lower concurrency/fractioning.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-gl.toml`
- **Purpose:** Main RPi3 GL CI suite (GLES2 + KHR + piglit shader + EGL platform checks).
- **Important symbols/config:** GLES2 and GLES2-KHR dEQP blocks with version/renderer check; `piglit` uses `quick_shader` with process isolation; separate EGL wayland/x11 runs via prefixed blocks.
- **Dependencies:** `/deqp-gles/...`, `/piglit`, Weston/X11 availability in job env.
- **Integration role:** Default `DEQP_SUITE=broadcom-rpi3-gl` for vc4-rpi3 jobs.
- **Risks:** Commented-out `quick_gl` piglit indicates unresolved GPU hangs; EGL platform-specific flakes possible.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi3-piglit-full.toml`
- **Purpose:** Manual/full piglit workload for RPi3.
- **Important symbols/config:** One `[[piglit]]` block with `profile="gpu"`, `process_isolation=true`, `PIGLIT_PLATFORM="mixed_glx_egl"`.
- **Dependencies:** Full piglit corpus and mixed GLX/EGL runtime path.
- **Integration role:** Used by `DEQP_SUITE=broadcom-rpi3-piglit-full` manual job.
- **Risks:** Heavy runtime; broader GPU profile can expose existing hang sources.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-gl-arm32.toml`
- **Purpose:** RPi4 arm32-targeted GL/GLES conformance slice.
- **Important symbols/config:** GLES31 main + GLES31 KHR + GL31 CTS (`deqp-gl`), all with 256x256 hidden pbuffer; `version_check="GL ES 3.1.*git"`, `renderer_check="V3D 4.2.14"`, `prefix="arm32-"`; GL31 uses `--deqp-terminate-on-device-lost=disable` due to missing `KHR_robustness`.
- **Dependencies:** `/deqp-gles`, `/deqp-gl` assets; robustness behavior of driver.
- **Integration role:** Bound to manual `v3d-rpi4-gl:arm32`.
- **Risks:** Disabling terminate-on-device-lost can mask robustness/device-loss behavior regressions.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-gl-asan.toml`
- **Purpose:** ASan GL/GLES conformance for RPi4.
- **Important symbols/config:** Same three-test-family structure as arm32, `prefix="asan-"`, `tests_per_group=500` for each block, same GL31 device-lost disable flag.
- **Dependencies:** ASan runtime and test binaries.
- **Integration role:** Used by (currently disabled) RPi4 ASan job template.
- **Risks:** Very high sanitization cost; CI note indicates unresolved failures and inflated fractioning.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-gl-ubsan.toml`
- **Purpose:** UBSan GL/GLES conformance for RPi4.
- **Important symbols/config:** Same as ASan variant with `prefix="ubsan-"`, no explicit `tests_per_group` override.
- **Dependencies:** UBSan image/runtime.
- **Integration role:** Used by active `v3d-rpi4-gl-ubsan` job.
- **Risks:** Slow execution; CI forces low concurrency.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-gl.toml`
- **Purpose:** Main comprehensive GL suite for RPi4 (GLES2/3/3.1 + KHR + GL31 + piglit + EGL wayland/x11).
- **Important symbols/config:** Multiple `[[deqp]]` blocks across GLES modules and KHR case lists; GL31 CTS with `--deqp-terminate-on-device-lost=disable`; piglit `profile="gpu"` with `PIGLIT_PLATFORM="mixed_glx_egl"`; platform-prefixed EGL blocks.
- **Dependencies:** dEQP GLES/GL trees, piglit, compositor/window-system support.
- **Integration role:** Core suite for `v3d-rpi4-gl` and its full/manual variants.
- **Risks:** Broadest surface area, so more flake exposure; shared suite for many jobs means edits have large CI impact.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-vk-asan.toml`
- **Purpose:** ASan Vulkan CTS slice for RPi4.
- **Important symbols/config:** Single `deqp-vk` block, `vk-main.txt`, `tests_per_group=500`, `renderer_check="V3D 4.2.14"`, `prefix="asan-"`.
- **Dependencies:** Vulkan CTS binary/layout at `/deqp-vk/...`.
- **Integration role:** Suite for (disabled) RPi4 Vulkan ASan job.
- **Risks:** Small group size implies many shards or heavy fractioning; sanitizer Vulkan runs can be unstable.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-vk-ubsan.toml`
- **Purpose:** UBSan Vulkan CTS for RPi4.
- **Important symbols/config:** Same as ASan variant but `tests_per_group=5000`, `prefix="ubsan-"`.
- **Dependencies:** UBSan runtime + Vulkan CTS.
- **Integration role:** Suite for active `v3dv-rpi4-vk-ubsan`.
- **Risks:** Large groups plus UBSan overhead may cause long-tail timeouts.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi4-vk.toml`
- **Purpose:** Main Vulkan CTS suite for RPi4.
- **Important symbols/config:** Single `deqp-vk` run on `vk-main.txt`, `tests_per_group=5000`, `renderer_check="V3D 4.2.14"`.
- **Dependencies:** Vulkan CTS package and V3DV driver stack.
- **Integration role:** Baseline suite for regular/full RPi4 Vulkan jobs.
- **Risks:** One broad case list means skip/fail management elsewhere becomes critical.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi5-gl-asan.toml`
- **Purpose:** ASan GL/GLES conformance for RPi5.
- **Important symbols/config:** GLES31 + GLES31 KHR + GL31 CTS; `version_check="GL ES 3.1.*git"`, `renderer_check="V3D 7.1.7"`, `tests_per_group=500`, `prefix="asan-"`; GL31 robustness workaround flag retained.
- **Dependencies:** RPi5-capable dEQP images and ASan runtime.
- **Integration role:** Used by active `v3d-rpi5-gl-asan` job with fractioning.
- **Risks:** Sanitizer overhead and possible mismatch if renderer version string changes.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi5-gl.toml`
- **Purpose:** Main RPi5 GL suite (GLES2/3/3.1, KHR, GL31, piglit, EGL wayland/x11).
- **Important symbols/config:** Similar structure to RPi4 GL main but renderer check is `V3D 7.1.7`; includes GL31 CTS workaround and piglit `gpu` profile.
- **Dependencies:** Same toolchain families (`/deqp-gles`, `/deqp-gl`, `/piglit`).
- **Integration role:** Default `DEQP_SUITE=broadcom-rpi5-gl` for normal/full RPi5 GL jobs.
- **Risks:** Large mixed suite increases triage complexity; piglit and platform tests can introduce flakes.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi5-vk-asan.toml`
- **Purpose:** RPi5 Vulkan ASan suite.
- **Important symbols/config:** `deqp-vk` with `vk-main.txt`, `tests_per_group=500`, `renderer_check="V3D 7.1.7"`, `prefix="asan-"`.
- **Dependencies:** Vulkan CTS and ASan runtime.
- **Integration role:** Used by `v3dv-rpi5-vk-asan`.
- **Risks:** High `DEQP_FRACTION` in CI indicates heavy slicing and potential instability.

### `sources/graphics/mesa/src/broadcom/ci/deqp-broadcom-rpi5-vk.toml`
- **Purpose:** Main RPi5 Vulkan CTS suite.
- **Important symbols/config:** `deqp-vk`, `vk-main.txt`, `tests_per_group=5000`, renderer check `V3D 7.1.7`.
- **Dependencies:** Vulkan CTS binaries and V3DV runtime.
- **Integration role:** Baseline suite for normal/full RPi5 Vulkan jobs.
- **Risks:** Depends heavily on skiplists for runtime/flake control.

### `sources/graphics/mesa/src/broadcom/ci/deqp-v3d-rusticl.toml`
- **Purpose:** OpenCL-on-v3d validation via piglit.
- **Important symbols/config:** `profile="cl"`, `timeout=300`, process isolation, env `RUSTICL_ENABLE="v3d"`.
- **Dependencies:** Piglit CL tests and Rusticl-enabled Mesa build.
- **Integration role:** Used by manual `v3d-rpi{4,5}-rusticl-full` jobs.
- **Risks:** CL profile can be long/flaky on embedded GPUs; explicit timeout helps bound hangs.

### `sources/graphics/mesa/src/broadcom/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared CI templates/rules/variables for all Broadcom jobs.
- **Important symbols/config:** Rule anchors (`.broadcom-common-rules`, `.vc4-rules`, `.v3d-rules`, `.v3dv-rules`), device variable blocks (`.igalia-bcm*`), ci-tron boot/kernel packaging variables, bootloader/cmdline templates, arm32/arm64 per-board setup, common test templates (`.broadcom-test:*`).
- **Dependencies:** GitLab CI `extends`/`!reference` semantics, ci-tron infrastructure, Igalia farm tags, external downstream firmware package URL/versioning, shared base templates from top-level CI.
- **Integration role:** Underpins `gitlab-ci.yml` jobs; centralizes hardware provisioning and trigger logic for vc4/v3d/v3dv pipelines.
- **Risks:** High coupling: small variable changes can affect bootability across all boards; regex-heavy module extraction and kernel-version pins can break with upstream package layout changes.
- **Study notes:** Comments document fleet size snapshots and rationale (e.g., kernel/module architecture constraints), useful for ops capacity planning.

### `sources/graphics/mesa/src/broadcom/ci/gitlab-ci.yml`
- **Purpose:** Concrete Broadcom CI job matrix for RPi3/4/5 across GL/VK, sanitizer modes, traces, rusticl, and SKQP.
- **Important symbols/config:** Jobs map `DEQP_SUITE` to suite TOMLs; `parallel`, `timeout`, `DEQP_FRACTION`, `FDO_CI_CONCURRENT`, `HWCI_START_WESTON`, and `CI_TRON_TIMEOUT__OVERALL__MINUTES` tune runtime; several ASan jobs intentionally disabled via leading `.` and comments.
- **Dependencies:** Includes `gitlab-ci-inc.yml`; depends on shared templates (`.ci-tron-*`, `.broadcom-test:*`, rules anchors).
- **Integration role:** Entry point GitLab scheduler uses to instantiate board-specific workloads and full/manual variants.
- **Risks:** Fraction/parallel tuning is fragile; disabled jobs can hide sanitizer regressions; mixed farm backends (legacy vs ci-tron) may produce behavior differences.
- **Study notes:** `DEQP_SUITE` names are the key join between CI jobs and per-suite TOML files.

### `sources/graphics/mesa/src/broadcom/ci/traces-broadcom.yml`
- **Purpose:** Tracie trace replay manifest and expected outcomes for `broadcom-rpi4` and `broadcom-rpi5`.
- **Important symbols/config:** Global trace DB URL; per-trace per-GPU entries with `checksum` and optional labels/text (`unsupported`, `skip`, `flakes`, `timeout`) capturing known behavior.
- **Dependencies:** Tracie infrastructure, S3 trace storage, piglit-traces job wiring (`PIGLIT_TRACES_FILE`).
- **Integration role:** Drives trace-based regression checks in `v3d-rpi{4,5}-traces` jobs; labels filter expected non-actionable failures.
- **Risks:** Checksum drift from nondeterminism or trace updates causes false failures; persistent `skip/flakes` labels can normalize real regressions.
- **Study notes:** Unsupported reasons align with missing GL/GLSL capabilities (e.g., GL 3.2/3.3/4.x), matching skip policies elsewhere.

