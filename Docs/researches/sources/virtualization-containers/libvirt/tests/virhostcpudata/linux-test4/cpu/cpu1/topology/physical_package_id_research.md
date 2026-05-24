# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu1/topology/physical_package_id

Source group: `group-031922-5da7a8ec35ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu1/topology/core_id`

- **Purpose**: Fixture value representing Linux CPU topology attribute `core_id` for logical CPU `cpu1`.
- **Important symbol/configuration**: Value is `2`, meaning this logical CPU is mapped to core ID 2 (within its package namespace).
- **Dependencies**: Consumed by libvirt host CPU data parsing logic/tests that read sysfs-like topology files under `cpu/*/topology/`.
- **Integration role**: Helps validate that libvirt reconstructs host topology correctly from per-CPU sysfs data in `linux-test4`.
- **Risks**:
  - `core_id` is only unique within a package, not globally; tests must combine with package/socket context.
  - If sibling-thread files are inconsistent in the fixture, topology inference could silently skew expectations.
- **Study notes**: Cross-check with `physical_package_id` and other CPUs in this dataset to confirm intended socket/core/thread layout.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Fixture value for Linux topology attribute `physical_package_id` for logical CPU `cpu1`.
- **Important symbol/configuration**: Value is `0`, indicating CPU1 belongs to physical package (socket) 0.
- **Dependencies**: Used alongside `core_id`, sibling masks, and other topology files by libvirt test code that emulates sysfs host CPU discovery.
- **Integration role**: Provides socket-level grouping input for topology assembly in `virhostcpudata` tests.
- **Risks**:
  - On some platforms this field may be absent or represented differently; fixture-based tests can miss such variability.
  - Incorrect package ID values can cause wrong NUMA/socket modeling in derived test expectations.
- **Study notes**: Interpret jointly with `core_id=2` from the same CPU directory to understand per-socket core indexing behavior in this fixture.

