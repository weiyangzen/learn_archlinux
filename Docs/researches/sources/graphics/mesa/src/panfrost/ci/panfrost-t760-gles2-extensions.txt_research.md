# Research: sources/graphics/mesa/src/panfrost/ci/panfrost-t760-gles2-extensions.txt

Source group: `group-021715-ceabdd8080a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-g925-fails.txt`
- Purpose: Static expected-fail list for G925 CI, dominated by ANGLE+dEQP GLES/VK regressions.
- Important symbols/config: CSV-like `test-name,Fail`; comments document root-cause hints (paletted texture CTS bug, mediump-related fails, VKCTS 1.4.4.2->1.4.5.3 uprev effects).
- Dependencies: ANGLE test namespace, dEQP GLES2/3/31, VKCTS WSI timing cases.
- Integration role: Prevents known failures from failing pipeline signal while preserving visibility of newly introduced failures outside this list.
- Risks: Very large broad clusters (especially compressed-texture wrap permutations) can hide real regressions if underlying bug scope changes.
- Study notes: Major failure families are compressed-format wrap sampling (ASTC/EAC/ETC/ETC2), some GLES31 SSBO/atomic/cubemap-array, and a small VK WSI timing subset.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-g925-flakes.txt`
- Purpose: Known intermittent failures for G925, including transient driver/assertion/timeouts.
- Important symbols/config: Plain test IDs plus regex-like wildcard (`dEQP-VK.subgroups.*`); comments capture panic signature (`panvk_image_get_mod_from_list` invalid modifier) and `panthor` CSG timeout logs.
- Dependencies: Vulkan dEQP (command buffers, sparse resources, WSI), ANGLE GLES31 multisample/compute-interops, Wayland/X11.
- Integration role: Reclassifies unstable tests as flakes to reduce CI noise.
- Risks: Wide wildcarding (`subgroups.*`) can mask stabilization opportunities; flaky WSI may reflect compositor instability rather than driver correctness.
- Study notes: Hotspots are WSI/swapchain paths, sparse buffer residency, and subgroup arithmetic/shuffle coverage.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-g925-skips.txt`
- Purpose: Explicit skip policy for G925 where runtime cost or timeout/hang risk is too high.
- Important symbols/config: Regex-style lines; comments cite Mesa issue `#15116` and timeout-prone WSI cases.
- Dependencies: dEQP-VK external sync_fd and WSI maintenance/swapchain paths (xlib/wayland).
- Integration role: Removes selected tests pre-execution to keep CI duration/reliability bounded.
- Risks: Skipped areas receive no routine coverage; issue closure requires deliberate unskip review.
- Study notes: Skips are intentionally narrow (slow sync_fd exports + known WSI instability zones).

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t720-fails.txt`
- Purpose: Expected-fail list for Mali T720 GLES2 testing.
- Important symbols/config: `test,Fail` entries focused on FBO shared colorbuffer/depth combos and vertex cube mipmap filtering.
- Dependencies: dEQP-GLES2 functional suites.
- Integration role: Baseline failure envelope for older Midgard-class device CI.
- Risks: FBO completeness/render failures may indicate format/depth attachment correctness gaps affecting app compatibility.
- Study notes: Two main clusters only: shared-colorbuffer FBO paths and vertex-texture cube filtering with mipmap linear modes.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t720-flakes.txt`
- Purpose: Intermittent T720 failures separated from deterministic fails.
- Important symbols/config: Blend/random fragment-ops cases plus repeated FBO shared_colorbuffer tests noted as frequent near-fails.
- Dependencies: dEQP-GLES2 fragment ops and FBO suites.
- Integration role: Limits false-negative CI gating from unstable-but-known behavior.
- Risks: Overlap with fail file suggests some tests oscillate between fail/flake, complicating root-cause tracking.
- Study notes: Blend equation edge cases and shared-colorbuffer depth interactions appear timing/precision sensitive.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t720-gles2-extensions.txt`
- Purpose: Declared GLES2 extension capability set for T720 target environment.
- Important symbols/config: One extension token per line (EXT/KHR/OES/NV/MESA/ANGLE families).
- Dependencies: Driver extension reporting path and conformance expectations.
- Integration role: Used as capability snapshot for CI validation and feature-availability assumptions.
- Risks: If runtime extension exposure drifts from this list, tests may fail unexpectedly or miss enabled features.
- Study notes: T720 advertises broad GLES2-era coverage including ASTC, S3TC, BGRA, framebuffer fetch, and common OES texture/depth features.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t720-skips.txt`
- Purpose: Placeholder skip file for T720.
- Important symbols/config: Only documentation comment; no active skip regex entries.
- Dependencies: CI parser behavior (non-comment, non-empty lines are regex deletions).
- Integration role: Keeps mechanism present while effectively running full test list.
- Risks: Comment warns regex entries are destructive filters; accidental broad pattern would silently drop coverage.
- Study notes: Currently zero enforced skips.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t760-fails.txt`
- Purpose: Large expected-fail inventory for T760 across GLES3/GLES31.
- Important symbols/config: Heavy clusters in `draw_buffers_indexed.random.*`, FBO blit nearest consistency/out-of-bounds, texture gather/border-clamp mirrored-repeat patterns, and texstorage3d array formats.
- Dependencies: dEQP-GLES3/31 functional suites.
- Integration role: Captures known Midgard instability/incorrectness bands for CI pass criteria.
- Risks: Pattern is broad and repeated across many parameterizations, so underlying fixes can be hard to detect without targeted pruning.
- Study notes: Core themes are buffer-indexed draw state, blit coordinate handling, and gather sampling behavior with wrap/offset edge cases.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t760-flakes.txt`
- Purpose: Flake allowlist for T760 instability and occasional crashes.
- Important symbols/config: Regex for `fragment_out.array`/`random` tied to `INSTR_INVALID_PC` JS fault; multisample/fbo_max_samples and draw_buffers random entries marked crash-prone.
- Dependencies: dEQP GLES2/3/31; kernel fault reporting (`panfrost ... INSTR_INVALID_PC`).
- Integration role: Downgrades unstable tests to non-blocking CI outcomes.
- Risks: Regex flaking of entire families may hide newly introduced hard failures.
- Study notes: Fault signature indicates potential compiler/backend issue affecting fragment output array paths.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t760-gles2-extensions.txt`
- Purpose: GLES2 extension manifest for T760.
- Important symbols/config: Superset vs T720 (e.g., `GL_EXT_buffer_storage`, `GL_EXT_draw_buffers_indexed`, `GL_EXT_texture_view`, shader image/IO block features).
- Dependencies: Driver extension string exposure and API feature toggles.
- Integration role: Baseline capability declaration for CI/test selection and expectations.
- Risks: Rich extension set increases combinatorial test surface; mismatched support quality can produce sporadic failures.
- Study notes: Indicates more advanced feature exposure aligned with higher-tier Midgard capability.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t760-skips.txt`
- Purpose: Hard skip for a known hanging GLES31 area.
- Important symbols/config: Single regex `dEQP-GLES31.functional.copy_image.non_compressed.*`.
- Dependencies: dEQP GLES31 copy_image suite.
- Integration role: Prevents job hangs from blocking CI.
- Risks: Copy-image non-compressed behavior gets no continuous signal until hang is resolved.
- Study notes: Narrow but high-impact skip due to hang severity.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t820-fails.txt`
- Purpose: Fail list placeholder for T820.
- Important symbols/config: Empty content.
- Dependencies: CI fail-list loader.
- Integration role: Implies no currently tracked expected fails in this file.
- Risks: Empty file can mean “clean” or “not yet curated”; interpretation should be checked against job history.
- Study notes: Worth verifying whether T820 coverage is active and whether flakes/skips are managed elsewhere.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t860-fails.txt`
- Purpose: Very large expected-fail list for T860 spanning GLES3/31 plus OpenCL.
- Important symbols/config: GLES clusters mirror T760 themes (draw_buffers_indexed, FBO blit consistency, texture gather cube/wrap). OpenCL section (`api@...`, `program@...`) includes widespread Fail/Crash and a noted unresolved symbol `_Z21convert_char4_sat_rteDv4_i`.
- Dependencies: dEQP GLES suites plus OpenCL test harness namespace using `api@`/`program@` identifiers.
- Integration role: Encodes extensive known-bad surface to keep CI informative despite broad compute/graphics instability.
- Risks: Size and breadth significantly reduce sensitivity to regressions; OpenCL crash volume suggests deep compiler/runtime correctness gaps.
- Study notes: Prioritize triage by crash signatures first (builtins, vector load/store, scalar char/long ops), then systematic fail families.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t860-flakes.txt`
- Purpose: T860 intermittent failures and crash-prone test families.
- Important symbols/config: Regex flake for EGL multithread sharing (SEGV) and fragment_out array/random (JS fault `INSTR_INVALID_PC`), plus one recurring GLES2 FBO test.
- Dependencies: dEQP-EGL sharing and dEQP-GLES2/3 suites across X11/Wayland.
- Integration role: Shields CI from known intermittent crash behavior while preserving logs.
- Risks: Broad regex can hide regressions in adjacent cases; persistent multithread SEGV indicates high-priority stability debt.
- Study notes: Comments give temporal anchor (early 2025) and cross-platform reproducibility hints for debugging.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t860-gles2-extensions.txt`
- Purpose: GLES2 extension capability list for T860.
- Important symbols/config: Same advanced extension profile as T760 (buffer storage, indexed draw buffers, texture view/storage compression, shader image atomic, etc.).
- Dependencies: Extension reporting and feature enablement pipeline.
- Integration role: CI capability contract for test expectations and feature gating.
- Risks: Feature exposure may exceed fully stable implementation in some paths (consistent with large fail/flake sets).
- Study notes: Use alongside fail lists to distinguish “supported but unstable” vs “unsupported”.

