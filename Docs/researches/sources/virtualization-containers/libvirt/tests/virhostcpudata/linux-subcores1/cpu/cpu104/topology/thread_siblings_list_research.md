# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu104/topology/thread_siblings_list

Source group: `group-031256-47e31ad509ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu104/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs `core_id` of logical CPU `104`.
- **Important symbol/config**: `2152` (core identifier as exposed by kernel topology).
- **Dependencies**: Consumed with sibling topology files in the same `cpu104/topology/` directory; interpreted by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt preserves/parses non-trivial core IDs (not small contiguous numbers).
- **Risks**: Large numeric IDs can expose assumptions/bugs in code that expects dense or small core numbering.
- **Study notes**: Treat as opaque kernel-provided identifier; meaning is only reliable when correlated with sibling/package fields.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu104/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs considered package-level siblings of CPU `104`.
- **Important symbol/config**: `80,88,96,104,112`.
- **Dependencies**: Must align with `physical_package_id` and other CPU topology fixture entries in this dataset.
- **Integration role**: Exercises parsing of comma-separated CPU lists and socket/package sibling grouping.
- **Risks**: Parsers may wrongly assume contiguous ranges (`80-112`) instead of sparse lists; order/format sensitivity bugs.
- **Study notes**: Sparse stepping suggests a constrained/subcore topology scenario rather than full dense CPU visibility.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu104/topology/physical_package_id`

- **Purpose**: Fixture for socket/package assignment of CPU `104`.
- **Important symbol/config**: `16` (physical package ID).
- **Dependencies**: Should be consistent with `core_siblings_list` membership and other CPUs in package `16`.
- **Integration role**: Verifies libvirt maps logical CPUs to the correct physical package in host topology modeling.
- **Risks**: Code that assumes low package counts or package IDs starting at `0` can mis-handle this value.
- **Study notes**: Package ID is kernel-enumerated, not necessarily sequential across environments.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu104/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of CPU `104` within its core.
- **Important symbol/config**: `104` only.
- **Dependencies**: Interpreted alongside `core_id`; should reflect thread topology for that core in this scenario.
- **Integration role**: Tests single-entry sibling lists (no visible SMT peer) and ensures parser handles that correctly.
- **Risks**: Logic may incorrectly infer SMT must have 2+ entries; could break on single-thread-per-core or SMT-disabled cases.
- **Study notes**: Single-element list indicates only this logical CPU is present for its thread-sibling set in the captured host data.

