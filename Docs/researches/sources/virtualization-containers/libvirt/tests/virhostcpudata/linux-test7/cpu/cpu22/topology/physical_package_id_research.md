# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu22/topology/physical_package_id

Source group: `group-032009-2869b7d4c1be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu22/topology/core_id`

- **Purpose**: Test fixture value representing Linux CPU topology attribute `core_id` for logical CPU `cpu22`.
- **Important symbol/config**: Value is `4` (core identifier within a package/socket namespace, as exposed by sysfs).
- **Dependencies**:
  - Linux sysfs topology conventions (`/sys/devices/system/cpu/cpu*/topology/core_id`).
  - Libvirt host CPU data parsing logic in `virhostcpudata` tests.
- **Integration role**: Combined with sibling topology files (e.g., `physical_package_id`) to reconstruct expected host CPU topology during test validation.
- **Risks / caveats**:
  - `core_id` is not globally unique; uniqueness usually depends on package/socket context.
  - Incorrect assumptions about numbering origin or cross-architecture behavior can cause fragile tests.
- **Study notes**:
  - Interpret this as metadata for fixture-driven parser tests, not runtime discovery code.
  - Cross-check against other `cpu22/topology/*` files when reasoning about socket/core/thread relationships.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu22/topology/physical_package_id`

- **Purpose**: Test fixture value for Linux topology attribute `physical_package_id` for logical CPU `cpu22`.
- **Important symbol/config**: Value is `1` (socket/package index for this logical CPU).
- **Dependencies**:
  - Linux sysfs semantics (`/sys/devices/system/cpu/cpu*/topology/physical_package_id`).
  - Libvirt topology interpretation in test harnesses.
- **Integration role**: Provides package/socket context required to interpret `core_id=4` correctly and validate multi-socket topology parsing.
- **Risks / caveats**:
  - Package numbering may differ across platforms/firmware; fixture assumptions are environment-specific.
  - If related fixture files drift out of sync, topology reconstruction tests may fail or mislead.
- **Study notes**:
  - Read together with `core_id` and thread-sibling data to infer placement of `cpu22`.
  - Useful as a minimal input proving parser handling of nonzero package IDs.

