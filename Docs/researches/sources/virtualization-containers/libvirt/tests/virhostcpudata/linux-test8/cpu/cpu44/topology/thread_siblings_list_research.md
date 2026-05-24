# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu44/topology/thread_siblings_list

Source group: `group-032107-6c79c96d7890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu44/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, representing `cpu44`’s core index within its package.
- **Important symbol/config**: Value is `3` (core ID).
- **Dependencies**: Interpreted alongside sibling/package topology files in the same mock tree (`thread_siblings_list`, `physical_package_id`), and whatever parser in libvirt tests reads sysfs-style topology fields.
- **Integration role**: Helps libvirt host CPU discovery tests validate mapping of logical CPU `44` to core identity.
- **Risks**: If this value is inconsistent with sibling CPUs’ `core_id` entries, tests may pass/fail for the wrong reason (fixture drift).
- **Study notes**: In Linux topology data, `core_id` is not the logical CPU number; it groups SMT threads that share one core.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu44/topology/physical_package_id`

- **Purpose**: Encodes which physical CPU socket/package contains logical CPU `44`.
- **Important symbol/config**: Value is `0` (package/socket 0).
- **Dependencies**: Must align with other CPUs in this fixture and with parser expectations for package-level grouping.
- **Integration role**: Supports validation of socket/package topology reconstruction in libvirt host CPU data handling.
- **Risks**: Mismatched package IDs across related CPUs can break NUMA/socket interpretation in tests.
- **Study notes**: `physical_package_id` is socket-level metadata; multiple cores/threads should commonly share it.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu44/topology/thread_siblings_list`

- **Purpose**: Declares SMT thread siblings for logical CPU `44`.
- **Important symbol/config**: Value `40,44` indicates CPUs `40` and `44` are sibling threads on the same physical core.
- **Dependencies**: Should correspond to matching sibling metadata under `cpu40` and consistent `core_id` relationships.
- **Integration role**: Critical for testing how libvirt detects hyperthreading relationships from sysfs-like input.
- **Risks**: Asymmetry (e.g., `cpu40` not listing `40,44`) can introduce subtle fixture corruption and misleading test outcomes.
- **Study notes**: `thread_siblings_list` is often the clearest indicator of SMT pairing; verify bidirectional consistency when auditing fixture quality.

