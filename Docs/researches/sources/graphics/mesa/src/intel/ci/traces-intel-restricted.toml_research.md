# Research: sources/graphics/mesa/src/intel/ci/traces-intel-restricted.toml

Source group: `group-021465-c78405d639b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/ci/hasvk-hsw-fails.txt`
- **Purpose:** Baseline expected Vulkan failures/crashes for `hasvk` on Haswell (HSW), preventing known issues from failing CI.
- **Important symbols/configuration:** CSV-like `test,Fail|Crash` entries; inline comments capture hard assertions (e.g., `Unknown intrinsic` in `brw_vec4_nir.cpp`, `brw_inst_set_jip` assert). Huge concentration in:
  - integer image format capability tests (`*_sint/*_uint`)
  - sampler border swizzle/view-type/address-mode combinations
  - robustness/image robustness and robustness2 suites
  - texel-view-compatible BC compressed format compute paths
- **Dependencies:** dEQP Vulkan CTS naming and expected-result semantics; Intel compiler/runtime behavior (ANV/HasVK paths).
- **Integration role:** Feeds Intel CI expectation filtering for HSW HasVK jobs; documents current conformance gap profile.
- **Risks:** Very large static list can mask regressions and is high-maintenance; broad pattern of crashes suggests compiler/backend stability risks and device-loss side effects.
- **Study notes:** Prioritize root-cause buckets instead of per-test triage: (1) integer format feature reporting/sampling, (2) border color + swizzle semantics, (3) robustness image access on multisampled integer formats, (4) specific compiler assert paths noted in comments.

## FILE: `sources/graphics/mesa/src/intel/ci/hasvk-hsw-flakes.txt`
- **Purpose:** Tracks intermittently failing HasVK HSW tests.
- **Important symbols/configuration:** Plain test IDs (no explicit result token), comments describe failure mode (`DEVICE_LOST`, bad rendering).
- **Dependencies:** dEQP Vulkan synchronization/memory suites.
- **Integration role:** Quarantines unstable tests without fully classifying as permanent fail/skip.
- **Risks:** Flake lists can hide real regressions if intermittent behavior worsens.
- **Study notes:** Correlate with device-loss logs and preceding test history; timeline semaphore + external memory host synchronization should be audited together.

## FILE: `sources/graphics/mesa/src/intel/ci/hasvk-hsw-skips.txt`
- **Purpose:** Hard skip list for tests known to hang GPU and contaminate subsequent results.
- **Important symbols/configuration:** Regex patterns (`.*`) for compute empty-workgroup and event synchronization groups.
- **Dependencies:** dEQP Vulkan compute/synchronization suites; Gen7 hardware limitation (events not implemented per comment).
- **Integration role:** Protects job stability by avoiding tests that trigger `VK_ERROR_DEVICE_LOST`.
- **Risks:** Permanent skips reduce coverage in synchronization/event behavior.
- **Study notes:** Keep tied to explicit hardware limitation notes; reevaluate if event support/emulation changes.

## FILE: `sources/graphics/mesa/src/intel/ci/intel-adl-fails.txt`
- **Purpose:** Expected failures/crashes for Intel ADL OpenCL/piglit coverage.
- **Important symbols/configuration:** `test,Fail|Crash` format; grouped comments for unresolved externals, Piglit bugs, and `RUSTICL_FEATURES="fp64"` issues.
- **Dependencies:** Piglit OpenCL tests, Rusticl feature toggles (`fp64`), OpenCL builtin conversion symbols.
- **Integration role:** Stabilizes ADL CI signal while known Rusticl/Piglit issues remain.
- **Risks:** Feature-flag-specific failures can be misread as general regressions; unresolved external indicates toolchain/runtime linkage gap.
- **Study notes:** Separate true driver bugs from “Piglit CL bug” bucket; track fp64 crashes independently from core CL API fails.

## FILE: `sources/graphics/mesa/src/intel/ci/intel-adl-flakes.txt`
- **Purpose:** ADL flaky test quarantine.
- **Important symbols/configuration:** Plain test IDs with provenance comments (`initial flakes`, `Piglit uprev`, `kernel 6.13-rc4 uprev`).
- **Dependencies:** Piglit GL/CL tests and kernel version behavior.
- **Integration role:** Captures instability introduced by test-suite or kernel updates.
- **Risks:** Version-coupled flakes can become stale after environment changes.
- **Study notes:** Revalidate after piglit/kernel bumps; keep timeline tags updated.

