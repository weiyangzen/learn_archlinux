# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/physical_line_partition

Source group: `group-030455-60a7149d33a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu60`’s `index2` cache node in the sysfs fixture.
- **Key value:** `64` bytes; fundamental for cache geometry and capacity checks.
- **Dependencies/Integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate total cache size in capability conversion tests.
- **Risks/Study notes:** Unit assumptions matter (bytes); parser bugs around integer parsing would skew derived cache metrics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Key value:** `40`; likely a topology identifier shared by CPUs that see the same cache.
- **Dependencies/Integration:** Used alongside `shared_cpu_list/map` to model shared-cache relationships.
- **Risks/Study notes:** ID meaning is kernel/topology-dependent; tests should avoid assuming global ordering semantics beyond identity matching.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Key value:** `2` (L2).
- **Dependencies/Integration:** Drives libvirt capability XML placement/classification for cache level reporting.
- **Risks/Study notes:** Mislabeling level can cause wrong topology export even if all other geometry values are correct.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/number_of_sets`
- **Purpose:** Stores set count for this cache.
- **Key value:** `2048`.
- **Dependencies/Integration:** Participates in size derivation: `sets * line_size * associativity * partitions`.
- **Risks/Study notes:** Large integer parsing and overflow safety should be verified in conversion logic (especially on narrower types).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/physical_line_partition`
- **Purpose:** Provides physical line partition factor.
- **Key value:** `1`.
- **Dependencies/Integration:** Multiplier in effective capacity formula and cache descriptor completeness.
- **Risks/Study notes:** Often constant, so parser paths for non-1 values may be under-tested.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Key value:** `28,60`.
- **Dependencies/Integration:** Correlates with `shared_cpu_map`; used to infer shared cache domain (likely SMT/core pairing).
- **Risks/Study notes:** Range/list parsing edge cases (`1-3,8`) are common; this fixture only covers simple comma form.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key value:** `10000000,10000000`.
- **Dependencies/Integration:** Machine-parseable topology signal that should agree with `shared_cpu_list`.
- **Risks/Study notes:** Bit ordering/chunk ordering is easy to misinterpret; cross-check against list form is essential in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/size`
- **Purpose:** Kernel-reported cache size string.
- **Key value:** `1024K` (1 MiB).
- **Dependencies/Integration:** Should match computed geometry (`2048 * 64 * 8 * 1 = 1,048,576 bytes`).
- **Risks/Study notes:** String-unit parsing (`K`, `M`) can diverge from binary/decimal assumptions; verify normalization in XML output logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/type`
- **Purpose:** Indicates cache functional type.
- **Key value:** `Unified` (instruction + data).
- **Dependencies/Integration:** Affects how cache is described in capabilities and guest-visible topology reporting.
- **Risks/Study notes:** Enum handling should tolerate kernel spelling variants while preserving canonical XML mapping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs snapshot.
- **Key value:** empty content.
- **Dependencies/Integration:** Usually non-critical for cache geometry; presence of empty file tests robustness to missing optional metadata.
- **Risks/Study notes:** Parsers must treat empty as valid/ignorable, not as hard failure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index2/ways_of_associativity`
- **Purpose:** Captures cache associativity.
- **Key value:** `8` ways.
- **Dependencies/Integration:** Combined with `sets` and `line_size` for capacity/topology consistency checks.
- **Risks/Study notes:** Associativity may be reported differently on some platforms (including special values); test coverage may need non-standard cases.

