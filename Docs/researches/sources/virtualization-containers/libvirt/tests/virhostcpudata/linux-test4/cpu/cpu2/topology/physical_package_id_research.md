# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu2/topology/physical_package_id

Source group: `group-031936-08b516e4f8fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu2/topology/core_id`

- **Purpose**: Provides the Linux sysfs CPU topology value for CPU2’s `core_id` in a libvirt host CPU data test fixture.
- **Important symbol/config**: Value is `8`, meaning logical CPU `cpu2` is mapped to core identifier 8 (within its package’s numbering scheme).
- **Dependencies**: Consumed by libvirt test code that parses mock/sysfs-like topology files under `tests/virhostcpudata/...`.
- **Integration role**: Works with sibling topology files (for example `physical_package_id`, thread/core sibling masks in nearby paths) to reconstruct expected socket/core/thread layout during test validation.
- **Risks**: `core_id` semantics are kernel/architecture-dependent (not guaranteed globally contiguous or unique across packages), so assertions must combine this with package/socket context.
- **Study notes**: Treat this as fixture data, not a standalone invariant; verify consistency against other CPUs in `linux-test4` before inferring topology rules.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Supplies CPU2’s socket/package assignment in the same libvirt topology fixture.
- **Important symbol/config**: Value is `0`, indicating CPU2 belongs to physical package (socket) 0.
- **Dependencies**: Parsed alongside `core_id` and other topology attributes by libvirt host CPU detection/parsing tests.
- **Integration role**: Provides package scope needed to disambiguate core IDs and validate multi-socket topology modeling in test expectations.
- **Risks**: On real systems package numbering may be sparse or non-zero-based; tests relying on strict numbering patterns can become brittle if fixture assumptions are overgeneralized.
- **Study notes**: Interpret `physical_package_id=0` jointly with all CPUs in the fixture to understand whether the scenario is single-socket or part of a larger synthetic topology map.

