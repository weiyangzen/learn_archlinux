# Research: sources/graphics/mesa/src/freedreno/ci/freedreno-a618-android-cts-include.txt

Source group: `group-020913-6d66829261d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a420-fails.txt`
- **Purpose:** Baseline known-failing test allowlist for Adreno A420 in Freedreno CI.
- **Important symbols/config:** Line format is `test-id,Fail` (and occasional `Crash`); grouped by comments that encode hypotheses (clipping, stencil blit, nearest blit rounding, MSAA unsupported, XFB/indirect draw, ASTC precision, GLX/piglit regressions).
- **Dependencies:** dEQP GLES2/3/31, KHR-CTS, Piglit (`spec@...`), GLX/EGL tests; parser must understand exact test names and comma status suffix.
- **Integration role:** Prevents expected legacy/hardware/driver gaps from failing CI while preserving signal on new regressions.
- **Risks:** Very broad xfail surface can hide true fixes/regressions; comments are partly speculative (“needs investigation”), so stale reasoning is possible.
- **Study notes:** Prioritize by repeated failure families: depth/stencil blit semantics, transform feedback + indirect draw, ASTC path, and compute/image/SSBO correctness.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a420-flakes.txt`
- **Purpose:** Flaky-test regex filters for A420 CI.
- **Important symbols/config:** Pure regex lines (no `,Fail`), mostly dEQP texture function vertex cases and a few GLX swap/sync-control cases.
- **Dependencies:** CI collator that removes tests matching regex from hard pass/fail accounting.
- **Integration role:** Stabilizes intermittent tests without marking them as permanent fails.
- **Risks:** Regex overreach can unintentionally mask adjacent tests.
- **Study notes:** Tighten patterns to minimal scope once specific flaky variants are isolated.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a420-skips.txt`
- **Purpose:** Hard skips for A420 due to runtime, hangs, unsupported features, or destabilizing side effects.
- **Important symbols/config:** Regex skip rules with rationale comments; key classes: slow flush/finish tests, no-MSAA patterns, extension buckets, OOM-inducing max-size tests, unsupported legacy edgeflag/stipple.
- **Dependencies:** Runner must apply regex exclusion before scheduling tests.
- **Integration role:** Keeps CI duration and reliability acceptable on constrained hardware.
- **Risks:** Broad wildcards (`.*msaa.*`, `.*multisample.*`) can hide partial support progress.
- **Study notes:** Revisit “slow” skips periodically; split performance skips from correctness skips for clearer progress tracking.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a530-fails.txt`
- **Purpose:** Known failure catalog for A530; much larger and includes long-tail regressions and cross-suite failures.
- **Important symbols/config:** `test,Fail/Crash` entries plus chronology comments (“new with CTS uprev”, “device offline regressions”); major clusters include clipping/blit rounding, copy_tex_image conversions, transform feedback, packed pixels, ASTC, GLX, legacy GL state, and massive GLES31 compute/atomic/image/SSBO/layout/synchronization failures.
- **Dependencies:** dEQP/KHR-CTS/Piglit/GLX/EGL and variant-tagged tests (`gmem-`, `nobin-`, etc. in related files).
- **Integration role:** Encodes current A530 conformance debt while allowing CI to track incremental driver changes.
- **Risks:** Extremely large list reduces regression sensitivity; mixed root causes (functional bugs, infra instability, device offline periods) are co-located.
- **Study notes:** Break down by subsystem owner (compute+memory model, texture/pixel transfer, XFB/indirect, legacy GL). Add machine-readable tags beyond comments.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a530-flakes.txt`
- **Purpose:** Flake suppression list for A530 with historical context.
- **Important symbols/config:** Regex-based entries with rich comments on first-seen dates and suspected causes (SMP state reset, iommu faults, piglit reshuffles, kernel/uprev effects).
- **Dependencies:** Same regex filtering mechanism as other flake files.
- **Integration role:** Separates intermittent instability from deterministic failures to keep CI actionable.
- **Risks:** Long-lived flakes can normalize instability and hide kernel/firmware regressions.
- **Study notes:** High-value triage targets: synchronization-without-barrier patterns, transform feedback, compute-shared-context, and GLX sync-control cases.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a530-skips.txt`
- **Purpose:** Skip policy for A530 covering unsupported features, hangs, known fault-triggering tests, and high-runtime tests.
- **Important symbols/config:** Explicit note that non-comment lines are regex deletions; includes no-Vulkan-for-piglit-ext path, extension bucket skips, hangcheck-derived skips, fault-triggering offenders with example command traces, legacy GL unsupported patterns.
- **Dependencies:** Piglit/dEQP job scheduler and regex-based test list pruning.
- **Integration role:** Protects run completeness by excluding tests known to crash GPU or poison subsequent results.
- **Risks:** Heavy skip set can underrepresent real capability; skip rules tied to historical faults may outlive fixes.
- **Study notes:** Distinguish “hang/fault quarantine” vs “feature unsupported” vs “timeout” in separate files for better debt accounting.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-android-cts-include.txt`
- **Purpose:** Positive include list of Android CTS modules for A618 jobs.
- **Important symbols/config:** Triples of ABI + module (`arm64-v8a CtsGraphicsTestCases`, `CtsNativeHardwareTestCases`, `CtsSkQPTestCases`).
- **Dependencies:** Android CTS harness expecting module selectors and ABI.
- **Integration role:** Defines CTS scope before skip filters are applied.
- **Risks:** Narrow module list may miss regressions outside selected CTS packages.
- **Study notes:** Keep module set aligned with Android baseline requirements for target branch/device class.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-android-cts-skips.txt`
- **Purpose:** Targeted CTS test-case skips for A618 Android runs.
- **Important symbols/config:** Fully-qualified test identifiers (`package.Class#method`), plus rationale comments and external bug references (ANGLE issue and pending fix CL).
- **Dependencies:** CTS runner’s exact test filtering semantics.
- **Integration role:** Removes known false-fail or non-graphics infra failures from CTS signal.
- **Risks:** External bug references can stale; skipped CTS compliance tests may block readiness if not revisited.
- **Study notes:** Revalidate after ANGLE fix lands and after ABP 2021 requirement clarification.

## FILE: `sources/graphics/mesa/src/freedreno/ci/freedreno-a618-fails.txt`
- **Purpose:** Comprehensive A618 known-fail list spanning GL/GLES/VK/OpenCL/SkQP/ANGLE-related test streams.
- **Important symbols/config:** Mixed namespaces and statuses: `KHR-*`, `spec@...`, `dEQP-VK...`, `api@...`, `program@...`, `gl_*`/`gles_*`/`vk_*`, with `Fail/Crash`; includes variant prefixes (`angle-`, `gmem-`, `nobin-`, `asan-`) and detailed historical comments (uprevs, regressions, fault traces).
- **Dependencies:** Multi-runner CI stack (Piglit, CTS, Vulkan CTS, OpenCL piglit-like suites, SkQP, ANGLE jobs) and status parser consistency.
- **Integration role:** Central debt ledger for Gen1 A6xx CI across graphics and compute APIs.
- **Risks:** Scope is very broad; mixing API domains in one file increases maintenance complexity and can obscure ownership. Fault-inducing cases and conformance gaps coexist.
- **Study notes:** Consider splitting by API domain (GL/GLES/VK/CL/SkQP) and by cause class (spec gap, flake, crash, perf timeout) to improve triage velocity and regression detection.

