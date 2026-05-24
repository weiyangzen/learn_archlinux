# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu13/topology/physical_package_id

Source group: `group-031930-9f45f4a0d99a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu13/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs topology for logical CPU `cpu13`; identifies the core index this CPU belongs to.
- **Important symbols/configuration**: Contains single value `17` (`core_id`).
- **Dependencies**: Interpreted by libvirt host CPU data parsing tests that read sysfs-like trees under `tests/virhostcpudata/...`.
- **Integration role**: Contributes to reconstructed CPU topology (CPU → core mapping) for the `linux-test4` dataset.
- **Risks**: If this value is inconsistent with sibling/topology files in the same fixture, tests may fail or validate an unrealistic topology.
- **Study notes**: `core_id` is typically only unique within a physical package; pairing with `physical_package_id` is required for global uniqueness.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu13/topology/physical_package_id`

- **Purpose**: Test fixture value representing socket/package membership for logical CPU `cpu13`.
- **Important symbols/configuration**: Contains single value `1` (`physical_package_id`).
- **Dependencies**: Used alongside `core_id` and other topology fixture files during libvirt CPU topology parsing tests.
- **Integration role**: Places `cpu13` in physical package/socket `1`, enabling multi-socket topology validation in the fixture.
- **Risks**: Wrong package ID can distort NUMA/socket-level expectations and break comparisons against expected host topology behavior.
- **Study notes**: Combined with `core_id=17`, this implies CPU13 is modeled as core 17 on socket 1 within this test dataset.

