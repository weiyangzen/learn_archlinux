# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/physical_line_partition

Source group: `group-030748-e151f49b2649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/coherency_line_size`
- **Purpose:** Sysfs cache attribute for CPU37 `index2` line size.
- **Important config:** `64` (bytes), typical cache line granularity.
- **Dependencies:** Parsed alongside cache geometry files (`size`, `number_of_sets`, `ways_of_associativity`).
- **Integration role:** Input to libvirt test fixture for host capability/cache topology translation.
- **Risks:** Unit assumptions (bytes) must stay explicit; parser bugs can mis-handle whitespace/newlines.
- **Study notes:** Useful for validating cache math and alignment-sensitive feature reporting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/id`
- **Purpose:** Cache instance identifier for this cache index.
- **Important config:** `72`.
- **Dependencies:** Correlates with kernel sysfs cacheinfo model, not necessarily stable across machines.
- **Integration role:** Helps distinguish shared cache objects during capability generation.
- **Risks:** Treating `id` as globally stable across boots/hardware can cause brittle tests.
- **Study notes:** Prefer using as local fixture metadata, not a portable hardware identity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/level`
- **Purpose:** Cache hierarchy level indicator.
- **Important config:** `2` (L2).
- **Dependencies:** Interpreted with `type` and sharing data to build cache topology.
- **Integration role:** Ensures generated capabilities place this cache at correct hierarchy depth.
- **Risks:** Mislabeling level would distort guest scheduling/topology decisions derived from capabilities.
- **Study notes:** `index2` is not guaranteed to mean L2 universally; `level` is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter (set count).
- **Important config:** `2048`.
- **Dependencies:** Used with line size, ways, and partitions for capacity consistency checks.
- **Integration role:** Supports accurate reconstruction/validation of cache size and structure.
- **Risks:** Numeric parsing overflow/typing issues in weakly typed paths.
- **Study notes:** Geometry cross-check: `2048 sets * 16 ways * 64B * 1 partition = 2 MiB`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/physical_line_partition`
- **Purpose:** Cache line partition count in sysfs cacheinfo.
- **Important config:** `1`.
- **Dependencies:** Multiplier in cache capacity computation.
- **Integration role:** Confirms no extra line partitioning factor for this fixture.
- **Risks:** Ignoring this field can break size reconstruction on hardware where value > 1.
- **Study notes:** Here it is neutral but still important for generic parser correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important config:** `13,37`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Defines which logical CPUs share this L2 in test topology.
- **Risks:** Parser must handle list/range grammar used by sysfs generally.
- **Study notes:** Indicates pairwise sharing pattern in this fixture (likely SMT sibling or paired core design).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for this cache.
- **Important config:** `0020,00002000`.
- **Dependencies:** Kernel cpumap formatting conventions; should match `shared_cpu_list`.
- **Integration role:** Machine-readable sharing mask used by topology parsers.
- **Risks:** Endianness/group-order misinterpretation is a common bug source.
- **Study notes:** Good target for tests that verify list↔mask normalization logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/size`
- **Purpose:** Reported cache capacity.
- **Important config:** `2048K` (2 MiB).
- **Dependencies:** Should be consistent with geometry fields.
- **Integration role:** Exposed in generated capabilities as cache size metadata.
- **Risks:** Unit suffix parsing (`K` vs KiB semantics) can create off-by-1024 errors.
- **Study notes:** Matches computed geometry exactly, strengthening fixture consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/type`
- **Purpose:** Cache functional type classification.
- **Important config:** `Unified`.
- **Dependencies:** Combined with `level` for topology description.
- **Integration role:** Drives whether capabilities mark split I/D caches or unified cache.
- **Risks:** String matching should be case/format robust to kernel variations.
- **Study notes:** Unified L2 is common; parser should still support `Data`/`Instruction`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/uevent`
- **Purpose:** Optional sysfs uevent metadata file.
- **Important config:** Empty content.
- **Dependencies:** None for cache geometry/topology in this fixture.
- **Integration role:** Likely ignored by vircaps conversion; presence still mirrors real sysfs layout.
- **Risks:** Code assuming non-empty content could fail; empty-file handling should be graceful.
- **Study notes:** Useful as a negative/empty-input parser case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/cache/index2/ways_of_associativity`
- **Purpose:** Associativity degree of the cache.
- **Important config:** `16` (16-way set associative).
- **Dependencies:** Used with sets/line size/partition to validate capacity.
- **Integration role:** Part of detailed cache characterization in host capability output.
- **Risks:** Treating `0`/special values incorrectly on other systems; integer parsing robustness needed.
- **Study notes:** Confirms high-associativity L2; completes the geometry quartet used in consistency checks.

