# Research: sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-lavapipe-validation-settings.txt

Source group: `group-021172-77698805e26a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-anv-adl.toml`
- **Purpose:** Main ADL Intel Zink CI suite balancing coverage and runtime.
- **Key symbols/config:** Multiple `[[deqp]]` blocks for GLES2/3/31 + GL46 CTS; `fraction = 2`; focused no-opt regression blocks (`prefix = "noopt-"`, `include = ...`); EGL X11/Wayland blocks; one `[[piglit]] quick_gl`.
- **Dependencies:** dEQP/CTS binaries and mustpass lists under `/deqp-*`, piglit tree at `/piglit`, Zink env knobs (`ZINK_DEBUG`).
- **Integration role:** Consumed by `DEQP_SUITE=zink-anv-adl` jobs; pairs with per-GPU fails/flakes/skips/validation settings.
- **Risks / study notes:** Fractional runs can miss regressions; noopt coverage is intentionally narrow; X11/Wayland parity depends on external compositor stability.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-anv-cml.toml`
- **Purpose:** Minimal CML ASAN-oriented GLES31 sanity suite.
- **Key symbols/config:** Single `[[deqp]]` for `gles31-main`; `version_check` + `renderer_check`; `ZINK_DEBUG=validation`.
- **Dependencies:** GLES31 module and mustpass list.
- **Integration role:** Lightweight gate for CML hardware (`DEQP_SUITE=zink-anv-cml`) with high parallel fanout in CI.
- **Risks / study notes:** Very narrow coverage; only catches a subset of CML regressions.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-anv-full.toml`
- **Purpose:** Full/manual Intel ANV coverage profile.
- **Key symbols/config:** GLES2/3/31, GLES KHR, GL46 + KHR-single, 565/no-depth-stencil and multisample variants, EGL X11/Wayland, piglit `quick_gl`.
- **Dependencies:** Full dEQP/CTS mustpass corpus and piglit.
- **Integration role:** Used by manual “full” ANV jobs (`DEQP_SUITE=zink-anv-full`) for deep status checks.
- **Risks / study notes:** Runtime-heavy; ideal for nightly/manual rather than fast pre-merge gating.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-anv-tgl.toml`
- **Purpose:** TGL equivalent of ADL suite with stronger sampling reduction.
- **Key symbols/config:** Same structure as ADL but `fraction = 4`; includes noopt regression subsets and piglit `quick_gl`.
- **Dependencies:** Same dEQP/CTS/piglit assets as ADL.
- **Integration role:** Default TGL pre-merge profile (`DEQP_SUITE=zink-anv-tgl`).
- **Risks / study notes:** Higher fraction value means less coverage per run than ADL; relies on full jobs for missed areas.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-lavapipe.toml`
- **Purpose:** Software Vulkan (`lvp/llvmpipe`) Zink conformance + piglit profile.
- **Key symbols/config:** GLES2/3/31 + GL46 split into two blocks; special `ZINK_INLINE_UNIFORMS=0` for `gl46-khr-single`; piglit `profile="gpu"` with `ZINK_DEBUG=""` override.
- **Dependencies:** Lavapipe stack, dEQP/CTS binaries, piglit GPU profile.
- **Integration role:** Main software fallback CI lane and baseline for layered backend behavior.
- **Risks / study notes:** Validation layer disabled for piglit due teardown/UAF path; this can hide real validation defects in piglit phase.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-nvk.toml`
- **Purpose:** NVK-backed Zink suite including OpenCL piglit path.
- **Key symbols/config:** GLES2/3/31 + GL46; `tests_per_group = 1000`; renderer guard `zink.*NVK`; two piglit blocks (`gpu` with GBM env, `cl` with `RUSTICL_ENABLE=zink`).
- **Dependencies:** NVK driver, piglit GPU+CL profiles, Rusticl support.
- **Integration role:** Combined GL/GLES/CL signal for NVK pipeline in manual/nightly runs.
- **Risks / study notes:** Large grouping can amplify timeout/failure blast radius; CL results depend on Rusticl maturity.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-radv.toml`
- **Purpose:** RADV-backed Zink baseline suite.
- **Key symbols/config:** GLES2/3/31 + GL46-main; renderer checks for RADV; `ZINK_DEBUG=validation`; piglit GPU with GBM windowless env.
- **Dependencies:** RADV runtime, dEQP/CTS and piglit GPU profile.
- **Integration role:** Driver-specific suite used by Valve/CI-tron RADV jobs.
- **Risks / study notes:** No GL46 KHR-single block here; may miss edge CTS paths compared with fuller profiles.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-tu-a618.toml`
- **Purpose:** Turnip/Adreno 618 GLES-focused coverage.
- **Key symbols/config:** GLES2/3/31 + GLES KHR; explicit note skipping desktop GL due fp64 cost; 565-nozs and multisample subsets; EGL X11/Wayland blocks.
- **Dependencies:** Turnip/freedreno Vulkan path and GLES dEQP modules.
- **Integration role:** Main A618 hardware gate.
- **Risks / study notes:** No piglit block in this suite file; desktop GL behavior intentionally under-tested.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-tu-a750.toml`
- **Purpose:** Turnip/Adreno 750 suite with GLES + partial GL46 + piglit.
- **Key symbols/config:** GLES2/3/31, GLES KHR, GL46-main, piglit GPU/GBM env in job layer.
- **Dependencies:** Turnip Vulkan path, dEQP/CTS, piglit.
- **Integration role:** Valve a750 CI lane (`DEQP_SUITE=zink-tu-a750`).
- **Risks / study notes:** Lighter than full ANV-style matrix (no 565/multisample/EGL split blocks in this file).

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/deqp-zink-venus-lavapipe.toml`
- **Purpose:** Venus virtualization + lavapipe backend sanity focused on desktop GL CTS.
- **Key symbols/config:** Single GL46 block with main + khr-single; renderer check `zink.*llvmpipe`.
- **Dependencies:** Virtio/Venus stack plus lavapipe and GL CTS.
- **Integration role:** Used by crosvm-based `zink-venus-lavapipe` jobs.
- **Risks / study notes:** No GLES/EGL/piglit definitions here, so breadth depends on job composition outside this file.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/gitlab-ci-inc.yml`
- **Purpose:** Reusable GitLab CI templates/rules for all Zink jobs.
- **Key symbols/config:** `.zink-common-rules` with `changes` anchor `&zink_files_list`; per-backend rule bundles (`.zink-anv-rules`, `.zink-nvk-rules`, etc.); base variable templates (`.zink-test`, `.zink-trace-test`, backend-specific test blocks).
- **Dependencies:** Global rule blocks referenced via `!reference` (`.test`, backend rules, manual rules, rusticl rules).
- **Integration role:** Included by `gitlab-ci.yml` and drives auto/manual trigger behavior and shared job defaults.
- **Risks / study notes:** Anchor list includes variable-expanded paths; mismatches in `$DEQP_SUITE/$GPU_VERSION` naming can silently disable intended change triggers.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/gitlab-ci.yml`
- **Purpose:** Concrete Zink CI job definitions (lavapipe, venus, anv, turnip, nvk, radv, traces, full/manual variants).
- **Key symbols/config:** Extensive `extends` chains; per-job `DEQP_SUITE`, `GPU_VERSION`, `parallel`, timeouts, platform env (`GBM`, weston, crosvm, kernel pinning, trace files).
- **Dependencies:** Template blocks from included `gitlab-ci-inc.yml` and broader project CI library scripts (`deqp-runner.sh`, `weston.sh`, `crosvm-runner.sh`).
- **Integration role:** Primary orchestration layer mapping suite TOMLs and expectation files to actual hardware runners.
- **Risks / study notes:** Many runner-specific knobs (timeouts, concurrency, kernel tag) are brittle; config drift across similar jobs (ADL/TGL) is a recurring maintenance risk.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/traces-zink-restricted.yml`
- **Purpose:** Private trace replay expectations for restricted Intel Zink trace jobs.
- **Key symbols/config:** Private S3 DB URL; per-trace per-platform entries (`gl-zink-anv-adl`, `gl-zink-anv-tgl`) with `checksum`, `label` (`skip`, `flakes`, `broken`, `slow`, `crash`), and rationale text/issue links.
- **Dependencies:** Tracie/replay tooling, private artifact bucket access, trace replay jobs.
- **Integration role:** Feeds restricted trace pipelines and expected-result triage.
- **Risks / study notes:** Heavy use of skips/flakes can hide regressions; checksum churn comments indicate unstable oracle quality on some traces.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/traces-zink.yml`
- **Purpose:** Public trace replay expectation matrix for Intel + RADV Zink targets.
- **Key symbols/config:** Public S3 DB URL; shared trace list with per-target checksums and labels (`skip`, `broken`, `flakes`, `no-perf`); inline bug context comments.
- **Dependencies:** Public tracie DB, replay infra, GPU-target naming alignment.
- **Integration role:** Baseline non-restricted trace regression signal in CI.
- **Risks / study notes:** Contains at least one likely typo key (`gl-zink-anv-adll`) that can orphan expectations; many flaky labels indicate noisy signal.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-amdpro-fails.txt`
- **Purpose:** Known-fail allowlist for Zink-on-AMDPRO path.
- **Key symbols/config:** Regex-like test IDs ending with `,Fail`/`Crash`, grouped by comments (robustness, blend equation, transform feedback, VKCTS gaps, order-dependent failures).
- **Dependencies:** Parsed by CI collate/filter tooling for failure classification.
- **Integration role:** Prevents expected AMDPRO failures from failing the pipeline while tracking problem domains.
- **Risks / study notes:** Very broad list can mask regressions; comments indicate mixed root causes (driver bugs, CTS behavior, ordering sensitivity).

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-adl-fails.txt`
- **Purpose:** ADL-specific expected fail/crash list across dEQP, piglit, GLX/EGL.
- **Key symbols/config:** Massive sparse texture2 commitment matrix failures; many multisample/sample-location/sample-shading failures; later sections track piglit/GL CTS uprevs and noopt regression crashes.
- **Dependencies:** Suite output naming conventions (`noopt-`, `wayland-`, `spec@...`, `glx@...`).
- **Integration role:** Stabilizes ADL gating by converting known broken tests into tracked debt.
- **Risks / study notes:** Size and breadth suggest unresolved systemic issues (sparse/multisample paths); keeping this curated is high-maintenance.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-adl-flakes.txt`
- **Purpose:** ADL flaky-test suppression/annotation list.
- **Key symbols/config:** Mostly GLX, timer/query, shader image coherency, plus comments tied to kernel changes, engine reset, and CTS updates.
- **Dependencies:** CI flake classification pipeline.
- **Integration role:** Reduces false-negative CI failures while preserving a documented instability backlog.
- **Risks / study notes:** Flake lists can ossify; comments show environment-sensitive failures (kernel, GuC resets) that should be periodically revalidated.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-adl-skips.txt`
- **Purpose:** ADL skip regexes for tests not run in normal jobs.
- **Key symbols/config:** Functional skips, wildcard `glx.*` skip due crash path, and a specific OOM-related skip.
- **Dependencies:** Skip-file parser (regex line semantics).
- **Integration role:** Keeps pre-merge jobs stable and within time/resource limits.
- **Risks / study notes:** Broad `glx.*` skip removes an entire API surface from routine coverage.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-adl-slow-skips.txt`
- **Purpose:** ADL slow-test exclusion list for fast CI lanes.
- **Key symbols/config:** >1 minute tests and specific long-running GL46/Single-GL46/piglit cases with job log references.
- **Dependencies:** Time-based test management policy and full-job backstop.
- **Integration role:** Runtime control; paired with “full” jobs for deferred coverage.
- **Risks / study notes:** Requires full jobs to run regularly; otherwise performance-biased blind spots accumulate.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-adl-validation-settings.txt`
- **Purpose:** Vulkan validation layer configuration and suppression list for ADL.
- **Key symbols/config:** `khronos_validation.message_id_filter`, `report_flags=error`, debug printf enablement, stdout logging; extensive commented VUID justifications with triggering tests.
- **Dependencies:** Vulkan Validation Layers config parsing and environment ingestion.
- **Integration role:** Tunes validation signal-to-noise during CI while preserving audit trail of suppressed IDs.
- **Risks / study notes:** Over-filtering can hide true regressions; comments are valuable but must stay synchronized with VVL/CTS evolution.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-cml-fails.txt`
- **Purpose:** CML-specific crash allowlist.
- **Key symbols/config:** All entries linked to `intel_get_urb_config` assertion path in geometry/tessellation tests.
- **Dependencies:** GLES31 test naming.
- **Integration role:** Keeps CML ASAN lane passing despite known URB configuration bug.
- **Risks / study notes:** Concentrated around geometry output limits, suggesting a focused backend/compiler issue.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-cml-flakes.txt`
- **Purpose:** CML flaky-case list.
- **Key symbols/config:** Copy-image format/viewclass combos, geometry shading variants, image load/store and texture buffer cases.
- **Dependencies:** dEQP GLES31 test namespaces.
- **Integration role:** Prevents transient CML-specific instability from failing CI.
- **Risks / study notes:** Flakes overlap domains in fails (geometry/copy_image), indicating partial nondeterminism around same subsystems.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-cml-skips.txt`
- **Purpose:** CML hard skip for known deficient copy-image class.
- **Key symbols/config:** Wildcard `dEQP-GLES31...viewclass_32_bits.*` with MR rationale comment.
- **Dependencies:** Regex skip parser.
- **Integration role:** Carves out unsupported/flaky hardware path on Gfx9 CML.
- **Risks / study notes:** Very broad wildcard may hide improvements unless periodically re-tested.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-cml-validation-settings.txt`
- **Purpose:** CML validation layer filtering config.
- **Key symbols/config:** Smaller `message_id_filter` than ADL/TGL; same report/debug/printf stdout setup.
- **Dependencies:** Vulkan validation layer runtime.
- **Integration role:** Applies per-job validation policy in CML lane.
- **Risks / study notes:** Leaner filter likely yields stricter signal, but still requires periodic suppression review.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-icl-fails.txt`
- **Purpose:** ICL-specific expected failures.
- **Key symbols/config:** Mix of GL46 tessellation/texture_view issues, large GLES31 copy_image renderbuffer format matrix failures, and piglit tessellation-xfb fails.
- **Dependencies:** GL46 + GLES31 CTS naming.
- **Integration role:** Documents and suppresses known ICL regressions.
- **Risks / study notes:** Heavy copy_image matrix suggests format reinterpretation/viewclass handling gaps on ICL path.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-icl-skips.txt`
- **Purpose:** Placeholder skip file.
- **Key symbols/config:** Empty content.
- **Dependencies:** CI parser tolerates empty skip lists.
- **Integration role:** Provides target-specific hook for future ICL skip additions.
- **Risks / study notes:** No active skips means all non-fail/flaky cases remain exposed in this dimension.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-tgl-fails.txt`
- **Purpose:** TGL expected fail/crash list.
- **Key symbols/config:** Large domains: EGL sync control, dma-buf import, GLX stability, polygon/raster legacy tests, extensive sample location/shading failures, sparse texture2 matrix, Wayland buffer-age/partial-update/resize failures.
- **Dependencies:** Piglit/CTS/EGL/GLX naming conventions and prefixed variants.
- **Integration role:** Normalizes TGL CI signal under known widespread instability.
- **Risks / study notes:** Breadth indicates both driver logic and window-system integration issues; high chance of stale allowances.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-tgl-flakes.txt`
- **Purpose:** TGL flaky-test registry with context comments.
- **Key symbols/config:** GLX/context/swap flakes, query/timer flakes, sparse texture lookup patterns, pre-merge-only flakes, Weston's crash-related entries, i915 error-state references.
- **Dependencies:** Flake processing tooling and CI log triage process.
- **Integration role:** Suppresses intermittent failures and captures provenance links.
- **Risks / study notes:** Many infra-linked flakes (X/Weston/kernel) blur product vs environment defects.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-tgl-skips.txt`
- **Purpose:** TGL skip list for long-running/unsupported tests.
- **Key symbols/config:** Runtime-heavy GL46/Single-GL46 skips, regex blocks for fp64 `dmat` builtins, GLX FD-leak workaround, dma-buf implicit-modifier unsupported cases, piglit external object skips.
- **Dependencies:** Regex-aware skip parser.
- **Integration role:** Keeps TGL job duration and stability within CI budget.
- **Risks / study notes:** Pattern-based skips can overmatch; important to test these in periodic full runs.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-tgl-slow-skips.txt`
- **Purpose:** TGL slow-skip subset for fast jobs.
- **Key symbols/config:** Mirrors ADL slow-skip philosophy with >1min known heavy tests and references.
- **Dependencies:** Fast-vs-full suite split policy.
- **Integration role:** Runtime trimming for routine pipelines.
- **Risks / study notes:** Same as ADL: deferred coverage only works if full jobs are actively monitored.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-anv-tgl-validation-settings.txt`
- **Purpose:** TGL Vulkan validation configuration.
- **Key symbols/config:** Filtered VUID list, strict error reporting, debug printf/stdout logging, documented suppressions with repro tests.
- **Dependencies:** VVL config/env support.
- **Integration role:** Governs validation behavior for TGL runs.
- **Risks / study notes:** Shared suppression patterns with ADL imply common unresolved CTS/VVL interactions.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-lavapipe-fails.txt`
- **Purpose:** Known-fail list for software lavapipe Zink runs.
- **Key symbols/config:** Broad failures across GLX/EGL, legacy OpenGL behavior, sample shading, framebuffer multisample, ASTC, and specific issue-linked crashes.
- **Dependencies:** Piglit/CTS naming and lavapipe behavior.
- **Integration role:** Defines expected failure envelope for shared-runner software CI.
- **Risks / study notes:** Large software-driver fail surface can mask regressions; some entries are “spec impossible” class and should stay clearly labeled.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-lavapipe-flakes.txt`
- **Purpose:** Lavapipe flaky-case list.
- **Key symbols/config:** Mixed GLX/X11/Wayland synchronization and multithreaded EGL sharing flakes, plus occasional CTS/piglit rendering/query instability.
- **Dependencies:** Display server behavior in CI containers and tracie-like determinism.
- **Integration role:** Reduces false alarms for unstable software+window-system combinations.
- **Risks / study notes:** Heavy compositor/threading sensitivity; likely to vary with runner image/kernel upgrades.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-lavapipe-skips.txt`
- **Purpose:** Lavapipe skip regex list with parser usage guidance.
- **Key symbols/config:** Header comment explains regex semantics; skips long/unstable tests, known broken ballot paths, compute explosion, texture swizzle/copy_image heavy suites, and crash-prone cases.
- **Dependencies:** Skip parser that treats non-comment lines as regex delete rules.
- **Integration role:** Primary runtime/stability control for software pipeline.
- **Risks / study notes:** Regex broadness is powerful and risky; accidental over-skipping is easy.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-lavapipe-validation-settings.txt`
- **Purpose:** Lavapipe validation-layer suppression/config with extensive incident documentation.
- **Key symbols/config:** Very large `message_id_filter`; strict error flags; debug printf; long comment blocks mapping VUIDs to concrete failing CTS/EGL cases and swapchain/sync hazards.
- **Dependencies:** Vulkan validation layer and dynamic rendering/synchronization paths.
- **Integration role:** Keeps validation-enabled runs actionable on software backend despite known noisy IDs.
- **Risks / study notes:** Biggest suppression surface in this group; requires disciplined audits to avoid suppressing new correctness issues.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nv-fails.txt`
- **Purpose:** Generic NV Zink expected fails.
- **Key symbols/config:** Two sparse texture2 umbrella failures.
- **Dependencies:** GL46 sparse texture2 CTS grouping.
- **Integration role:** Minimal fail list for NV target profiles.
- **Risks / study notes:** Coarse-grained entries hide which subcases regress/improve.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nv-flakes.txt`
- **Purpose:** NV flaky-case registry.
- **Key symbols/config:** Single OOM-prone large indirect draw test.
- **Dependencies:** Memory pressure on CI hardware.
- **Integration role:** Prevents one heavy stress test from destabilizing normal CI signal.
- **Risks / study notes:** OOM sensitivity may change with runner memory/concurrency settings.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nv-skips.txt`
- **Purpose:** NV skip list for very long tests.
- **Key symbols/config:** Skips fp64 max-uniform-components and large copy/texture-swizzle suites.
- **Dependencies:** Regex skip application in suite generation.
- **Integration role:** Runtime budget control on NV lane.
- **Risks / study notes:** Excludes high-value robustness areas (copy_image/swizzle/fp64), so periodic full coverage is important.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-flakes.txt`
- **Purpose:** AD106+NVK flaky test inventory.
- **Key symbols/config:** Large cross-domain list: occlusion/copy_image/fp64 builtins/packed pixels/sparse/tessellation plus many piglit specs and external object/multisample cases.
- **Dependencies:** NVK-specific runtime behavior and broad CTS/piglit namespaces.
- **Integration role:** Stabilizes NVK manual/nightly job outcomes by quarantining nondeterministic cases.
- **Risks / study notes:** Very large flake surface suggests either unstable platform maturity or overly permissive triage; candidates for domain-by-domain revalidation.

