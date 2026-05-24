# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu11/topology/physical_package_id

Source group: `group-031926-5900d3c5e9d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu11/topology/core_id`

- **Purpose**: Test-fixture leaf value for CPU topology, representing the Linux `core_id` for logical CPU `cpu11`.
- **Important symbol/configuration**: Value is `9`, meaning this logical CPU is mapped to core ID 9 (within whatever package/socket context the fixture defines).
- **Dependencies**: Interpreted together with sibling topology fixture files (for the same CPU and other CPUs), especially `physical_package_id`, thread sibling data, and overall test dataset `linux-test4`.
- **Integration role**: Used by libvirt host CPU data parsing tests to validate that topology extraction from Linux-style CPU metadata is read and modeled correctly.
- **Risks**: By itself, this scalar has no validation context; mismatches only surface when cross-checked against other per-CPU topology files. Easy to misread as globally unique when it is typically package-scoped.
- **Study notes**: Confirm how libvirt’s test harness treats `core_id` scope (package-local vs host-global) and whether CPU11 is expected to share this core ID with SMT siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Test-fixture value for socket/package placement of logical CPU `cpu11`.
- **Important symbol/configuration**: Value is `1`, indicating CPU11 belongs to physical package/socket 1 in this fixture.
- **Dependencies**: Must align with `core_id` and all other CPUs’ `physical_package_id` values in `linux-test4` to form a coherent multi-socket topology.
- **Integration role**: Supports libvirt tests that verify package/socket detection and CPU grouping from Linux host topology data.
- **Risks**: Incorrect package IDs can silently distort NUMA/socket assumptions in test expectations; correctness depends on consistency across the entire fixture tree.
- **Study notes**: Compare package distribution across `cpu*/topology/physical_package_id` in `linux-test4` to confirm intended socket split and pairing with core/thread topology.

