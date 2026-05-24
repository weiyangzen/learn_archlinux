# Research: sources/graphics/mesa/src/amd/ci/radv-polaris10-vkd3d-fails.txt

Source group: `group-020693-7f7ce8a0b5c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/ci/radeonsi-stoney-flakes.txt`
- **Purpose:** Expected flaky-test allowlist for `radeonsi` on Stoney (GL path).
- **Important symbols/config:** Piglit-style IDs (`spec@...`, `glx@...`, `dEQP-*`, `KHR-*`), plus comments documenting chronology (e.g., Piglit uprev effects, xfail that sometimes passes).
- **Dependencies:** Piglit, dEQP GLES, GLCTS/KHR tests, GLX runner behavior.
- **Integration role:** Prevents intermittent known instabilities from failing CI signal.
- **Risks / study notes:** Very broad and legacy-heavy; duplicate root causes (copy-image, multisample, texture LOD, occlusion query) suggest driver-wide correctness gaps rather than isolated test bugs.

### `sources/graphics/mesa/src/amd/ci/radeonsi-stoney-skips.txt`
- **Purpose:** Hard skips for Stoney GL CI, mostly timeout and memory-pressure cases.
- **Important symbols/config:** Wildcard-like Piglit selectors, explicit rationale comments (`times out`, `allocate too much memory`, `GLX broken`).
- **Dependencies:** Piglit/GLX/ext_external_objects coverage and system memory limits.
- **Integration role:** Keeps job runtime bounded and avoids pathological runs.
- **Risks / study notes:** Skipping max-size/capability tests can hide real limits regressions; split “infra timeout” vs “driver bug” into separate files for better accountability.

### `sources/graphics/mesa/src/amd/ci/radeonsi-vangogh-fails.txt`
- **Purpose:** Expected hard failures/crashes for `radeonsi` on VanGogh.
- **Important symbols/config:** CSV-style status suffixes (`,Fail`, `,Crash`), massive GL46 sparse-texture failure block.
- **Dependencies:** Piglit GL legacy tests, EGL, external objects, GLCTS sparse texture suites.
- **Integration role:** Baselines known-red tests so CI can detect only *new* regressions.
- **Risks / study notes:** The sparse-texture block is extremely large and likely masks multiple distinct defects; prioritize clustering by feature (`UncommittedRegionsAccess`, `StandardPageSizes`, `SparseTextureClampLookupColor`).

### `sources/graphics/mesa/src/amd/ci/radeonsi-vangogh-flakes.txt`
- **Purpose:** VanGogh GL flaky allowlist.
- **Important symbols/config:** dEQP GLES/GL46/KHR-Single and Piglit entries; visible duplicate entries.
- **Dependencies:** dEQP occlusion/tessellation/image-load-store/timer-query and descriptor behavior.
- **Integration role:** Reduces CI noise from non-deterministic behavior.
- **Risks / study notes:** Duplicates indicate hygiene drift; deduplicate first, then track flake frequency by test family.

### `sources/graphics/mesa/src/amd/ci/radeonsi-vangogh-skips.txt`
- **Purpose:** VanGogh GL skips (GLX blanket + >60s tests).
- **Important symbols/config:** `glx@` prefix skip-all for GLX; explicit long-running KHR cases.
- **Dependencies:** GLX environment in CI and runtime budget constraints.
- **Integration role:** Prevents known infra-incompatible coverage from destabilizing pipelines.
- **Risks / study notes:** Blanket `glx@` removes an entire subsystem from CI coverage.

### `sources/graphics/mesa/src/amd/ci/radv-cezanne-fails.txt`
- **Purpose:** Expected Vulkan failures for RADV Cezanne.
- **Important symbols/config:** Two buckets called out by comments: “RADV bug” vs “VKCTS test bug”.
- **Dependencies:** dEQP-VK `copy_and_blit/use_after_copy` depth-stencil paths, MSAA variants.
- **Integration role:** Encodes known conformance deviations while keeping run green.
- **Risks / study notes:** Repeated depth/stencil + queue-region patterns suggest synchronization/layout hazard class; fix one root may collapse many entries.

