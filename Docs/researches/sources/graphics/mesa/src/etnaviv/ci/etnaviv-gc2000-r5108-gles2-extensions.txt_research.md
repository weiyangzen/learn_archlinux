# Research: sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc2000-r5108-gles2-extensions.txt

Source group: `group-020899-0ba517bf0bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/etnaviv/ci/deqp-etnaviv-gc2000-piglit.toml`
- **Purpose:** Defines Piglit CI run config for GC2000.
- **Key config:** `profile="gpu"`, `process_isolation=true`, headless GBM env (`PIGLIT_NO_WINDOW=1`, `PIGLIT_PLATFORM=gbm`, `WAFFLE_PLATFORM=gbm`).
- **Dependencies:** `/piglit` test tree, Piglit runner supporting `[[piglit]]` TOML schema, GBM-capable test image.
- **Integration/risk/study notes:** Used by `DEQP_SUITE=etnaviv-gc2000-piglit`; process isolation improves stability but increases runtime/cost.

### `sources/graphics/mesa/src/etnaviv/ci/deqp-etnaviv-gc2000.toml`
- **Purpose:** dEQP + Khronos CTS test suite definition for GC2000 GLES2 CI.
- **Key config:** Two `[[deqp]]` blocks (`deqp-gles2` and `glcts`), shared pbuffer/hidden 256x256 args, `renderer_check="GC2000"`, `version_check="GL ES 2.0.*git"`, extension baseline file.
- **Dependencies:** dEQP binaries/caselists at fixed container paths; extension snapshot file `/install/etnaviv-gc2000-r5108-gles2-extensions.txt`.
- **Integration/risk/study notes:** Hard checks prevent wrong DUT usage; stale extension snapshot or renderer string drift can fail jobs even when functionality is acceptable.

### `sources/graphics/mesa/src/etnaviv/ci/deqp-etnaviv-gc3000.toml`
- **Purpose:** Same suite structure for GC3000.
- **Key config:** `renderer_check="GC3000"`, extension baseline `/install/etnaviv-gc3000-r5450-gles2-extensions.txt`.
- **Dependencies:** Same dEQP/CTS runtime layout as GC2000.
- **Integration/risk/study notes:** Ensures per-GPU expectation segregation; mismatch between DUT revision and extension snapshot will generate noise.

### `sources/graphics/mesa/src/etnaviv/ci/deqp-etnaviv-gc7000-r6204.toml`
- **Purpose:** GLES2 test suite definition for GC7000 revision 6204.
- **Key config:** `renderer_check="GC7000"`, extension baseline `/install/etnaviv-gc7000-r6204-gles2-extensions.txt`.
- **Dependencies:** dEQP + glcts binaries and caselists.
- **Integration/risk/study notes:** Revision-specific extension check distinguishes this lane from r6214; prevents cross-device false baselines.

