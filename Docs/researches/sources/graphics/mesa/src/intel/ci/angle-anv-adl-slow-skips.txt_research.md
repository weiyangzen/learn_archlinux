# Research: sources/graphics/mesa/src/intel/ci/angle-anv-adl-slow-skips.txt

Source group: `group-021464-77cad3a259ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/ci/angle-anv-adl-slow-skips.txt`
- **Purpose:** Marks ANGLE+ANV ADL tests that are skipped in “slow” class to avoid pre-merge timeout noise.
- **Key symbols/config:** `KHR-GLES31.core.tessellation_shader.vertex.vertex_ordering`.
- **Dependencies/integration:** Consumed by Intel CI test harness when `GPU_VERSION=angle-anv-adl` is selected.
- **Risks/study notes:** Real regressions can hide behind timeout-based skips; this test also appears in flake lists on other platforms, so stability/perf should be tracked together.

### `sources/graphics/mesa/src/intel/ci/angle-anv-jsl-fails.txt`
- **Purpose:** Expected permanent failures for ANGLE on JSL in GLES/CTS.
- **Key symbols/config:** `...,Fail` entries; comments link Mesa issue `9795`, CTS issue `4292`, ANGLE issue `7877`; includes `blend_equation_advanced...multiplySequence`.
- **Dependencies/integration:** Used to downgrade known failures from red CI to expected-fail for `angle-anv-jsl`.
- **Risks/study notes:** Mix of likely driver bugs and known CTS/spec interpretation mismatches; stale entries can mask fixes after ANGLE/CTS uprevs.

### `sources/graphics/mesa/src/intel/ci/angle-anv-jsl-flakes.txt`
- **Purpose:** Flaky-test quarantine list for ANGLE JSL.
- **Key symbols/config:** Regex-heavy copy-image patterns; specific multisample/tessellation/coherency tests; pipeline reference comments.
- **Dependencies/integration:** Applied as flaky allowlist during JSL ANGLE job result triage.
- **Risks/study notes:** Broad regexes (`.*viewclass_.*`) may hide unrelated regressions; needs periodic narrowing.

### `sources/graphics/mesa/src/intel/ci/angle-anv-tgl-flakes.txt`
- **Purpose:** Flake list for ANGLE TGL.
- **Key symbols/config:** Multisample constancy/sample_coverage failures plus copy_image regex patterns.
- **Dependencies/integration:** Used by TGL ANGLE CI to classify intermittent failures.
- **Risks/study notes:** Comments indicate potential bogus/hang-adjacent behavior; image-validation flakes suggest nondeterministic render ordering or clear-state issues.

### `sources/graphics/mesa/src/intel/ci/anv-adl-fails.txt`
- **Purpose:** Expected failures/crashes for ANV ADL Vulkan and fluster suites.
- **Key symbols/config:** Small set of dEQP-VK fails/crashes plus very large `GStreamer-H.264/H.265-Vulkan-Gst1.0` fail/crash matrix.
- **Dependencies/integration:** Bound to `GPU_VERSION=anv-adl`; consumed by Vulkan CTS + fluster CI jobs.
- **Risks/study notes:** Extremely large static faillist can become technical debt; crash-heavy video decode/encode coverage implies high risk around Vulkan video paths and Xe KMD interactions.

### `sources/graphics/mesa/src/intel/ci/anv-adl-flakes.txt`
- **Purpose:** Intermittent-failure list for ANV ADL.
- **Key symbols/config:** WSI ordering/present-fence, sparse resources, pipeline cache-control, sync2, video encode cases.
- **Dependencies/integration:** Used to prevent unstable known flakes from failing merge pipelines.
- **Risks/study notes:** Contains out-of-spec/valgrind comment around buffer mapping timing; indicates real conformance risk, not just random instability.