### `sources/graphics/mesa/src/amd/ci/radv-cezanne-flakes.txt`
- **Purpose:** Flake list for RADV Cezanne.
- **Important symbols/config:** Empty file.
- **Dependencies:** None beyond parser accepting empty list.
- **Integration role:** Explicitly indicates no known flakes tracked here.
- **Risks / study notes:** Could mean genuinely stable or untracked flakes; verify with historical CI flake data.

### `sources/graphics/mesa/src/amd/ci/radv-cezanne-skips.txt`
- **Purpose:** Skip patterns for Cezanne Vulkan due to ASan leak fallout.
- **Important symbols/config:** Wildcards `dEQP-VK.wsi.*`, `dEQP-VK.image.swapchain_mutable.*`.
- **Dependencies:** WSI/swapchain test groups and ASan job configuration.
- **Integration role:** Prevents leak-induced mass false negatives.
- **Risks / study notes:** Broad WSI exclusion can hide presentation regressions; tie removal to specific leak-fix issue.

### `sources/graphics/mesa/src/amd/ci/radv-fails.txt`
- **Purpose:** Global RADV fail baseline (not GPU-specific file).
- **Important symbols/config:** Device extension dependency check + known VKCTS tracker issue reference.
- **Dependencies:** VKCTS binding model/device extension metadata handling.
- **Integration role:** Central expected-fail set shared across RADV jobs.
- **Risks / study notes:** Small file; high value to keep current because global failures affect all devices.

### `sources/graphics/mesa/src/amd/ci/radv-gfx1201-fails.txt`
- **Purpose:** GFX1201-specific RADV failures (WSI + Fluster video decode).
- **Important symbols/config:** WSI colorspace failures and very large H.264/H.265 GStreamer list with `Fail/Crash`.
- **Dependencies:** dEQP-VK WSI direct/direct_drm and Fluster (GStreamer Vulkan decode path).
- **Integration role:** Stabilizes CI for newest GPU generation where video path is immature.
- **Risks / study notes:** Massive crash-heavy codec corpus implies systemic video stack instability; segment by codec/profile first, then by crash signature.

### `sources/graphics/mesa/src/amd/ci/radv-gfx1201-flakes.txt`
- **Purpose:** GFX1201 Vulkan flake baseline.
- **Important symbols/config:** Mixed pipeline depth compare-op variants, sparse resources, WSI present timing/scaling.
- **Dependencies:** dEQP pipeline library/monolithic/shader-object modes, WSI direct/direct_drm.
- **Integration role:** Marks intermittently unstable tests that would otherwise flap.
- **Risks / study notes:** Flakes in both WSI and depth compare pipelines suggest multiple independent instability channels; triage separately.

### `sources/graphics/mesa/src/amd/ci/radv-hawaii-fails.txt`
- **Purpose:** Hawaii RADV expected failures.
- **Important symbols/config:** Large `use_after_copy` matrix split into “RADV bug” and “VKCTS invalid behavior”.
- **Dependencies:** Depth-stencil copy/blit correctness across layouts and MSAA.
- **Integration role:** Device-specific conformance baseline.
- **Risks / study notes:** Repeated pattern across many ASIC files indicates shared RADV core issue, not Hawaii-only.

### `sources/graphics/mesa/src/amd/ci/radv-hawaii-flakes.txt`
- **Purpose:** Hawaii flake allowlist.
- **Important symbols/config:** Buffer marker compute memory-dependency tests and a query-pool stats case.
- **Dependencies:** dEQP buffer marker synchronization and query-pool reset/copy behavior.
- **Integration role:** Removes nondeterministic synchronization/query noise from CI.
- **Risks / study notes:** These are sync-sensitive tests; flakes may indicate race or timing dependence in queue/event ordering.

### `sources/graphics/mesa/src/amd/ci/radv-hawaii-vkd3d-fails.txt`
- **Purpose:** Hawaii vkd3d-proton expected failures.
- **Important symbols/config:** Small set: VBV stride/border color/depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d-proton D3D12 translation paths on Vulkan.
- **Integration role:** Keeps D3D-over-Vulkan validation actionable.
- **Risks / study notes:** Failures map to resource format and depth/stencil queue behavior; correlate with native dEQP depth issues.

