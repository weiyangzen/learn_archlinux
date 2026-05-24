# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/shared_cpu_list

Source group: `group-030947-fa93655512d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/id`

- **Purpose:** Captures cache instance ID for `cpu6` at cache `index3` in a sysfs-like test fixture.
- **Important symbol/config:** Value `1` (cache ID).
- **Dependencies:** Interpreted alongside sibling cache metadata files (`level`, `type`, `size`, sharing fields).
- **Integration role:** Lets libvirt test logic correlate this cache with other CPUs that reference the same cache ID.
- **Risks:** If inconsistent with sharing fields, topology synthesis in tests may be wrong.
- **Study notes:** In Linux cache topology, identical `id` values are commonly used to identify a shared cache object.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/level`

- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Important symbol/config:** Value `3` (L3 cache).
- **Dependencies:** Must align with `type=Unified` and sharing scope fields for realistic topology.
- **Integration role:** Used by capability conversion/tests to classify this cache as last-level/shared cache.
- **Risks:** Wrong level value can mislead NUMA/cache-aware scheduling logic under test.
- **Study notes:** `index3` is not guaranteed to mean L3 by name; `level` is the authoritative indicator.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/shared_cpu_list`

- **Purpose:** Human-readable CPU set sharing this cache.
- **Important symbol/config:** Value `6-11`.
- **Dependencies:** Should correspond to the bitmask in `shared_cpu_map` and cache `id`.
- **Integration role:** Helps tests validate parsing of cpulist-style sharing topology.
- **Risks:** Range formatting/parsing edge cases (`6-11` vs discrete lists) can cause parser regressions.
- **Study notes:** This indicates a 6-CPU shared domain for this cache instance.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/shared_cpu_map`

- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** Value `fc0` (hex mask).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list=6-11`.
- **Integration role:** Exercises parser handling of kernel-style CPU masks in capability discovery paths.
- **Risks:** Endianness/bit-order interpretation mistakes can map wrong CPU memberships.
- **Study notes:** `0xfc0` corresponds to bits 6..11 set, matching the cpulist file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/size`

- **Purpose:** Records cache capacity string for this cache object.
- **Important symbol/config:** Value `15360K`.
- **Dependencies:** Interpreted with `level/type`; unit suffix parsing (`K`) is required.
- **Integration role:** Feeds capability XML generation/validation for cache size reporting.
- **Risks:** Unit parsing bugs or integer conversion issues can distort reported cache sizes.
- **Study notes:** `15360K` is a non-round MiB-like value (15 MiB), useful for catching hardcoded assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index3/type`

- **Purpose:** Specifies cache content type classification.
- **Important symbol/config:** Value `Unified`.
- **Dependencies:** Should be coherent with `level=3` and shared scope values.
- **Integration role:** Used by test conversion paths to emit cache type in capability output.
- **Risks:** Misclassification (e.g., Data/Instruction/Unified) changes guest capability semantics in tests.
- **Study notes:** Unified at L3 is a common topology pattern and likely part of expected baseline fixtures.