### `sources/graphics/mesa/src/intel/ci/anv-adl-skips.txt`
- **Purpose:** Hard skips for unsupported/timeout-prone ADL Vulkan tests.
- **Key symbols/config:** Reconvergence subgroup/workgroup control-flow cases; descriptor-buffer sparse binding/residency wildcard skips.
- **Dependencies/integration:** Applied in ADL ANV suite filtering before execution.
- **Risks/study notes:** “Not supported” wildcard skips can hide partial support regressions when capabilities evolve.

### `sources/graphics/mesa/src/intel/ci/anv-adl-vkd3d-fails.txt`
- **Purpose:** Expected failures for vkd3d-proton coverage on ADL.
- **Key symbols/config:** Undefined behavior typed/untyped buffer read tests; one fence rewind crash.
- **Dependencies/integration:** Used by `anv-adl-vkd3d` CI job (single-threaded run).
- **Risks/study notes:** Crash entry points to possible GPU hang/timeline robustness issue; UB tests are expected but can still regress in severity (fail → crash).

### `sources/graphics/mesa/src/intel/ci/anv-jsl-fails.txt`
- **Purpose:** Known persistent failures for ANV JSL.
- **Key symbols/config:** VK CTS 1.4.4.0-era video decode VP9/H264 fail/crash cases.
- **Dependencies/integration:** Attached to JSL Vulkan CI result expectations.
- **Risks/study notes:** Concentration in video decode layout paths suggests DPB/video-profile handling fragility.

### `sources/graphics/mesa/src/intel/ci/anv-jsl-flakes.txt`
- **Purpose:** Flake list for ANV JSL.
- **Key symbols/config:** Two timeline semaphore synchronization tests.
- **Dependencies/integration:** Suppresses intermittent failures in JSL pipelines.
- **Risks/study notes:** Both entries are sync/timeline related; can mask true ordering regressions under load.

### `sources/graphics/mesa/src/intel/ci/anv-jsl-skips.txt`
- **Purpose:** Skip list placeholder for ANV JSL.
- **Key symbols/config:** Empty file.
- **Dependencies/integration:** Still part of standard CI lookup pattern (`$GPU_VERSION-skips.txt`).
- **Risks/study notes:** Empty means maximum coverage but also no mitigation for newly unstable cases until explicitly added.

### `sources/graphics/mesa/src/intel/ci/anv-jsl-slow-skips.txt`
- **Purpose:** Skip expensive robustness cases in non-full jobs.
- **Key symbols/config:** Wildcards targeting `robustness...no_fmt_qual...samples_1` across array/3d/cube fragment tests.
- **Dependencies/integration:** Used by JSL partial pipelines to keep runtime manageable.
- **Risks/study notes:** Performance-driven exclusion may hide regressions in robustness/no-format qualification paths.

### `sources/graphics/mesa/src/intel/ci/anv-rpl-fails.txt`
- **Purpose:** Expected ANV RPL failures.
- **Key symbols/config:** Video capability/decode failures, sparse residency strict fail, display-control/display-mode crash/fail.
- **Dependencies/integration:** Loaded by `anv-rpl` suite expectations.
- **Risks/study notes:** File tracks CTS uprev-induced fallout (`1.4.4.2 -> 1.4.5.3`), so entries should be revisited after each CTS bump.

### `sources/graphics/mesa/src/intel/ci/anv-rpl-flakes.txt`
- **Purpose:** Flake quarantine for RPL.
- **Key symbols/config:** One H265 encode resolution-change case.
- **Dependencies/integration:** Applied in RPL CI result classification.
- **Risks/study notes:** Single-entry flake list is easy to forget; may represent emerging instability rather than harmless flake.

### `sources/graphics/mesa/src/intel/ci/anv-skips.txt`
- **Purpose:** Global ANV Vulkan skips/timeouts.
- **Key symbols/config:** External semaphore/fence export-multiple-times and one intentional alloc-fail init test.
- **Dependencies/integration:** Driver-wide skip file (`$VK_DRIVER-skips.txt` pattern).
- **Risks/study notes:** Timeout-based skipping can conceal deadlock/liveness regressions.