### `sources/graphics/mesa/src/amd/ci/radv-navi10-fails.txt`
- **Purpose:** Navi10 RADV fail baseline.
- **Important symbols/config:** Very large `copy_and_blit/use_after_copy` matrix incl. 32x32 and 64x64, `cq`/`tq`, `general`/`transfer_dst_optimal`.
- **Dependencies:** dEQP-VK copy/blit depth-stencil correctness and MSAA CTS behavior.
- **Integration role:** Normalizes known failures for this ASIC.
- **Risks / study notes:** Enormous combinatorial list likely compressible by root-cause tags and generated patterns rather than hand-maintained enumeration.

### `sources/graphics/mesa/src/amd/ci/radv-navi10-flakes.txt`
- **Purpose:** Navi10 Vulkan flake list.
- **Important symbols/config:** Two cases: pipeline image suballocation + shader-object stencil separate-layout.
- **Dependencies:** dEQP pipeline/image allocation and shader-object state interaction.
- **Integration role:** Handles low-volume intermittent failures.
- **Risks / study notes:** Small but nontrivial; likely can be eliminated by targeted fixes.

### `sources/graphics/mesa/src/amd/ci/radv-navi10-vkd3d-fails.txt`
- **Purpose:** Navi10 vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d compute/copy queue depth-stencil handling.
- **Integration role:** Shared guardrail with other GPUs showing same vkd3d issue.
- **Risks / study notes:** Recurs across many ASICs; likely common RADV/vkd3d interaction defect.

### `sources/graphics/mesa/src/amd/ci/radv-navi21-fails.txt`
- **Purpose:** Navi21 RADV fail baseline.
- **Important symbols/config:** Extensive `use_after_copy` variants (including plain `tq` forms) + VKCTS invalid-behavior subset.
- **Dependencies:** dEQP copy/blit depth-stencil and queue layout transitions.
- **Integration role:** Device-specific expected failure catalog.
- **Risks / study notes:** High duplication with Navi10/Raphael/VanGogh suggests central dedup strategy would reduce maintenance cost.

### `sources/graphics/mesa/src/amd/ci/radv-navi21-flakes.txt`
- **Purpose:** Navi21 flake list.
- **Important symbols/config:** Mix of copy/blit edge formats (`e5b9g9r9`), dynamic rendering draw cases, suballocation, WSI colorspace/present timing.
- **Dependencies:** dEQP draw, copy/blit, WSI direct/direct_drm.
- **Integration role:** Captures intermittent failures across graphics and presentation paths.
- **Risks / study notes:** Contains both feature correctness and platform-timing flakes; separate by subsystem ownership.

### `sources/graphics/mesa/src/amd/ci/radv-navi21-vkd3d-fails.txt`
- **Purpose:** Navi21 vkd3d expected fails.
- **Important symbols/config:** Same two depth-stencil queue tests as other ASICs.
- **Dependencies:** vkd3d queue/depth-stencil logic.
- **Integration role:** Common cross-device vkd3d baseline.
- **Risks / study notes:** Indicates unresolved global issue, not Navi21-specific.

### `sources/graphics/mesa/src/amd/ci/radv-navi21-vkd3d-flakes.txt`
- **Purpose:** Navi21 vkd3d flake baseline.
- **Important symbols/config:** `test_uav_counter_null_behavior_dxil`.
- **Dependencies:** DXIL UAV counter behavior in vkd3d.
- **Integration role:** Prevents single intermittent DXIL edge case from failing jobs.
- **Risks / study notes:** Valuable sentinel for descriptor/UAV correctness; don’t leave flaky indefinitely.

### `sources/graphics/mesa/src/amd/ci/radv-navi31-fails.txt`
- **Purpose:** Navi31 RADV fail baseline.
- **Important symbols/config:** `use_after_copy` depth-stencil matrix (slightly reduced vs Navi21) + VKCTS invalid subset.
- **Dependencies:** dEQP-VK copy/blit depth-stencil and MSAA behavior.
- **Integration role:** Expected-fail profile for RDNA3-class target.
- **Risks / study notes:** Absence/presence deltas vs Navi21 may pinpoint generation-specific progress/regressions.