## FILE: `sources/graphics/mesa/src/intel/ci/intel-tgl-flakes.txt`
- **Purpose:** Flake list for Intel TGL runs.
- **Important symbols/configuration:** Small plain list of GL/GLES/VK flaky tests.
- **Dependencies:** Piglit + targeted VK regression case (`vk_crbug_899512`).
- **Integration role:** Prevents intermittent TGL failures from blocking CI.
- **Risks:** Small list can silently grow if not regularly pruned.
- **Study notes:** Good candidate for periodic retry campaign due to compact scope.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-adl-flakes.txt`
- **Purpose:** Iris ADL flaky tests.
- **Important symbols/configuration:** dEQP-GLES31 cases + one explicitly documented occasional GPU hang with linked CI job.
- **Dependencies:** dEQP GLES31 and CI job diagnostics.
- **Integration role:** Quarantine for ADL/i915 instability patterns in no-attachment FBO/primitive bbox tests.
- **Risks:** GPU hang flakes may indicate broader scheduler/reset fragility.
- **Study notes:** Preserve job-link breadcrumbs; cross-check against kernel/i915 changes.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-adl-skips.txt`
- **Purpose:** ADL Iris skip list focused on timeouts.
- **Important symbols/configuration:** KHR GL46/GLES3 timeout-heavy tests, mostly fp64 and enhanced_layouts transform-feedback variants.
- **Dependencies:** KHR CTS timeout behavior under CI limits.
- **Integration role:** Keeps runtime bounded.
- **Risks:** Timeout skips can mask severe perf regressions.
- **Study notes:** Re-test with longer timeout/offline profiling to separate correctness from runtime slowness.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-amly-flakes.txt`
- **Purpose:** Flake quarantine for Iris AMLY platform.
- **Important symbols/configuration:** Mix of EGL multithread sharing crashes, wildcard pbuffer render/clear instability, query-buffer-object broad patterns, and noted “not actually detected as flaky” tests.
- **Dependencies:** dEQP-EGL, Piglit `arb_query_buffer_object`, KHR GL46 tests.
- **Integration role:** Catches unstable tests and known pseudo-flakes.
- **Risks:** Contains very broad patterns (`spec@arb_query_buffer_object@qbo@query-.*`) and duplicated blocks, which can over-quarantine.
- **Study notes:** Deduplicate and narrow regex scope where possible; verify whether pseudo-flakes should move to fails/skips.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-amly-skips.txt`
- **Purpose:** Skip OOM-prone and irrelevant-platform tests.
- **Important symbols/configuration:** OOM-trigger patterns (`max-texture-size`, `tex3d-maxsize`), Windows-only `wgl@.*`; content appears duplicated.
- **Dependencies:** Piglit namespace conventions and platform-specific test sets.
- **Integration role:** Prevents OOM killer collateral damage in Linux CI.
- **Risks:** Duplicate entries increase maintenance noise and drift risk.
- **Study notes:** Cleanup duplicates; keep explicit rationale comments (OOM, Windows-only).

