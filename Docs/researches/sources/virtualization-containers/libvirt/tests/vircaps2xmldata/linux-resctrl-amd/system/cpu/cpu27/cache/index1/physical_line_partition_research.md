# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/physical_line_partition

Source group: `group-030195-97b65ce29ed0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/coherency_line_size)
- Purpose: Declares cache line size for `cpu27/cache/index1`.
- Important value: `64` (bytes), typical L1I line size.
- Dependencies: Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate capacity.
- Integration role: Input to libvirt topology/capability test fixtures when reconstructing cache characteristics.
- Risks: Unit assumptions; parser must treat as numeric bytes.
- Study notes: With peer files, `64 * 64 * 8 * 1 = 32768` bytes, matching `size=32K`.

### FILE: [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/id)
- Purpose: Kernel cache identifier for this cache object.
- Important value: `59`.
- Dependencies: Correlates with cache-sharing metadata (`shared_cpu_list`, `shared_cpu_map`) and same-index entries on sibling CPUs.
- Integration role: Helps deduplicate/associate shared caches in topology logic.
- Risks: Treat as opaque identifier; do not assume ordering or CPU-number semantics.
- Study notes: In shared-cache scenarios, same cache `id` may appear from multiple CPUs.

### FILE: [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/level)
- Purpose: Cache hierarchy level.
- Important value: `1` (L1).
- Dependencies: Meaning depends on `type` (`Instruction` here) to classify as L1I.
- Integration role: Used by capability export to place cache in hierarchy.
- Risks: `index1` is not guaranteed to mean L1I on all systems; must trust `level` + `type`.
- Study notes: Confirms this entry is near-core private/shared front-end cache data.

### FILE: [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/number_of_sets)
- Purpose: Exposes number of cache sets.
- Important value: `64`.
- Dependencies: Used with line size, associativity, and partitioning to compute total size.
- Integration role: Structural cache geometry for test conversion accuracy.
- Risks: Numeric parsing only; avoid locale/unit handling mistakes.
- Study notes: Geometry is consistent with 32 KiB L1I.

### FILE: [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/physical_line_partition)
- Purpose: Physical line partition factor in cache size formula.
- Important value: `1`.
- Dependencies: Multiplier in cache-capacity computation.
- Integration role: Ensures formula-based validation reproduces `size`.
- Risks: Easy to ignore because often `1`; still part of ABI and should be parsed.
- Study notes: No partitioning effect in this fixture.

### FILE: [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/shared_cpu_list)
- Purpose: Human-readable CPU list sharing this cache.
- Important value: `27,59`.
- Dependencies: Should match `shared_cpu_map`.
- Integration role: Topology grouping for shared-cache relationships.
- Risks: Parser must support ranges/lists generally (not just comma pairs).
- Study notes: Indicates this L1I is shared by two logical CPUs (likely SMT siblings).

### FILE: [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/shared_cpu_map)
- Purpose: Bitmask form of CPUs sharing this cache.
- Important value: `08000000,08000000`.
- Dependencies: Bitmask should encode same members as `shared_cpu_list`.
- Integration role: Machine-friendly topology source for robust parsers.
- Risks: Multiword mask parsing/order bugs are common.
- Study notes: Decodes to CPUs `27` and `59` (first and second 32-bit words, bit 27).

### FILE: [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/size)
- Purpose: Reported cache capacity string.
- Important value: `32K`.
- Dependencies: Cross-check against geometry files (`sets`, `ways`, `line`, `partition`).
- Integration role: Direct cache-size value consumed by capability conversion.
- Risks: Unit suffix parsing (`K`) and decimal vs binary interpretation assumptions.
- Study notes: Geometry-derived size equals 32 KiB, so fixture is internally consistent.

### FILE: [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/type)
- Purpose: Cache function/type classifier.
- Important value: `Instruction`.
- Dependencies: Combined with `level` to identify L1I specifically.
- Integration role: Distinguishes I-cache vs D-cache/unified cache in exported topology.
- Risks: String matching should be tolerant to expected kernel values (`Data`, `Instruction`, `Unified`).
- Study notes: Confirms this index is instruction-side, not data-side.

### FILE: [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/uevent)
- Purpose: Sysfs uevent payload for this object.
- Important value: Empty.
- Dependencies: None significant for cache geometry/topology.
- Integration role: Usually irrelevant for libvirt cache capability tests.
- Risks: Tooling should handle empty file content without treating it as missing/error.
- Study notes: Empty `uevent` is normal for many static sysfs entries.

### FILE: [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/cache/index1/ways_of_associativity)
- Purpose: Associativity (number of ways).
- Important value: `8`.
- Dependencies: Part of size/geometry formula with sets and line size.
- Integration role: Needed for accurate cache-shape reconstruction in tests.
- Risks: Some platforms may expose special values (e.g., fully associative markers); parser should be robust.
- Study notes: `8-way` with `64 sets` and `64-byte lines` matches 32 KiB L1I profile.

