# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/physical_line_partition

Source group: `group-030637-30a7f891413a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/coherency_line_size`
- **Purpose:** Sysfs fixture value for cache line size at `cpu22/index3` (L3).
- **Important value:** `64` bytes.
- **Dependencies/Integration:** Consumed by libvirt capability parsing tests (`vircaps2xml`) to model cache geometry.
- **Risks/Study notes:** Units are implicit bytes; parser must not treat as KiB. Should align with `number_of_sets * ways * partition * line_size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/id`
- **Purpose:** Cache instance identifier in sysfs.
- **Important value:** `0`.
- **Dependencies/Integration:** Helps identify shared last-level cache object across CPUs in topology reconstruction.
- **Risks/Study notes:** Low-cardinality IDs can be reused per socket/package context; avoid assuming global uniqueness beyond kernel semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/level`
- **Purpose:** Cache hierarchy level marker.
- **Important value:** `3` (L3 cache).
- **Dependencies/Integration:** Used with `type`, `size`, sharing mask/list for LLC detection and resctrl capability modeling.
- **Risks/Study notes:** Tests may break if code hardcodes level assumptions for non-x86 or unusual topologies.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important value:** `32768` sets.
- **Dependencies/Integration:** Combined with line size, associativity, and partition count to validate total cache size.
- **Risks/Study notes:** Numeric parsing must handle large integers safely.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/physical_line_partition`
- **Purpose:** Number of physical partitions per cache line.
- **Important value:** `1`.
- **Dependencies/Integration:** Part of cache size formula from sysfs metadata.
- **Risks/Study notes:** Often `1`; code should still support non-`1` systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value:** Even CPUs `0..46`.
- **Dependencies/Integration:** Topology sharing input for libvirt’s CPU/cache relationship mapping.
- **Risks/Study notes:** Non-contiguous list; parser must correctly handle comma-separated sparse sets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `5555,55555555` (hex cpumask pattern).
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; both should resolve to same CPU set.
- **Risks/Study notes:** Endianness/chunk ordering and hex parsing are common pitfalls; consistency check vs `shared_cpu_list` is important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/size`
- **Purpose:** Reported cache capacity.
- **Important value:** `30720K` (30 MiB).
- **Dependencies/Integration:** Directly exported to capability XML; should match computed geometry.
- **Risks/Study notes:** Suffix `K` is KiB-style in sysfs conventions; avoid decimal-kilobyte interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/type`
- **Purpose:** Cache type classifier.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Distinguishes unified vs instruction/data caches in generated capabilities.
- **Risks/Study notes:** Must be treated as enum-like string; case-sensitive handling may matter in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata.
- **Important value:** Empty content.
- **Dependencies/Integration:** Usually ignored for capability math/topology in this fixture.
- **Risks/Study notes:** Parser should tolerate empty files without error.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index3/ways_of_associativity`
- **Purpose:** Associativity parameter of cache geometry.
- **Important value:** `15` ways.
- **Dependencies/Integration:** Used with sets/line/partition to derive cache size; here it is internally consistent with `30720K`.
- **Risks/Study notes:** Non-power-of-two associativity can expose assumptions in downstream logic; keep parsing generic.