### `sources/graphics/mesa/src/etnaviv/ci/deqp-etnaviv-gc7000-r6214.toml`
- **Purpose:** GLES2 suite definition for GC7000 revision 6214.
- **Key config:** same args, `renderer_check="GC7000"`, extension baseline `/install/etnaviv-gc7000-r6214-gles2-extensions.txt`.
- **Dependencies:** Same as other dEQP suite files.
- **Integration/risk/study notes:** Separate revision baseline allows tracking capability deltas between GC7000 boards.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc2000-r5108-fails.txt`
- **Purpose:** Expected-failure list for GC2000 lane (dEQP + Piglit), with status labels (`Fail`, `Crash`, `Timeout`).
- **Important symbols/config:** Test identifiers across GLES2 functional, KHR, and extensive `spec@...` Piglit namespaces; includes annotated update blocks (`Added on 2025-01-30`, nightly updates, CI-collate style comments).
- **Dependencies:** Consumed by Mesa CI test harness/collation logic to classify known failures.
- **Integration role:** Core noise-suppression contract for `GPU_VERSION=etnaviv-gc2000-r5108`.
- **Risks:** Very large surface can hide regressions; mixed reasons (unsupported features vs crashes vs timeouts) are not normalized; stale entries can over-mask.
- **Study notes:** Dominant clusters are depth/stencil, texwrap/internal-format behavior, shader precision/operator cases, legacy OpenGL compatibility paths, and recurring multisample/resolve limitations.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc2000-r5108-flakes.txt`
- **Purpose:** Known intermittent tests for GC2000.
- **Important symbols/config:** Wildcards used heavily (e.g., `*.random.*`, `texture.format.*`, sampler-related patterns), includes manually added and nightly update blocks.
- **Dependencies:** Flake classification tooling in CI; Piglit/dEQP test naming stability.
- **Integration role:** Prevents intermittent failures from hard-failing MRs.
- **Risks:** Broad patterns can hide deterministic regressions; list growth indicates unstable areas (FBO, shader randomness, texture formats, legacy GL).
- **Study notes:** Good candidate for periodic pruning with deterministic reruns + narrower patterning.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc2000-r5108-gles2-extensions.txt`
- **Purpose:** Expected GLES2 extension fingerprint for GC2000.
- **Important symbols/config:** Explicit extension list (EXT/KHR/OES/NV/MESA/etc), notably no half-float texture extensions present.
- **Dependencies:** Compared by `extensions_check` in dEQP TOML.
- **Integration/risk/study notes:** Detects capability regressions/additions; every driver capability change requires synchronized baseline update to avoid false failures.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc2000-r5108-skips.txt`
- **Purpose:** Hard skip rules for problematic tests.
- **Important symbols/config:** Regex-style skips for OOM (`max-texture-size`, `tex3d-maxsize`), no-X-server tests (`glx.*`), long-running tests, GPU-hang-prone variable indexing, ASan timeout case, Vulkan-missing workaround.
- **Dependencies:** Piglit skip parser and regex matching semantics.
- **Integration role:** Protects farm stability and total pipeline time.
- **Risks/study notes:** Broad skip regexes can suppress newly-fixable issues; comments document rationale and should be kept current.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc3000-r5450-fails.txt`
- **Purpose:** Expected deterministic failures for GC3000.
- **Important symbols/config:** Smaller targeted list; main clusters are half-float renderability/completeness, shader invariance/operator selection, cube vertex filtering, depth internalformat KHR tests.
- **Dependencies:** dEQP/KHR naming consistency.
- **Integration/risk/study notes:** Compact list suggests better maturity than GC2000 lane; still points at precision/invariance and half-float support gaps.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc3000-r5450-flakes.txt`
- **Purpose:** GC3000 intermittent failures.
- **Important symbols/config:** Mostly shader random/precision cases plus some color clear, fragment ops, texture filtering/specification.
- **Dependencies:** CI flake handling.
- **Integration/risk/study notes:** Precision-sensitive shader math dominates instability; prioritize reproducibility with fixed seeds or tighter tolerances if possible.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc3000-r5450-gles2-extensions.txt`
- **Purpose:** Extension baseline for GC3000.
- **Important symbols/config:** Includes features absent on GC2000 (e.g., `GL_EXT_color_buffer_half_float`, instancing, `GL_OES_texture_half_float[_linear]`).
- **Dependencies:** dEQP `extensions_check`.
- **Integration/risk/study notes:** Serves as capability contract; explains why some GC3000 fails focus on half-float conformance rather than missing-extension gating.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6204-fails.txt`
- **Purpose:** Expected failures for GC7000 r6204.
- **Important symbols/config:** Similar failure signature to GC3000/GC7000-r6214 but shorter; includes half-float renderable texture + shader selection + cube filtering + depth internalformat failures.
- **Dependencies:** dEQP/KHR test sets.
- **Integration/risk/study notes:** Useful baseline for revision comparison; indicates persistent shader/operator and texture-vertex paths across high-end Vivante revisions.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6204-flakes.txt`
- **Purpose:** Intermittent cases for r6204.
- **Important symbols/config:** Only three texture specification cube tests listed.
- **Dependencies:** dEQP naming.
- **Integration/risk/study notes:** Very narrow flake surface; likely isolated cube texture upload/format instability.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6204-gles2-extensions.txt`
- **Purpose:** Extension baseline for GC7000 r6204.
- **Important symbols/config:** Adds `GL_EXT_sRGB`, `GL_EXT_texture_rg`, `GL_NV_generate_mipmap_sRGB`; notably no anisotropic filtering line here.
- **Dependencies:** `extensions_check` in r6204 TOML.
- **Integration/risk/study notes:** Revision- and board-specific capability fingerprint; important for detecting environment drift on LAVA node.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6214-fails.txt`
- **Purpose:** Expected failures for GC7000 r6214.
- **Important symbols/config:** Same visible signature as r6204 fail list.
- **Dependencies:** dEQP/KHR test catalog.
- **Integration/risk/study notes:** Near parity with r6204 implies shared driver limitations, not just board-specific issues.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6214-flakes.txt`
- **Purpose:** r6214 intermittent test list.
- **Important symbols/config:** Color clear/depth clear, matrix shader op, texture specification random/basic cube cases; includes duplicate `random_teximage2d.cube_5`.
- **Dependencies:** Flake classifier.
- **Integration/risk/study notes:** Duplicate entry suggests manual curation drift; low-risk cleanup opportunity.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-gc7000-r6214-gles2-extensions.txt`
- **Purpose:** Extension baseline for r6214.
- **Important symbols/config:** Similar to r6204 but includes `GL_EXT_texture_filter_anisotropic`.
- **Dependencies:** dEQP extension check.
- **Integration/risk/study notes:** Captures a concrete capability delta versus r6204, reinforcing need for per-revision files.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-fails.txt`
- **Purpose:** Expected failures for VIPNano NPU/ML test lane.
- **Important symbols/config:** Massive parameterized `Add.Op`, many `Conv2D`/`DepthwiseConv2D` variants, plus `YoloX.Whole`.
- **Dependencies:** Teflon/TFLite-style operator/model test runner naming.
- **Integration role:** Prevents NPU lane from being red due to known unsupported/incorrect operator paths.
- **Risks:** Extremely broad fail surface likely masks regressions and performance-driven correctness bugs; hard to track root causes by pattern alone.
- **Study notes:** Failures concentrate on convolution-like ops across tensor sizes/channels/strides, suggesting kernel coverage or quantization/data-layout constraints.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-flakes.txt`
- **Purpose:** Flake list placeholder for VIPNano.
- **Important symbols/config:** Empty file.
- **Dependencies:** CI expects file presence due to `$GPU_VERSION-*.txt` convention.
- **Integration/risk/study notes:** Indicates no tracked intermittent failures currently; if flakes emerge they may be misclassified as hard fails until added.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-si-plus-fails.txt`
- **Purpose:** Expected failures for VIPNano “si-plus” variant model tests.
- **Important symbols/config:** Comment explains likely postprocess ordering change in TFLite; failures dominated by full-model checks (`mobiledet`, `yolox`, `efficientdet`, `inception`, `movenet`, `ssdmobilenetv2`).
- **Dependencies:** Model zoo artifacts + runner output ordering semantics.
- **Integration/risk/study notes:** Model-level fails are higher-level than op-level and can hide partial correctness; comments suggest at least one known false-negative style case.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-si-plus-flakes.txt`
- **Purpose:** Flake list placeholder for si-plus lane.
- **Important symbols/config:** Empty.
- **Dependencies:** CI naming convention.
- **Integration/risk/study notes:** Same implication as other empty flakes file: no tracked intermittents, but may under-report flakiness.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-si-plus-skips.txt`
- **Purpose:** Skip policy for si-plus NPU tests.
- **Important symbols/config:** Regex skips for broad op families (`Add`, `Conv2D`, `DepthwiseConv2D`, `FullyConnected`) and explicit GatherNd-related model skips with runner-bug comment.
- **Dependencies:** Runner skip regex behavior.
- **Integration/risk/study notes:** Aggressive skipping drastically narrows executed coverage; comment documents unsupported-op vs runner-bug distinction.

