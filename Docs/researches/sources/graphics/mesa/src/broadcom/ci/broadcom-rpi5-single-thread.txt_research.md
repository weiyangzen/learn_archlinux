# Research: sources/graphics/mesa/src/broadcom/ci/broadcom-rpi5-single-thread.txt

Source group: `group-020811-5efbb91dad59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi3-fails.txt`
- **Purpose:** Baseline expected failures/crashes for RPi3 Broadcom CI across Piglit, dEQP (GLES/EGL), KHR-CTS, GLX, and SKQP.
- **Important symbols/config:** CSV-like `test_name,Fail|Crash`; many annotated blocks explain known causes (spec mismatch, unsupported HW features, CMA OOM, precision, index-size limits, loop behavior, bisected regressions, external issue links).
- **Dependencies:** Piglit test naming (`spec@...`, `glx@...`, `shaders@...`), dEQP/KHR namespaces, Mesa driver behavior (VC4/Gallium), Rusticl/OpenCL test families, platform variants (`arm32-`, `ubsan-`, `x11-`, `wayland-`).
- **Integration role:** Acts as a waiver list so CI reports stable expected red while highlighting only new/unexpected regressions.
- **Risks:** Very large and mixed list can hide real regressions; stale waivers may persist after fixes; broad thematic failures (texwrap/polygon-mode/stipple/3D texture) suggest systemic gaps rather than isolated tests.
- **Study notes:** Prioritize blocks with explicit root cause comments and bisected commit notes; treat repeated pattern families as a single defect class when triaging.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi3-flakes.txt`
- **Purpose:** Catalog of intermittently failing RPi3 tests (non-deterministic failures), separate from permanent fails.
- **Important symbols/config:** Plain one-test-per-line list; includes GLES2 fragment ops/stencil/blend/shader randoms, texture filtering/mipmap/specification cases, EGL sharing/buffer-age/wide-color, GLX, selected Piglit/SKQP cases, plus `arm32-` variants.
- **Dependencies:** Same harness families as fails file; flake behavior likely tied to timing, synchronization, precision variance, and window-system interactions.
- **Integration role:** Prevents CI instability from transient failures while keeping permanent fail list cleaner.
- **Risks:** Flakes can mask true race/synchronization bugs; list growth reduces signal quality; weak root-cause annotation compared to fails file.
- **Study notes:** Start with EGL multithread-sharing/buffer-age and depth-stencil random families; these are high-probability synchronization or state-leak candidates.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi3-skips.txt`
- **Purpose:** Hard skip filters for RPi3 CI to remove unusable/unsupported/too-slow tests before execution.
- **Important symbols/config:** Regex-based deletion semantics (explicit warning in header); skips include memory-overflow, GPU-reset hazards, unsupported API/version buckets, and slow tests.
- **Dependencies:** Test-list generation pipeline must support regex matching and line deletion; depends on Piglit naming stability.
- **Integration role:** Runtime-control lever to keep CI duration and reliability within budget.
- **Risks:** Regex overreach can unintentionally drop valid tests; skip rationale can become outdated (e.g., upstream piglit fix noted); skipped coverage reduces regression detection.
- **Study notes:** Audit regex breadth periodically, especially `spec@!opengl ...` and extension-wide patterns.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi4-fails.txt`
- **Purpose:** Expected failure list for RPi4 Broadcom CI, focused on GL/GLSL/EGL/Piglit plus some CTS and SKQP.
- **Important symbols/config:** `test,Fail|Crash` lines with thematic clusters: texwrap bordercolor/offset across many formats, depth/depth-stencil texture format handling, polygon/stipple/edgeflag gaps, RT-count limitations, sampler-indirect-indexing failures, precision-dependent texture-view cases, OpenCL Rusticl regressions with bisected commits.
- **Dependencies:** V3D hardware capability limits (noted in comments), Piglit/CTS naming, Rusticl CL test suites, x11/wayland/glx contexts.
- **Integration role:** Stabilizes RPi4 CI expectations and documents known hardware/spec mismatches.
- **Risks:** Cross-cutting format-related failures suggest shared implementation bottlenecks; heavy SKQP and CL failure sets may obscure incremental graphics-driver improvements.
- **Study notes:** Use comment-anchored groups first (RT count, non-seamless cubemap spec behavior, texture-view precision, bisected CL regressions).

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi4-flakes.txt`
- **Purpose:** Intermittent failure list for RPi4, including EGL/GL/VK/CL/Piglit categories.
- **Important symbols/config:** Plain list, no status suffix; includes numerous Vulkan dEQP cases (sync, memory barriers, rendering paths), some GLES31 compute/SSBO/image-load-store flakes, GLX, and selected classic Piglit tests.
- **Dependencies:** Broad dependency surface: Vulkan CTS, GLES CTS, window-system EGL paths, kernel/Mesa interaction (explicit comment references kernel uprev sensitivity).
- **Integration role:** Shields CI from noise due to unstable timing/platform-sensitive cases while preserving hard fail list meaning.
- **Risks:** Very broad Vulkan flake scope can hide real synchronization or memory-model regressions; environment-specific flakes (baremetal vs ci-tron note) complicate reproducibility.
- **Study notes:** Partition flakes by subsystem (WSI/EGL, Vulkan sync/memory model, GLX) and track trend counts rather than individual names.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi4-single-thread.txt`
- **Purpose:** Tests forced to run single-threaded on RPi4 due to OOM when parallelized.
- **Important symbols/config:** List is entirely `dEQP-VK.image.concurrent_copy...vk_image_type_3d...` variants across formats (`r32g32_sfloat`, `r8_unorm`, `r8g8b8a8_unorm`), tilings, and gradient/random modes.
- **Dependencies:** CI scheduler/executor must support per-list serialization.
- **Integration role:** Targeted resource-throttling to preserve job stability without globally reducing parallelism.
- **Risks:** If list is incomplete, residual parallel OOMs remain; if stale, unnecessary serialization slows CI.
- **Study notes:** Candidate for heuristic rule generation (all 3D concurrent_copy stress cases) rather than enumerating each variant manually.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi4-skips.txt`
- **Purpose:** RPi4 skip policy file combining unsupported features, excessive runtime tests, flaky WSI classes, and intentional-OOM tests.
- **Important symbols/config:** Regex-heavy exclusions (`dEQP-VK.wsi.*`, ray tracing/mesh/protected/sparse/shader_object blocks), plus long explicit slow-test enumerations and broad “unsupported feature” categories.
- **Dependencies:** Test harness regex matching; CTS taxonomy stability.
- **Integration role:** Primary CI scope control for Vulkan-heavy matrix, ensuring useful coverage within time/memory limits.
- **Risks:** Duplicate entries exist (same tests repeated), indicating maintenance drift; broad patterns may suppress future newly-supported features.
- **Study notes:** Periodically deduplicate and revalidate “unsupported” buckets against current advertised caps/extensions.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi5-fails.txt`
- **Purpose:** Expected fail/crash baseline for RPi5; structurally similar to RPi4 but with some differing format subsets and crash/fail outcomes.
- **Important symbols/config:** Same major clusters: GLX failures, point-vertex-id shader tests, depth/texwrap families, polygon/stipple/edgeflag limitations, indirect sampler indexing, OES texture view precision issues, Rusticl OpenCL failures with bisected notes, SKQP broad failures.
- **Dependencies:** V3D driver behavior for RPi5 generation, Piglit/CTS naming, Rusticl CL stack.
- **Integration role:** Platform-specific stabilization file enabling regression detection on RPi5 without noise from known gaps.
- **Risks:** High overlap with RPi4 can diverge silently if not synchronized; persistent mass-format waivers can hide incremental backend fixes.
- **Study notes:** Diff regularly against RPi4 fails to isolate true generational differences versus copy-forward debt.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi5-flakes.txt`
- **Purpose:** RPi5 intermittent failure inventory across GL/EGL/VK and select OES/Piglit tests.
- **Important symbols/config:** Mix of short classic flakes and extensive Vulkan CTS cases (copy/blit, memory model, rendering/sync, tessellation, filtering, shadow, subgroup); includes environment-specific comment (“works with ci-tron, fails with baremetal”).
- **Dependencies:** Strong dependency on execution environment/kernel/driver timing; CTS breadth indicates stress-sensitive behavior.
- **Integration role:** Keeps CI actionable by quarantining unstable tests while maintaining coverage breadth.
- **Risks:** Large flaky Vulkan surface can normalize instability; environment-bound flakes hinder root-cause isolation.
- **Study notes:** Segment by Vulkan feature area and correlate with kernel/firmware revisions; prioritize deterministic repro candidates first.

## `sources/graphics/mesa/src/broadcom/ci/broadcom-rpi5-single-thread.txt`
- **Purpose:** RPi5 single-thread execution list for known parallel-OOM Vulkan image concurrent-copy tests.
- **Important symbols/config:** Same pattern and nearly same corpus as RPi4 single-thread list: 3D concurrent copy permutations over formats/tilings/modes.
- **Dependencies:** CI runner must honor serialized execution list.
- **Integration role:** Memory-pressure mitigation specific to heavy Vulkan stress tests.
- **Risks:** Manual list maintenance can miss new variants; unnecessary serialization if upstream memory behavior improves.
- **Study notes:** Candidate to replace with pattern-based classification plus periodic memory-budget revalidation.

