# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/shared_cpu_list

Source group: `group-030916-70b550e91c3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/id`
- **Purpose:** Fixture value for cache ID in a mocked Linux sysfs CPU cache topology.
- **Important symbols/configuration:** `13` (cache identifier for `cpu11/cache/index2`).
- **Dependencies:** Interpreted together with sibling files in `index2` (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps libvirt test logic map cache instances and avoid collapsing distinct cache objects.
- **Risks:** If ID is inconsistent with sibling topology fields, tests may validate unrealistic cache grouping.
- **Study notes:** Compare with IDs from other CPUs/indexes in the same fixture tree to understand sharing/uniqueness expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/level`
- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Important symbols/configuration:** `2` (L2).
- **Dependencies:** Must align with `size`, `type`, and sharing fields for a coherent L2 model.
- **Integration role:** Drives capability-to-XML output that labels cache level correctly in tests.
- **Risks:** Wrong level can misclassify cache in generated XML and hide parser/formatter regressions.
- **Study notes:** Validate whether other `index*` entries under `cpu11/cache/` reflect expected L1/L2/L3 pattern.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache instance.
- **Important symbols/configuration:** `11` (only CPU 11 listed).
- **Dependencies:** Should match `shared_cpu_map` bitmask and cache ID sharing behavior across CPUs.
- **Integration role:** Used by tests that consume sysfs-like topology to verify share-domain parsing.
- **Risks:** Mismatch with map or cross-CPU fixtures can produce false positives/negatives in topology tests.
- **Study notes:** Single-CPU sharing suggests private cache behavior in fixture (often L2-private), but confirm via other CPU entries.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbols/configuration:** `800` (hex-style sysfs mask text; indicates one CPU bit set).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list` (`11`).
- **Integration role:** Exercises parser paths that read map format instead of list format.
- **Risks:** Encoding/endianness/format assumptions can break if parser expects commas or wider masks.
- **Study notes:** Check parser normalization rules in libvirt tests for map strings with/without delimiters.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/size`
- **Purpose:** Provides cache capacity string for this topology node.
- **Important symbols/configuration:** `256K`.
- **Dependencies:** Interacts with `level=2` and `type=Unified` to model an L2 unified cache entry.
- **Integration role:** Validates size parsing/unit handling in capability extraction and XML serialization.
- **Risks:** Unit parsing bugs (`K` vs KiB semantics) can cause subtle numeric mismatches in expected output.
- **Study notes:** Verify how libvirt normalizes sysfs size strings internally and in expected XML fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index2/type`
- **Purpose:** Declares cache type classification.
- **Important symbols/configuration:** `Unified`.
- **Dependencies:** Should be consistent with level/size and with any data/instruction cache entries at same CPU.
- **Integration role:** Ensures test coverage for type mapping into vircaps XML cache descriptors.
- **Risks:** Type vocabulary drift (`Unified` casing/spelling) can break strict string comparisons.
- **Study notes:** Review whether test harness treats type values case-sensitively and whether alternatives (`Data`, `Instruction`) are also covered.

