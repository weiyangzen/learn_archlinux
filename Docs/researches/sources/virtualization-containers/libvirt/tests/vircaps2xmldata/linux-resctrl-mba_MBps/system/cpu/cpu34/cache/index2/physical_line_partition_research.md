# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/physical_line_partition

Source group: `group-030727-4b5034dac94c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/coherency_line_size`
- Purpose: Captures cache line size for CPU34 cache `index2` in a sysfs-style test fixture.
- Important symbols/configuration: Value `64` (bytes).
- Dependencies: Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to derive total cache size.
- Integration role: Input to libvirt capability parsing tests (`vircaps2xml`) that model host cache topology.
- Risks: Parser/unit mistakes (bytes vs KiB) can silently skew computed cache geometry.
- Study notes: Check consistency formula: line size participates in `sets * ways * line * partition`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/id`
- Purpose: Provides cache instance identifier for this cache index.
- Important symbols/configuration: Value `8`.
- Dependencies: Related to `level`/`type`; meaning is kernel/sysfs-defined and platform-specific.
- Integration role: Helps distinguish caches when libvirt builds per-CPU cache descriptors.
- Risks: Treating `id` as globally stable across machines can create brittle tests outside fixture context.
- Study notes: In this fixture, `id` should be read as local metadata, not a portable hardware key.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/level`
- Purpose: Declares cache hierarchy level.
- Important symbols/configuration: Value `2` (L2).
- Dependencies: Must align with other geometry/type files under the same `index2` directory.
- Integration role: Drives XML capability output for cache level classification.
- Risks: Off-by-one interpretation (L2 vs index number) can mislabel cache in output.
- Study notes: `index2` directory name is not the cache level; this file is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/number_of_sets`
- Purpose: Encodes cache set count.
- Important symbols/configuration: Value `2048`.
- Dependencies: Combined with line size and associativity for capacity checks.
- Integration role: Validates parser handling of numeric cache geometry inputs.
- Risks: Integer parsing/overflow issues in tooling that assumes smaller values.
- Study notes: With sibling values, yields a 2 MiB cache (matches `size` file).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/physical_line_partition`
- Purpose: Gives physical line partition factor.
- Important symbols/configuration: Value `1`.
- Dependencies: Multiplier in size derivation formula with sets/ways/line size.
- Integration role: Confirms parser supports this sysfs field even when trivial.
- Risks: Some consumers may ignore this field; non-1 cases could break assumptions.
- Study notes: Here it is neutral (`1`), simplifying consistency validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/shared_cpu_list`
- Purpose: Lists logical CPUs sharing this cache.
- Important symbols/configuration: Value `10,34`.
- Dependencies: Should correspond to `shared_cpu_map` bitmask representation.
- Integration role: Important for topology sharing relationships in capabilities XML.
- Risks: List parsing (ranges, commas) is a common bug surface; this case is a simple pair.
- Study notes: Indicates CPU34 shares this cache with CPU10 (likely SMT/core pairing pattern).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/shared_cpu_map`
- Purpose: Bitmask form of CPUs sharing this cache.
- Important symbols/configuration: Value `0004,00000400`.
- Dependencies: Alternate encoding of `shared_cpu_list`; parser should keep both coherent.
- Integration role: Exercises mask parsing logic used in low-level topology interpretation.
- Risks: Endianness/chunk-order misunderstandings can map the wrong CPUs.
- Study notes: Useful cross-check target against `shared_cpu_list` during parser validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/size`
- Purpose: Declares cache capacity in sysfs text form.
- Important symbols/configuration: Value `2048K`.
- Dependencies: Should match computed geometry from sets/ways/line/partition.
- Integration role: Direct source for reported cache size in generated capabilities XML.
- Risks: Suffix parsing (`K`) and KiB vs KB semantics can cause subtle mismatches.
- Study notes: `2048K` equals 2 MiB; consistent with other index2 geometry fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/type`
- Purpose: States cache type category.
- Important symbols/configuration: Value `Unified`.
- Dependencies: Interacts with `level` and sharing data when building cache descriptors.
- Integration role: Affects XML classification (unified vs instruction/data).
- Risks: Case-sensitive parsing or enum mapping bugs can misclassify cache type.
- Study notes: Unified L2 is typical; fixture likely ensures correct enum handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/uevent`
- Purpose: Placeholder for kernel uevent metadata in sysfs snapshot.
- Important symbols/configuration: Empty file.
- Dependencies: None functionally in this fixture unless parser probes optional metadata.
- Integration role: Verifies test harness tolerates absent/empty optional sysfs content.
- Risks: Code that assumes non-empty text may fail unexpectedly.
- Study notes: Good negative-path input for robust file-reading logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu34/cache/index2/ways_of_associativity`
- Purpose: Captures cache associativity.
- Important symbols/configuration: Value `16`.
- Dependencies: Key factor with sets and line size for capacity validation.
- Integration role: Feeds cache geometry in libvirt’s host capability extraction tests.
- Risks: Misreading as “fully associative” sentinel in some code paths if enum/number logic is loose.
- Study notes: Together with other fields gives exact 2 MiB unified L2 geometry.

