# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/topology/thread_siblings_list

Source group: `group-030988-a239343f3aae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/topology/core_id`
- **Purpose**: Fixture value for Linux CPU topology, identifying CPU104’s core identifier (`2152`) in this test host snapshot.
- **Important symbol/config**: `core_id=2152` (integer string).
- **Dependencies**: Consumed by libvirt test code that parses sysfs-like topology files under `virhostcpudata`.
- **Integration role**: Helps reconstruct core/thread grouping logic for host CPU modeling and capability detection.
- **Risks**: Large/non-sequential IDs can break code that incorrectly assumes compact or low core IDs.
- **Study notes**: Treat as opaque numeric identity scoped to package/topology context, not as a CPU index.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/topology/core_siblings_list`
- **Purpose**: Declares CPUs in the same physical package as CPU104 for this fixture (`104,112`).
- **Important symbol/config**: `core_siblings_list=104,112` (CPU list format).
- **Dependencies**: Parser must support Linux cpulist syntax (comma-separated ranges/items).
- **Integration role**: Used to derive socket/package affinity and NUMA/placement-relevant topology behavior in tests.
- **Risks**: Misparsing cpulist formats can cause wrong package membership and bad scheduling decisions.
- **Study notes**: Cross-check consistency with `physical_package_id` and other sibling files during topology validation.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/topology/physical_package_id`
- **Purpose**: Fixture socket/package ID for CPU104 (`16`).
- **Important symbol/config**: `physical_package_id=16`.
- **Dependencies**: Topology assembly logic combines this with sibling/core data.
- **Integration role**: Anchors CPU104 to a package, supporting host CPU hierarchy reconstruction in tests.
- **Risks**: Assuming package IDs are dense/0-based may fail on real hardware-like fixtures.
- **Study notes**: Validate this matches peer CPUs listed in `core_siblings_list`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu104/topology/thread_siblings_list`
- **Purpose**: Lists logical CPUs sharing a core with CPU104; here only `104`.
- **Important symbol/config**: `thread_siblings_list=104`.
- **Dependencies**: Consumer expects Linux cpulist semantics even for single-element lists.
- **Integration role**: Indicates per-core SMT sibling relationship for test topology behavior.
- **Risks**: Single-entry sibling list may represent SMT-off or partial/offline topology; code must not assume at least two siblings.
- **Study notes**: Compare with `core_id` and neighboring CPU directories (e.g., cpu112) to confirm whether this fixture models disabled or absent hyperthread pairing.

