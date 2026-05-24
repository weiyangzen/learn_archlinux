# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu40/topology/thread_siblings_list

Source group: `group-031354-d22e7f6dae7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu40/topology/core_id`
- **Purpose**: Test fixture for Linux CPU-topology parsing (`cpu40`’s `core_id`), mirroring sysfs-style data.
- **Important symbol/config**: `160` (logical CPU 40 maps to core identifier 160 in this captured host dataset).
- **Dependencies**: Interpreted alongside `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` for full topology reconstruction.
- **Integration role**: Helps libvirt tests verify host CPU discovery logic can consume non-trivial core IDs (not necessarily contiguous/small).
- **Risks**: Hardware-specific value; if parser assumes dense/sequential IDs, this fixture catches/illustrates that risk.
- **Study notes**: Cross-check with `thread_siblings_list=40` suggests this logical CPU is presented as a single-thread sibling set in this snapshot.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu40/topology/core_siblings_list`
- **Purpose**: Fixture for package-level sibling topology for CPU 40.
- **Important symbol/config**: `40,48,56,64,72` (CPUs considered core siblings by kernel topology export for this test capture).
- **Dependencies**: Must stay consistent with `physical_package_id` and per-CPU topology files across listed CPUs.
- **Integration role**: Used by topology parsing tests to validate sibling-list parsing and socket/package grouping behavior.
- **Risks**: Comma-list parsing edge cases; mismatches with other CPUs’ sibling files can create subtle fixture inconsistency.
- **Study notes**: List cardinality (5) is unusual versus common x86 patterns, useful for testing non-default host topologies.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu40/topology/physical_package_id`
- **Purpose**: Fixture for socket/package assignment of CPU 40.
- **Important symbol/config**: `1` (CPU belongs to physical package/socket ID 1).
- **Dependencies**: Should align with package-level sibling declarations (`core_siblings_list`) for this and peer CPUs.
- **Integration role**: Enables tests that verify package detection and NUMA/topology mapping stages in host capability probing.
- **Risks**: Assumptions that package IDs start at 0 or are contiguous can break on real-world captures like this.
- **Study notes**: Useful when validating that libvirt treats package IDs as opaque identifiers, not array indexes.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu40/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT/thread sibling relation of CPU 40.
- **Important symbol/config**: `40` (only itself listed as thread sibling in this dataset).
- **Dependencies**: Interacts with `core_id` semantics and broader host SMT expectations in parser/test logic.
- **Integration role**: Validates that libvirt handles single-entry thread sibling lists (effectively no visible SMT pair for this CPU).
- **Risks**: Code that assumes at least two siblings for SMT-capable architectures may mis-handle this case.
- **Study notes**: Good edge-case input for distinguishing “core siblings” (package scope) from “thread siblings” (same core/SMT scope).

