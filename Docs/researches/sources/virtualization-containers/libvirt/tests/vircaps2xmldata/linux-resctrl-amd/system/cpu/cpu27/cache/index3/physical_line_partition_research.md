# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/physical_line_partition

Source group: `group-030197-cf6accdec9d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache coherency line size for CPU27 in a sysfs-like test fixture.
- **Key value:** `64` (bytes), a core cache geometry input.
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache sizing logic in `vircaps2xml` tests.
- **Risks/Study notes:** Unit mismatches (bytes vs KiB) can break derived-size checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/id`
- **Purpose:** Provides cache ID for this cache instance.
- **Key value:** `14`.
- **Dependencies/Integration:** Helps distinguish/cache-group cache objects when multiple CPUs expose shared caches.
- **Risks/Study notes:** Treat as kernel-exposed identifier, not necessarily globally stable across machines/boots.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/level`
- **Purpose:** Indicates cache hierarchy level.
- **Key value:** `3` (L3).
- **Dependencies/Integration:** Drives capability mapping (e.g., LLC semantics) in topology/resctrl-related parsing.
- **Risks/Study notes:** Misreading level would misclassify cache and break higher-level capability XML expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/number_of_sets`
- **Purpose:** Defines cache set count.
- **Key value:** `16384`.
- **Dependencies/Integration:** Combined with line size and associativity to validate `size`.
- **Risks/Study notes:** Large integer parsing must be exact; overflow/format bugs would corrupt geometry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/physical_line_partition`
- **Purpose:** Encodes physical line partition factor from sysfs.
- **Key value:** `1`.
- **Dependencies/Integration:** Part of standard Linux cache-size derivation formula.
- **Risks/Study notes:** Often `1`, so parser paths for non-1 values may be under-tested elsewhere.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this L3 cache.
- **Key value:** `24-27,56-59`.
- **Dependencies/Integration:** Cross-checks cache-sharing topology across sibling threads/cores in capability generation.
- **Risks/Study notes:** Range-list parsing is error-prone (commas, spans, ordering).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for the same cache.
- **Key value:** `0f000000,0f000000`.
- **Dependencies/Integration:** Should represent the same scope as `shared_cpu_list`; useful for parser consistency tests.
- **Risks/Study notes:** Endianness/chunk ordering and mask-width assumptions are common failure points.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/size`
- **Purpose:** Declares cache capacity string.
- **Key value:** `16384K` (16 MiB).
- **Dependencies/Integration:** Should match derived geometry: `16384 sets * 64 B * 16 ways * 1 = 16,777,216 B = 16384K`.
- **Risks/Study notes:** String parsing (`K` suffix) and decimal/binary interpretation must match test expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/type`
- **Purpose:** Indicates cache type.
- **Key value:** `Unified`.
- **Dependencies/Integration:** Affects capability classification versus `Data`/`Instruction` cache types.
- **Risks/Study notes:** Incorrect enum mapping can cause XML schema/value mismatches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent payload.
- **Key value:** empty content.
- **Dependencies/Integration:** Confirms parser/test behavior when optional sysfs files are present but blank.
- **Risks/Study notes:** Code that assumes non-empty text may fail; good edge-case fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index3/ways_of_associativity`
- **Purpose:** Defines cache associativity.
- **Key value:** `16`.
- **Dependencies/Integration:** Critical geometry parameter used with sets/line size for derived capacity checks.
- **Risks/Study notes:** Must be parsed as integer, not symbolic text (some systems expose special values in other contexts).

