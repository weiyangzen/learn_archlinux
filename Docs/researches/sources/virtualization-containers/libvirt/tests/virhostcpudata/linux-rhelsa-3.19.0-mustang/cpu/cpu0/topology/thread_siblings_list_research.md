# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031231-7e33719d7338`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/topology/core_id`

- **Purpose**: Test-fixture value mirroring Linux sysfs CPU topology for `cpu0`’s core ID.
- **Important symbol/config**: `0` means logical CPU0 belongs to core index 0 within its package.
- **Dependencies**: Parsed by libvirt host CPU data test logic that emulates reads from `/sys/devices/system/cpu/.../topology/core_id`.
- **Integration role**: Helps validate libvirt’s topology parsing/mapping from kernel-like files into internal CPU/core structures.
- **Risks**: If inconsistent with sibling/package files, tests may pass/fail for the wrong reason (bad fixture coherence).
- **Study notes**: Compare with `thread_siblings_list`; here both indicate no SMT sibling for CPU0 in this fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package as CPU0.
- **Important symbol/config**: `0-7` encodes a CPU mask/list covering CPUs 0 through 7.
- **Dependencies**: Relies on Linux list format parsing in test code (`N-M` range syntax).
- **Integration role**: Drives socket/package-level topology expectations (package span = 8 logical CPUs).
- **Risks**: Range parsing bugs or mismatch with per-CPU `physical_package_id` can produce misleading topology test outcomes.
- **Study notes**: Cross-check every `cpuX/topology/physical_package_id`; all CPUs in `0-7` should typically report package `0` for consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package ID of CPU0.
- **Important symbol/config**: `0` indicates CPU0 is on package/socket 0.
- **Dependencies**: Consumed with `core_siblings_list` and other CPUs’ package IDs to reconstruct socket topology.
- **Integration role**: Validates libvirt’s host-capability modeling across NUMA/socket/core dimensions.
- **Risks**: Single-value file is easy to overlook; wrong package ID silently invalidates package-level expectations.
- **Study notes**: Should be aligned with package membership implied by `core_siblings_list` (`0-7`).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of CPU0.
- **Important symbol/config**: `0` means only itself is in the thread sibling set (no hyperthread pair for CPU0).
- **Dependencies**: Parsed using Linux CPU list semantics, same parser path as other sibling-list fixtures.
- **Integration role**: Establishes per-core threading expectations used by libvirt when computing threads-per-core.
- **Risks**: If other CPUs in the same core imply SMT but this file does not, test fixture becomes internally contradictory.
- **Study notes**: Together with `core_id=0`, this suggests 1 thread for core 0 in this captured host snapshot.

