# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu4/topology/thread_siblings_list

Source group: `group-032097-e5620af68c99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, giving `cpu4`’s core identifier.
- **Important symbol/config**: `core_id = 1`.
- **Dependencies**: Consumed with sibling topology files under the same `cpu4/topology/` directory (notably `physical_package_id`, `thread_siblings_list`) by libvirt host CPU data parsing tests.
- **Integration role**: Helps libvirt tests reconstruct logical-to-physical CPU mapping for the `linux-test8` dataset.
- **Risks**: If this value is inconsistent with sibling lists or other CPUs’ `core_id`s, topology parsing tests may pass/fail for the wrong reason.
- **Study notes**: `core_id` is package-local; it is meaningful only when combined with package and thread-sibling data.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of `cpu4`.
- **Important symbol/config**: `physical_package_id = 0`.
- **Dependencies**: Interpreted together with per-CPU topology files across the same test snapshot.
- **Integration role**: Confirms `cpu4` belongs to package/socket `0` in test expectations.
- **Risks**: Wrong package ID can misrepresent NUMA/socket layout and skew scheduler/topology-related test behavior.
- **Study notes**: Package IDs are host/kernel-reported integers; tests rely on stable fixture consistency, not on global semantic naming.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/hyperthread sibling relationship of `cpu4`.
- **Important symbol/config**: `thread_siblings_list = 0,4`.
- **Dependencies**: Must align with sibling CPU entries (e.g., `cpu0` should reciprocally include `4`) and with `core_id`.
- **Integration role**: Drives test reconstruction of thread-level topology (which logical CPUs share a physical core).
- **Risks**: Asymmetric or malformed sibling lists can produce incorrect CPU affinity/topology models in tests.
- **Study notes**: `0,4` implies `cpu4` shares a core with `cpu0`; together with `core_id=1`, this indicates fixture-specific core numbering that should be validated across the full snapshot rather than assumed from CPU index.

