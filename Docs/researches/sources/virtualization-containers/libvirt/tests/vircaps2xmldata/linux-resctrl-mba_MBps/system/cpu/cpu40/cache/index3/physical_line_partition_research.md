# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/physical_line_partition

Source group: `group-030777-6d41c9d47308`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu40` `index3` (L3) in a libvirt capability-conversion test.
- **Important value/config:** `64` bytes line size.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps `vircaps2xml` logic reconstruct cache geometry and validate expected XML output.
- **Risks/study notes:** Parser must treat this as numeric bytes; unit mistakes would break cache-size consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/id`
- **Purpose:** Cache ID fixture for this cache instance.
- **Important value/config:** `0`.
- **Dependencies:** Correlates with other cache metadata files under the same `index3` directory.
- **Integration role:** Supports stable identification/grouping of shared cache objects in topology export.
- **Risks/study notes:** ID semantics can vary by kernel/platform; tests rely on this exact fixture value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/level`
- **Purpose:** Cache hierarchy level fixture.
- **Important value/config:** `3` (L3).
- **Dependencies:** Should align with `type=Unified` and large shared CPU mask/list.
- **Integration role:** Drives XML classification of cache level in host capabilities.
- **Risks/study notes:** If treated as string label instead of integer level, sorting/formatting bugs are possible.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/number_of_sets`
- **Purpose:** Set count fixture for cache geometry.
- **Important value/config:** `32768`.
- **Dependencies:** Combines with line size, partition, and associativity to match reported `size`.
- **Integration role:** Enables deterministic cache-capacity derivation in tests.
- **Risks/study notes:** Large integer parsing must be robust; overflow risk in narrow integer paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/physical_line_partition`
- **Purpose:** Physical line partitioning factor fixture.
- **Important value/config:** `1`.
- **Dependencies:** Multiplier in cache-size formula.
- **Integration role:** Part of full cache geometry used by capability converters.
- **Risks/study notes:** Often `1`; code paths should still preserve general handling for non-1 values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value/config:** `0,2,4,...,46` (24 CPUs, even-numbered).
- **Dependencies:** Must be consistent with `shared_cpu_map`.
- **Integration role:** Tests topology/shared-cache relationships used in NUMA/cache reporting.
- **Risks/study notes:** List format parsing (commas/ranges) is fragile if parser assumptions are narrow; this sample uses explicit comma-separated IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value/config:** `5555,55555555`.
- **Dependencies:** Alternative representation of `shared_cpu_list`; both should decode equivalently.
- **Integration role:** Exercises bitmap parsing code paths in capability discovery.
- **Risks/study notes:** Endianness/chunk-order interpretation is a common source of bugs in cpumap parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/size`
- **Purpose:** Reported cache size fixture.
- **Important value/config:** `30720K`.
- **Dependencies:** Matches geometry: `32768 * 64 * 1 * 15 = 31,457,280 bytes` (`30720 KiB`).
- **Integration role:** Validates that emitted XML size fields align with sysfs input.
- **Risks/study notes:** Units are `K` in sysfs-style notation; parser must avoid SI-vs-binary ambiguity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/type`
- **Purpose:** Cache type fixture.
- **Important value/config:** `Unified`.
- **Dependencies:** Interacts with level/type mapping in capability XML schema.
- **Integration role:** Distinguishes unified vs instruction/data cache representations.
- **Risks/study notes:** Case-sensitive string handling may matter; keep normalization rules explicit.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture tree.
- **Important value/config:** Empty file.
- **Dependencies:** None functionally for cache geometry.
- **Integration role:** Preserves realistic sysfs directory completeness for test walkers.
- **Risks/study notes:** Code should tolerate empty optional files without warnings/failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important value/config:** `15` ways.
- **Dependencies:** With sets/line/partition, explains `size=30720K`.
- **Integration role:** Ensures converter includes/uses associativity when modeling cache.
- **Risks/study notes:** Non-power-of-two associativity is valid; avoid assumptions that ways must be 2^n.

