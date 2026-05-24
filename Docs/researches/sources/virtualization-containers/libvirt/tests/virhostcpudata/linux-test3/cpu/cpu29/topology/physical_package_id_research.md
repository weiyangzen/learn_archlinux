# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu29/topology/physical_package_id

Source group: `group-031859-a844552e5d73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu29/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology in libvirt host CPU data tests.
- **Observed value / symbol**: `core_id = 1` (for logical CPU `cpu29`).
- **Dependencies**: Consumed with sibling topology files under the same CPU node (notably `physical_package_id`, likely also thread/core sibling metadata in adjacent files).
- **Integration role**: Helps libvirt test code validate parsing and reconstruction of per-CPU topology from sysfs-like fixture data.
- **Risks**:  
  - If this value is inconsistent with other CPUs in the fixture, topology grouping assertions may fail.  
  - Single-line scalar format is brittle to whitespace/formatting edits.
- **Study notes**: Treat as ground-truth input data, not computed output. Verify consistency across all `cpu*/topology/core_id` entries when debugging topology-related test failures.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu29/topology/physical_package_id`

- **Purpose**: Fixture value identifying the socket/package for logical CPU `cpu29`.
- **Observed value / symbol**: `physical_package_id = 3`.
- **Dependencies**: Interpreted together with `core_id` and other CPU topology attributes for the same test dataset (`linux-test3`).
- **Integration role**: Enables tests to confirm libvirt maps CPUs to the correct physical package (socket) during host capability/topology parsing.
- **Risks**:  
  - Mismatch with expected package distribution across dataset can cause subtle topology regressions in tests.  
  - Manual edits can silently skew NUMA/socket assumptions in fixture-based assertions.
- **Study notes**: Use alongside package IDs of neighboring CPUs to infer intended socket layout for `linux-test3`; avoid reading this file in isolation when diagnosing failures.

