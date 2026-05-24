# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/physical_line_partition

Source group: `group-030237-60623a18b863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/coherency_line_size`
- Purpose: Fixture value for sysfs cache coherency line size used by libvirt capability parsing tests.
- Important config/symbol: `64` (bytes per cache line).
- Dependencies: Consumed with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- Integration role: Helps `vircaps2xml` test data emulate a realistic AMD L1 instruction cache.
- Risks: If mismatched with other geometry fields, parser/tests may accept inconsistent topology or fail unexpectedly.
- Study notes: `64B` is a common x86 cache line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/id`
- Purpose: Cache instance identifier in sysfs fixture.
- Important config/symbol: `0` (cache ID).
- Dependencies: Interpreted alongside `shared_cpu_list/map` to describe sharing domain.
- Integration role: Aids deterministic cache object identification in test parsing.
- Risks: ID collisions across fixture entries could hide grouping bugs.
- Study notes: In Linux cache sysfs, IDs are not guaranteed globally meaningful beyond topology context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/level`
- Purpose: Declares cache hierarchy level for this entry.
- Important config/symbol: `1` (L1).
- Dependencies: Must align with `type=Instruction` and `size=32K` expectations for L1I.
- Integration role: Drives XML output fields for cache level in capability data.
- Risks: Wrong level can misrepresent host cache topology and alter scheduling assumptions.
- Study notes: `index1` here maps to an L1 instruction cache, not necessarily numeric level mapping by index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/number_of_sets`
- Purpose: Provides set count for cache geometry.
- Important config/symbol: `64` sets.
- Dependencies: Used with line size and associativity to validate total size.
- Integration role: Supports parser fidelity for cache parameter export.
- Risks: Inconsistent geometry can produce impossible cache descriptions.
- Study notes: `64 sets * 8 ways * 64B = 32KiB` (matches `size`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/physical_line_partition`
- Purpose: Indicates partitions per cache line in sysfs model.
- Important config/symbol: `1`.
- Dependencies: Part of cache size equation with sets/ways/line size.
- Integration role: Preserves exact kernel-reported cache attributes in fixture.
- Risks: Non-default values are rare; parser assumptions of `1` can mask edge cases.
- Study notes: Here it acts as neutral multiplier in size calculation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/shared_cpu_list`
- Purpose: Human-readable CPU sharing scope for this cache.
- Important config/symbol: `0,32`.
- Dependencies: Should correspond to `shared_cpu_map`.
- Integration role: Captures SMT sibling sharing (CPU 32 paired with CPU 0) for topology export.
- Risks: List/map divergence can break parser trust in topology source data.
- Study notes: Suggests this L1I is shared by two logical CPUs (likely one core with SMT).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/shared_cpu_map`
- Purpose: Bitmask form of CPUs sharing this cache.
- Important config/symbol: `00000001,00000001`.
- Dependencies: Machine-readable counterpart to `shared_cpu_list=0,32`.
- Integration role: Used by topology code paths that parse cpumasks instead of lists.
- Risks: Endianness/segment parsing bugs are common around cpumask strings.
- Study notes: Two 32-bit chunks imply CPUs 0 and 32 set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/size`
- Purpose: Declares cache capacity for this entry.
- Important config/symbol: `32K`.
- Dependencies: Must match computed geometry (`64*8*64*1` bytes).
- Integration role: Directly affects cache size fields in generated capability XML.
- Risks: Unit parsing (`K` vs `KiB`) inconsistencies can cause subtle test regressions.
- Study notes: This is typical L1 instruction cache size on many AMD CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/type`
- Purpose: Identifies cache function/type.
- Important config/symbol: `Instruction`.
- Dependencies: Should align with level/size/sharing expectations for L1I.
- Integration role: Differentiates I-cache from Data/Unified in capability representation.
- Risks: Mis-typed cache can distort guest tuning logic that depends on cache class.
- Study notes: L1 instruction and data caches are commonly split on x86.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/uevent`
- Purpose: Placeholder for kernel uevent metadata in sysfs fixture.
- Important config/symbol: Empty content.
- Dependencies: Typically optional for cache parsing.
- Integration role: Confirms parser/test paths tolerate absent uevent payload.
- Risks: If code starts requiring non-empty uevent fields, this fixture may fail.
- Study notes: Empty uevent files are normal in many synthetic test trees.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index1/ways_of_associativity`
- Purpose: Provides associativity value for cache geometry.
- Important config/symbol: `8` ways.
- Dependencies: Combines with sets/line size/partition to produce `32K`.
- Integration role: Ensures exported cache model includes associativity detail.
- Risks: Parser assumptions (e.g., power-of-two ways) may break on unusual hardware if untested.
- Study notes: 8-way L1I associativity is plausible for AMD-like topology in this fixture.