### `sources/graphics/mesa/src/intel/ci/anv-tgl-fails.txt`
- **Purpose:** Expected failures for ANV TGL.
- **Key symbols/config:** Format-modifier mismatch, AV1 capability tests (noted CTS bug), sparse residency and VP9 decode failures.
- **Dependencies/integration:** Used by `anv-tgl` Vulkan jobs.
- **Risks/study notes:** Includes both acknowledged CTS bug and likely driver issues; must separate when triaging regressions.

### `sources/graphics/mesa/src/intel/ci/anv-tgl-flakes.txt`
- **Purpose:** Flaky test list for TGL Vulkan.
- **Key symbols/config:** One subgroups clustered compute test and one H265 encode test.
- **Dependencies/integration:** Non-fatal classification in TGL CI.
- **Risks/study notes:** Subgroup required-subgroup-size flakes can indicate hardware/compiler scheduling nondeterminism.

### `sources/graphics/mesa/src/intel/ci/anv-tgl-skips.txt`
- **Purpose:** TGL-specific hard skips.
- **Key symbols/config:** Reconvergence timeout case; descriptor_buffer sparse binding/residency wildcards.
- **Dependencies/integration:** Filter layer for TGL test suite.
- **Risks/study notes:** Capability-based wildcard skips should be removed when descriptor-buffer sparse support lands.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-adl-angle.toml`
- **Purpose:** ANGLE-on-ANV ADL GLES/CTS test suite definition.
- **Key symbols/config:** Multiple `[[deqp]]` blocks (GLES2/3/31 + glcts + multisample variants), pbuffer hidden surfaces, `renderer_check="ANGLE.*ADL"`, `version_check="GL ES 3.2"`.
- **Dependencies/integration:** Selected by `DEQP_SUITE=anv-adl-angle`; ties to `angle-anv-adl-*` expectation files.
- **Risks/study notes:** No fractions except multisample partitioning by prefix, so runtime can be high.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-adl-full.toml`
- **Purpose:** Full Vulkan CTS run on ADL.
- **Key symbols/config:** Single `deqp-vk` block, `vk-main.txt`, `renderer_check="ADL"`, `tests_per_group=5000`.
- **Dependencies/integration:** Used by manual/full ADL job variant.
- **Risks/study notes:** Full mustpass breadth increases timeout/infra sensitivity.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-adl.toml`
- **Purpose:** Primary ADL Vulkan pipeline config with targeted reruns.
- **Key symbols/config:** Base run `fraction=6`; extra rerun blocks with prefixes `shaderquery-`, `indirectgen-inplace-`, `indirectgen-inring-`, `without-format-emulation-`; env toggles for query/indirect/format emulation.
- **Dependencies/integration:** Core suite for `anv-adl-vk`.
- **Risks/study notes:** Environment-based feature toggles create non-default execution paths that can diverge from production behavior.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-fluster.toml`
- **Purpose:** Fluster video compliance suite config for ANV.
- **Key symbols/config:** `[[fluster]]` with H.264/H.265 Vulkan decoders; AV1/VP9 commented pending GStreamer >=1.28.
- **Dependencies/integration:** Used by `anv-adl-fluster`.
- **Risks/study notes:** Decoder coverage is intentionally limited by toolchain version gating.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-jsl-angle-full.toml`
- **Purpose:** Full ANGLE JSL GLES/CTS coverage.
- **Key symbols/config:** Same structure as ADL/TGL ANGLE full configs; `renderer_check="ANGLE.*JSL"`.
- **Dependencies/integration:** Used by `anv-jsl-angle-full`.
- **Risks/study notes:** Large suite without fractions can be costly; relies heavily on fail/flake files for signal quality.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-jsl-angle.toml`
- **Purpose:** Fractional ANGLE JSL pre-merge suite.
- **Key symbols/config:** `fraction=15` for main GLES/glcts sets; multisample blocks un-fractioned with `multisample-` prefix.
- **Dependencies/integration:** Used by `anv-jsl-angle`.
- **Risks/study notes:** High fraction divisor lowers coverage per run; regressions may take multiple pipelines to surface.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-jsl-full.toml`
- **Purpose:** Full ANV JSL Vulkan CTS config.
- **Key symbols/config:** `timeout=180`, `renderer_check="JSL"`, `tests_per_group=5000`.
- **Dependencies/integration:** Manual/full counterpart for JSL Vulkan.
- **Risks/study notes:** Extended timeout suggests known long-running tests; can hide hangs until very late.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-jsl.toml`
- **Purpose:** Fractional ANV JSL Vulkan config.
- **Key symbols/config:** `fraction=15`, `renderer_check="JSL"`, `tests_per_group=5000`.
- **Dependencies/integration:** Main pre-merge suite for `anv-jsl-vk`.
- **Risks/study notes:** Sparse sampling trades speed for lower detection probability.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-rpl.toml`
- **Purpose:** RPL Vulkan suite with targeted optimization reruns.
- **Key symbols/config:** Base full-ish run plus same rerun families/env knobs as ADL (`query_*`, `generated_indirect_*`, `anv_emulate_read_without_format`).
- **Dependencies/integration:** Used by `anv-rpl-vk`.
- **Risks/study notes:** Multiple reruns increase confidence in optimized paths but also inflate job complexity and triage volume.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-tgl-angle-full.toml`
- **Purpose:** Full ANGLE TGL GLES/CTS config.
- **Key symbols/config:** GLES2/3/31 + glcts + multisample blocks; `renderer_check="ANGLE.*TGL"`.
- **Dependencies/integration:** Used by `anv-tgl-angle-full`.
- **Risks/study notes:** Full ANGLE matrix is broad; without fractions, stability depends on robust expectation maintenance.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-tgl-angle.toml`
- **Purpose:** Standard ANGLE TGL suite for merge pipelines.
- **Key symbols/config:** `fraction=3` on GLES3/31 only; GLES2/glcts full; multisample prefixed runs.
- **Dependencies/integration:** Used by `anv-tgl-angle`.
- **Risks/study notes:** Uneven fractioning across APIs can bias detection toward GLES2/glcts regressions.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-tgl-full.toml`
- **Purpose:** Full TGL Vulkan CTS suite.
- **Key symbols/config:** `renderer_check="TGL GT2"`, `tests_per_group=5000`.
- **Dependencies/integration:** Manual full job (`anv-tgl-vk-full`).
- **Risks/study notes:** Large parallel group chunking can interact with memory pressure.

