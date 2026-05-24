# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu46/topology/thread_siblings_list

Source group: `group-032111-5c95ab787af1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu46/topology/core_id`

- **Purpose**: Provides the Linux sysfs core identifier for logical CPU `46` in this test fixture.
- **Important symbols/configuration**: Value is `3`, meaning CPU 46 is mapped to core index 3 (within its package/NUMA topology as represented by fixture data).
- **Dependencies**: Consumed alongside sibling topology files (`thread_siblings_list`, `physical_package_id`) and likely parsed by libvirt host CPU topology test logic.
- **Integration role**: Helps validate that libvirt’s CPU discovery/parsing reproduces expected core-level topology from kernel-style sysfs snapshots.
- **Risks**: On its own, `core_id` is ambiguous without package/socket context; incorrect assumptions can happen if tooling treats core IDs as globally unique.
- **Study notes**: Cross-check with package ID and sibling list to infer SMT pairing and socket-local core mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu46/topology/physical_package_id`

- **Purpose**: Declares socket/package assignment for logical CPU `46`.
- **Important symbols/configuration**: Value is `2`, indicating CPU 46 belongs to physical package (socket) 2 in this fixture.
- **Dependencies**: Interpreted with per-CPU topology fields (`core_id`, sibling masks/lists) and broader fixture directory layout.
- **Integration role**: Supports validation of multi-socket topology handling in libvirt test coverage.
- **Risks**: Package numbering is platform/fixture-defined; code/tests must not assume contiguous or single-socket environments.
- **Study notes**: Combine with all CPUs’ `physical_package_id` files to reconstruct socket distribution and detect cross-socket SMT assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu46/topology/thread_siblings_list`

- **Purpose**: Encodes SMT thread siblings for logical CPU `46`.
- **Important symbols/configuration**: Value `42,46` indicates CPUs 42 and 46 are sibling threads of the same physical core.
- **Dependencies**: Works with `core_id` and `physical_package_id`; parser behavior may mirror Linux `/sys/devices/system/cpu/*/topology/thread_siblings_list`.
- **Integration role**: Key input for verifying libvirt’s interpretation of hyperthreading relationships and vCPU pinning/topology decisions in tests.
- **Risks**: Format-sensitive parsing (`comma-separated list` here; other systems may expose ranges) can cause brittle tests if parser assumptions are narrow.
- **Study notes**: Validate reciprocal consistency by checking CPU 42’s sibling list should also include `42,46`; mismatches would indicate fixture or parser issues.

