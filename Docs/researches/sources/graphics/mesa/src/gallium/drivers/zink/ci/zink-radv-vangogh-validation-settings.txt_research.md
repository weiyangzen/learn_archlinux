# Research: sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-vangogh-validation-settings.txt

Source group: `group-021173-3fdd852d52d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-flakes.txt`
- **Purpose:** Flake allowlist for Zink-on-NVK on GA106; marks unstable tests as intermittent rather than hard regressions.
- **Important symbols/config:** Large mixed list of exact test IDs plus regex patterns (`spec@.*@execution@built-in-functions@.*(double|dvec|dmat).*`), spanning KHR-GL46, dEQP GLES2/3/31, and Piglit `spec@...`.
- **Dependencies:** Test namespaces from GL CTS (`KHR-*`), dEQP (`dEQP-*`), Piglit/GLX/EGL (`spec@`, `glx@`, `fast_color_clear@`).
- **Integration role:** Stabilizes CI signal for a specific NVIDIA+NVK target while preserving coverage by not globally skipping these tests.
- **Risks:** Very broad patterns (especially fp64/double) can hide new real regressions in the same domain.
- **Study notes:** Cluster failures by subsystem (copy_image, texture swizzle, sample shading, sparse resources) to replace broad flakes with targeted fixes.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-skips.txt`
- **Purpose:** Hard skip list for tests that mostly timeout on this target.
- **Important symbols/config:** Short list labeled `# Timeouts`, includes `KHR-GL46.copy_image.functional` and several heavy Piglit tests.
- **Dependencies:** Same CI harness regex matching against test IDs.
- **Integration role:** Removes known runtime-expensive or deadlocking tests to keep job completion predictable.
- **Risks:** Timeout-based skips can conceal performance regressions or rare deadlocks that should be fixed.
- **Study notes:** Periodically retest skipped cases with longer timeout buckets to see if they can be re-enabled.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-fails.txt`
- **Purpose:** Expected-failure/crash baseline for generic RADV-backed Zink CI.
- **Important symbols/config:** `test,Fail`/`test,Crash` entries; huge concentration in sample locations/sample shading, old GL fixed-function compatibility, GLX sync/control, and ASTC/packhalf paths.
- **Dependencies:** Piglit GLX/EGL + ARB/EXT specs, GL CTS-style entries.
- **Integration role:** Canonical “known broken” list for this RADV lane; prevents red CI from longstanding issues.
- **Risks:** Massive enumerations can become stale and duplicate underlying root causes; promotes baseline drift.
- **Study notes:** Prioritize dedup by root-cause themes: multisample/sample mask, GLX lifecycle, ASTC/sRGB, shader pack/unpack, and crashes in GLSL loop-expansion tests.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-gfx1201-fails.txt`
- **Purpose:** Expected hard fails/crashes specific to RADV `gfx1201`.
- **Important symbols/config:** Includes core shared failures plus “Delta over NAVI10” comments and a large `ext_image_dma_buf_import` failure block.
- **Dependencies:** Same Piglit/dEQP/GLX/EGL matrix; hardware-specific behavior for gfx12 generation.
- **Integration role:** Variant-specific overlay to isolate gfx1201 regressions from common RADV behavior.
- **Risks:** Copy-paste drift between navi31/gfx1201 lists can mask true per-ASIC deltas.
- **Study notes:** Compare directly against navi31 list; many entries are identical and likely share common dma-buf/modifier handling gaps.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-gfx1201-flakes.txt`
- **Purpose:** Flake allowlist for RADV gfx1201.
- **Important symbols/config:** Dominated by occlusion query, copy_image ASTC mixed viewclass, GLX multithread/visual tests, and many legacy Piglit texture/copy/image barrier cases.
- **Dependencies:** GL CTS/dEQP/Piglit suites; relies on regex and exact test naming.
- **Integration role:** Keeps noisy instability from failing this target’s CI while still running tests.
- **Risks:** Broad instability across synchronization, copy_image, and GLX indicates systemic nondeterminism.
- **Study notes:** Good candidate for splitting into “timing flakes” vs “memory-corruption/crash flakes” with separate triage priority.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-gfx1201-skips.txt`
- **Purpose:** Skip file placeholder for gfx1201.
- **Important symbols/config:** Empty file.
- **Dependencies:** CI parser supports empty skip list.
- **Integration role:** Explicitly indicates no additional permanent skips beyond global lists.
- **Risks:** None directly; but can hide expectation that target is fully covered when flakes already broad.
- **Study notes:** Keep empty unless a failure is deterministic and non-actionable short-term.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi10-fails.txt`
- **Purpose:** Deterministic fail list for RADV Navi10.
- **Important symbols/config:** Small, focused set: GLX multi-window context, program interface query, configless EGL, and two issue-linked MSAA alpha-to-coverage tests.
- **Dependencies:** Piglit GLX/EGL/ARB tests.
- **Integration role:** Baseline for older RDNA generation; acts as comparison anchor for “delta over NAVI10” in newer lists.
- **Risks:** Minimal list is good, but risk of under-capturing intermittent failures that should be flakes.
- **Study notes:** Strong reference file for regression detection due to compactness.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi10-flakes.txt`
- **Purpose:** Navi10 intermittent failure catalog.
- **Important symbols/config:** Sparse texture commitments, copy_image variants, rasterpos/texfetch/transform feedback, GLX visuals, and explicit note about ESO vs pipelines crash.
- **Dependencies:** GL CTS + dEQP + Piglit/GLX.
- **Integration role:** Captures nondeterministic behaviors specific to Navi10 without broad skips.
- **Risks:** Some entries look near-deterministic class-wide (e.g., mesh-shader-adjacent GLX visuals comments); flake vs fail classification may be stale.
- **Study notes:** Revalidate noted pipeline-vs-ESO crash path; may justify targeted skip or engine fix.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi10-skips.txt`
- **Purpose:** Navi10 permanent skip list, mainly dma-buf import paths.
- **Important symbols/config:** Comment says implicit modifier selection unsupported; all entries are `ext_image_dma_buf_import` variants.
- **Dependencies:** External memory/import/export feature support in stack.
- **Integration role:** Explicit capability gating for unsupported modifier workflows.
- **Risks:** If support lands, stale skips will suppress new coverage.
- **Study notes:** Tie each skipped format path to a tracked capability bit to automate unskip.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi31-fails.txt`
- **Purpose:** Deterministic failure list for RADV Navi31.
- **Important symbols/config:** Mirrors gfx1201 structure: shared failures, tessellation crash, delta-over-NAVI10 depthstencil, extensive dma-buf import fails, and uprev Piglit regressions.
- **Dependencies:** Same as gfx1201.
- **Integration role:** ASIC-specific fail baseline for RDNA3.
- **Risks:** High overlap with gfx1201 can hide true per-chip divergence.
- **Study notes:** Maintain with diff tooling against gfx1201 to keep intentional deltas explicit.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi31-flakes.txt`
- **Purpose:** Navi31 flake list.
- **Important symbols/config:** Broad across explicit uniform location/layout binding, packed pixels, sparse textures, occlusion queries, copy_image matrices, GLX lifecycle tests, and many Piglit legacy paths.
- **Dependencies:** CTS/dEQP/Piglit/GLX/EGL.
- **Integration role:** Main noise-control layer for this high-capability target.
- **Risks:** Very large surface area suggests several foundational synchronization and state-tracking issues.
- **Study notes:** Prioritize by repeated motifs: image load/store barriers, copy_image format/viewclass conversions, GLX threading/context churn.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi31-skips.txt`
- **Purpose:** Additional Navi31 skip list.
- **Important symbols/config:** Empty.
- **Dependencies:** CI parser only.
- **Integration role:** Signals no target-specific permanent skips beyond shared lists.
- **Risks:** None direct.
- **Study notes:** Keep empty for strictness; prefer fail/flake unless truly untestable.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-navi31-validation-settings.txt`
- **Purpose:** Vulkan validation-layer tuning for Navi31 CI runs.
- **Important symbols/config:** `khronos_validation.message_id_filter` suppresses selected VUIDs/UNASSIGNED IDs; `report_flags=error`; `debug_action` logs + break; debug printf enabled; large inline rationale/comments with triggering tests.
- **Dependencies:** Khronos validation layer configuration parser and Vulkan runtime.
- **Integration role:** Keeps VVL useful while filtering known false positives/CTS bugs and known upstream issues.
- **Risks:** Over-filtering may hide genuine regressions if same VUID appears for new root cause.
- **Study notes:** File is high-value for bug provenance; each filter should stay coupled to reproducible testcase comments (already partially done).

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-polaris10-fails.txt`
- **Purpose:** Expected failures/crashes for older Polaris10.
- **Important symbols/config:** Heavy GLX crash block, dma-buf import fails, depth/stencil texture format failures, massive bordercolor/texwrap swizzle failures, adjacency geometry failures.
- **Dependencies:** Piglit GLX/EGL + dEQP texture/depth suites.
- **Integration role:** Documents substantial limitations/instability on this older hardware path.
- **Risks:** Large deterministic fail base reduces effective conformance coverage substantially.
- **Study notes:** The depth-stencil + texwrap bordercolor clusters imply format/state translation issues likely shared across many listed tests.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-polaris10-flakes.txt`
- **Purpose:** Polaris10 intermittent failures.
- **Important symbols/config:** Sparse texture flakes, no-attachment FBO variance, query/coherency tests, copy_image families, plus repeated “mesh shaders somehow?” GLX visual notes.
- **Dependencies:** dEQP + Piglit + GLX.
- **Integration role:** Separates nondeterministic behavior from hard fails on constrained hardware.
- **Risks:** Some flakes overlap deterministic fail domains; boundary may be inconsistent.
- **Study notes:** Clean up duplicates and overlap with fail list for clearer triage ownership.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-polaris10-skips.txt`
- **Purpose:** Polaris10 permanent skips for unsupported dma-buf modifier paths.
- **Important symbols/config:** `ext_image_dma_buf_import` subset with comment on unsupported implicit modifier selection.
- **Dependencies:** dma-buf import/modifier support.
- **Integration role:** Capability-based test suppression.
- **Risks:** Narrow list can miss adjacent unsupported paths; too broad can hide progress.
- **Study notes:** Good candidate for auto-generation from capability probes.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-skips.txt`
- **Purpose:** Global RADV skip patterns across ASIC-specific lists.
- **Important symbols/config:** Regex-heavy exclusions for hangs/timeouts/OOM/random crashes; includes documented issue links and rationale comments.
- **Dependencies:** Piglit/CTS naming conventions and CI regex matcher.
- **Integration role:** Base suppression layer inherited by RADV jobs before per-ASIC overlays.
- **Risks:** Broad patterns (`spec@arb_shader_image_load_store.*`, `spec@ext_external_objects@.*`) can hide regressions across major feature areas.
- **Study notes:** Most critical governance file; should be audited regularly with “quarantine expiry” dates.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-vangogh-fails.txt`
- **Purpose:** Deterministic fails for Vangogh.
- **Important symbols/config:** Compact list: GLX multi-window, configless EGL, uprev Piglit regressions, and geometry query-buffer-object variants.
- **Dependencies:** Piglit GLX/EGL/ARB.
- **Integration role:** Vangogh-specific fail baseline with much smaller hard-fail set than older Polaris.
- **Risks:** Might underrepresent issues currently tracked as flakes.
- **Study notes:** The QBO geometry-invocation cluster suggests query result handling path deserves focused review.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-vangogh-flakes.txt`
- **Purpose:** Large Vangogh flake catalog.
- **Important symbols/config:** Extensive explicit uniform/location, layout binding, sparse/copy_image, occlusion/synchronization, GLX threading, shader atomic/image/store domains; includes comments for malloc corruption and pipeline cache assert.
- **Dependencies:** Full CTS+dEQP+Piglit matrix, plus runtime stability of GLX/EGL.
- **Integration role:** Main instability filter for Vangogh lane.
- **Risks:** Contains likely memory-corruption indicators (`malloc(): unaligned tcache chunk`, pipeline cache assert), not just timing flakes.
- **Study notes:** Split “safety-critical flakes” (heap corruption/asserts/device-lost) from normal noise for higher-priority blocking triage.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-vangogh-skips.txt`
- **Purpose:** Vangogh skip list for unsupported dma-buf import paths.
- **Important symbols/config:** Full matrix of `ext_image_dma_buf_import` formats/actions.
- **Dependencies:** External memory/import capability set.
- **Integration role:** Capability-based suppression analogous to Navi/Polaris skip files.
- **Risks:** If capabilities change, this list can become stale quickly.
- **Study notes:** Cross-check with fails list to avoid same test being both skipped and expected-fail in different layers.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-radv-vangogh-validation-settings.txt`
- **Purpose:** Vangogh Vulkan validation configuration with filtered VUIDs.
- **Important symbols/config:** Similar to Navi31 settings; includes per-VUID rationale blocks and triggering tests; debug printf enabled and logs to stdout.
- **Dependencies:** Khronos validation layer behavior and message IDs.
- **Integration role:** Keeps validation-enabled CI usable by suppressing known non-actionable validation noise.
- **Risks:** Filter drift when VUID semantics change upstream.
- **Study notes:** Compared with Navi31 file, this one omits one filter (`VUID-VkRenderingAttachmentInfo-pNext-pNext`) and `vkCmdBlitImage-srcImageLayout-00221`; differences are meaningful and should stay intentional.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a618-fails.txt`
- **Purpose:** Turnip A618 hard fail baseline.
- **Important symbols/config:** Transform-feedback tessellation piglit fails, many dEQP blit-rect consistency fails, multisample stencil regression markers, and EGL resize failures.
- **Dependencies:** Turnip Vulkan stack + dEQP/Piglit/EGL runners.
- **Integration role:** Targeted expected failures for Adreno A618 CI lane.
- **Risks:** Blit-rect failures are broad and may indicate coordinate/clip handling defects affecting multiple APIs.
- **Study notes:** “Autotune regression” comments provide temporal anchors for bisect windows.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a618-flakes.txt`
- **Purpose:** A618 flaky test inventory with rich incident notes.
- **Important symbols/config:** Regex groups for blit conversion, copy_image cubemap corruption patterns, intermittent device-lost, multithread EGL crashes, and specific issue links.
- **Dependencies:** dEQP (GLES/EGL), KHR GLES tests, and CI runner stability.
- **Integration role:** Detailed quarantine list for intermittent failures and occasional crashes.
- **Risks:** Contains signs of memory/address faults and device loss; classification as flake may understate severity.
- **Study notes:** This is one of the most diagnostically useful files due to contextual comments; preserve comment quality when editing.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a618-skips.txt`
- **Purpose:** A618 skip list for long/timeout-prone tests.
- **Important symbols/config:** Tessellation tests >60s and one `texture_lod_bias_all` timeout under `ZINK_DEBUG=validation`.
- **Dependencies:** Runtime performance and validation-mode overhead.
- **Integration role:** Prevents CI timeout churn in known expensive cases.
- **Risks:** Validation-only timeout skip can hide validation-path regressions.
- **Study notes:** Maintain separate “normal mode” and “validation mode” skip rationale.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a618-validation-settings.txt`
- **Purpose:** Validation-layer filters/settings for A618.
- **Important symbols/config:** Extensive VUID/UNASSIGNED filters including threading and swapchain lifecycle issues; logs plus break; long explanatory examples mapped to concrete dEQP tests.
- **Dependencies:** Vulkan validation layer and Zink command/barrier behavior.
- **Integration role:** Enables validation CI without constant noise from known benign/CTS-induced findings.
- **Risks:** Includes true synchronization/threading VUIDs; over-filter can mask serious race conditions.
- **Study notes:** Distinguish filters justified as “CTS bug” from filters masking real engine limitations.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a750-fails.txt`
- **Purpose:** A750 deterministic failure/crash list (very broad).
- **Important symbols/config:** Includes GLX/EGL, legacy OpenGL fixed-function, sample shading matrices, ASTC suites, external object interop, max fragment input components limit mismatch comment, and fp64 crash.
- **Dependencies:** Turnip A750 capabilities vs GL requirements, plus full Piglit/CTS/dEQP suites.
- **Integration role:** Main expected-fail baseline for this newer Turnip target.
- **Risks:** Scale suggests structural conformance gaps; some failures are spec-limit mismatches rather than bugs (explicitly documented).
- **Study notes:** Separate “spec-minimum limitation” (e.g., max fragment input components) from “implementation bug” in tracking.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a750-flakes.txt`
- **Purpose:** A750 intermittent failure list.
- **Important symbols/config:** Mixed KHR/dEQP/Piglit/GLX flakes, with multisample accuracy clusters and one linked issue (`#14453`).
- **Dependencies:** Same test suites, strong sensitivity to timing/synchronization.
- **Integration role:** Reduces noise for Turnip A750 while retaining broad execution.
- **Risks:** Accuracy-related multisample flakes can hide subtle rendering correctness regressions.
- **Study notes:** Linked issue tags are sparse; expanding issue linkage would improve maintainability.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-tu-a750-skips.txt`
- **Purpose:** A750 permanent skip rules for unsupported/too-slow/hanging/crashing domains.
- **Important symbols/config:** Regex-heavy excludes for fp64/int64/dvec/dmat, long-running tests, sparse-3d unsupported paths, and specific crash/hang cases.
- **Dependencies:** Feature support boundaries (e.g., sparse 3D images, storage image MSAA).
- **Integration role:** Capability/perf guardrail file for A750 pipeline.
- **Risks:** Very broad regex (`spec@.*double.*`, `.*64bit.*`) removes large conformance surface.
- **Study notes:** Documented rationale is strong; future work should narrow broad regex as features mature.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-venus-lavapipe-fails.txt`
- **Purpose:** Expected failures for Venus-on-Lavapipe path.
- **Important symbols/config:** Mix of GLX behavior mismatches, multisample/sample shading failures, ASTC srgb-fp failures, image load/store crashes, and several comments noting tests no driver can pass.
- **Dependencies:** Venus virtualization + lavapipe software Vulkan implementation + GLX/EGL stack.
- **Integration role:** Captures known incompatibilities/regressions in virtualized/software path.
- **Risks:** Some entries reflect “expected incompatibility” vs actual regressions; without tagging, triage priority can be unclear.
- **Study notes:** Keep explicit comments like “no driver can pass” and issue links; they prevent wasted investigation.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-venus-lavapipe-flakes.txt`
- **Purpose:** Flake list for Venus/Lavapipe CI.
- **Important symbols/config:** Includes heap corruption hints, X connection breakage, sporadic GLX crashes, and specific flaky specs.
- **Dependencies:** X11/GLX robustness in CI containers plus software rendering determinism.
- **Integration role:** Prevents random infrastructure/runtime noise from breaking software-path CI.
- **Risks:** Memory corruption indicators (`free(): invalid next size`) are severe and should not remain long-term flakes.
- **Study notes:** This file strongly mixes infra flakes with potential core bugs; classify by failure mode.

## `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-venus-lavapipe-skips.txt`
- **Purpose:** Permanent skip list for Venus/Lavapipe, with extensive rationale comments.
- **Important symbols/config:** Regex and exact test skips for broken tests, long tests, old runner carryovers, timeouts, Kopper regression, and slow subgroup/array tests.
- **Dependencies:** CI regex filter semantics (comment warns about line-based regex deletion).
- **Integration role:** Core control plane for what this lane executes.
- **Risks:** Legacy copied ignores can outlive their original causes.
- **Study notes:** The top note about regex semantics is critical; accidental broad patterns can silently drop major test groups.

