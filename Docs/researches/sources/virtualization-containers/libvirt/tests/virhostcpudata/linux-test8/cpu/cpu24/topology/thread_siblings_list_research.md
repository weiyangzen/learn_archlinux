# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu24/topology/thread_siblings_list

Source group: `group-032063-8a61651db078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu24/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology for logical CPU `24`; used by libvirt host CPU data parsing tests.
- **Important symbol/config**: Scalar value `6` (core ID within package).
- **Dependencies**: Consumed with sibling topology files under the same `cpu24/topology/` directory (`physical_package_id`, `thread_siblings_list`, etc.) by test code that reconstructs CPU/core/thread relationships.
- **Integration role**: Helps validate that libvirt correctly maps logical CPUs to physical cores when ingesting host topology snapshots.
- **Risks**:  
  - Assumes kernel/sysfs formatting remains compatible with fixture expectations.  
  - Core numbering is platform-specific; misuse outside this fixture set could cause wrong assumptions.
- **Study notes**: `core_id=6` is only meaningful when correlated with package ID and sibling list; alone it does not identify SMT peers.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu24/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU `24`.
- **Important symbol/config**: Scalar value `0` (CPU package/socket 0).
- **Dependencies**: Parsed together with per-CPU topology files to build socket-aware topology in tests.
- **Integration role**: Verifies libvirt’s package/socket detection and grouping logic for NUMA/topology-sensitive features.
- **Risks**:  
  - Single-package value may under-exercise multi-socket edge cases.  
  - Fixture drift from real hardware layouts can hide parser regressions.
- **Study notes**: Confirms CPU24 belongs to package 0; combine with `core_id` and `thread_siblings_list` to derive full placement.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu24/topology/thread_siblings_list`

- **Purpose**: Fixture expressing SMT thread siblings for logical CPU `24`.
- **Important symbol/config**: CSV/range-style list `24,28` (CPU24 shares a core with CPU28).
- **Dependencies**: Relies on Linux sysfs sibling-list formatting; interpreted by libvirt test parsers expecting sibling sets.
- **Integration role**: Critical for validating hyperthread/SMT topology handling (pairing logical CPUs on the same core).
- **Risks**:  
  - Parser bugs around list formats (comma/range variants) are a common failure point.  
  - If fixture assumes SMT enabled, behavior differs on non-SMT hosts.
- **Study notes**: This sibling pairing should align with shared `core_id` and `physical_package_id` across CPUs 24 and 28 in the same dataset.

