# Research: sources/graphics/mesa/src/amd/ci/external/radv-pitcairn-fails.txt

Source group: `group-020694-4d36229423e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/ci/external/radv-bonaire-fails.txt`
- **Purpose**: Per-GPU allowlist of expected Vulkan test failures for RADV on **Bonaire** in external CI.
- **Important symbols/config**: No entries (empty file).
- **Dependencies**: Inferred consumer is Mesa AMD CI test-list parser keyed by filename pattern `radv-<gpu>-fails.txt`.
- **Integration role**: Signals “no currently tracked expected fails” for this GPU bucket, unless failures are managed elsewhere.
- **Risks**: Empty file can mean either true clean state or stale/missing triage; unexpected regressions may fail CI if not captured.
- **Study notes**: Check commit history to confirm whether emptiness is intentional versus recently pruned data.

### `sources/graphics/mesa/src/amd/ci/external/radv-bonaire-skips.txt`
- **Purpose**: Per-GPU skip list for Bonaire.
- **Important symbols/config**: No skip entries; no comments.
- **Dependencies**: Likely consumed by same CI list-merging logic as fails/flakes files.
- **Integration role**: Indicates no explicit permanent skips configured for this shard.
- **Risks**: If known hangs/timeouts exist but are unlisted, pipeline instability may appear as intermittent infra/test failures.
- **Study notes**: Compare with flakes/timeouts in neighboring GPU files to detect missing skip hygiene.

### `sources/graphics/mesa/src/amd/ci/external/radv-fiji-fails.txt`
- **Purpose**: Expected failures for **Fiji**.
- **Important symbols/config**:
  - 18 `,Fail` entries.
  - All entries are `dEQP-VK.renderpass2.depth_stencil_resolve...`.
  - Failure cluster is specifically **stencil resolve ops** (`stencil_max/min/zero`) with `d32_sfloat_s8_uint`, including `_separate_layouts`.
  - Affects sample counts `2`, `4`, and `8`.
- **Dependencies**: dEQP Vulkan suite naming; CI parser expecting CSV-like `<test>,Fail`.
- **Integration role**: Encodes known hardware/driver limitation (or unresolved bug) in depth/stencil resolve path for this architecture.
- **Risks**: Broad pattern-based failures can mask regressions in nearby renderpass2 logic; list may grow silently if not periodically revalidated.
- **Study notes**: Good candidate for root-cause bucketing by feature: stencil resolve + multisample + separate layouts.

### `sources/graphics/mesa/src/amd/ci/external/radv-kabini-fails.txt`
- **Purpose**: Expected failures for **Kabini**.
- **Important symbols/config**:
  - 14 failures total.
  - Cluster 1: `copy_and_blit ... resolve_image.layer_copy_before_resolving` across `copy_commands2`, `core`, `dedicated_allocation`, and bit depths `2/4/8`.
  - Cluster 2: `pipeline.monolithic.timestamp.calibrated.calibration_test`.
  - Cluster 3: compressed texture sampling tests with two samplers (64-bit and 128-bit, including cubemap variants).
- **Dependencies**: dEQP-VK test taxonomy; CI result matcher on exact test IDs.
- **Integration role**: Documents multiple known weakness areas: resolve-image sequencing, calibrated timestamps, and compressed-format sampling behavior.
- **Risks**: Mixed-domain failures in one file reduce signal; real regressions in these domains may be ignored.
- **Study notes**: Split tracking by subsystem (copy/resolve, timing, sampling) in issue tracker to avoid “single bucket” ambiguity.

### `sources/graphics/mesa/src/amd/ci/external/radv-kabini-flakes.txt`
- **Purpose**: Intermittent failures for Kabini.
- **Important symbols/config**:
  - 2 entries.
  - Both in reconvergence/subgroup/workgroup uniform control-flow elect compute nesting case (`nesting4.2.35`).
- **Dependencies**: Flake-handling path in CI (likely retry/allow-flaky semantics).
- **Integration role**: Prevents noisy red CI from known nondeterministic subgroup-control-flow tests.
- **Risks**: Flake lists can hide true nondeterministic driver bugs and reduce pressure to stabilize.
- **Study notes**: Track retry pass rate over time; if stabilized, remove from flakes to restore strictness.

### `sources/graphics/mesa/src/amd/ci/external/radv-kabini-skips.txt`
- **Purpose**: Hard skip list for Kabini.
- **Important symbols/config**:
  - Comment marker: `# Timeouts`.
  - One skipped test: `dEQP-VK.api.device_init.create_instance_device_intentional_alloc_fail`.
- **Dependencies**: Parser must ignore comment lines and consume plain test IDs.
- **Integration role**: Excludes a known timeout-prone test from execution.
- **Risks**: Permanent skip may conceal performance/initialization regressions around allocation-failure paths.
- **Study notes**: Re-test periodically under updated timeout budgets or isolated runner conditions.

### `sources/graphics/mesa/src/amd/ci/external/radv-navi14-fails.txt`
- **Purpose**: Expected failures for Navi14.
- **Important symbols/config**: Empty.
- **Dependencies**: Same per-GPU fail-list plumbing.
- **Integration role**: Implies no recorded expected failures in this external list.
- **Risks**: Could be intentional clean state or missing migration from other CI metadata sources.
- **Study notes**: Confirm alignment with current CI dashboards for Navi14.

### `sources/graphics/mesa/src/amd/ci/external/radv-navi22-fails.txt`
- **Purpose**: Expected failures for Navi22.
- **Important symbols/config**: Empty.
- **Dependencies**: CI file-based expectation ingestion.
- **Integration role**: No explicit expected-fail overrides.
- **Risks**: If failures exist in practice, CI may be overly strict or triage may be occurring in another layer.
- **Study notes**: Cross-check with flakes/skip files and recent test logs.

### `sources/graphics/mesa/src/amd/ci/external/radv-navi22-flakes.txt`
- **Purpose**: Flake list for Navi22.
- **Important symbols/config**: Empty.
- **Dependencies**: Flake parser and retry policy.
- **Integration role**: No known intermittent tests currently encoded.
- **Risks**: Latent intermittents may degrade CI signal until explicitly captured.
- **Study notes**: If sporadic failures are observed, prefer short-lived flakes with expiration review.

### `sources/graphics/mesa/src/amd/ci/external/radv-pitcairn-fails.txt`
- **Purpose**: Expected failures for Pitcairn.
- **Important symbols/config**: Empty.
- **Dependencies**: Standard RADV CI expected-fail mechanism by filename.
- **Integration role**: No listed expected fails for this GPU in this file.
- **Risks**: Same ambiguity as other empty fail lists (clean vs unmaintained).
- **Study notes**: Audit alongside Pitcairn-specific CI outcomes and historical changes.