### `sources/graphics/mesa/src/amd/ci/radv-navi31-flakes.txt`
- **Purpose:** Navi31 flake list.
- **Important symbols/config:** Single AV1 video encode test case.
- **Dependencies:** dEQP Vulkan video encode AV1 path.
- **Integration role:** Isolates one intermittent video encode instability.
- **Risks / study notes:** Even single-case encode flake can hide broader scheduler/bitstream determinism issues.

### `sources/graphics/mesa/src/amd/ci/radv-polaris10-fails.txt`
- **Purpose:** Polaris10 fail baseline.
- **Important symbols/config:** Includes expected failures under `RADV_EXPERIMENTAL=video_decode,video_encode` and copy/blit depth-stencil failures.
- **Dependencies:** Vulkan video sync tests and dEQP copy/blit.
- **Integration role:** Supports experimental feature gating while preserving CI pass criteria.
- **Risks / study notes:** Mixed “expected experimental” and “real bug” categories in one file can blur severity; keep separated conceptually.

### `sources/graphics/mesa/src/amd/ci/radv-polaris10-flakes.txt`
- **Purpose:** Polaris10 flake list.
- **Important symbols/config:** Empty.
- **Dependencies:** None.
- **Integration role:** Explicit no-flake baseline.
- **Risks / study notes:** Verify if truly stable or simply untracked.

### `sources/graphics/mesa/src/amd/ci/radv-polaris10-vkd3d-fails.txt`
- **Purpose:** Polaris10 vkd3d expected fails.
- **Important symbols/config:** Sampler reduction + border color + depth/stencil queue comments and tests.
- **Dependencies:** vkd3d sampler/format/depth-stencil translation.
- **Integration role:** Captures known hardware-sensitive vkd3d gaps.
- **Risks / study notes:** Comment suggests hardware limitations, so fixes may require workaround policy rather than pure driver bugfix.

### `sources/graphics/mesa/src/amd/ci/radv-raphael-fails.txt`
- **Purpose:** Raphael RADV fail baseline.
- **Important symbols/config:** Large `use_after_copy` matrix plus `e5b9g9r9` color attachment flag variants.
- **Dependencies:** dEQP copy/blit depth-stencil and packed-float color format behavior.
- **Integration role:** Expected failure profile for this ASIC.
- **Risks / study notes:** Added packed-float failures suggest format-specific path issue beyond generic depth/stencil copy bug.

### `sources/graphics/mesa/src/amd/ci/radv-raphael-flakes.txt`
- **Purpose:** Raphael flake baseline.
- **Important symbols/config:** One `e5b9g9r9` copy case + descriptor-buffer sparse binding custom border color case.
- **Dependencies:** dEQP copy/blit and descriptor-buffer capture/replay paths.
- **Integration role:** Filters intermittent regressions in advanced features.
- **Risks / study notes:** Descriptor buffer + custom border color flakes can map to descriptor state lifetime bugs.

### `sources/graphics/mesa/src/amd/ci/radv-raphael-vkd3d-fails.txt`
- **Purpose:** Raphael vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d queue depth/stencil behavior.
- **Integration role:** Cross-device vkd3d consistency baseline.
- **Risks / study notes:** Same repeated signature as many GPUs.

### `sources/graphics/mesa/src/amd/ci/radv-raven-fails.txt`
- **Purpose:** Raven RADV fail baseline.
- **Important symbols/config:** WSI direct colorspace failures + smaller `use_after_copy` set + VKCTS invalid behavior entries.
- **Dependencies:** dEQP WSI direct and copy/blit tests.
- **Integration role:** ASIC-specific expected fail file for older APU.
- **Risks / study notes:** WSI failures indicate platform/display stack mismatch in CI environment or driver WSI bugs.

