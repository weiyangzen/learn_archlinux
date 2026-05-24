# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/physical_line_partition

Source group: `group-030141-88ee73ce2b5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of CPU2 `index3` cache.
- **Important config/symbols:** `64` bytes line size.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Feeds libvirt `vircaps2xml` test parsing of cache topology/capabilities.
- **Risks:** Unit mismatch bugs (bytes vs bits) can corrupt computed cache sizes.
- **Study notes:** Typical x86 cache line; useful baseline when validating parser assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/id`
- **Purpose:** Cache ID fixture for this cache instance.
- **Important config/symbols:** `0`.
- **Dependencies:** Interpreted alongside `level` and sharing metadata to group logical CPUs by cache.
- **Integration role:** Helps test stable cache identity mapping in generated capabilities XML.
- **Risks:** Treating ID as globally unique across levels/packages may be incorrect.
- **Study notes:** Low/non-unique IDs are common in sysfs; grouping logic should not rely on ID alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for `index3`.
- **Important config/symbols:** `3` (L3/LLC).
- **Dependencies:** Correlates with `type=Unified` and `shared_cpu_list/map` for LLC modeling.
- **Integration role:** Drives XML cache-level classification and resctrl-related capability context.
- **Risks:** Off-by-one or index-vs-level confusion during parsing.
- **Study notes:** `index3` filename does not itself guarantee level; parser must trust `level` file.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/number_of_sets`
- **Purpose:** Provides number of cache sets for geometry.
- **Important config/symbols:** `16384`.
- **Dependencies:** Combined with line size and associativity for size verification.
- **Integration role:** Supports detailed cache description in capability output.
- **Risks:** Integer parsing/overflow issues in derived size calculations.
- **Study notes:** `16384 sets * 64B * 16 ways = 16 MiB`, matching `size=16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partitioning multiplier fixture.
- **Important config/symbols:** `1`.
- **Dependencies:** Part of Linux cache geometry model with sets/ways/line size.
- **Integration role:** Ensures parser handles presence of this field even when neutral (`1`).
- **Risks:** Ignoring non-1 values in other fixtures could underreport cache partition behavior.
- **Study notes:** Here it has no scaling effect, simplifying expected output.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important config/symbols:** `0-3,32-35`.
- **Dependencies:** Cross-checks with `shared_cpu_map`; tied to host CPU topology fixture.
- **Integration role:** Critical for cache-sharing domain generation in capabilities XML.
- **Risks:** Parser bugs around comma/range expansion can misassign cache-sharing groups.
- **Study notes:** Indicates an LLC shared across 8 logical CPUs (likely SMT pairs across 4 cores).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important config/symbols:** `0000000f,0000000f`.
- **Dependencies:** Should represent same set as `shared_cpu_list`.
- **Integration role:** Tests parser support for kernel bitmask format, not just list format.
- **Risks:** Endianness/segment-order interpretation mistakes can invert CPU mapping.
- **Study notes:** Valuable for validating consistency checks between map and list representations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/size`
- **Purpose:** Cache capacity fixture.
- **Important config/symbols:** `16384K` (16 MiB).
- **Dependencies:** Should align with computed geometry from sets/ways/line size.
- **Integration role:** User-visible capacity field in generated capabilities.
- **Risks:** Parsing `K` suffix ambiguities (KiB vs KB) can introduce subtle mismatch.
- **Study notes:** Internal consistency with other geometry files strengthens fixture reliability.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/type`
- **Purpose:** Cache type classification fixture.
- **Important config/symbols:** `Unified`.
- **Dependencies:** Interacts with `level=3` to describe LLC behavior.
- **Integration role:** Ensures XML output uses correct cache type enum/string.
- **Risks:** Case-sensitive parsing or enum mapping errors could misclassify cache type.
- **Study notes:** Unified L3 is expected on modern AMD systems in many configurations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Important config/symbols:** Empty content.
- **Dependencies:** None functionally in this snippet unless parser probes optional files.
- **Integration role:** Verifies parser tolerance of present-but-empty sysfs files.
- **Risks:** Code assuming non-empty content may fail or emit noisy warnings.
- **Study notes:** Good negative/edge-case signal for robust file-reading logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity fixture.
- **Important config/symbols:** `16` ways.
- **Dependencies:** Part of cache geometry with sets and line size.
- **Integration role:** Supports detailed cache capability emission and consistency checks.
- **Risks:** Treating special values (e.g., fully associative markers in other systems) as plain integers can break portability.
- **Study notes:** Together with other fields confirms a 16 MiB, 16-way L3 representation for this fixture.

