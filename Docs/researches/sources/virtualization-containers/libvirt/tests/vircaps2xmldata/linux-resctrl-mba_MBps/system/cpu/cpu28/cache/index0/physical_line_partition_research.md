# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/physical_line_partition

Source group: `group-030676-c07bede360c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/coherency_line_size`
- Purpose: Fixture value for Linux sysfs cache metadata used by libvirt capability-conversion tests.
- Important symbol/config: `64` (bytes per cache line), a core cache geometry input.
- Dependencies: Consumed with `size`, `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- Integration role: Helps test that cache topology is parsed/serialized correctly into capability XML.
- Risks/study notes: If this diverges from related geometry files, derived cache size checks can fail or produce inconsistent XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/id`
- Purpose: Cache instance identifier in sysfs fixture.
- Important symbol/config: `4` (cache ID).
- Dependencies: Interpreted alongside `shared_cpu_list/map` and cache `level/type` to group shared cache objects.
- Integration role: Supports stable cache object mapping in parsing logic.
- Risks/study notes: ID collisions or unexpected ID semantics across CPUs can break grouping assumptions in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/level`
- Purpose: Declares cache hierarchy level.
- Important symbol/config: `1` (L1 cache).
- Dependencies: Must align with `type=Data` and expected L1 geometry values.
- Integration role: Drives how libvirt represents cache hierarchy in generated capabilities XML.
- Risks/study notes: Wrong level value would misrepresent topology and invalidate expected test output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/number_of_sets`
- Purpose: Cache geometry parameter.
- Important symbol/config: `64` sets.
- Dependencies: Combined with line size, associativity, and partition to derive total size.
- Integration role: Verifies parser handles numeric sysfs cache parameters correctly.
- Risks/study notes: Inconsistent geometry across files can expose parser bugs or fixture drift.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/physical_line_partition`
- Purpose: Cache partitioning factor in geometry.
- Important symbol/config: `1` (no extra partition multiplier).
- Dependencies: Used in size derivation formula with sets/ways/line size.
- Integration role: Ensures full sysfs cache schema is represented in test input.
- Risks/study notes: Non-1 values are less common and may reveal edge-case parser behavior; this fixture covers the simple case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/shared_cpu_list`
- Purpose: Human-readable CPU sharing set for this cache.
- Important symbol/config: `4,28` (cache shared by CPUs 4 and 28).
- Dependencies: Should match `shared_cpu_map`.
- Integration role: Used to validate sibling/shared-cache topology conversion.
- Risks/study notes: Mismatch with map format or CPU numbering expectations can cause incorrect sibling relationships in XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/shared_cpu_map`
- Purpose: Bitmask representation of CPUs sharing this cache.
- Important symbol/config: `0000,10000010`.
- Dependencies: Must be consistent with `shared_cpu_list=4,28`.
- Integration role: Exercises parser support for kernel-style CPU mask encoding.
- Risks/study notes: Mask parsing is format-sensitive (comma-separated hex groups, bit ordering); common source of subtle bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/size`
- Purpose: Total cache capacity field.
- Important symbol/config: `48K`.
- Dependencies: Cross-checkable from geometry (`64 * 64 * 12 * 1 = 49152` bytes = 48 KiB).
- Integration role: Validates unit parsing (`K`) and consistency of emitted cache size in XML.
- Risks/study notes: Unit interpretation (`K` vs KiB semantics) can cause off-by-factor issues if parser assumptions differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/type`
- Purpose: Cache functional type descriptor.
- Important symbol/config: `Data` (data cache, not instruction/unified).
- Dependencies: Interacts with `level=1` to represent L1D specifically.
- Integration role: Ensures type-specific cache nodes are serialized accurately.
- Risks/study notes: Enum/string normalization issues (`Data` casing/labels) can break strict expected-output comparisons.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/uevent`
- Purpose: Placeholder for sysfs uevent metadata.
- Important symbol/config: Empty content.
- Dependencies: Parser should tolerate absent/empty auxiliary metadata.
- Integration role: Confirms robust handling of optional files in fixture trees.
- Risks/study notes: Code that assumes non-empty uevent data may fail; this fixture implicitly tests null/empty-path handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/cache/index0/ways_of_associativity`
- Purpose: Associativity parameter for cache geometry.
- Important symbol/config: `12` ways.
- Dependencies: Used with sets/line size/partition to match `size=48K`.
- Integration role: Ensures numeric associativity is captured correctly in capabilities generation.
- Risks/study notes: Non-power-of-two associativity (12) is realistic and useful for catching simplistic assumptions in parser/test code.

