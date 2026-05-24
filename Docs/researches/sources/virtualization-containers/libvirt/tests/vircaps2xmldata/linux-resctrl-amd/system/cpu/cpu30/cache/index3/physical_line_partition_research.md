# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/physical_line_partition

Source group: `group-030225-e6255787ed1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache line size from Linux sysfs test fixture.
- **Important value:** `64` (bytes), typical x86 cache line granularity.
- **Integration role:** Used by libvirt capability parsing tests when reconstructing cache geometry.
- **Risk/Study notes:** Must stay numerically consistent with `size`, `number_of_sets`, and `ways_of_associativity` in the same `index3` directory.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/id`
- **Purpose:** Cache instance identifier for this shared cache domain.
- **Important value:** `10`.
- **Integration role:** Helps distinguish this L3 from other cache objects in multi-CCX/CCD topologies.
- **Risk/Study notes:** Treat as opaque ID; do not assume stable semantic ordering beyond fixture context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3 cache).
- **Integration role:** Drives XML capability output that labels cache level.
- **Risk/Study notes:** Parser should handle integer-as-text sysfs format reliably.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/number_of_sets`
- **Purpose:** Encodes cache set count.
- **Important value:** `16384`.
- **Integration role:** Part of cache geometry reconstruction.
- **Risk/Study notes:** Cross-check with line size/associativity/partition: `16384 * 64 * 16 * 1 = 16 MiB`, matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/physical_line_partition`
- **Purpose:** Physical line partition factor from sysfs.
- **Important value:** `1`.
- **Integration role:** Included in geometry math and fidelity of capability modeling.
- **Risk/Study notes:** Non-`1` values are rare; parsers should still support them.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important value:** `28-31,60-63` (8 logical CPUs).
- **Integration role:** Used to map cache sharing domain to CPU topology in tests.
- **Risk/Study notes:** Range parsing must correctly handle comma-separated spans.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important value:** `f0000000,f0000000`.
- **Integration role:** Alternate machine-readable topology source alongside `shared_cpu_list`.
- **Risk/Study notes:** Hex mask parsing must preserve segment ordering/width; should remain consistent with `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/size`
- **Purpose:** Total cache capacity string from sysfs.
- **Important value:** `16384K` (16 MiB).
- **Integration role:** Directly emitted/validated in capability conversion tests.
- **Risk/Study notes:** Unit-suffixed parsing (`K`) is required; verify against derived geometry for fixture integrity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Integration role:** Affects how libvirt reports cache purpose (not instruction-only or data-only).
- **Risk/Study notes:** Treat as enum-like string from kernel sysfs contract.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value:** empty content.
- **Integration role:** Usually irrelevant for cache capability extraction; included for filesystem realism.
- **Risk/Study notes:** Test logic should tolerate empty files without failing parse.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity value.
- **Important value:** `16` (16-way associative).
- **Integration role:** Core geometry parameter for capability modeling.
- **Risk/Study notes:** Must be interpreted as integer; consistency with `size` and `number_of_sets` is a useful fixture sanity check.

