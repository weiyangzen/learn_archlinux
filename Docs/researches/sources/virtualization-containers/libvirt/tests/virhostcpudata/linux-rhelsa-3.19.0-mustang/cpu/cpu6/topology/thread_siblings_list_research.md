# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu6/topology/thread_siblings_list

Source group: `group-031243-99451f41051c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu6/topology/core_id`

- **Purpose**: Fixture value for CPU6’s `core_id` in a libvirt host-CPU test dataset (mirrors Linux sysfs topology layout).
- **Important symbol/config**: `6` (CPU6 belongs to core ID 6).
- **Dependencies**: Consumed by test code that reads `cpu/*/topology/core_id` from the `virhostcpudata` tree.
- **Integration role**: Helps validate libvirt CPU-topology parsing and internal core/thread/socket mapping for this captured host profile.
- **Risks**: If this value is inconsistent with sibling files, tests may pass/fail for the wrong reason or represent impossible topology.
- **Study notes**: Compare with `thread_siblings_list` and `core_siblings_list` to confirm this is a single-thread-per-core layout for this CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu6/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package (socket-level sibling mask/list) with CPU6.
- **Important symbol/config**: `0-7` (CPU6 is grouped with CPUs 0 through 7 at package scope).
- **Dependencies**: Parsed alongside other topology files by libvirt test logic emulating Linux sysfs CPU topology.
- **Integration role**: Defines socket-level grouping; supports validation of package boundaries and CPU affinity/topology interpretation.
- **Risks**: Range-format parsing bugs (`0-7`) or mismatch with `physical_package_id` can skew detected NUMA/socket topology.
- **Study notes**: This implies an 8-CPU package view in this fixture; verify other CPUs in this dataset mirror the same package list.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Fixture for CPU6’s socket/package identifier.
- **Important symbol/config**: `0` (CPU6 is in package/socket 0).
- **Dependencies**: Used with `core_siblings_list` and per-CPU topology files to reconstruct full host CPU hierarchy.
- **Integration role**: Anchors CPU6 to package 0 for tests that verify package-aware scheduling/topology reporting.
- **Risks**: Incorrect package IDs can silently distort package counts and placement logic in tests.
- **Study notes**: Cross-check that CPUs listed in `core_siblings_list` also map to package `0` in their own `physical_package_id` files.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu6/topology/thread_siblings_list`

- **Purpose**: Fixture for logical CPUs that are SMT thread siblings of CPU6 at core scope.
- **Important symbol/config**: `6` (only itself listed).
- **Dependencies**: Interpreted by topology parsers expecting Linux sysfs `thread_siblings_list` semantics.
- **Integration role**: Signals no additional SMT sibling for CPU6 in this dataset, affecting detected threads-per-core.
- **Risks**: If other topology files imply SMT but this remains singleton, tests may encode contradictory topology assumptions.
- **Study notes**: Singleton thread sibling list typically indicates SMT disabled/absent for this core in the fixture snapshot.