### `sources/graphics/mesa/src/etnaviv/ci/etnaviv-vipnano-skips.txt`
- **Purpose:** Skip policy for base VIPNano lane.
- **Important symbols/config:** Same broad op-family skips + GatherNd list, plus extra temporary/problematic model skips (`mobiledet...postprocess`) and Rocket-fusion limitation list for specific `mobiledet`/`yolox` cases.
- **Dependencies:** Test runner regex and model naming.
- **Integration/risk/study notes:** Encodes product limitations (fusion requirements) directly in CI; useful documentation, but high skip volume reduces regression-detection power.

### `sources/graphics/mesa/src/etnaviv/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared EtnaViv CI templates, rules, and DUT definitions.
- **Important symbols/config:** `.etnaviv-rules` and `.etnaviv-manual-rules`; `&etnaviv_file_list` change-trigger set; farm template `.austriancoder-ci-tron`; per-board variables (`VIVANTE_MODEL_TAG`, `VIVANTE_REVISION_TAG`, `GPU_VERSION`, kernel/dtb URLs, concurrency/tags).
- **Dependencies:** Upstream templates (`.test`, `.gl-rules`, `.ci-tron-b2c-diskless-v1`, LAVA infra variables), kernel image hosting via `$KERNEL_IMAGE_BASE`.
- **Integration role:** Central binding between CI infrastructure and per-GPU expectation files via `GPU_VERSION`.
- **Risks/study notes:** Variable-driven file paths/rules are powerful but fragile to renames; hardware inventory comments (device counts/dates) indicate operational constraints that affect lane throughput.

### `sources/graphics/mesa/src/etnaviv/ci/gitlab-ci.yml`
- **Purpose:** Declares concrete EtnaViv jobs using shared templates.
- **Important symbols/config:** Jobs for `gc2000-gles2`, `gc2000-piglit`, `gc3000-gles2`, `gc7000-imx8mq-gles2`, `gc7000-imx8mp-gles2`; sets `DEQP_SUITE`, timeouts, disables flake reporting channels (`FLAKES_CHANNEL=""`) on isolated DUTs; `gc2000-gles2-asan` currently disabled.
- **Dependencies:** `gitlab-ci-inc.yml` include and inherited templates (`.ci-tron-arm*-test-gl`, `.lava-arm64-test-gl`, `.test-piglit`).
- **Integration role:** Connects suite TOMLs and expectation files to real runner lanes through `DEQP_SUITE`/`GPU_VERSION`.
- **Risks/study notes:** Manual-rule gating means reduced automatic coverage on MRs; ASan lane disabled leaves memory-safety regression blind spots on GC2000.

