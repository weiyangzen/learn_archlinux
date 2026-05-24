# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/physical_line_partition

Source group: `group-030176-3dca165b5f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache attribute `coherency_line_size` (cache line bytes) for CPU24 L3 (`index3`).
- **Important symbols/config**: `64` bytes.
- **Dependencies**: Consumed with other `cache/index3/*` files by libvirt test logic that emulates host sysfs reads.
- **Integration role**: Helps vircaps/resctrl capability parsing compute cache geometry and alignment assumptions.
- **Risks**: If inconsistent with `size`, `number_of_sets`, or associativity, tests may represent impossible hardware.
- **Study notes**: With `sets=16384` and `ways=16`, `64 * 16384 * 16 = 16 MiB`, matching `size=16384K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/id`
- **Purpose**: Fixture cache ID for this L3 slice/domain.
- **Important symbols/config**: `14`.
- **Dependencies**: Cross-referenced implicitly with sibling CPUs’ cache IDs to determine shared LLC domains.
- **Integration role**: Enables parser logic to group CPUs by cache identity where applicable.
- **Risks**: Duplicate/misaligned IDs across fixture tree can break cache-sharing topology expectations.
- **Study notes**: Should be validated against neighboring CPU directories for domain consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/level`
- **Purpose**: Declares cache hierarchy level of `index3`.
- **Important symbols/config**: `3` (L3).
- **Dependencies**: Interpreted together with `type`, `size`, and sharing metadata.
- **Integration role**: Distinguishes LLC from L1/L2 during capability XML generation.
- **Risks**: Wrong level would distort topology and potentially resctrl resource mapping.
- **Study notes**: Naming (`index3`) is not itself authoritative; `level` is the semantic source.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/number_of_sets`
- **Purpose**: Fixture count of cache sets for L3 geometry.
- **Important symbols/config**: `16384`.
- **Dependencies**: Mathematically tied to line size and associativity.
- **Integration role**: Supports derived validation of cache capacity and structure in tests.
- **Risks**: Incoherent geometry can cause parser/test divergence from realistic hardware.
- **Study notes**: Combined with other fields yields 16 MiB total, internally consistent here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/physical_line_partition`
- **Purpose**: Sysfs cache attribute for physical line partitioning.
- **Important symbols/config**: `1`.
- **Dependencies**: Read as part of complete cache descriptor; often static on x86 fixtures.
- **Integration role**: Preserves fidelity of kernel sysfs snapshot used by tests.
- **Risks**: Usually low impact, but missing/unexpected values could affect strict parsers.
- **Study notes**: Value `1` indicates no additional partitioning granularity beyond line.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this L3 cache.
- **Important symbols/config**: `24-27,56-59`.
- **Dependencies**: Should match `shared_cpu_map` bitmask and peer CPUs’ reciprocal entries.
- **Integration role**: Critical for topology synthesis (which logical CPUs share LLC).
- **Risks**: List/map mismatch is a common fixture integrity issue and can mislead tests.
- **Study notes**: Represents an 8-CPU sharing group, likely spanning SMT siblings across two ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of LLC-sharing CPUs.
- **Important symbols/config**: `0f000000,0f000000`.
- **Dependencies**: Must encode same CPU set as `shared_cpu_list`.
- **Integration role**: Exercises parser paths that consume kernel-style cpumask strings.
- **Risks**: Endianness/word-order interpretation mistakes can silently alter topology.
- **Study notes**: Appears consistent with two 4-bit groups in separate mask words, aligning with two CPU ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/size`
- **Purpose**: Reported L3 cache capacity.
- **Important symbols/config**: `16384K` (16 MiB).
- **Dependencies**: Should agree with geometry fields (`line`, `sets`, `ways`).
- **Integration role**: Used by capability reporting and potential policy decisions around cache resources.
- **Risks**: Unit parsing (`K`) bugs or mismatch with geometry can cause incorrect XML output.
- **Study notes**: Geometry check confirms internal consistency for this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/type`
- **Purpose**: Cache type classification.
- **Important symbols/config**: `Unified`.
- **Dependencies**: Interpreted with `level` to characterize LLC behavior.
- **Integration role**: Affects how libvirt models cache capabilities (instruction/data combined vs split).
- **Risks**: Mislabeling could break assumptions in consumers expecting unified L3 on AMD.
- **Study notes**: Expected value for modern x86 L3.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs `uevent` content in fixture snapshot.
- **Important symbols/config**: Empty file.
- **Dependencies**: Usually optional for cache parsing paths.
- **Integration role**: Ensures test tree mirrors real sysfs structure, including empty/non-essential nodes.
- **Risks**: If code starts requiring non-empty `uevent`, this fixture may expose regressions.
- **Study notes**: Empty content is likely intentional; treat as “present but unused”.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/cache/index3/ways_of_associativity`
- **Purpose**: Associativity (ways) for L3 cache.
- **Important symbols/config**: `16`.
- **Dependencies**: Coupled with `line size` and `number_of_sets` for capacity derivation.
- **Integration role**: Contributes to complete cache topology data consumed by vircaps2xml tests.
- **Risks**: Non-numeric or inconsistent associativity values can break parsing or validation logic.
- **Study notes**: Together with other fields, confirms a coherent 16 MiB, 16-way LLC model.

