# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu10/topology/physical_package_id

Source group: `group-031819-55e1ae64f10f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu10/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology, giving `cpu10`’s core index within its package.
- **Important symbol/config:** Raw scalar content is `2` (newline-terminated), matching `/sys/devices/system/cpu/cpu10/topology/core_id` style data.
- **Dependencies:** Consumed by libvirt host CPU data parsing tests (`virhostcpudata` fixture reader) that expect integer text files in kernel sysfs layout.
- **Integration role:** Helps validate that topology reconstruction maps `cpu10` to core ID `2`, contributing to socket/core/thread grouping logic in tests.
- **Risks:** Misalignment with sibling topology files (e.g., `thread_siblings_list`, `core_siblings_list`) can produce inconsistent synthetic topology and false test outcomes.
- **Study notes:** Verify this value is coherent with all `cpu*/topology/core_id` entries in `linux-test3` to confirm expected multi-core numbering pattern.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu10/topology/physical_package_id`
- **Purpose:** Fixture value identifying which physical CPU package/socket contains `cpu10`.
- **Important symbol/config:** Raw scalar content is `2` (newline-terminated), mirroring `/sys/devices/system/cpu/cpu10/topology/physical_package_id`.
- **Dependencies:** Parsed by the same host topology test machinery; depends on kernel-like directory/file naming and integer payload conventions.
- **Integration role:** Drives socket-level grouping in the `linux-test3` scenario, ensuring `cpu10` is assigned to package/socket `2` during test topology assembly.
- **Risks:** If package IDs across CPUs are inconsistent with intended fixture design, NUMA/socket-sensitive logic tests may pass/fail for the wrong reason.
- **Study notes:** Cross-check package distribution across all CPUs in this fixture to infer expected socket count and validate test intent around multi-socket handling.

