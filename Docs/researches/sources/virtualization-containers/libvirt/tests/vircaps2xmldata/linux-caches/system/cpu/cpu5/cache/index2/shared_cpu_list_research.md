# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/shared_cpu_list

Source group: `group-029889-69d78364a55b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/id`
- **Purpose:** Test fixture value for cache identifier in a sysfs-like cache entry (`cpu5/cache/index2`).
- **Important value:** `2` (cache ID).
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing fields) under the same `index2` directory.
- **Integration role:** Helps libvirt test logic build/validate one cache record and preserve ID mapping from Linux cache topology input.
- **Risks:** If IDs are inconsistent across fixtures, tests may validate wrong cache grouping behavior.
- **Study notes:** Treat as raw kernel-exported text input, not a computed value in this fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important value:** `2` (L2).
- **Dependencies:** Must align with `type` and `size` for realistic topology; consumed with all files in `index2`.
- **Integration role:** Drives XML/cache topology generation in tests where level-specific handling matters.
- **Risks:** Wrong level can silently distort expected topology (e.g., L1/L2/L3 classification).
- **Study notes:** This fixture indicates `cpu5` has an `index2` cache at L2.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing scope for this cache.
- **Important value:** `4-5` (shared by CPUs 4 and 5).
- **Dependencies:** Should match `shared_cpu_map` semantically.
- **Integration role:** Used by parsers/tests that consume list-form CPU affinity/sharing info.
- **Risks:** List/map mismatch can expose parser precedence/consistency bugs or create flaky expectations.
- **Study notes:** Indicates this cache is not private to `cpu5`; it is a shared cache domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask-form CPU-sharing scope for this cache.
- **Important value:** `30` (hex-style sysfs mask text; likely CPUs 4-5 in this fixture context).
- **Dependencies:** Must be consistent with `shared_cpu_list` (`4-5`).
- **Integration role:** Validates code paths that parse bitmap-form shared CPU sets.
- **Risks:** Bit-order/format interpretation errors are common when converting masks to CPU sets.
- **Study notes:** Useful for verifying parser behavior across both textual range and bitmap inputs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/size`
- **Purpose:** Declares cache capacity string for the cache entry.
- **Important value:** `256K`.
- **Dependencies:** Parsed alongside `level`/`type`; unit parsing (`K`) is part of consumer logic.
- **Integration role:** Contributes numeric/normalized cache size in generated capability XML test outputs.
- **Risks:** Unit parsing assumptions (`K`, `M`, case sensitivity) can cause incorrect normalization.
- **Study notes:** This fixture represents a moderate-size shared L2 cache typical in paired-core topology samples.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/cache/index2/type`
- **Purpose:** Declares cache function/type for this cache entry.
- **Important value:** `Unified`.
- **Dependencies:** Must align with `level` and expected topology model for the fixture.
- **Integration role:** Affects how libvirt test code classifies cache (instruction/data vs unified) in capabilities output.
- **Risks:** Mis-typed cache category can produce subtle semantic mismatches even if size/level parse correctly.
- **Study notes:** Combined with `level=2` and `size=256K`, this describes a shared unified L2 cache record for `cpu5/index2`.