## `sources/graphics/mesa/src/panfrost/ci/panfrost-t860-skips.txt`
- Purpose: Curated skip set for T860 to avoid pathological runtime and noisy nondeterminism.
- Important symbols/config: Regex skips for slow flush/finish tests, large emulated draw_indirect interop, unstable draw_buffers random family, and OpenCL timeout-heavy kernels.
- Dependencies: dEQP GLES suites and OpenCL test corpus.
- Integration role: Reduces CI runtime and prevents timeout/hang-driven job instability.
- Risks: Broad skips (`draw_buffers_indexed.random.*`) remove coverage in areas already showing correctness issues.
- Study notes: Explicit rationale comments are strong; revisit regularly as performance/driver behavior improves.

## `sources/graphics/mesa/src/panfrost/ci/panvk-skips.txt`
- Purpose: Vulkan skip list tied to “Arm waiver 4936”.
- Important symbols/config: Massive explicit enumeration of `dEQP-VK.glsl.texture_functions.*mirrored_repeat*` variants (offset/lod/grad/proj, sampler type permutations, including `_pcoffset` forms).
- Dependencies: dEQP-VK GLSL texture function suites and waiver tracking (`waivers.xml` reference).
- Integration role: Formal waiver-based exclusion of known problematic mirrored-repeat texture-function cases.
- Risks: Extremely broad waived surface can obscure incremental improvements; list maintenance is expensive and error-prone.
- Study notes: Structure is systematic Cartesian expansion; likely script-generated candidate for dedup/compression if CI format allows regex.

## `sources/graphics/mesa/src/panfrost/ci/traces-panfrost.yml`
- Purpose: Trace replay CI manifest (Tracie) for panfrost devices with golden checksums and expected-status labels.
- Important symbols/config: `traces-db.download-url`, per-trace per-device keys (`gl-panfrost-t760`/`t860`), `checksum`, optional `label` (`crash`, `hang`, `skip`, `flakes`, `broken`, `unsupported`) and `text`.
- Dependencies: Tracie infrastructure, remote trace storage (`s3.freedesktop.org/mesa-tracie-public`), device-specific replay runners.
- Integration role: Defines visual/regression trace coverage and expected outcomes in graphics CI beyond synthetic dEQP tests.
- Risks: Stale checksums or labels can hide regressions; known crash/hang labels indicate persistent stability blockers in real workloads.
- Study notes: Includes both sanity traces (glxgears, triangle) and app-like traces (0ad, warzone2100, blender, valve, paraview), giving broad workload signal.

