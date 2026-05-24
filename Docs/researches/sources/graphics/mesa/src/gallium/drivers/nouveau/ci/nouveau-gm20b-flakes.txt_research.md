# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-flakes.txt

Source group: `group-021072-15ff92857938`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/deqp-nouveau-gk20a.toml`
- **Purpose:** dEQP/CTS manifest for GK20A CI runs (GLES2, GLES3, GLES31, plus Khronos GL CTS bundles).
- **Key config/symbols:** `[[deqp]]` entries, `deqp` binary paths, `caselists`, shared `deqp_args` (`256x256`, `pbuffer`, `rgba8888d24s8ms0`, hidden window), `renderer_check="NVEA"`, `version_check="GL ES 3.2"`.
- **Dependencies:** `/deqp-gles/...` binaries and mustpass text lists; a runner that understands this TOML schema.
- **Integration role:** selected via `DEQP_SUITE=nouveau-gk20a` in CI jobs; forms the baseline test plan before fail/flake/skip filtering.
- **Risks/study notes:** strong duplication with GM20B file (drift risk); renderer/version checks appear only in first block (assumes runner validates globally).

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/deqp-nouveau-gm20b.toml`
- **Purpose:** same test manifest pattern as GK20A but targeted at GM20B.
- **Key config/symbols:** identical module/caselist layout and `deqp_args`; `renderer_check="NV12B"`, `version_check="GL ES 3.2"`.
- **Dependencies:** same dEQP/CTS filesystem layout and runner support.
- **Integration role:** bound by `DEQP_SUITE=nouveau-gm20b` in CI.
- **Risks/study notes:** near-copy of GK20A config; useful for factoring shared template if maintenance cost grows.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/gitlab-ci-inc.yml`
- **Purpose:** reusable GitLab CI fragments for Nouveau jobs: change-based rules, manual/nightly rules, and board-specific bare-metal definitions.
- **Key config/symbols:** `.nouveau-rules`, `.nouveau-manual-rules`, `&nouveau_file_list` anchor, `.nouveau-bm-test`, board stanzas (`.anholt-tegra124-jetson-tk1:arm32`, `.google-tegra210-p3450-0000:arm64`), `GPU_VERSION`, `FDO_CI_CONCURRENT`, `HWCI_KERNEL_MODULES`.
- **Dependencies:** base templates (`.test`, `.gl-rules`, `.baremetal...` elsewhere), bare-metal scripts (`./install/bare-metal/poe-powered.sh`), farm tags.
- **Integration role:** central policy layer that decides when Nouveau jobs run and with what hardware boot/test parameters.
- **Risks/study notes:** device count comments show capacity volatility; change rules rely on variable-expanded filenames (`$GPU_VERSION`, `$DEQP_SUITE`) which must match job vars exactly.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/gitlab-ci.yml`
- **Purpose:** concrete Nouveau GLES job definitions built from shared includes.
- **Key config/symbols:** include of `gitlab-ci-inc.yml`; `.gk20a-gles` (`parallel: 4`, `DEQP_SUITE=nouveau-gk20a`), `.gm20b-gles-full` (manual/nightly, `timeout: 2h`), `.gm20b-gles` (`DEQP_FRACTION: 10` for sampled run).
- **Dependencies:** inherited templates and variable contracts from include file plus `/install/deqp-runner.sh`.
- **Integration role:** maps hardware definitions + suite TOMLs into runnable CI jobs.
- **Risks/study notes:** split between “full” and fractioned GM20B run controls runtime vs. coverage; timeout tuning is critical for embedded boards.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gf108-fails.txt`
- **Purpose:** expected permanent failures for GF108 test runs.
- **Key config/symbols:** CSV-like `test,Fail|Crash|Timeout`; many `KHR-GL43`, `KHR-GLES3`, `KHR-GLES31`, `dEQP-*`; inline root-cause comments (e.g., image-binding sync, sqrt/fp64 quality, XFB issues).
- **Dependencies:** consumed by CI/deqp runner as expected-fail allowlist.
- **Integration role:** stabilizes CI signal by downgrading known regressions/noise.
- **Risks/study notes:** very broad surface area (compute/SSBO/image/tess/copy/pixelstore/transform feedback) can mask regressions; comments provide prioritization hints worth converting into tracked issues.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gf108-skips.txt`
- **Purpose:** hard skip list for GF108.
- **Key config/symbols:** single pattern `KHR-GL43.copy_image.functional`.
- **Dependencies:** runner pattern matching.
- **Integration role:** excludes a problematic suite entirely instead of expected-failing per-case.
- **Risks/study notes:** coarse skip hides partial improvements; candidate to reduce to narrower filters if stability improves.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gk20a-fails.txt`
- **Purpose:** deterministic fail list for GK20A.
- **Key config/symbols:** massive `copy_tex_image_conversions.forbidden.*` and `packed_pixels.*` blocks; added failures in occlusion query, texture buffer, vertex attrib binding, rasterization points, texture function gradients.
- **Dependencies:** deqp result classifier.
- **Integration role:** separates “known bad” from new regressions on Tegra124.
- **Risks/study notes:** repeated failure families suggest shared backend issues (format conversion, visibility/occlusion accounting, integer/pack paths).

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gk20a-flakes.txt`
- **Purpose:** flaky-test patterns for GK20A.
- **Key config/symbols:** wildcard-heavy patterns plus forensic comments (NIR deserialize validation failure, CE2/PTE FIFO faults, occasional segfault/no-stderr cases).
- **Dependencies:** runner support for flaky classification/pattern matching.
- **Integration role:** reduces CI false negatives while preserving signal on stable tests.
- **Risks/study notes:** includes crash/fault signatures that may indicate memory/pushbuf/channel-lifetime bugs; broad wildcards (`texture.format.*`, `copy_tex_image_conversions.*`) can hide regressions.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gk20a-skips.txt`
- **Purpose:** skip list for GK20A, mainly for very slow or highly unstable tests.
- **Key config/symbols:** explicit slow tests, GPU-fault-linked tests, and broad exclusions for SSBO/compute/tess/occlusion/transform-feedback/synchronization families.
- **Dependencies:** pattern-based skip handling in runner.
- **Integration role:** keeps arm32 CI runtime and stability manageable.
- **Risks/study notes:** large functional gaps (notably GLES31 compute/SSBO/image paths) mean pass rate is not feature-complete quality; periodic revalidation needed.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm206-fails.txt`
- **Purpose:** expected-fail inventory for GM206, spanning GLES/KHR plus many Piglit `spec@...` tests.
- **Key config/symbols:** repeated copy/packed-pixel failures, multisample/sample-location/query/image-store issues, GLX/EGL/ext coverage, and crash markers.
- **Dependencies:** piglit/dEQP naming conventions and CI parser.
- **Integration role:** defines known breakage for desktop-class Nouveau CI.
- **Risks/study notes:** breadth suggests systemic gaps across MSAA, query coherency, texture/image paths, and interop extensions; very long lists are expensive to curate and easy to stale.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm206-flakes.txt`
- **Purpose:** flaky marker list for GM206.
- **Key config/symbols:** single entry `spec@arb_texture_buffer_object@render-no-bo`.
- **Dependencies:** same parser as fail/skip lists.
- **Integration role:** isolates one intermittent case from hard failures.
- **Risks/study notes:** overlap with same test crashing in fail list implies instability severity may vary run-to-run; classification policy may need consolidation.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm206-skips.txt`
- **Purpose:** skip patterns for GM206 where runtime/flake cost is too high.
- **Key config/symbols:** transform feedback wildcard, `KHR-GL43.copy_image.functional`, long-running `texture_swizzle`, stress tests (`tex3d-maxsize`, `streaming-texture-leak`), `glx@` when under GBM.
- **Dependencies:** runner glob semantics.
- **Integration role:** trims unstable or environment-mismatched suites.
- **Risks/study notes:** environment-specific skip (`glx@`) highlights platform coupling; skip comments contain valuable repro clues (e.g., `ttm_validate` failures).

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-flakes.txt`
- **Purpose:** flaky families for GM20B, mostly advanced GLES31 features.
- **Key config/symbols:** occlusion/transform-feedback, atomic/compute/image-load-store, SSBO/synchronization, tessellation and vertex-attrib-binding classes.
- **Dependencies:** wildcard pattern matching in test harness.
- **Integration role:** prevents highly unstable feature areas from failing every CI run on Tegra210.
- **Risks/study notes:** comments explicitly link instability to SSBO stores; implies memory ordering/cache/sync correctness is a primary investigation axis.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gm20b-skips.txt`
- **Purpose:** skip set for GM20B, heavily aligned with GK20A skip strategy.
- **Key config/symbols:** large draw_indirect grids, broad compute/SSBO/image/tess/synchronization exclusions, selected texture storage/cube-array/vertex-attrib cases.
- **Dependencies:** deqp runner skip ingestion.
- **Integration role:** controls runtime/noise for limited-device Tegra210 CI.
- **Risks/study notes:** extensive skipped GLES31 coverage means CI confidence is concentrated on core GLES2/3 and selected GLES31 subsets.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gt215-fails.txt`
- **Purpose:** expected-fail catalog for older GT215 hardware.
- **Key config/symbols:** comments indicate missing hardware counters, TODOs, and known weak areas (copy conversions, packed pixels, compute/image/SSBO, texture gather/border clamp, rasterization limits).
- **Dependencies:** runner classification and test namespace consistency.
- **Integration role:** encodes legacy-hardware limitations/bugs so regressions can still be detected outside this baseline.
- **Risks/study notes:** mix of “likely common” and TODO entries suggests technical debt in root-cause tracking; useful source for cross-GPU failure-family comparison.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-gt215-skips.txt`
- **Purpose:** minimal skip list for GT215.
- **Key config/symbols:** `KHR-GL33.texture_swizzle.smoke`.
- **Dependencies:** skip-pattern handling.
- **Integration role:** excludes one problematic smoke test while keeping most suite visible.
- **Risks/study notes:** single skip with related swizzle failures elsewhere suggests swizzle path is fragile and should be analyzed with corresponding fail entries.

