# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx10_3-navi21-flakes.csv

Source group: `group-021123-0f92e6b8a6ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx10-navi10-fail.csv`
- **Purpose:** Baseline known-fail list for Navi10 (GFX10) in radeonsi CI.
- **Important symbols/config:** `suite@test,Fail` format; includes `# LLVM 18.1.2`; split into piglit + ES CTS blocks.
- **Dependencies/signals:** Repeated failures in GLX context/swap paths, `packhalf2x16`, ASTC sRGB precision, `rasterpos`, `arb_program_interface_query`.
- **Integration role:** Prevents known issues from turning pipelines red while preserving signal on new regressions.
- **Risks:** Long-lived “expected fail” entries can mask fixes/regressions; no per-failure rationale except a few grouped comments.
- **Study notes:** Good candidate to bucket by subsystem: window-system (GLX/EGL), compiler/IR (`packhalf2x16`, IO blocks), texture/compression (ASTC), legacy fixed-function (`rasterpos`).

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx10_3-navi21-fail.csv`
- **Purpose:** Known failures for Navi21 (GFX10.3), much broader than Navi10 due large GL CTS sparse-texture coverage.
- **Important symbols/config:** `Fail` status only; piglit + extensive `KHR-GL46.sparse_texture2_tests.*` and `sparse_texture_clamp_tests.*`.
- **Dependencies/signals:** Same recurring GLX/piglit failures plus massive sparse texture failures across formats/dimensions/buffer/array variants.
- **Integration role:** Encodes expected instability for sparse-texture feature matrix on this GPU path.
- **Risks:** Huge matrix entries are hard to maintain manually; prone to stale entries and missed partial fixes.
- **Study notes:** Normalize by pattern groups (StandardPageSizes, UncommittedRegionsAccess, ClampLookupColor) to track coverage instead of individual lines.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx10_3-navi21-flakes.csv`
- **Purpose:** Tracks intermittent failures (non-deterministic) for Navi21.
- **Important symbols/config:** Wildcards (`timing.*`), explicit assertion signature from `hash_table_search`, NGG culling caveat note.
- **Dependencies/signals:** Flakes tied to GLX timing/multithread behavior, dma-buf multithread refcount path, and pipeline-statistics semantics under NGG culling.
- **Integration role:** Distinguishes flaky signal from deterministic regressions in CI triage.
- **Risks:** Wildcards can over-match; infra/version sensitivity (timing) can inflate noise.
- **Study notes:** Separate infra-sensitive flakes (X/GLX timing) from likely driver correctness flakes (NGG statistics expectations).

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx11-navi31-fail.csv`
- **Purpose:** Known fails for Navi31 (GFX11) with explicit toolchain and CTS rationale comments.
- **Important symbols/config:** `# LLVM 20-dev (da439d3af47b)`; includes `Warn` and `Crash` statuses; comments cite Khronos issue 5587 and alpha behavior for uncommitted sparse reads.
- **Dependencies/signals:** Same GLX/piglit core failures; sparse texture failures split into “spec mismatch” and “alpha from uncommitted region” behavior.
- **Integration role:** Adds richer semantics than older lists by documenting why many failures are expected.
- **Risks:** Mixed status (`Warn`, `Fail`, `Crash`) requires consumers to parse severity correctly; comment-to-entry drift possible.
- **Study notes:** Keep issue-linked groups intact; they are actionable anchors for future cleanup when spec/tests change.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx11-navi31-flakes.csv`
- **Purpose:** Navi31 flaky-test registry.
- **Important symbols/config:** Wildcards for GLX timing/import-context; explicit X server/DDX dependency note; random fragment-op and tessellation invariance test lists.
- **Dependencies/signals:** Flakes span window-system timing, dma-buf multithread assertion path, external object interop, random shader/fragment ops.
- **Integration role:** Shields CI from intermittent failures while preserving deterministic fail list elsewhere.
- **Risks:** Environment-dependent entries (`X server version, DDX`) can hide real regressions on one stack while passing on another.
- **Study notes:** Track flakes by environment fingerprint (Xorg/DDX/kernel) to reduce over-broad quarantining.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx12-gfx1200-fail.csv`
- **Purpose:** Known-fail list for GFX12 (`gfx1200`) across piglit/glcts/escts/deqp-style namespaces.
- **Important symbols/config:** Includes sparse-texture Khronos issue 5587 note; very large packed-pixels integer-format failures; transform-feedback overflow and cube shadow clusters.
- **Dependencies/signals:** Core recurring failures plus broad failures in sparse texture, packed pixel integer paths, shadow cube/cube-array sampling, shader-image/TF overflow queries.
- **Integration role:** Captures immature/transition behavior for newest architecture across many conformance surfaces.
- **Risks:** Extremely broad fail surface may conceal regressions and raises maintenance burden.
- **Study notes:** Prioritize by cross-cutting subsystems: sparse resources, integer pixel transfer, shadow compare sampling, transform feedback.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx12-gfx1200-flakes.csv`
- **Purpose:** Flake quarantine list for GFX12.
- **Important symbols/config:** Notes “started crashing” for GLX visuals, random ACO unimplemented intrinsic, mesh shader property test randomness.
- **Dependencies/signals:** Mix of GLX timing/thread flakes, compiler backend intermittent failures (ACO), interop semaphore test flake, mesh shader limits/property tests.
- **Integration role:** Isolates unstable tests while fail list carries deterministic expectations.
- **Risks:** Compiler “unimplemented intrinsic” labeled random may hide deterministic compiler bug triggered by nondeterministic conditions.
- **Study notes:** ACO-related flake should be triaged as potential correctness bug, not only infra instability.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx6-tahiti-fail.csv`
- **Purpose:** Legacy GFX6 known failures with explicit hardware limitation annotations.
- **Important symbols/config:** Commented groups: GS + primitive restart HW bugs; “GFX6-8 doesn’t support swizzled border colors” marked unfixable.
- **Dependencies/signals:** GLX/context failures, shader packing/ASTC/rasterpos baseline, large `bordercolor-swizzled` matrix tied to hardware capability, dma-buf sample format failures.
- **Integration role:** Acts as architectural capability ledger plus expected conformance gaps.
- **Risks:** “Unfixable” tags are useful but can become outdated if emulation/workaround paths appear.
- **Study notes:** Treat swizzled-border-color failures as capability exclusions; separate from genuine regressions.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx6-tahiti-flakes.csv`
- **Purpose:** Intermittent-failure list for Tahiti.
- **Important symbols/config:** Hash-table assertion fingerprint; note that many are auto-reported flakes that rarely reproduce in fail list.
- **Dependencies/signals:** GLX timing/multithread instability plus scattered shadow-lod and flush/finish tests.
- **Integration role:** Noise-control for old hardware CI lanes.
- **Risks:** “Mostly reported but never repeated” suggests detector false positives or infra noise.
- **Study notes:** Useful place to validate flake-detection heuristics, not just driver behavior.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx7-hawaii-fail.csv`
- **Purpose:** GFX7 failure baseline, broad across piglit/glcts/escts/deqp.
- **Important symbols/config:** Includes `Crash` entries (`arb_bindless_texture`), many `glx_ext_import_context` failures, large texture/mipmap/copy-image matrices.
- **Dependencies/signals:** Recurring legacy adjacency/primitive restart, bordercolor-swizzled capability limits, image/copy/mipmap/texture-shadow failures.
- **Integration role:** Documents deep compatibility debt for pre-GFX8 path.
- **Risks:** Very high volume can obscure new failures; mixed root causes (infra, capability, correctness) are co-located.
- **Study notes:** Partition into capability limits vs correctness bugs vs context/interop issues before prioritization.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx8-polaris11-fail.csv`
- **Purpose:** Polaris11 (GFX8) fail catalog with many inherited legacy buckets.
- **Important symbols/config:** Includes `Crash` (`arb_bindless_texture`) and large packed-pixels / shadow / image-load-store matrices.
- **Dependencies/signals:** Strong overlap with GFX7/GFX9 in bordercolor-swizzled, adjacency prims, ASTC, shadow compare, integer pixel transfer, cube-map-array sampling.
- **Integration role:** Mid-generation baseline for regression gating across mature but still non-conformant paths.
- **Risks:** Cross-generation copied lists may retain obsolete entries if not regularly pruned.
- **Study notes:** Compare against GFX7/GFX9 diffs to identify architecture-specific vs inherited blanket failures.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx9-raven-fail.csv`
- **Purpose:** Raven (GFX9) fail list with notable compiler crash patterns and large sparse-texture blocks.
- **Important symbols/config:** Multiple `Crash` entries in `texturequerylod` shader compiler tests; includes WGL failures; extensive sparse texture/uncommitted/clamp matrices.
- **Dependencies/signals:** Compiler front-end/back-end instability for shadow-sampler query LOD, geometry adjacency path failures, sparse buffer/storage failures, GLX/WGL context issues.
- **Integration role:** Captures both Linux/GLX and cross-API conformance weaknesses for GFX9 APU line.
- **Risks:** Crash-class entries are high-priority correctness/stability debt; WGL entries may be environment-dependent and noisy.
- **Study notes:** Separate shader-compiler crash triage from sparse-resource functional failures to avoid mixed-priority queues.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/gfx9-vega20-fail.csv`
- **Purpose:** Vega20 (GFX9 dGPU) known failures, smaller than Raven but still multi-suite.
- **Important symbols/config:** Includes `AMD_DEBUG=nodcc fixes this` note for `texture_view.view_classes`; has piglit/glcts/escts partitions.
- **Dependencies/signals:** GLX import-context failures, geometry adjacency, shader-image load/store, ASTC/packhalf/rasterpos recurring failures.
- **Integration role:** Serves as dGPU GFX9 reference with one explicitly workaround-sensitive failure.
- **Risks:** Config-sensitive behavior (`nodcc`) implies hidden state-dependent regressions in default path.
- **Study notes:** DCC interaction should be tracked as a targeted subsystem issue; good candidate for dedicated reproduction profile.

