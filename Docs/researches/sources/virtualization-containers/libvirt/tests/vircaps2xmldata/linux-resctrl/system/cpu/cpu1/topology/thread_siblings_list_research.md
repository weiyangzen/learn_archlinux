# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/topology/thread_siblings_list

Source group: `group-030906-185127b0eea1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`/sys/devices/system/cpu/cpu1/topology/core_id`) used by libvirt `vircaps2xmldata` tests.
- **Important symbol/config**: Value is `1`, meaning logical CPU1 belongs to core ID 1 (within its package namespace).
- **Dependencies**: Interpreted together with `physical_package_id`, `core_siblings_list`, and `thread_siblings_list` in the same fixture tree.
- **Integration role**: Helps test capability/XML generation logic that maps host CPU topology into internal structures and output XML.
- **Risks**: If other sibling/package files are changed without this value being updated consistently, topology inference tests can become misleading or flaky.
- **Study notes**: In Linux topology, `core_id` is package-local, not globally unique across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package as CPU1.
- **Important symbol/config**: Value `0-5` indicates package peers are CPUs 0 through 5.
- **Dependencies**: Must align with per-CPU `physical_package_id` files across CPUs `0..5` in this dataset.
- **Integration role**: Supports package/socket-level topology parsing in libvirt test conversion paths.
- **Risks**: Range format parsing (`0-5`) is a specific kernel text encoding; parser regressions often show up here first.
- **Study notes**: `core_siblings_list` is broader than SMT siblings; it is package-level affinity, not thread-level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of CPU1.
- **Important symbol/config**: Value `0` means CPU1 is on physical package 0.
- **Dependencies**: Should be consistent with `core_siblings_list` (`0-5`) and other CPUs’ package IDs in this fixture.
- **Integration role**: Used by topology grouping logic when generating capabilities data for tests.
- **Risks**: Package ID mismatches can silently alter NUMA/socket interpretations in generated XML expectations.
- **Study notes**: Package IDs are kernel-reported numeric labels; they are not necessarily contiguous on all systems, but this fixture uses a simple contiguous case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of CPU1.
- **Important symbol/config**: Value `1` indicates CPU1 has no distinct hyperthread sibling in this test topology view.
- **Dependencies**: Interacts with `core_id=1`; a single-entry thread sibling list implies effectively 1 thread per core for CPU1 in this fixture.
- **Integration role**: Validates libvirt handling of non-SMT (or SMT-disabled) style topology inputs.
- **Risks**: If the broader fixture intends SMT elsewhere, single-value lists can create asymmetric cases that need explicit expected outputs.
- **Study notes**: Contrast with `core_siblings_list`: thread siblings are per-core SMT peers; package siblings are all CPUs in socket.

