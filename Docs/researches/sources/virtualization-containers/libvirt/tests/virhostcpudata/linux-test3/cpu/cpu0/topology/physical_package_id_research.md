# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu0/topology/physical_package_id

Source group: `group-031815-5d278f2e76ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu0/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for `cpu0` in a mocked host CPU topology dataset.
- **Important symbol/config**: Content is `0`, indicating this logical CPU belongs to core ID 0.
- **Dependencies**: Consumed together with sibling topology files (for example `physical_package_id`, thread/core sibling maps) by libvirt host CPU data parsing tests.
- **Integration role**: Helps libvirt validate that topology extraction from filesystem-like test data correctly maps CPU-to-core relationships.
- **Risks**:  
  - Alone, value `0` is ambiguous without other CPUs’ `core_id` values (cannot distinguish single-thread core vs multi-thread core sharing ID).  
  - If fixture values drift from expected parser assumptions, tests may pass/fail for the wrong reason.
- **Study notes**: Verify this file in conjunction with all `cpu*/topology/*` entries in `linux-test3` to reconstruct expected socket/core/thread layout.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Test fixture value representing Linux sysfs `physical_package_id` (socket/package ID) for `cpu0`.
- **Important symbol/config**: Content is `0`, meaning CPU0 is assigned to package/socket 0.
- **Dependencies**: Interpreted with per-CPU package IDs across the fixture and with core/thread topology fields during host topology parsing tests.
- **Integration role**: Supports verification of libvirt logic that groups logical CPUs by physical package when building internal host CPU topology.
- **Risks**:  
  - Single value gives no package distribution insight unless compared across other CPU entries.  
  - Incorrect package IDs in fixtures can mask topology grouping bugs or create false negatives.
- **Study notes**: Cross-check package IDs for all CPUs in `linux-test3` to confirm whether this dataset models single-socket or multi-socket behavior.

