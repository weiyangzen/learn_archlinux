# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/physical_line_partition

Source group: `group-030258-25c57e277dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu35` cache `index1`.
- **Important symbol/config:** `64` bytes per cache line.
- **Dependencies/integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` when libvirt test code reconstructs cache geometry for capabilities XML.
- **Risks:** Unit assumptions (bytes) must stay consistent; parser bugs here can misreport cache sizing.
- **Study note:** Combined geometry is internally consistent with the other files for this index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/id`
- **Purpose:** Cache identifier fixture for this sysfs cache entry.
- **Important symbol/config:** `3` (kernel-exposed cache ID, not cache level).
- **Dependencies/integration:** Used to preserve stable cache identity when serializing capabilities.
- **Risks:** Confusing `id` with `index` or `level` can cause wrong grouping logic.
- **Study note:** Treat as opaque identifier value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies/integration:** Interpreted together with `type` to represent L1 instruction cache in generated XML.
- **Risks:** Level/type mismatches would produce invalid CPU cache topology output.
- **Study note:** `level=1` + `type=Instruction` is the key classification pair.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/number_of_sets`
- **Purpose:** Fixture for set count in cache geometry.
- **Important symbol/config:** `64` sets.
- **Dependencies/integration:** Used with line size, partitions, and associativity to validate/derive total cache size.
- **Risks:** Wrong numeric parsing can break size reconciliation logic.
- **Study note:** Works with other geometry fields to match `32K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/physical_line_partition`
- **Purpose:** Captures partition factor for cache line allocation in sysfs model.
- **Important symbol/config:** `1` partition.
- **Dependencies/integration:** Multiplier in standard cache size formula.
- **Risks:** Ignoring this field can be harmless here (`1`) but unsafe for platforms where it differs.
- **Study note:** Neutral value in this fixture, but structurally important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `3,35` (cache shared by logical CPUs 3 and 35).
- **Dependencies/integration:** Helps libvirt tests verify cache sharing/topology relationships.
- **Risks:** Parser must correctly handle comma-separated CPU lists/ranges.
- **Study note:** Indicates this L1I is not per-single-thread in this synthetic snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask representation of shared CPUs for the same scope as `shared_cpu_list`.
- **Important symbol/config:** `00000008,00000008`.
- **Dependencies/integration:** Cross-check field for CPU affinity/share parsing (mask vs list forms).
- **Risks:** Endianness/chunk-order interpretation mistakes can map to wrong CPUs.
- **Study note:** Should remain semantically aligned with `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important symbol/config:** `32K`.
- **Dependencies/integration:** Compared against computed geometry and emitted into capabilities output.
- **Risks:** String-unit parsing (`K`) needs careful normalization.
- **Study note:** Matches computed size: `64 sets * 64B * 1 * 8 ways = 32768B`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/type`
- **Purpose:** Cache type classification for this entry.
- **Important symbol/config:** `Instruction`.
- **Dependencies/integration:** Combined with `level` to identify this as L1I in test-generated host capabilities.
- **Risks:** Case-sensitive parsing or enum mapping issues can misclassify cache.
- **Study note:** Distinguishes this from data/unified cache entries at other indexes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture tree.
- **Important symbol/config:** Empty content.
- **Dependencies/integration:** Presence mirrors real sysfs layout even when value is unused.
- **Risks:** Test code that assumes non-empty text may fail on realistic empty files.
- **Study note:** Good edge case for “file exists but has no payload”.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index1/ways_of_associativity`
- **Purpose:** Associativity field for cache geometry.
- **Important symbol/config:** `8` ways.
- **Dependencies/integration:** Critical multiplicand in size/shape reconstruction.
- **Risks:** Misreading as string or signed sentinel can break topology math.
- **Study note:** Completes a coherent L1I geometry with `size=32K`, `sets=64`, `line=64`, `partition=1`.

