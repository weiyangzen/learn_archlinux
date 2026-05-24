# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu30/topology/physical_package_id

Source group: `group-031863-3cfd99ff07ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu30/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology in a libvirt test dataset (`linux-test3`), representing `cpu30`’s core index within its socket/package.
- **Important symbol/config**: Literal value `1` (the `core_id` for logical CPU 30).
- **Dependencies**: Consumed with adjacent topology fixture files (for example `physical_package_id`, likely siblings/thread info) by libvirt host CPU data parsing tests.
- **Integration role**: Part of a synthetic/recorded sysfs-like tree used to validate libvirt CPU topology detection and mapping logic.
- **Risks**:  
  - If this value is inconsistent with other `cpu30` topology files, tests may fail or validate the wrong behavior.  
  - Changing it can silently alter expected topology semantics across parser tests.
- **Study notes**: Interpreted alone, `core_id=1` means logical CPU 30 maps to core index 1 (final topology meaning depends on other fixture fields).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu30/topology/physical_package_id`

- **Purpose**: Fixture value representing socket/package placement for logical `cpu30` in the same libvirt topology test dataset.
- **Important symbol/config**: Literal value `2` (the physical package/socket ID).
- **Dependencies**: Must align with `core_id` and other per-CPU topology fixture files consumed by virhostcpudata-related tests.
- **Integration role**: Supplies package-level topology input so libvirt can reconstruct multi-socket layout during test parsing.
- **Risks**:  
  - Inconsistent package IDs across CPUs can produce invalid topology expectations or brittle tests.  
  - Off-by-one assumptions (0-based vs observed IDs) can mislead analysis when extending fixtures.
- **Study notes**: Combined with the paired file, this indicates `cpu30` is modeled on package/socket `2`, core `1` within that package.

