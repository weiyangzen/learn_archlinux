# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/shared_cpu_list

Source group: `group-030911-a7365241868c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/id`
- **Purpose:** Test fixture value for sysfs cache `id` at `cpu10/cache/index3`.
- **Important symbol/config:** `1` (cache instance identifier as exposed by kernel sysfs).
- **Dependencies:** Interpreted together with sibling cache files (`level`, `type`, `size`, shared CPU metadata).
- **Integration role:** Helps libvirt test logic group/identify cache objects when converting capabilities to XML.
- **Risks:** If `id` disagrees with other CPUs’ cache topology data, tests may encode impossible cache grouping.
- **Study notes:** Treat as opaque numeric identifier; meaning comes from cross-file consistency, not this file alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this cache index.
- **Important symbol/config:** `3` (L3 / last-level cache on most x86 topologies).
- **Dependencies:** Must align with `type`, `size`, and shared CPU scope to represent realistic LLC topology.
- **Integration role:** Used by capability parsing code to emit cache-level metadata in generated XML.
- **Risks:** Wrong level would misclassify cache (e.g., L2 vs L3), affecting scheduler/resctrl-related test expectations.
- **Study notes:** `index3` name is not the level; this file is authoritative for hierarchy level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU set sharing this cache.
- **Important symbol/config:** `6-11` (CPUs sharing this cache with CPU10).
- **Dependencies:** Should match `shared_cpu_map` bitmask exactly.
- **Integration role:** Lets tests validate CPU affinity/cache-sharing relationships in parsed host capabilities.
- **Risks:** Range/list parsing bugs or mismatch with map can cause false topology in XML output.
- **Study notes:** Inclusive range notation; useful for quick sanity checks against map (`fc0`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/shared_cpu_map`
- **Purpose:** Hex bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `fc0` (binary bits for CPUs 6–11 set).
- **Dependencies:** Alternate encoding of `shared_cpu_list`; parser must support both forms.
- **Integration role:** Exercises bitmask parsing path in libvirt capability/resctrl topology handling.
- **Risks:** Endianness/bit-order assumptions can break CPU set interpretation.
- **Study notes:** Cross-check: `fc0` corresponds to `6-11`, indicating fixture internal consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/size`
- **Purpose:** Cache capacity string from sysfs fixture.
- **Important symbol/config:** `15360K` (15 MiB-equivalent in KiB units as kernel-style string).
- **Dependencies:** Must be parsed with unit suffix handling; meaningful with `level=3` and shared scope.
- **Integration role:** Feeds XML cache size fields during vircaps-to-XML test conversion.
- **Risks:** Unit parsing/normalization errors (`K` vs KiB assumptions) can skew expected XML values.
- **Study notes:** Keep raw string fidelity in fixtures; conversion policy belongs to parser logic under test.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index3/type`
- **Purpose:** Cache type classification for this cache entry.
- **Important symbol/config:** `Unified` (combined instruction+data cache).
- **Dependencies:** Interpreted alongside `level` and `size` to describe full cache characteristics.
- **Integration role:** Drives emitted cache-type attributes in capability XML and related assertions.
- **Risks:** Type mismatches (`Data`/`Instruction`/`Unified`) can alter topology semantics and break test intent.
- **Study notes:** For L3 fixtures, `Unified` is typical; consistency with other CPUs in same shared set is important.

