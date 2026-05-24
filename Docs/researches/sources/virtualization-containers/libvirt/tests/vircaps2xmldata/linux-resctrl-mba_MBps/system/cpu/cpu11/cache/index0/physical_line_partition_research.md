# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/physical_line_partition

Source group: `group-030550-a95624e1b4e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size at `cpu11/cache/index0`.
- **Important value:** `64` bytes (standard x86 cache line).
- **Dependencies:** Linux sysfs cache ABI (`.../cache/index*/coherency_line_size`).
- **Integration role:** Parsed by libvirt capability test logic when reconstructing host cache topology.
- **Risks / study notes:** Unit mismatch bugs (bytes vs bits) would distort derived cache calculations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/id`
- **Purpose:** Stable cache instance identifier in the fixture.
- **Important value:** `74`.
- **Dependencies:** Kernel-provided cache ID exposure.
- **Integration role:** Helps correlate shared cache objects across CPUs in topology parsing.
- **Risks / study notes:** IDs are platform-specific; tests must avoid assuming global meaning beyond correlation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/level`
- **Purpose:** Cache hierarchy level metadata.
- **Important value:** `1` (L1 cache).
- **Dependencies:** sysfs `level` semantics.
- **Integration role:** Used to classify cache into L1/L2/L3 in generated capabilities XML.
- **Risks / study notes:** Misread level causes incorrect topology nesting and potential scheduling assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/number_of_sets`
- **Purpose:** Cache geometry component.
- **Important value:** `64` sets.
- **Dependencies:** sysfs cache geometry fields.
- **Integration role:** Combined with line size and associativity for cache size consistency checks.
- **Risks / study notes:** Parser must treat as integer; overflow/format errors can break geometry-derived validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/physical_line_partition`
- **Purpose:** Physical line partition count for cache geometry.
- **Important value:** `1`.
- **Dependencies:** Linux cache sysfs ABI.
- **Integration role:** Part of formula: `size ~= sets * line_size * ways * partitions`.
- **Risks / study notes:** Often `1`; code should still support non-1 values for other architectures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Important value:** `11,35`.
- **Dependencies:** CPU topology/hyperthread layout from kernel.
- **Integration role:** Indicates this L1D is shared by logical siblings (likely SMT pair), relevant to cache grouping.
- **Risks / study notes:** Must parse list/ranges robustly; topology assumptions differ across systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/shared_cpu_map`
- **Purpose:** Hex cpumask representation of cache-sharing CPUs.
- **Important value:** `0008,00000800` (mask form corresponding to CPUs 11 and 35).
- **Dependencies:** Kernel cpumask text formatting.
- **Integration role:** Alternative machine-readable sharing data used by some parsers/tests.
- **Risks / study notes:** Endianness/group formatting can be misinterpreted; list/map consistency should be validated.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/size`
- **Purpose:** Declared cache capacity.
- **Important value:** `48K` (L1 data cache size).
- **Dependencies:** sysfs `size` string format with unit suffix.
- **Integration role:** Feeds capabilities XML cache size fields and cache model reporting.
- **Risks / study notes:** Requires unit parsing (`K`); geometry cross-check here is consistent (`64*64*12=49152` bytes).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/type`
- **Purpose:** Cache function classification.
- **Important value:** `Data` (L1D, not instruction/unified).
- **Dependencies:** sysfs cache `type` enum text.
- **Integration role:** Affects XML cache type output and downstream feature interpretation.
- **Risks / study notes:** Case/string matching must handle known values (`Data`, `Instruction`, `Unified`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in captured sysfs tree.
- **Important value:** empty.
- **Dependencies:** sysfs file presence, even when no content captured.
- **Integration role:** Mostly structural completeness of test fixture.
- **Risks / study notes:** Parsers should tolerate empty optional files without failing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important value:** `12` ways.
- **Dependencies:** sysfs cache geometry ABI.
- **Integration role:** Used with sets/line size/partition to represent L1D structure in capability processing.
- **Risks / study notes:** Non-power-of-two associativity is valid on some CPUs; code must not enforce power-of-two assumptions.