### `sources/graphics/mesa/src/amd/ci/radv-raven-flakes.txt`
- **Purpose:** Raven flake list.
- **Important symbols/config:** Single reconvergence maximal nesting test.
- **Dependencies:** dEQP reconvergence compute control-flow suite.
- **Integration role:** Suppresses one unstable control-flow conformance case.
- **Risks / study notes:** Could indicate compiler/control-flow nondeterminism under stress.

### `sources/graphics/mesa/src/amd/ci/radv-raven-vkd3d-fails.txt`
- **Purpose:** Raven vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d depth/stencil queue behavior.
- **Integration role:** Shared baseline.
- **Risks / study notes:** Persistent common issue remains unresolved across gens.

### `sources/graphics/mesa/src/amd/ci/radv-renoir-fails.txt`
- **Purpose:** Renoir RADV fail baseline.
- **Important symbols/config:** WSI direct/direct_drm colorspace and present timing failures/crashes + large copy/blit matrix.
- **Dependencies:** dEQP WSI and copy/blit depth-stencil suites.
- **Integration role:** Stabilizes CI signal on Renoir by classifying known failures.
- **Risks / study notes:** Blend of WSI crashes and copy failures suggests both platform-level and core-driver issues.

### `sources/graphics/mesa/src/amd/ci/radv-renoir-flakes.txt`
- **Purpose:** Renoir flake baseline.
- **Important symbols/config:** Descriptor-buffer custom border color cases plus WSI present/incremental present flakes.
- **Dependencies:** dEQP binding_model descriptor_buffer and WSI direct/direct_drm.
- **Integration role:** Tracks intermittent advanced descriptor and presentation issues.
- **Risks / study notes:** WSI flakes around present timing are high-noise; isolate CI timing sensitivity vs driver bug.

### `sources/graphics/mesa/src/amd/ci/radv-renoir-vkd3d-fails.txt`
- **Purpose:** Renoir vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d queue/depth-stencil.
- **Integration role:** Consistent with other RADV ASICs.
- **Risks / study notes:** Good candidate for shared fix validation once resolved.

### `sources/graphics/mesa/src/amd/ci/radv-renoir-vkd3d-flakes.txt`
- **Purpose:** Renoir vkd3d flake baseline.
- **Important symbols/config:** `test_uav_counter_null_behavior_dxbc`.
- **Dependencies:** DXBC UAV counter behavior under vkd3d.
- **Integration role:** Contains intermittent behavior in legacy shader path.
- **Risks / study notes:** DXBC and DXIL variants appear on different GPUs; compare implementation parity.

### `sources/graphics/mesa/src/amd/ci/radv-single-thread.txt`
- **Purpose:** Tests forced to single-thread execution due to parallel timeout behavior.
- **Important symbols/config:** Two GStreamer Vulkan video tests listed explicitly.
- **Dependencies:** Test scheduler/executor honoring per-test serialization.
- **Integration role:** Prevents false timeout failures caused by parallel contention.
- **Risks / study notes:** Symptom suggests shared resource bottleneck or scheduler starvation.

### `sources/graphics/mesa/src/amd/ci/radv-skips.txt`
- **Purpose:** Global RADV skip file for hang-prone tests.
- **Important symbols/config:** Explicit policy header: only GPU hangs belong here; includes indirect dispatch, synchronization2 WSI, video event sync, compute sampler cases.
- **Dependencies:** dEQP-VK categories known to hang.
- **Integration role:** Safety valve to protect CI workers/hardware stability.
- **Risks / study notes:** Broad wildcard skips reduce coverage; maintain strict admission criteria as header intends.

### `sources/graphics/mesa/src/amd/ci/radv-slow-skips.txt`
- **Purpose:** Global RADV skips for very slow tests.
- **Important symbols/config:** Runtime-motivated exclusions for memory, ray-tracing build/recursive traces, descriptor-buffer multiplicity, explicit LOD, reconvergence.
- **Dependencies:** dEQP-VK runtime-heavy suites.
- **Integration role:** Keeps CI wall-clock acceptable.
- **Risks / study notes:** Some entries tagged both slow and hang-prone; consider split between “slow” and “dangerous” to improve triage clarity.

