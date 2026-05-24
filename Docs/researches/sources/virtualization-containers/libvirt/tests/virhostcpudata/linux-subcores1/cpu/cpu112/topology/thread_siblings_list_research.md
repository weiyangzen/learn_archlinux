# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu112/topology/thread_siblings_list

Source group: `group-031266-75ca8c9a7789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu112/topology/core_id`

- **Purpose**: Captures Linux sysfs topology value for logical CPU `112`’s `core_id` in a libvirt host CPU data fixture.
- **Important symbol/configuration**: `2160` (core identifier as exported by kernel topology).
- **Dependencies**: Produced by kernel CPU topology reporting (`/sys/devices/system/cpu/cpu112/topology/core_id`), consumed by libvirt test parsing/validation logic.
- **Integration role**: Contributes to reconstructing per-core grouping in the `linux-subcores1` test dataset.
- **Risks**: `core_id` semantics are platform-dependent and not guaranteed contiguous; tests must avoid assumptions like small/linear IDs.
- **Study notes**: Compare with sibling files to confirm whether `core_id` is shared across SMT threads or unique per logical CPU in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu112/topology/core_siblings_list`

- **Purpose**: Records CPUs sharing the same physical core cluster/domain as CPU `112` (kernel-defined “core siblings” mask rendered as list).
- **Important symbol/configuration**: `80,88,96,104,112`.
- **Dependencies**: Kernel topology exposure (`.../core_siblings_list`), libvirt CPU-topology parser in tests.
- **Integration role**: Validates libvirt handling of non-trivial sibling sets (more than 2 entries), relevant for subcore/SMT modeling.
- **Risks**: Misreading this as strictly SMT siblings is incorrect; it is broader than `thread_siblings_list` on many architectures.
- **Study notes**: Cross-check with `physical_package_id` and `thread_siblings_list` to distinguish package-level/core-level/thread-level relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu112/topology/physical_package_id`

- **Purpose**: Stores socket/package association for CPU `112`.
- **Important symbol/configuration**: `16` (physical package/socket ID).
- **Dependencies**: Kernel sysfs topology field (`.../physical_package_id`), test consumers building NUMA/socket topology expectations.
- **Integration role**: Anchors this CPU and its siblings to package `16`, enabling socket-aware validation in host CPU data tests.
- **Risks**: Package IDs can be sparse/non-zero-based; brittle tests may fail if they assume compact numbering.
- **Study notes**: Verify all CPUs in `core_siblings_list` map to the same package in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu112/topology/thread_siblings_list`

- **Purpose**: Captures SMT thread siblings for logical CPU `112`.
- **Important symbol/configuration**: `112` only.
- **Dependencies**: Kernel SMT topology export (`.../thread_siblings_list`), libvirt topology interpretation in tests.
- **Integration role**: Indicates no additional hardware thread sibling for this CPU in fixture terms (single-entry thread sibling set).
- **Risks**: Could be misinterpreted as SMT-disabled globally; this value is per-CPU and must be interpreted with whole-fixture context.
- **Study notes**: Compare other `cpu*/thread_siblings_list` entries to determine if this is a uniform 1-thread pattern or CPU-specific.