### `sources/graphics/mesa/src/intel/ci/deqp-anv-tgl.toml`
- **Purpose:** Primary TGL Vulkan pre-merge suite plus focused reruns.
- **Key symbols/config:** Base `fraction=10`; rerun blocks for query/indirect/without-format emulation with env toggles.
- **Dependencies/integration:** Used by `anv-tgl-vk`.
- **Risks/study notes:** Same split-path risk as ADL/RPL: reruns validate optimized code paths but may complicate root-cause mapping.

### `sources/graphics/mesa/src/intel/ci/deqp-hasvk-hsw.toml`
- **Purpose:** Basic hasvk Vulkan CTS suite for HSW.
- **Key symbols/config:** Single `deqp-vk` block, `renderer_check="HSW"`.
- **Dependencies/integration:** Consumed by `.hasvk-hsw`/`.hasvk-hsw-full` jobs.
- **Risks/study notes:** Minimal config implies external controls (fraction/timeouts) are mostly in job definitions.

### `sources/graphics/mesa/src/intel/ci/deqp-intel-adl-cl.toml`
- **Purpose:** Piglit OpenCL (Rusticl) coverage on ADL.
- **Key symbols/config:** `profile="cl"`, `process_isolation=true`, `timeout=180`; env `PIGLIT_PLATFORM=mixed_glx_egl`, `RUSTICL_ENABLE=iris`, `RUSTICL_FEATURES=fp64`, `INTEL_DEBUG=cl-quiet`.
- **Dependencies/integration:** Used by `intel-adl-cl` job.
- **Risks/study notes:** Mixed platform + Rusticl feature flags can expose environment-sensitive failures.

