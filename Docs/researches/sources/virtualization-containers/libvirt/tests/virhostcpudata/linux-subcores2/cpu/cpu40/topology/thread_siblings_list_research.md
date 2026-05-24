# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu40/topology/thread_siblings_list

Source group: `group-031537-dc00234da16a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu40/topology/core_id`

- **Purpose**: Fixture value emulating Linux sysfs `core_id` for logical CPU `40` in libvirt host CPU data tests.
- **Important symbol/config**: `160` = the kernel-reported core identifier for this logical CPU (not the CPU index itself).
- **Dependencies**: Consumed alongside sibling/package topology files under the same `cpu40/topology/` directory.
- **Integration role**: Helps validate libvirt topology parsing and grouping logic (mapping logical CPUs to cores).
- **Risks**: `core_id` semantics are platform-dependent; tests can become brittle if assumptions tie `core_id` to contiguous numbering.
- **Study notes**: Compare with neighboring CPU fixtures to confirm expected core grouping behavior in this `linux-subcores2` scenario.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu40/topology/core_siblings_list`

- **Purpose**: Fixture for sysfs `core_siblings_list` (CPUs sharing package-level/core-complex affinity with CPU 40).
- **Important symbol/config**: `40,48,56,72` indicates the sibling set used by tests.
- **Dependencies**: Must stay consistent with `physical_package_id` and other CPUs’ sibling lists in the same dataset.
- **Integration role**: Exercises libvirt parsing of cpulist syntax and topology relationship reconstruction.
- **Risks**: Inconsistency across fixture files can cause false failures that look like parser bugs.
- **Study notes**: Verify reciprocal symmetry (other listed CPUs should usually include `40` in their corresponding sibling lists).

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu40/topology/physical_package_id`

- **Purpose**: Fixture value for sysfs `physical_package_id` of logical CPU 40.
- **Important symbol/config**: `1` places CPU 40 in socket/package 1.
- **Dependencies**: Cross-check with package IDs for CPUs in `core_siblings_list` and wider dataset.
- **Integration role**: Supports socket-level topology validation in libvirt test logic.
- **Risks**: If package IDs and sibling/core mappings diverge, tests may misdiagnose parser behavior.
- **Study notes**: Use this with NUMA/package-related fixture files (if present) to understand full host layout assumptions.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu40/topology/thread_siblings_list`

- **Purpose**: Fixture for sysfs `thread_siblings_list` for CPU 40 (SMT siblings within the same core).
- **Important symbol/config**: `40` only, implying no additional SMT thread sibling in this dataset view.
- **Dependencies**: Should align with `core_id` grouping and any SMT expectations encoded in this test case.
- **Integration role**: Validates libvirt handling of single-entry thread sibling lists (effectively SMT-disabled or single-thread-per-core mapping).
- **Risks**: Easy to misinterpret as missing data versus intentional topology; parser must handle singleton lists correctly.
- **Study notes**: Compare with other CPUs in `linux-subcores2` to determine whether singleton thread siblings are global or selective.

