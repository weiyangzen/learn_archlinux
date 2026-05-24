# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/physical_line_partition

Source group: `group-030245-c28474e47cb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux cacheinfo `coherency_line_size` of CPU33 L2 (`index2`).
- **Important symbols/config:** `64` bytes cache line.
- **Dependencies:** Parsed alongside `size`, `number_of_sets`, `ways_of_associativity` in libvirt capability test input.
- **Integration role:** Helps vircaps parsing/rendering produce correct cache geometry in generated XML.
- **Risks:** If line size is misread, derived cache calculations and exposed topology can be wrong.
- **Study notes:** This is a raw sysfs-style scalar file (newline-terminated integer).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/id`
- **Purpose:** Cache instance identifier for this cache index.
- **Important symbols/config:** `1`.
- **Dependencies:** Interpreted with other `index2/*` metadata; meaning can be architecture/kernel-specific.
- **Integration role:** Distinguishes cache object identity in capability extraction.
- **Risks:** Treating `id` as globally unique across all levels/sockets may be incorrect.
- **Study notes:** Keep interpretation minimal in tests; primarily verify parser stability.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** `2` (L2).
- **Dependencies:** Consumed with `type` and `size` to emit cache description.
- **Integration role:** Ensures XML output reflects correct L2 vs L1/L3 placement.
- **Risks:** Off-by-one or wrong level mapping would misrepresent CPU topology.
- **Study notes:** `index2` aligning to level 2 is common but should rely on file content, not index name.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/number_of_sets`
- **Purpose:** Supplies number of cache sets.
- **Important symbols/config:** `2048`.
- **Dependencies:** Combines with line size and associativity for total size checks.
- **Integration role:** Supports cache geometry validation in capability conversion.
- **Risks:** Parser type/overflow issues if assumptions about bounds change.
- **Study notes:** With provided values: `2048 * 64 * 8 * 1 = 1,048,576 bytes` (matches `1024K`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor from sysfs cacheinfo.
- **Important symbols/config:** `1`.
- **Dependencies:** Part of size derivation formula used by kernel docs/tools.
- **Integration role:** Preserves fidelity of cache hardware description in tests.
- **Risks:** Ignoring non-`1` values would break correctness on other CPUs.
- **Study notes:** Here it is neutral (no additional partitioning effect).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbols/config:** `1,33`.
- **Dependencies:** Cross-checks with `shared_cpu_map`; depends on system CPU numbering.
- **Integration role:** Encodes cache sharing domain used in topology/capability output.
- **Risks:** Incorrect parsing of list syntax (ranges, commas) can corrupt sharing topology.
- **Study notes:** Indicates this L2 is shared by CPUs 1 and 33 (likely sibling threads).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbols/config:** `00000002,00000002`.
- **Dependencies:** Must be interpreted with kernel cpumap word ordering.
- **Integration role:** Machine-oriented counterpart to `shared_cpu_list` for robust parser testing.
- **Risks:** Endianness/word-order mistakes can map wrong CPUs.
- **Study notes:** Consistent with CPUs 1 and 33 set across two 32-bit segments.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/size`
- **Purpose:** Exposes cache capacity text as reported by sysfs.
- **Important symbols/config:** `1024K`.
- **Dependencies:** Compared with computed geometry (`sets * line * ways * partition`).
- **Integration role:** Directly feeds XML cache size fields in test expectations.
- **Risks:** Unit parsing (`K`/`M`) bugs can produce wrong byte counts.
- **Study notes:** Value matches computed 1 MiB for this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Parsed with `level` to characterize L2 behavior.
- **Integration role:** Affects emitted cache type semantics in capabilities XML.
- **Risks:** Enum mapping issues if code expects only instruction/data split at some levels.
- **Study notes:** Unified L2 is typical on many AMD systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs layout.
- **Important symbols/config:** Empty content.
- **Dependencies:** Presence may matter for filesystem-walk logic even when content is unused.
- **Integration role:** Keeps fixture directory structurally faithful to real sysfs.
- **Risks:** Parsers that assume non-empty content may fail.
- **Study notes:** Treat as optional/no-op data source.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity value for geometry/topology.
- **Important symbols/config:** `8`.
- **Dependencies:** Used with sets/line/partition and size sanity.
- **Integration role:** Completes L2 cache shape needed by capability conversion tests.
- **Risks:** Hardcoded associativity assumptions reduce portability across CPU models.
- **Study notes:** Together with other fields, confirms a 1 MiB 8-way L2 shared by CPUs 1 and 33.

