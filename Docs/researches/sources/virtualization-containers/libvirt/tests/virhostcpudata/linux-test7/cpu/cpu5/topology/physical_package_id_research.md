# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu5/topology/physical_package_id

Source group: `group-032017-f9531f38b6d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu5/topology/core_id`

- **Purpose**: Encodes the Linux sysfs-style CPU topology attribute `core_id` for logical CPU `cpu5` in a libvirt host CPU data test fixture.
- **Important value/config**: `5`  
  This identifies which core logical CPU 5 belongs to within its package.
- **Dependencies**: Interpreted together with sibling topology files (for the same CPU) such as `physical_package_id`, and typically compared across other `cpu*/topology/*` entries in the fixture.
- **Integration role**: Used by libvirt test logic that parses host CPU topology snapshots and validates mapping/normalization behavior.
- **Risks**: If this value is inconsistent with other CPUs’ topology entries, tests may fail or mask parser assumptions (e.g., about core numbering continuity or SMT layout).
- **Study notes**: On its own, `core_id=5` is just a label; meaning comes from cross-CPU comparison in the same dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu5/topology/physical_package_id`

- **Purpose**: Stores the `physical_package_id` for logical CPU `cpu5` in the same libvirt Linux host CPU topology fixture.
- **Important value/config**: `0`  
  Indicates CPU 5 is in socket/package 0.
- **Dependencies**: Must align with `core_id` and other CPUs’ `physical_package_id` files to represent a coherent socket/core topology.
- **Integration role**: Supports libvirt tests that verify host topology ingestion (socket/package grouping and related CPU placement logic).
- **Risks**: Incorrect package IDs can misrepresent NUMA/socket structure in tests, leading to false positives/negatives in topology-sensitive behavior.
- **Study notes**: Combined with `core_id=5`, this suggests core 5 resides in package 0 for this fixture snapshot.

