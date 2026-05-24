# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/physical_line_partition

Source group: `group-030196-a566db85cb4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for `cpu27/index2`.
- **Important value/config:** `64` (bytes per cache line).
- **Dependencies & integration role:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` during cache-topology parsing in `vircaps2xmldata` tests.
- **Risks & study notes:** If inconsistent with other geometry files, test data can become internally contradictory.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/id`
- **Purpose:** Fixture cache identifier from sysfs for this cache instance.
- **Important value/config:** `59`.
- **Dependencies & integration role:** Used as a stable cache-domain ID when correlating shared caches across CPUs.
- **Risks & study notes:** Parsers must treat this as an ID, not as cache `index` or level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important value/config:** `2` (L2).
- **Dependencies & integration role:** Drives placement of this cache in the generated capabilities hierarchy.
- **Risks & study notes:** Wrong level changes topology semantics (e.g., could be mistaken for L3/shared-last-level behavior).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/number_of_sets`
- **Purpose:** Fixture for cache set count.
- **Important value/config:** `2048`.
- **Dependencies & integration role:** Combines with line size and associativity to define cache geometry.
- **Risks & study notes:** Geometry consistency check: `2048 * 64 * 8 * 1 = 1,048,576` bytes, matching `1024K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/physical_line_partition`
- **Purpose:** Fixture for physical line partitioning.
- **Important value/config:** `1`.
- **Dependencies & integration role:** Part of sysfs cache geometry fields expected by parser logic.
- **Risks & study notes:** Non-`1` values are rarer; keeping this in fixtures helps ensure baseline handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value/config:** `27,59`.
- **Dependencies & integration role:** Cross-check companion `shared_cpu_map`; used to model cache-sharing domains in capabilities output.
- **Risks & study notes:** Parser must correctly handle comma-separated lists and avoid assuming contiguous ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value/config:** `08000000,08000000`.
- **Dependencies & integration role:** Machine-parseable counterpart to `shared_cpu_list`; validates cpumask parsing behavior.
- **Risks & study notes:** Bit ordering/word-splitting bugs are common in cpumask parsing; this multiword mask is useful for catching them.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/size`
- **Purpose:** Declares total cache size.
- **Important value/config:** `1024K` (1 MiB).
- **Dependencies & integration role:** Must align with geometry files; emitted into capability/cache descriptors.
- **Risks & study notes:** Unit parsing (`K`) must be consistent across parser paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value/config:** `Unified`.
- **Dependencies & integration role:** Affects how libvirt represents instruction/data sharing at this level.
- **Risks & study notes:** Misclassification (e.g., Data vs Instruction vs Unified) alters topology interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important value/config:** Empty file.
- **Dependencies & integration role:** Ensures test traversal tolerates present-but-empty sysfs nodes.
- **Risks & study notes:** Readers must not assume non-empty content for every file under `cache/index*`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index2/ways_of_associativity`
- **Purpose:** Fixture for cache associativity.
- **Important value/config:** `8` (8-way set associative).
- **Dependencies & integration role:** Completes geometry with sets/line size/partition; used in capability synthesis.
- **Risks & study notes:** Numeric parsing errors here can silently distort derived cache characteristics.