## FILE: `sources/graphics/mesa/src/intel/ci/iris-apl-flakes.txt`
- **Purpose:** APL Iris flake list with historical context.
- **Important symbols/configuration:** EGL multithread random cases, pbuffer render/clear wildcards, dated GPU hang kernel log excerpt, nightly expectation updates.
- **Dependencies:** dEQP-EGL/GLES31, KHR GL46.
- **Integration role:** Records persistent instability and historical incidents to justify quarantine.
- **Risks:** Historical flakes may no longer reproduce; stale expectations can hide progress.
- **Study notes:** Date-tagged entries are useful for pruning campaigns; reevaluate 2022-era hang-related cases.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-apl-skips.txt`
- **Purpose:** APL skip list for timeouts.
- **Important symbols/configuration:** Wayland-prefixed dEQP-EGL timeout patterns plus two KHR single-test skips.
- **Dependencies:** Wayland backend behavior in CI.
- **Integration role:** Avoids repeated timeout noise on APL.
- **Risks:** Broad Wayland patterns reduce coverage of context/query/resize paths.
- **Study notes:** Compare against non-Wayland jobs to isolate backend-specific instability.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-cml-fails.txt`
- **Purpose:** Single expected timeout failure for CML.
- **Important symbols/configuration:** Explicit `Timeout` result after raising parallelism from 4 to 8; includes job URL.
- **Dependencies:** KHR GL46 test runtime sensitivity to parallel load.
- **Integration role:** Documents known concurrency-induced timeout.
- **Risks:** Environment-tuned expectation may be invalid if job parallelism changes again.
- **Study notes:** Track alongside CI parallelism settings; may belong in flakes if intermittent.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-cml-flakes.txt`
- **Purpose:** CML flaky tests.
- **Important symbols/configuration:** `arb_query_buffer_object@qbo` plus KHR arrays-of-arrays tests with parallelism note.
- **Dependencies:** Piglit/KHR CTS behavior under high parallelism.
- **Integration role:** Stabilizes CML job by quarantining timing-sensitive tests.
- **Risks:** Parallelism-induced flakes can mask real contention/perf bugs.
- **Study notes:** Retest with controlled worker count to confirm root cause.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-glk-fails.txt`
- **Purpose:** GLK expected failures for texture buffer atomic functions.
- **Important symbols/configuration:** Two fail entries (GL46 + GLES31), with mismatch example in comment.
- **Dependencies:** KHR texture buffer atomic correctness.
- **Integration role:** Tracks deterministic wrong-result bug.
- **Risks:** Atomic correctness failures are high severity (not mere flake).
- **Study notes:** Use cited index/value mismatch as repro signature.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-glk-flakes.txt`
- **Purpose:** GLK flaky tests across KHR, dEQP-EGL/GLES31, and Piglit-like paths.
- **Important symbols/configuration:** Includes same texture-buffer atomics as flakes plus as fails in separate file; comments note cascade from previous hangs and no-log crashes.
- **Dependencies:** Mixed CTS and piglit suites.
- **Integration role:** Captures intermittent behavior beyond deterministic fail list.
- **Risks:** Overlap with fails can create ambiguity in expectation precedence.
- **Study notes:** Verify CI parser precedence when a test appears in both fail and flake contexts (across files).

## FILE: `sources/graphics/mesa/src/intel/ci/iris-glk-skips.txt`
- **Purpose:** GLK skip list for timeout-prone Wayland dEQP-EGL and one KHR test.
- **Important symbols/configuration:** Multiple `wayland-dEQP-EGL.functional.*` wildcard patterns.
- **Dependencies:** Wayland path stability and CI timeout budget.
- **Integration role:** Prevents frequent timeout failures.
- **Risks:** Wide wildcard coverage may suppress regressions in EGL functional behavior.
- **Study notes:** Partition by sub-area (buffer_age/query_context/resize/wide_color) for future narrowing.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-jsl-fails.txt`
- **Purpose:** Placeholder for JSL Iris hard fails.
- **Important symbols/configuration:** Empty file.
- **Dependencies:** CI expectation loader handling of empty manifests.
- **Integration role:** Signals no pinned fail expectations currently.
- **Risks:** Could hide missing curation if failures exist elsewhere.
- **Study notes:** Confirm emptiness is intentional after each uprev.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-jsl-flakes.txt`
- **Purpose:** JSL flaky tests.
- **Important symbols/configuration:** Includes longstanding flakes and one kernel-uprev-related Vulkan subgroup case.
- **Dependencies:** dEQP GLES3/VK + KHR GL46 CTS; kernel version interactions.
- **Integration role:** Stabilizes JSL CI while tracking environment-linked instability.
- **Risks:** Kernel-specific flakes can be misattributed to userspace changes.
- **Study notes:** Maintain kernel provenance comments for bisect context.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-jsl-skips.txt`
- **Purpose:** JSL skip list for random long timeouts.
- **Important symbols/configuration:** fp64 and enhanced_layouts KHR cases.
- **Dependencies:** KHR GL46 test runtime behavior.
- **Integration role:** Keeps JSL jobs within CI time limits.
- **Risks:** Timeout-only classification may hide performance cliffs.
- **Study notes:** Periodic profiling needed before converting skips back to active coverage.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-kbl-fails.txt`
- **Purpose:** Large KBL Iris deterministic failure/ crash manifest.
- **Important symbols/configuration:** Diverse failures across GLX, core GL features, query buffer object, EGL sync/control, framebuffer blit limits, ASTC compression, transform feedback, subgroup, external objects; many entries include concrete error messages/log snippets.
- **Dependencies:** Piglit, KHR CTS, GLX/EGL paths, external object interop.
- **Integration role:** Defines known broken behavior envelope for KBL CI.
- **Risks:** Breadth indicates multiple subsystem correctness gaps; long list can accumulate stale or redundant entries.
- **Study notes:** Use comment breadcrumbs to cluster by subsystem (GLX/X errors, query timing, ASTC decode, EGL config/sync, external-object crashes) for targeted cleanup.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-kbl-flakes.txt`
- **Purpose:** KBL flaky/quasi-flaky list.
- **Important symbols/configuration:** Includes `arb_query_buffer_object`, AMD perf monitor counters, GLX bad-value transient, EGL sync-control xfails that sometimes pass, issue-linked large pbuffer case, uprev additions.
- **Dependencies:** Piglit + issue tracker context.
- **Integration role:** Keeps known nondeterminism out of hard-fail path.
- **Risks:** Contains xfails that intermittently pass, suggesting opportunity to tighten expectations.
- **Study notes:** Distinguish true flakes from “expected fail but sometimes pass” to avoid pessimistic baselines.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-kbl-skips.txt`
- **Purpose:** KBL skip list for slow/timeout-prone tests.
- **Important symbols/configuration:** Shader varying stress, local-id explosion, transform feedback max-varyings, random timeout case.
- **Dependencies:** Piglit and KHR runtime under CI constraints.
- **Integration role:** Limits job duration and timeout noise.
- **Risks:** Stress tests removed from coverage may conceal scalability issues.
- **Study notes:** These are prime candidates for non-blocking/nightly extended-time jobs.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-skips.txt`
- **Purpose:** Global Iris skip list (cross-platform) for 60s CI timeout issues.
- **Important symbols/configuration:** dEQP-GLES31, KHR-GL46/GLES31, and KHR-Single variants; many are enhanced_layouts and tessellation/texture_swizzle related.
- **Dependencies:** Shared Iris CI timeout budget.
- **Integration role:** Common baseline skip policy reused across Iris hardware jobs.
- **Risks:** Global skips can suppress platform-specific improvements.
- **Study notes:** Reassess per-platform overrides to recover coverage where faster hardware can pass.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-whl-fails.txt`
- **Purpose:** Placeholder for WHL Iris hard fails.
- **Important symbols/configuration:** Empty file.
- **Dependencies:** Expectation parser should tolerate empties.
- **Integration role:** Indicates no explicit WHL fail pinning.
- **Risks:** Same as other empty fail lists: possible curation lag.
- **Study notes:** Validate against recent WHL CI results periodically.

## FILE: `sources/graphics/mesa/src/intel/ci/iris-whl-flakes.txt`
- **Purpose:** WHL flaky-test quarantine.
- **Important symbols/configuration:** Single flaky pattern `spec@arb_query_buffer_object@qbo`.
- **Dependencies:** Piglit query-buffer-object behavior.
- **Integration role:** Minimal flake suppression for WHL.
- **Risks:** Single broad token may still hide multiple distinct sub-failures.
- **Study notes:** Consider splitting into specific subtests if failure signature stabilizes.

## FILE: `sources/graphics/mesa/src/intel/ci/traces-intel-restricted.toml`
- **Purpose:** Private trace-replay manifest for restricted Intel trace jobs (ANV ADL focus).
- **Important symbols/configuration:**
  - `[traces_db].download_url` points to private S3 bucket.
  - `[[traces]]` entries with `path`, per-device checksum, optional flags (`singlethread`, `nonloopable`).
  - Commented-out trace indicates known crash flake exclusion.
- **Dependencies:** Tracie infrastructure, private trace storage access, per-device checksum validation.
- **Integration role:** Defines replay corpus and expected outputs for restricted (likely non-public) regression/perf validation.
- **Risks:** Checksum drift and private-bucket availability can break jobs; memory-heavy traces require `singlethread` tuning.
- **Study notes:** `singlethread` annotations encode resource constraints; preserve when updating traces/checksums.

## FILE: `sources/graphics/mesa/src/intel/ci/traces-iris.yml`
- **Purpose:** Public Iris trace-replay manifest across multiple Intel GL devices (APL/GLK/AMLY/KBL/WHL/CML/ADL, some `gl-intel-glx` keys).
- **Important symbols/configuration:**
  - `traces-db.download-url` for public trace bucket.
  - Per-trace per-device `checksum`.
  - Optional per-device metadata: `label` (`skip`, `flakes`, `no-perf`) and `text` rationale.
- **Dependencies:** YAML-based tracie runner, public trace assets, device-specific rendering determinism.
- **Integration role:** Core artifact for trace-based regression/perf CI gating on Iris.
- **Risks:** Inconsistent device key usage (`gl-intel-glk` vs `gl-intel-glx`) and many per-device checksum overrides increase maintenance complexity; stale skip/proxy notes can linger.
- **Study notes:** Metadata is valuable policy context (e.g., proxy issues, intermittent timeouts). Normalize key naming and audit long-lived `skip/no-perf` labels for relevance.

