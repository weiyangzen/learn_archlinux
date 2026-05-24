# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index1/physical_line_partition

Source group: `group-030754-7a7e2646d942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu38/cache/index1/coherency_line_size`
- **Purpose**: Sysfs cache descriptor for cache line size on CPU 38, cache `index1`.
- **Value / symbol**: `64` (bytes implied by Linux cache sysfs conventions).
- **Dependencies**: Read by capability-detection/parsing code that walks `/system/cpu/*/cache/*`.
- **Integration role**: Helps reconstruct cache geometry in libvirt test fixtures (used by `vircaps2xml` test input set).
- **Risks**: Unit assumptions (bytes) must stay consistent; parser bugs can mis-handle numeric strings.
- **Study notes**: Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` for internal consistency.

### FILE: `.../cpu38/cache/index1/id`
- **Purpose**: Cache ID for this cache instance.
- **Value / symbol**: `9`.
- **Dependencies**: Consumer logic that groups caches by ID/shared topology.
- **Integration role**: Distinguishes this cache from other index entries when generating topology output.
- **Risks**: ID semantics can vary by platform/kernel; should not be over-interpreted as global uniqueness beyond sysfs context.
- **Study notes**: Compare with sibling CPUs’ same-level caches to understand sharing model.

### FILE: `.../cpu38/cache/index1/level`
- **Purpose**: Indicates cache hierarchy level.
- **Value / symbol**: `1` (L1).
- **Dependencies**: Topology builders and XML emitters that classify L1/L2/L3.
- **Integration role**: Drives how this cache is represented in capabilities output.
- **Risks**: Misclassification if parser treats as string label instead of integer level.
- **Study notes**: Interpreted together with `type` (here Instruction) to identify L1I specifically.

### FILE: `.../cpu38/cache/index1/number_of_sets`
- **Purpose**: Number of cache sets.
- **Value / symbol**: `64`.
- **Dependencies**: Cache-geometry calculations/validation.
- **Integration role**: Supports deriving/validating effective cache size with line size and associativity.
- **Risks**: Integer parsing/overflow edge cases in generic parsers (less likely with small values).
- **Study notes**: With `64` sets, `64`-byte lines, `8` ways => `32 KiB`, matching `size`.

### FILE: `.../cpu38/cache/index1/physical_line_partition`
- **Purpose**: Physical line partition factor from sysfs cache attributes.
- **Value / symbol**: `1`.
- **Dependencies**: Any logic that computes cache size via kernel formula.
- **Integration role**: Needed for precise geometry (`size = sets * line_size * ways * partition`).
- **Risks**: Often ignored by simplistic tooling; can matter on non-default hardware.
- **Study notes**: Value `1` means no extra partition multiplier impact here.

### FILE: `.../cpu38/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Value / symbol**: `14,38`.
- **Dependencies**: Topology/share-domain mapping code.
- **Integration role**: Encodes that this L1I cache is shared between CPUs 14 and 38 in fixture data.
- **Risks**: Parser must handle comma/range formats generally; assumptions about SMT pairing may be platform-specific.
- **Study notes**: Compare with `shared_cpu_map` for consistency.

### FILE: `.../cpu38/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Value / symbol**: `0040,00004000`.
- **Dependencies**: Parsers that prefer cpumask over list format.
- **Integration role**: Machine-friendly representation of same sharing domain as `shared_cpu_list`.
- **Risks**: Endianness/word-order interpretation mistakes are common in cpumask parsing.
- **Study notes**: Should resolve to CPUs 14 and 38, matching `shared_cpu_list`.

### FILE: `.../cpu38/cache/index1/size`
- **Purpose**: Kernel-reported cache size string.
- **Value / symbol**: `32K`.
- **Dependencies**: XML capability serialization and validation logic.
- **Integration role**: High-level cache capacity presented in generated capabilities data.
- **Risks**: Unit suffix parsing (`K`, `M`) must be consistent; avoid mixing decimal vs binary assumptions.
- **Study notes**: Geometry fields imply 32 KiB, aligning with this value.

### FILE: `.../cpu38/cache/index1/type`
- **Purpose**: Cache type classification.
- **Value / symbol**: `Instruction`.
- **Dependencies**: Capability code that distinguishes instruction/data/unified caches.
- **Integration role**: Marks this as L1I cache (`level=1` + `type=Instruction`).
- **Risks**: String-enum mapping must tolerate exact kernel spelling/casing.
- **Study notes**: Important for correct CPU model/topology representation in virtualization capabilities.

### FILE: `.../cpu38/cache/index1/uevent`
- **Purpose**: Optional uevent metadata file for this sysfs node.
- **Value / symbol**: empty.
- **Dependencies**: Usually none for cache topology parsing.
- **Integration role**: Likely ignored in libvirt capability tests; present for sysfs completeness.
- **Risks**: Parser should handle empty file gracefully without treating as missing/error.
- **Study notes**: Empty content is expected in many static fixture snapshots.

### FILE: `.../cpu38/cache/index1/ways_of_associativity`
- **Purpose**: Cache associativity.
- **Value / symbol**: `8`.
- **Dependencies**: Geometry computation and validation code.
- **Integration role**: Contributes to derived size and architectural characterization.
- **Risks**: Some platforms report special values (e.g., fully associative markers); parser should be robust beyond this case.
- **Study notes**: With sets/line size/partition gives `64 * 64 * 8 * 1 = 32768` bytes (`32K`).

