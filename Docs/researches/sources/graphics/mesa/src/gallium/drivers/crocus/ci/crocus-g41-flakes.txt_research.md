# Research: sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-g41-flakes.txt

Source group: `group-021013-4aad29e93879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [crocus-g41-fails.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-g41-fails.txt)
- **Purpose:** Baseline expected failures/crashes for Crocus on Intel G41 in CI, so known issues don’t fail pipelines.
- **Important symbols/config:** `test-name,Fail/Crash` format; inline comments annotate root-cause hints (assertions, regressions, test bugs, frontbuffer suspicion).
- **Dependencies:** Consumed by Mesa CI test harness around dEQP/KHR, Piglit `spec@...`, and shader tests.
- **Integration role:** Acts as suppression/expectation list for old-gen hardware coverage with many GLES2-era edge cases.
- **Risks:** File is very broad and mixes driver bugs, test bugs, and infra issues; stale entries can hide fixes/regressions. Crash entries indicate stability hazards (batch submit/context close/asserts).
- **Study notes:** Dominant clusters are clipping/rasterization precision, float/depth format handling, cube/vertex texture filtering, copy-image format compatibility, EGL init/surfaceless issues, and multisample/integer-format behavior.

### [crocus-g41-flakes.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-g41-flakes.txt)
- **Purpose:** Intermittent failures list (tests mostly pass standalone, fail under mixed load/order).
- **Important symbols/config:** Raw test IDs (no `,Fail` suffix here); comments document flaky signature (`glsl-max-varyings` mismatch example).
- **Dependencies:** Used by CI flake-handling/notification logic (`FLAKES_CHANNEL` in CI job vars).
- **Integration role:** Prevents random red pipelines while preserving signal on deterministic regressions.
- **Risks:** Flake lists can grow into “silent suppressions”; instability from shared state/order dependence is likely.
- **Study notes:** Flakes center on shader control flow/loops, 3D texture filtering, VBO/map-buffer paths, query/perf tests, and legacy attrib paths.

### [crocus-g41-skips.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-g41-skips.txt)
- **Purpose:** Hard skips for G41 (timeouts/segfault-prone categories and unavailable platform features).
- **Important symbols/config:** Wildcards (`KHR-GLES2.texture_3d.filtering.combinations.*`, `glx.*`) and explicit `max-texture-size`.
- **Dependencies:** Skip matcher in CI test runner.
- **Integration role:** Keeps manual/shared hardware jobs bounded and reliable in headless environments.
- **Risks:** Broad wildcards may mask newly-fixed behavior.
- **Study notes:** `glx.*` skip is infra-driven (“no X server”), not necessarily driver capability.

### [crocus-hsw-fails.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-hsw-fails.txt)
- **Purpose:** Expected fail/crash inventory for Crocus on Haswell GT2 (much wider API surface than G41).
- **Important symbols/config:** Large `spec@...`, `KHR-GL46...`, `KHR-GLES31...`, and `dEQP...` sets; includes comments with assertion traces and linked issues.
- **Dependencies:** CI result classification for dEQP GLES2/3/3.1, GL CTS, Piglit.
- **Integration role:** Defines current conformance gap envelope for HSW across compat GL, modern GL/GLES, multisample/integer formats, tessellation, copy-image families.
- **Risks:** Extremely large repetitive blocks (notably `arb_copy_image`/`nv_copy_image` by sample count and format pairs) are hard to maintain and easy to desync from reality.
- **Study notes:** Key failure themes: multisample+integer interactions, copy-image format reinterpretation, sample shading/mask behavior, texture-view reinterpretation, query/timestamp paths, tessellation correctness, and occasional compiler/backend asserts.

### [crocus-hsw-flakes.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-hsw-flakes.txt)
- **Purpose:** Tracks non-deterministic HSW failures.
- **Important symbols/config:** Texture barrier, tessellation barrier, query buffer object, SSBO atomic, perf monitor, and high-vertex-count legacy drawarrays pattern.
- **Dependencies:** CI flake handling and alerting.
- **Integration role:** Stabilizes manual CI signal on shared HSW runners.
- **Risks:** Includes concurrency/barrier-sensitive tests, so runner load/order effects likely; may hide real memory ordering bugs.
- **Study notes:** Flake domains suggest synchronization/timing sensitivity more than pure rendering math.

### [crocus-hsw-skips.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/crocus-hsw-skips.txt)
- **Purpose:** Skip list for HSW due to infra limits and runtime cost.
- **Important symbols/config:** `glx.*` (no X), plus very slow suites (`KHR-GL46.copy_image.functional`, texture swizzle functional/smoke, DSA framebuffer-layer attachment, `glsl-max-varyings`, perf monitor).
- **Dependencies:** Test selection filters in CI.
- **Integration role:** Keeps manual jobs within practical runtime and avoids frequent timeout noise.
- **Risks:** Performance-driven skips can delay detection of regressions in expensive but important functional paths.
- **Study notes:** Several skipped tests overlap domains that already show fails/flakes (copy_image, perf counters), indicating both correctness and runtime pressure.

### [deqp-crocus-g41.toml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/deqp-crocus-g41.toml)
- **Purpose:** Defines dEQP + Piglit suite composition for G41 CI runs.
- **Important symbols/config:** Two `[[deqp]]` blocks (`deqp-gles2`, `glcts` GLES2 KHR), fixed pbuffer `256x256`, config `rgba8888d24s8ms0`, hidden visibility; checks `version_check = "GL ES 2.0.*git"` and `renderer_check = "Intel.*G41"`.
- **Dependencies:** dEQP binaries/caselists paths in CI image; Piglit at `/piglit`.
- **Integration role:** Pins expected API level and renderer identity before running tests.
- **Risks:** Hardcoded paths and strict regex checks can break with container/image changes or renderer-string churn.
- **Study notes:** Piglit uses `profile = "gpu"` and `process_isolation = true`, prioritizing robustness over speed.

### [deqp-crocus-hsw.toml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/deqp-crocus-hsw.toml)
- **Purpose:** Full HSW suite definition across GLES2/3/3.1, GLES KHR CTS, GL46 CTS, and Piglit.
- **Important symbols/config:** Multiple `[[deqp]]` blocks with same pbuffer args; `version_check = "GL ES 3.2.*git"`, `renderer_check = "Intel.*HSW GT2"` for GLES modules; GL CTS uses `/deqp-gl/.../gl46-main.txt`.
- **Dependencies:** Requires both `/deqp-gles` and `/deqp-gl` trees plus Piglit.
- **Integration role:** Expands coverage to modern feature sets where most HSW fail lists originate.
- **Risks:** Broad suite size increases runtime/flakiness exposure; shared arg config may not fit all module expectations.
- **Study notes:** Same `gpu` Piglit profile and process isolation strategy as G41 for consistency.

### [gitlab-ci-inc.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/gitlab-ci-inc.yml)
- **Purpose:** Shared/manual CI job fragments for Crocus GPU-specific runners (especially G41).
- **Important symbols/config:** `.anholt-g41-test` and `.anholt-hsw-test` templates; variables like `GPU_VERSION`, `FLAKES_CHANNEL`, `FDO_CI_CONCURRENT`; `.crocus-g41` and `.crocus-g41-traces` jobs compose `.test-gl`, `.test-piglit`, `.deqp-test`, `.piglit-traces-test`.
- **Dependencies:** Relies on upstream CI templates (`.test-gl`, `.deqp-test`, etc.) and runner tags (`anholt-g41`, `anholt-hsw`).
- **Integration role:** Encodes manual hardware routing and test mode selection for Crocus CI.
- **Risks:** Comment says G41 system is dead/needs maintenance; infra health, not code, can block signal entirely.
- **Study notes:** Trace job uses `EGL_PLATFORM=surfaceless` and `PIGLIT_TRACES_FILE=traces-crocus.yml`.

### [gitlab-ci.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/gitlab-ci.yml)
- **Purpose:** Main Crocus CI entrypoint wiring HSW test and trace jobs.
- **Important symbols/config:** Includes `gitlab-ci-inc.yml`; defines `.crocus-hsw` and `.crocus-hsw-traces` with shared templates and manual rules; sets `GPU_VERSION`, `DEQP_SUITE`, `PIGLIT_PLATFORM`, `PIGLIT_REPLAY_DEVICE_NAME`.
- **Dependencies:** Depends on included file plus global Mesa CI templates.
- **Integration role:** Activates HSW path as primary maintained manual hardware target.
- **Risks:** Manual-rule gating can reduce automatic regression detection cadence.
- **Study notes:** HSW jobs explicitly use `gbm` for Piglit and `surfaceless` for traces, mirroring headless CI assumptions.

### [traces-crocus.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/crocus/ci/traces-crocus.yml)
- **Purpose:** Trace-replay manifest for Crocus GPUs with expected per-device checksums/labels.
- **Important symbols/config:** `traces-db.download-url` S3 endpoint; per-trace device keys (`crocus-g41`, `crocus-hsw`) with `checksum` or `label` (`skip`, `flakes`, `unsupported`, `broken`) and optional `text` issue notes.
- **Dependencies:** Piglit traces replay infrastructure and remote trace database.
- **Integration role:** Validates real-app rendering regressions beyond synthetic conformance suites.
- **Risks:** Checksums are brittle to nondeterminism/driver drift; many g41 entries marked `unsupported`, reducing coverage there.
- **Study notes:** HSW coverage is substantially richer; issue links embedded for known unstable traces (`neverball`, `unvanquished`, etc.).

