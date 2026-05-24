# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu14/topology/physical_package_id

Source group: `group-031827-e49e1d3b02e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu14/topology/core_id`
- **Purpose**: Fixture value for Linux sysfs-like CPU topology, indicating the core index for logical CPU `cpu14`.
- **Important symbol/config**: Raw value is `3` (single-line integer).
- **Dependencies**: Parsed together with other topology fields (`physical_package_id`, thread/core sibling masks, etc.) by libvirt host CPU data test code.
- **Integration role**: Helps the `linux-test3` dataset model a multi-core/multi-socket machine so topology detection logic can be validated.
- **Risks**:  
  - If this value is inconsistent with sibling maps or other CPUs’ topology entries, tests may fail or validate an impossible topology.  
  - Implicit assumption that `core_id` semantics match kernel sysfs expectations.
- **Study notes**: Verify `cpu14`’s sibling/thread entries and compare with other `cpu*/topology/core_id` files to confirm numbering scheme (per package vs global indexing behavior in fixture).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu14/topology/physical_package_id`
- **Purpose**: Fixture value for socket/package placement of logical CPU `cpu14`.
- **Important symbol/config**: Raw value is `2` (single-line integer), meaning CPU 14 is assigned to package/socket 2 in this test model.
- **Dependencies**: Interpreted with `core_id` and package-wide sibling data to reconstruct socket/core/thread hierarchy.
- **Integration role**: Contributes to validating libvirt’s host topology parsing for systems with multiple physical packages.
- **Risks**:  
  - Misalignment with other CPUs’ `physical_package_id` values can break expected package grouping in tests.  
  - Overfitting to one topology layout if fixture is reused beyond intended scenario.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` entries in `linux-test3` to map full socket distribution and ensure test intent (e.g., number of packages) is explicit.