### `sources/graphics/mesa/src/amd/ci/radv-stoney-fails.txt`
- **Purpose:** Stoney RADV expected fails.
- **Important symbols/config:** One historical timestamp calibration failure + one VKCTS invalid-behavior test.
- **Dependencies:** dEQP-VK pipeline timestamp calibration and copy/blit msaa case.
- **Integration role:** Minimal per-device exception file.
- **Risks / study notes:** Tiny file makes stale entry detection easy; verify if MR-linked issue is still relevant.

### `sources/graphics/mesa/src/amd/ci/radv-stoney-flakes.txt`
- **Purpose:** Stoney RADV flake baseline.
- **Important symbols/config:** Broad mix of copy/blit, image clearing, pipeline stencil/suballocation, query_pool stats, dynamic rendering seeds, synchronization multi-queue.
- **Dependencies:** dEQP-VK API, pipeline, renderpasses, query, sync suites.
- **Integration role:** Contains substantial intermittent behavior surface for older hardware.
- **Risks / study notes:** Diversity of affected areas suggests infra sensitivity and/or broad instability; prioritize by flake frequency and crash impact.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-fails.txt`
- **Purpose:** Tahiti RADV expected failures focused on display WSI.
- **Important symbols/config:** `dEQP-VK.wsi.display.*` family mostly failing.
- **Dependencies:** Vulkan display extension test coverage.
- **Integration role:** Isolates known unsupported/broken display path behavior.
- **Risks / study notes:** All-display failure cluster may be due to environment support gaps, not only driver defects.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-flakes.txt`
- **Purpose:** Tahiti flake baseline.
- **Important symbols/config:** Descriptor set randomization + shader-object depth range + image suballocation ASTC case.
- **Dependencies:** dEQP binding_model/pipeline shader object/image tests.
- **Integration role:** Captures low-frequency instability in advanced paths.
- **Risks / study notes:** Flakes in randomized descriptor tests can hide memory lifetime bugs.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-skips.txt`
- **Purpose:** Tahiti skip list for mostly failing direct WSI/swapchain-mutable areas.
- **Important symbols/config:** Wildcards for `swapchain_mutable.direct` and `wsi.direct`.
- **Dependencies:** dEQP WSI direct/mutable suites.
- **Integration role:** Prevents widespread expected failures from dominating CI.
- **Risks / study notes:** Very broad; likely temporary but high coverage loss in presentation features.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-vkd3d-fails.txt`
- **Purpose:** Tahiti vkd3d expected failures.
- **Important symbols/config:** `test_vbv_stride_edge_cases`, `test_custom_border_color_srgb`.
- **Dependencies:** vkd3d vertex buffer view and border color behavior.
- **Integration role:** Baseline for D3D translation correctness gaps.
- **Risks / study notes:** Small targeted list; good candidates for focused debugging.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-vkd3d-flakes.txt`
- **Purpose:** Tahiti vkd3d flakes.
- **Important symbols/config:** Two quad tessellation DXIL topology tests.
- **Dependencies:** vkd3d tessellation pipeline state translation.
- **Integration role:** Suppresses intermittent tessellation pipeline instability.
- **Risks / study notes:** Topology mismatch flakes may indicate nondeterministic PSO/state caching issues.

### `sources/graphics/mesa/src/amd/ci/radv-tahiti-vkd3d-skips.txt`
- **Purpose:** Tahiti vkd3d skips for GPU hang triggers.
- **Important symbols/config:** One explicit skip with hang rationale.
- **Dependencies:** vkd3d undefined descriptor heap mismatch test.
- **Integration role:** Safety skip to avoid hard hangs.
- **Risks / study notes:** High-priority from stability perspective even if single test.

### `sources/graphics/mesa/src/amd/ci/radv-vangogh-fails.txt`
- **Purpose:** VanGogh RADV fail baseline.
- **Important symbols/config:** WSI direct/direct_drm colorspace fails plus very large copy/blit matrix and VKCTS invalid subset.
- **Dependencies:** dEQP WSI + copy/blit depth-stencil suites.
- **Integration role:** Defines expected red set for VanGogh Vulkan CI.
- **Risks / study notes:** Near-identical matrices across GPUs point to shared framework/driver issue; automate pattern generation to avoid drift.

### `sources/graphics/mesa/src/amd/ci/radv-vangogh-flakes.txt`
- **Purpose:** VanGogh RADV flake baseline.
- **Important symbols/config:** Copy/blit color/depth variants, pipeline vertex-input library, RT pipeline-library configs, transform feedback query, WSI present timing.
- **Dependencies:** dEQP copy/blit, pipeline library, ray tracing, transform feedback, WSI.
- **Integration role:** Filters intermittent failures in broad Vulkan feature surface.
- **Risks / study notes:** Includes both modern RT and legacy copy paths; likely multiple unrelated instability roots.

### `sources/graphics/mesa/src/amd/ci/radv-vangogh-vkd3d-fails.txt`
- **Purpose:** VanGogh vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d queue depth-stencil handling.
- **Integration role:** Shared baseline.
- **Risks / study notes:** Common cross-device defect persists.

### `sources/graphics/mesa/src/amd/ci/radv-vangogh-vkd3d-flakes.txt`
- **Purpose:** VanGogh vkd3d flake baseline.
- **Important symbols/config:** `test_bindless_cbv_sm51`.
- **Dependencies:** vkd3d bindless constant-buffer behavior (SM5.1).
- **Integration role:** Tracks intermittent bindless descriptor correctness issue.
- **Risks / study notes:** Bindless flakes can imply descriptor heap race/resource lifetime bugs.

### `sources/graphics/mesa/src/amd/ci/radv-vega10-fails.txt`
- **Purpose:** Vega10 RADV fail baseline.
- **Important symbols/config:** Experimental video sync fails + very large copy/blit matrix + VKCTS invalid subset.
- **Dependencies:** dEQP Vulkan video sync and copy/blit depth-stencil suites.
- **Integration role:** Defines expected failures for Vega10 CI target.
- **Risks / study notes:** Combines optional experimental features with core conformance bugs; keep issue ownership explicit.

### `sources/graphics/mesa/src/amd/ci/radv-vega10-flakes.txt`
- **Purpose:** Vega10 flake baseline.
- **Important symbols/config:** Empty.
- **Dependencies:** None.
- **Integration role:** Indicates no tracked flakes.
- **Risks / study notes:** Confirm against CI history to ensure no silent flake accumulation.

### `sources/graphics/mesa/src/amd/ci/radv-vega10-vkd3d-fails.txt`
- **Purpose:** Vega10 vkd3d expected failures.
- **Important symbols/config:** Two depth-stencil MSAA queue tests.
- **Dependencies:** vkd3d queue/depth-stencil handling.
- **Integration role:** Shared cross-GPU baseline.
- **Risks / study notes:** Another data point for centralized fix validation.

### `sources/graphics/mesa/src/amd/ci/traces-amd-restricted.toml`
- **Purpose:** Private Tracie trace manifest for AMD CI.
- **Important symbols/config:** `[traces_db].download_url` points to private S3 bucket; `[[traces]]` entries map `path` to per-device checksums (`radv-raven`), optional `nonloopable = true`.
- **Dependencies:** Tracie runner, private artifact storage, deterministic trace checksums.
- **Integration role:** Validates rendering correctness/regressions with restricted traces not in public DB.
- **Risks / study notes:** Checksum drift or unavailable private assets can break CI; ensure secure access and checksum update process.

### `sources/graphics/mesa/src/amd/ci/traces-amd.yml`
- **Purpose:** Public Tracie manifest for AMD CI traces.
- **Important symbols/config:** `traces-db.download-url` (public S3), per-trace per-device checksums, labels (`skip`, `slow`, `no-perf`), and freeform notes (`text`).
- **Dependencies:** YAML parser in Tracie tooling, public trace repository, device key naming (`vk-radv-raven`, `gl-radeonsi-stoney`).
- **Integration role:** Drives trace replay coverage and expected checksum validation in CI.
- **Risks / study notes:** Label semantics are critical (`skip` can silently drop coverage); comments indicate temporary workarounds that should be periodically revalidated.

