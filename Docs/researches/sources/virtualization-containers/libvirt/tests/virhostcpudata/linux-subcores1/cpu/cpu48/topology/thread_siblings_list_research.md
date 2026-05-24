# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu48/topology/thread_siblings_list

Source group: `group-031363-2371cb677945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu48/topology/core_id`

- **Purpose**: Captures Linux sysfs topology `core_id` for logical CPU 48 in a libvirt host-CPU test fixture.
- **Important value/config**: `168` (the core identifier as exposed by kernel topology).
- **Dependencies**: Consumed with sibling/package topology files under the same `cpu48/topology` directory; semantics depend on Linux sysfs CPU topology conventions.
- **Integration role**: Part of `virhostcpudata` test input used to validate libvirt CPU-topology parsing and normalization for the `linux-subcores1` scenario.
- **Risks**: `core_id` numbering is platform/kernel-dependent and not globally meaningful alone; misreading it as contiguous or socket-local could cause incorrect assumptions.
- **Study notes**: Interpret jointly with `core_siblings_list`, `thread_siblings_list`, and `physical_package_id` to derive actual placement.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu48/topology/core_siblings_list`

- **Purpose**: Records CPUs sharing the same core-level sibling domain (as defined by sysfs) for CPU 48.
- **Important value/config**: `40,48,56,64,72`.
- **Dependencies**: Relies on Linux topology export format (comma-separated CPU list); meaningful only when correlated with per-CPU directories for those IDs.
- **Integration role**: Exercises libvirt handling of non-trivial sibling sets in subcore/topology test data.
- **Risks**: Could be mistaken for SMT thread siblings; here it is a broader core sibling mask/list and differs from `thread_siblings_list`.
- **Study notes**: Compare with other CPUs in the same fixture to confirm symmetry and parser correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu48/topology/physical_package_id`

- **Purpose**: Stores socket/package mapping for logical CPU 48.
- **Important value/config**: `1` (CPU belongs to physical package/socket 1).
- **Dependencies**: Linux sysfs topology field; expected to align with package IDs in peer CPU entries.
- **Integration role**: Enables libvirt tests to verify socket-level grouping during host topology ingestion.
- **Risks**: Package IDs are host-specific labels, not guaranteed dense or portable across systems.
- **Study notes**: Use with sibling/core IDs to separate intra-socket vs inter-socket relationships in fixture analysis.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu48/topology/thread_siblings_list`

- **Purpose**: Defines SMT/hardware-thread sibling set for logical CPU 48.
- **Important value/config**: `48` (singleton thread-sibling list).
- **Dependencies**: Linux thread-topology export; interpretation depends on SMT/subcore configuration in this fixture.
- **Integration role**: Critical for testing libvirt behavior when a CPU has no additional thread siblings (effectively single-thread-visible at this level).
- **Risks**: Easy to misinterpret as missing data; singleton can be valid in disabled-SMT or partitioned subcore scenarios.
- **Study notes**: Contrast with `core_siblings_list` to understand hierarchy: singleton thread sibling vs multi-CPU core sibling domain.