### `sources/graphics/mesa/src/intel/ci/deqp-intel-adl-skqp.toml`
- **Purpose:** SKQP test launcher config for ADL.
- **Key symbols/config:** `skqp` binary path and assets path only.
- **Dependencies/integration:** Used by `intel-adl-skqp`.
- **Risks/study notes:** Minimal config shifts most behavior to harness defaults.

### `sources/graphics/mesa/src/intel/ci/deqp-intel-tgl-skqp.toml`
- **Purpose:** SKQP config for TGL.
- **Key symbols/config:** Same two-path setup as ADL SKQP.
- **Dependencies/integration:** Used by `intel-tgl-skqp`.
- **Risks/study notes:** Identical structure suggests portability, but hardware differences are entirely externalized to CI job vars.

### `sources/graphics/mesa/src/intel/ci/deqp-intel-whl-skqp.toml`
- **Purpose:** SKQP config for WHL.
- **Key symbols/config:** Same `skqp`/assets paths.
- **Dependencies/integration:** Referenced by `intel-whl-skqp` flow.
- **Risks/study notes:** No explicit timeout/fraction controls here; runtime behavior is harness-controlled.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-adl.toml`
- **Purpose:** Full-ish Iris ADL GL/GLES conformance matrix.
- **Key symbols/config:** GLES2/3/31, GLES KHR, GL46 KHR, 565-nozs and multisample variants; `renderer_check="ADL"`, `version_check="GL ES 3.2.*git"`.
- **Dependencies/integration:** Used by `iris-adl-deqp` and filtered by iris expectation files.
- **Risks/study notes:** Broad matrix maximizes coverage but is expensive and sensitive to flaky multisample/khr paths.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-amly-egl.toml`
- **Purpose:** Iris AMLY EGL backend validation.
- **Key symbols/config:** Two runs: `deqp-egl-x11` and `deqp-egl-wayland`, each prefixed `x11-` / `wayland-`.
- **Dependencies/integration:** Used by `iris-amly-egl` job with windowing enabled.
- **Risks/study notes:** Compositor/session setup issues can fail jobs independent of driver logic.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-amly.toml`
- **Purpose:** Iris AMLY GL/GLES CTS suite.
- **Key symbols/config:** Same multi-block structure as other iris suites; `renderer_check="AML"`.
- **Dependencies/integration:** Used by `iris-amly-deqp`.
- **Risks/study notes:** Includes many domains (GL, GLES, variants), making failure attribution harder without per-block telemetry.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-apl-egl.toml`
- **Purpose:** Iris APL EGL x11/wayland coverage.
- **Key symbols/config:** `deqp-egl-x11` + `deqp-egl-wayland` blocks with prefixes.
- **Dependencies/integration:** Used by `iris-apl-egl`.
- **Risks/study notes:** EGL backend regressions may be backend-specific; prefixed results aid separation.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-apl-glk.toml`
- **Purpose:** EGL-only config shared naming-wise between APL/GLK context.
- **Key symbols/config:** Same x11/wayland dual blocks.
- **Dependencies/integration:** Acts as a backend-validation suite artifact in this CI tree.
- **Risks/study notes:** Filename is atypical (`apl-glk`), so mapping mistakes are possible if referenced manually.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-apl.toml`
- **Purpose:** Iris APL primary GL/GLES suite.
- **Key symbols/config:** `renderer_check="APL"`, `fraction=3` on GLES3/31, plus GL46/KHR, 565-nozs, multisample.
- **Dependencies/integration:** Used by `iris-apl-deqp`.
- **Risks/study notes:** Partial fractions reduce coverage on some subsets; can delay regression detection.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-cml.toml`
- **Purpose:** Iris CML GL/GLES suite.
- **Key symbols/config:** Standard iris matrix with `renderer_check="CML"`.
- **Dependencies/integration:** Used by `iris-cml-deqp` (nightly/manual due to infra notes in job file).
- **Risks/study notes:** Job-level note says networking issues, so infra noise may obscure true GPU signal.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-glk-egl.toml`
- **Purpose:** Iris GLK EGL backend tests.
- **Key symbols/config:** x11 and wayland EGL modules with prefixed outputs.
- **Dependencies/integration:** Used by `iris-glk-egl`.
- **Risks/study notes:** Cross-backend differences should be compared with prefix segmentation.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-glk.toml`
- **Purpose:** Fractional Iris GLK GL/GLES suite optimized for runtime.
- **Key symbols/config:** Fractions: 20 (main GLES), 5 (KHR/GL/565/multisample); `renderer_check="GLK"`.
- **Dependencies/integration:** Used by `iris-glk-deqp`.
- **Risks/study notes:** Heavy sampling reduction means broader confidence comes from repeated pipeline runs.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-jsl.toml`
- **Purpose:** Iris JSL GL/GLES suite with longer timeouts.
- **Key symbols/config:** `renderer_check="JSL"`; `timeout=90.0` on GLES/GL KHR blocks; includes 565 and multisample variants.
- **Dependencies/integration:** Used by `iris-jsl-deqp` with additional `DEQP_FRACTION` at job level.
- **Risks/study notes:** Explicit timeout uplift indicates borderline-long tests; may hide performance regressions short of timeout.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-kbl-piglit.toml`
- **Purpose:** Piglit GPU profile config for iris KBL.
- **Key symbols/config:** `profile="gpu"`, `process_isolation=true`, env `PIGLIT_PLATFORM=mixed_glx_egl`.
- **Dependencies/integration:** Used by `iris-kbl-piglit`.
- **Risks/study notes:** Mixed GLX/EGL path increases matrix coverage but can add environment-dependent flakiness.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-kbl.toml`
- **Purpose:** Iris KBL comprehensive GL/GLES suite.
- **Key symbols/config:** Standard iris matrix; `renderer_check="KBL"`.
- **Dependencies/integration:** Used by `iris-kbl-deqp`.
- **Risks/study notes:** Large scope; without fractions, runtime and flake management are critical.

