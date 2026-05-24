# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu55/topology/thread_siblings_list

Source group: `group-032131-0255270fbfe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu55/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology for logical CPU `55`; records the core index within a socket.
- **Important symbol/config**: Value `5` (core ID).
- **Dependencies**: Consumed alongside sibling topology files (`physical_package_id`, `thread_siblings_list`) by libvirt host CPU-data parsing tests.
- **Integration role**: Helps validate that libvirt correctly reconstructs host core/thread layout from per-CPU topology files.
- **Risks**: `core_id` numbering is platform/kernel-dependent and not globally unique without socket context; tests must combine it with package ID.
- **Study notes**: Interpret as a local identifier within package/socket, not as a unique machine-wide core key.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu55/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of logical CPU `55`.
- **Important symbol/config**: Value `3` (physical package/socket ID).
- **Dependencies**: Paired with `core_id` and sibling list to build complete CPU topology assertions.
- **Integration role**: Verifies libvirt grouping of CPUs by socket in host capability detection paths.
- **Risks**: Package IDs are firmware/kernel-enumeration artifacts and may be sparse/non-zero-based across systems; fixture-specific assumptions should stay local to this dataset.
- **Study notes**: Use with `core_id=5` to identify CPU55 as core 5 in socket/package 3.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu55/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT sibling set for logical CPU `55`.
- **Important symbol/config**: Value `51,55` (comma-separated sibling CPUs sharing one physical core).
- **Dependencies**: Cross-checks with per-CPU topology entries for CPUs 51 and 55 and with libvirt parser logic for sibling masks/lists.
- **Integration role**: Confirms libvirt detects hyperthread pairs and models thread topology correctly.
- **Risks**: Format handling (list/range parsing) can be error-prone; inconsistency with sibling CPU directories would cause brittle tests.
- **Study notes**: Indicates 2-way SMT for this core in this fixture (`cpu55` is paired with `cpu51`).

