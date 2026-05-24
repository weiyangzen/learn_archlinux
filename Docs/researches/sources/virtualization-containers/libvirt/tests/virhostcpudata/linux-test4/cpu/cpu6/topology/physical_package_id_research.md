# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu6/topology/physical_package_id

Source group: `group-031944-b929e4cd9c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu6/topology/core_id`

- **Purpose**: Fixture value mirroring Linux sysfs CPU topology (`.../cpu6/topology/core_id`) for libvirt host CPU data tests.
- **Important symbol/configuration**: Scalar value `18` (CPU 6 is mapped to core ID 18 in this synthetic/recorded topology set).
- **Dependencies**: Consumed with sibling topology files (for the same CPU and other CPUs), especially `physical_package_id`, to reconstruct socket/core/thread layout.
- **Integration role**: Part of `virhostcpudata` test input (`linux-test4`) used to validate libvirt parsing/normalization of host CPU topology.
- **Risks**:  
  - Inconsistency with other per-CPU fixture files can produce misleading topology expectations.  
  - Non-sequential core IDs (like `18` for CPU 6) are valid on real systems but can confuse assumptions in tests/scripts.
- **Study notes**: Treat `core_id` as a topology label, not as CPU index; confirm interpretation alongside full `cpu*/topology/*` set before drawing core-count conclusions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Fixture value for Linux sysfs socket/package mapping (`.../cpu6/topology/physical_package_id`) in libvirt test data.
- **Important symbol/configuration**: Scalar value `0` (CPU 6 belongs to physical package/socket 0).
- **Dependencies**: Interpreted jointly with `core_id` and other CPUs’ package IDs to derive NUMA/socket-level topology expectations.
- **Integration role**: Contributes to end-to-end host topology reconstruction in `virhostcpudata` tests for `linux-test4`.
- **Risks**:  
  - If package IDs across CPUs are inconsistent with intended fixture design, socket topology assertions may fail or become ambiguous.  
  - Over-assuming single-socket behavior from one CPU’s value can lead to incorrect analysis.
- **Study notes**: `physical_package_id=0` is common even on multi-socket fixtures for CPUs on the first socket; verify distribution across all CPU directories.

