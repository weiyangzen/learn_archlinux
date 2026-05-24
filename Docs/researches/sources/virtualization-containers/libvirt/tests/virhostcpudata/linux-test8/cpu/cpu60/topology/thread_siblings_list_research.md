# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu60/topology/thread_siblings_list

Source group: `group-032143-329821a9fb8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu60/topology/core_id`

- **Purpose**: Test-fixture value for CPU topology, representing `cpu60`’s core identifier.
- **Important value**: `7` (logical CPU 60 is mapped to core ID 7).
- **Dependencies**: Read by libvirt host-CPU data parsing tests that emulate Linux sysfs topology (`.../cpu/*/topology/*`).
- **Integration role**: Works with sibling/package files to validate that topology reconstruction (core/thread/socket mapping) is parsed correctly.
- **Risks**: If this value drifts from related fixture files, tests may assert wrong SMT/core grouping behavior.
- **Study notes**: `core_id` is not globally unique; it must be interpreted alongside package/socket context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu60/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of `cpu60`.
- **Important value**: `0` (CPU belongs to physical package/socket 0).
- **Dependencies**: Consumed with other topology entries during host CPU model/topology test runs.
- **Integration role**: Anchors `cpu60` into socket-level grouping; needed when validating multi-core/multi-thread hierarchy parsing.
- **Risks**: Inconsistent package IDs across fixture CPUs can produce misleading NUMA/socket expectations in tests.
- **Study notes**: Package ID is a Linux sysfs topology field; test realism depends on consistency across all CPUs in this fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu60/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT sibling relationship for `cpu60`.
- **Important value**: `56,60` (CPU 60 shares a core with CPU 56).
- **Dependencies**: Parsed by topology logic that validates thread sibling discovery and core construction.
- **Integration role**: Cross-checks with `core_id=7`; sibling list should match CPUs sharing the same core in the dataset.
- **Risks**: Format assumptions (`comma list`, possible range syntax in Linux) can break parsers if not handled generally; mismatches with other CPU entries create inconsistent topology graphs.
- **Study notes**: This is a high-signal field for SMT detection; useful for verifying whether libvirt correctly distinguishes threads vs cores.