### `sources/graphics/mesa/src/intel/ci/deqp-iris-whl.toml`
- **Purpose:** Iris WHL comprehensive GL/GLES suite.
- **Key symbols/config:** Standard matrix with `renderer_check="WHL"`.
- **Dependencies/integration:** Used by `iris-whl` pipelines.
- **Risks/study notes:** Similar to KBL/CML configs; drift between near-duplicate suites is a maintenance hazard.

### `sources/graphics/mesa/src/intel/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared Intel CI rule library and hardware/job templates.
- **Key symbols/config:** Rule anchors (`.intel-common-rules`, `.anv-rules`, `.iris-rules`, etc.), file-change trigger lists, LAVA device templates with `GPU_VERSION`, kernel module/force-probe variables, base job fragments (`.anv-test`, `.iris-test`, `.intel-test`).
- **Dependencies/integration:** Included by `gitlab-ci.yml`; parameterizes how suite files (`deqp-*.toml`, `*-fails/flakes/skips`) trigger and execute jobs.
- **Risks/study notes:** High coupling via anchors/extends and variable indirection; incorrect `GPU_VERSION/DEQP_SUITE` mapping can silently route to wrong expectation files.

### `sources/graphics/mesa/src/intel/ci/gitlab-ci.yml`
- **Purpose:** Concrete Intel CI job definitions built from shared includes.
- **Key symbols/config:** Jobs for ANV Vulkan/ANGLE/fluster/vkd3d and Iris deqp/egl/piglit/traces/skqp; key vars like `DEQP_SUITE`, `GPU_VERSION`, `parallel`, `FDO_CI_CONCURRENT`, `KERNEL_TAG`, manual/full variants.
- **Dependencies/integration:** Imports `gitlab-ci-inc.yml`; maps each job to corresponding suite TOML and fail/flake/skip files by naming convention.
- **Risks/study notes:** Many extends/overrides and per-job exceptions (timeouts, concurrency, kernel tags) make behavior nontrivial; regressions can stem from CI config drift as much as driver changes.

