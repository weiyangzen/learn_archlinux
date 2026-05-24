# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu4/topology/physical_package_id

Source group: `group-031883-b566dc97c578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology (`.../cpu4/topology/core_id`) for libvirt host CPU data parsing tests.
- **Important symbol/configuration**: Value is `1`, meaning logical CPU `cpu4` is assigned to core ID 1 (within its package).
- **Dependencies**: Consumed indirectly by libvirt test code that reads synthetic `virhostcpudata` trees shaped like `/sys/devices/system/cpu/*`.
- **Integration role**: Works with sibling topology files (`physical_package_id`, likely thread/core sibling maps elsewhere) to validate CPU topology reconstruction logic.
- **Risks**: By itself, this scalar is ambiguous; incorrect pairing with sibling files can create inconsistent topology expectations (e.g., wrong socket/core/thread mapping).
- **Study notes**: Verify consistency across all `cpu*/topology/*` entries in `linux-test3` when debugging test failures in host topology detection.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Test fixture value corresponding to Linux sysfs socket/package identifier for `cpu4`.
- **Important symbol/configuration**: Value is `0`, placing `cpu4` in physical package (socket) 0.
- **Dependencies**: Used by libvirt’s test-time host CPU data loader alongside `core_id` and other topology metadata.
- **Integration role**: Establishes socket membership for `cpu4`; combined with `core_id=1` helps test multi-core/multi-thread topology assembly rules.
- **Risks**: If package IDs across CPUs are not coherent in fixture set, tests may pass/fail for the wrong reason (fixture error vs parser error).
- **Study notes**: Compare package IDs across all CPUs in `linux-test3` to confirm intended socket count and ensure expected NUMA/socket behavior in related tests.

