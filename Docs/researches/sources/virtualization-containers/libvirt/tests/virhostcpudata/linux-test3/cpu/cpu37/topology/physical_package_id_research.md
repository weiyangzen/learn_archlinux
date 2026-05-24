# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu37/topology/physical_package_id

Source group: `group-031877-e8b643ebdb32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu37/topology/core_id`
- **Purpose**: Test fixture value for `cpu37` core topology, mirroring Linux sysfs-style `core_id`.
- **Important symbol/config**: Contains `3` (single integer). This is the logical core identifier used by topology parsing code.
- **Dependencies**: Consumed by libvirt test logic that reads per-CPU topology files under `virhostcpudata` fixtures.
- **Integration role**: Helps validate host CPU topology reconstruction (mapping thread/CPU to core/package) in `linux-test3` dataset.
- **Risks**:
  - If inconsistent with sibling topology fields (e.g., thread siblings or package IDs), tests may model impossible hardware.
  - Ambiguity if code assumes global uniqueness vs package-local uniqueness of `core_id`.
- **Study notes**: Verify consistency against other `cpu*/topology/core_id` entries in the same fixture to confirm expected core grouping behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu37/topology/physical_package_id`
- **Purpose**: Test fixture value for socket/package assignment of `cpu37`, mirroring sysfs `physical_package_id`.
- **Important symbol/config**: Contains `3` (single integer), indicating package/socket ID.
- **Dependencies**: Parsed together with `core_id` and other topology files by libvirt CPU host-data tests.
- **Integration role**: Contributes to validation of multi-socket topology detection in the synthetic `linux-test3` host snapshot.
- **Risks**:
  - Misalignment with other CPUs’ package IDs can hide or create false NUMA/socket topology behaviors in tests.
  - Parser edge cases (newline handling, integer parsing) rely on this strict minimal format.
- **Study notes**: Cross-check all `physical_package_id` values in `linux-test3` to understand expected socket distribution and whether package IDs are contiguous.

