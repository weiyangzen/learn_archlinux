# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/physical_line_partition

Source group: `group-030133-645132420a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/coherency_line_size`
- Purpose: Fixture for Linux sysfs cache attribute `coherency_line_size` used by libvirt capability parsing tests.
- Important value: `64` bytes cache line.
- Dependencies: Interpreted together with `size`, `number_of_sets`, `ways_of_associativity`, and `type` in the same `index2` directory.
- Integration role: Helps `vircaps2xml` logic reconstruct cache geometry and emit stable XML for AMD resctrl test data.
- Risks: Unit confusion (bytes vs KiB fields in nearby files) can cause wrong derived cache calculations.
- Study note: Validate consistency via `sets * ways * line_size` against `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/id`
- Purpose: Cache ID fixture from sysfs.
- Important value: `35` (kernel-provided cache identifier, not cache level).
- Dependencies: Mapped with `shared_cpu_list/map` to represent shared cache instance identity.
- Integration role: Lets tests verify parser keeps cache-instance distinction across CPUs.
- Risks: Treating this as sequential/local index instead of global cache ID can break topology grouping.
- Study note: Compare IDs across sibling CPUs in dataset when analyzing sharing model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/level`
- Purpose: Fixture for cache hierarchy level.
- Important value: `2` (L2).
- Dependencies: Must align with `type=Unified` and size/associativity entries for realistic L2 description.
- Integration role: Drives XML cache level field in capability output.
- Risks: Misparsed level changes topology semantics and scheduling/tuning interpretation.
- Study note: Keep separate from directory name `index2`; index is sysfs slot, not necessarily level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/number_of_sets`
- Purpose: Cache geometry fixture for set count.
- Important value: `2048`.
- Dependencies: Used with line size and associativity to infer effective capacity.
- Integration role: Supports correctness checks of parsed cache parameters.
- Risks: Numeric parsing errors (string/int) can silently skew derived cache size.
- Study note: `2048 * 8 * 64 = 1048576` bytes, matching `1024K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/physical_line_partition`
- Purpose: Fixture for physical line partitioning attribute.
- Important value: `1` (no additional partition factor).
- Dependencies: Part of full kernel cache schema; relevant when deriving effective line usage.
- Integration role: Ensures parser tolerates/records this field in AMD fixture set.
- Risks: Ignoring non-`1` values in real systems could misrepresent effective cache allocation.
- Study note: In this sample it is neutral, but code paths should still parse generically.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/shared_cpu_list`
- Purpose: Human-readable cpulist of CPUs sharing this cache.
- Important value: `19,51`.
- Dependencies: Must correspond to `shared_cpu_map`.
- Integration role: Critical for cache-sharing topology in capability XML and resctrl-aware interpretation.
- Risks: Parser bugs in cpulist range/comma handling can corrupt sharing groups.
- Study note: Indicates this L2 is shared by two logical CPUs (likely SMT pair).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/shared_cpu_map`
- Purpose: Bitmask form of shared CPU topology.
- Important value: `00080000,00080000`.
- Dependencies: Binary-equivalent representation of `shared_cpu_list`; kernel mask formatting rules apply.
- Integration role: Provides alternate topology source; robust parsers may prefer one and cross-check the other.
- Risks: Endianness/chunk-order misinterpretation can map wrong CPUs.
- Study note: Keep cpumap parsing logic tested against both single-word and multi-word masks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/size`
- Purpose: Cache capacity fixture.
- Important value: `1024K` (1 MiB).
- Dependencies: Should match derived size from sets/ways/line size.
- Integration role: Directly exposed in capability output and compared in regression tests.
- Risks: `K` parsing differences (1000 vs 1024) can create off-by-factor errors.
- Study note: Here it is consistent with binary KiB interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/type`
- Purpose: Cache type fixture.
- Important value: `Unified` (combined instruction+data cache).
- Dependencies: Interacts with `level` and sharing fields to define cache role.
- Integration role: Influences emitted XML cache type and downstream interpretation.
- Risks: Enum/string mapping bugs (`Unified` vs `Data`/`Instruction`) may alter guest tuning decisions.
- Study note: Ensure case-sensitive handling matches kernel sysfs output conventions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/uevent`
- Purpose: Placeholder for sysfs `uevent` file in fixture tree.
- Important value: Empty content.
- Dependencies: None functionally for cache geometry; presence may be required for faithful sysfs snapshot.
- Integration role: Verifies tooling handles optional/empty sysfs files without failure.
- Risks: Parsers that assume non-empty `key=value` lines may error on empty fixtures.
- Study note: Good negative test input for robust file-read paths.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/cache/index2/ways_of_associativity`
- Purpose: Associativity fixture for cache geometry.
- Important value: `8` (8-way set associative).
- Dependencies: Combined with sets and line size for capacity validation.
- Integration role: Required for accurate topology/capability modeling in test output.
- Risks: Special values seen in some kernels (e.g., fully associative markers) must be handled; this fixture is normal numeric.
- Study note: Together with other fields confirms a coherent 1 MiB L2 profile.

