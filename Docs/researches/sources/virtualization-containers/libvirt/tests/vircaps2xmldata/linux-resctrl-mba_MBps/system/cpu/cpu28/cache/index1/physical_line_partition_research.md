# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/physical_line_partition

Source group: `group-030677-e0598467995a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache metadata for CPU28 `index1`.
- **Important config:** `64` bytes cache line size.
- **Dependencies:** Parsed with sibling cache files under the same `index1` directory.
- **Integration role:** Contributes to libvirt capability/test synthesis of cache topology and sizing math.
- **Risks:** If inconsistent with `size/sets/ways`, tests may validate unrealistic cache geometry.
- **Study note:** `64B` is typical x86 line size and usually assumed by tooling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/id`
- **Purpose:** Stable cache ID fixture.
- **Important config:** `4`.
- **Dependencies:** Correlates with per-CPU/per-index cache entries across sibling CPUs.
- **Integration role:** Helps represent shared cache identity in generated capabilities.
- **Risks:** Mismatched IDs across shared CPUs can break cache-sharing expectations in tests.
- **Study note:** In sysfs, ID is not “level”; it is a cache-instance identifier.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/level`
- **Purpose:** Cache hierarchy level fixture.
- **Important config:** `1` (L1).
- **Dependencies:** Interpreted together with `type` (`Instruction`) and `size`.
- **Integration role:** Drives capability output describing cache hierarchy.
- **Risks:** Wrong level can misclassify caches and produce incorrect XML topology.
- **Study note:** L1I and L1D are separate entries in Linux cache sysfs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/number_of_sets`
- **Purpose:** Cache geometry fixture field.
- **Important config:** `64` sets.
- **Dependencies:** Must align with `ways_of_associativity`, `coherency_line_size`, and `size`.
- **Integration role:** Enables validation/derivation of effective cache capacity.
- **Risks:** Geometry inconsistency can signal corrupted fixture or parser bugs.
- **Study note:** `sets * ways * line_size` should match `size` (here 64*8*64 = 32768 bytes = 32K).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/physical_line_partition`
- **Purpose:** Sysfs cache partitioning parameter fixture.
- **Important config:** `1`.
- **Dependencies:** Used with other geometry files when parsers consume full cache attributes.
- **Integration role:** Preserves fidelity with Linux cacheinfo fields even if not heavily used.
- **Risks:** Often ignored; parser regressions may go unnoticed if tests don’t assert it.
- **Study note:** Value `1` is common (no extra physical partition factor).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable sharing mask fixture.
- **Important config:** `4,28`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Defines that this L1I is shared by CPUs 4 and 28 (likely SMT siblings).
- **Risks:** Divergence from map format may expose parser edge cases or broken fixture coherence.
- **Study note:** This is key for topology-aware capabilities and pinning logic tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/shared_cpu_map`
- **Purpose:** Hex bitmap form of shared CPUs.
- **Important config:** `0000,10000010`.
- **Dependencies:** Must represent the same CPU set as `shared_cpu_list`.
- **Integration role:** Exercises parser handling of Linux bitmap-style CPU masks.
- **Risks:** Endianness/format interpretation errors are common in bitmap parsing.
- **Study note:** Keep list/map pair synchronized during fixture updates.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/size`
- **Purpose:** Cache capacity fixture.
- **Important config:** `32K`.
- **Dependencies:** Should match derived geometry from sets/ways/line size.
- **Integration role:** Populates cache size fields in generated capabilities XML.
- **Risks:** Unit parsing (`K`) errors can silently distort reported capabilities.
- **Study note:** Here size is internally consistent with other geometry files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/type`
- **Purpose:** Cache kind fixture.
- **Important config:** `Instruction`.
- **Dependencies:** Combined with `level=1` to model L1 instruction cache.
- **Integration role:** Ensures capability generation distinguishes I-cache vs D-cache/unified cache.
- **Risks:** Mis-typed value can collapse cache classes in output.
- **Study note:** Linux emits canonical strings (`Data`, `Instruction`, `Unified`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important config:** Empty file.
- **Dependencies:** None functionally, but present for filesystem realism.
- **Integration role:** Verifies parsers tolerate empty/non-essential sysfs entries.
- **Risks:** Parsers that assume non-empty content could fail unexpectedly.
- **Study note:** Empty `uevent` in test fixtures is usually intentional noise preservation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index1/ways_of_associativity`
- **Purpose:** Associativity fixture value.
- **Important config:** `8` ways.
- **Dependencies:** Couples with sets/line size/size for cache geometry consistency.
- **Integration role:** Supports realistic cache characterization in vircaps2xml test data.
- **Risks:** Incorrect associativity can invalidate topology assumptions or size checks.
- **Study note:** With current values, fixture models a conventional 32K 8-way L1I cache.

