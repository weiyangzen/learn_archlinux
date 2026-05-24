# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu88/topology/thread_siblings_list

Source group: `group-031413-6c5bcd94ab60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu88/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology parsing tests (`virhostcpudata`) for logical CPU `88`.
- **Important symbol/config**: `core_id = 2096` (kernel-exposed core identifier, not required to be small/contiguous).
- **Dependencies**: Linux sysfs topology semantics (`/sys/devices/system/cpu/cpu*/topology/core_id`); libvirt test readers that parse numeric text files.
- **Integration role**: Contributes to reconstructing host core grouping in the `linux-subcores1` dataset used by libvirt tests.
- **Risks**: Parsers or assumptions expecting dense/small IDs may fail; this high ID helps catch that class of bug.
- **Study notes**: Treat `core_id` as an opaque grouping key scoped by package, not as an index.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu88/topology/core_siblings_list`

- **Purpose**: Declares CPUs in the same core-level sibling domain as `cpu88`.
- **Important symbol/config**: `core_siblings_list = 80,88,96,104,112`.
- **Dependencies**: Linux list encoding format in topology files; libvirt logic that tokenizes comma/range CPU lists.
- **Integration role**: Validates that libvirt preserves/understands non-trivial sibling sets (multiple logical CPUs related at core scope).
- **Risks**: Misinterpreting list semantics (e.g., assuming only 1–2 entries) can break topology modeling.
- **Study notes**: This dataset appears designed to exercise “subcores” behavior where sibling relationships are broader than simple SMT pairs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu88/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of `cpu88`.
- **Important symbol/config**: `physical_package_id = 16`.
- **Dependencies**: Kernel sysfs package ID exposure; libvirt host CPU topology aggregation by package.
- **Integration role**: Anchors `cpu88` to package/socket `16` during topology reconstruction and comparison tests.
- **Risks**: Code assuming package IDs start at 0 or are contiguous can misgroup CPUs.
- **Study notes**: Package ID should be treated as an identifier label, not a guaranteed ordinal.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu88/topology/thread_siblings_list`

- **Purpose**: Declares thread-level siblings for `cpu88` (SMT peer set).
- **Important symbol/config**: `thread_siblings_list = 88` (self-only).
- **Dependencies**: Linux thread sibling sysfs format; libvirt SMT/thread detection logic.
- **Integration role**: Provides a test case where no additional SMT sibling is present for this logical CPU.
- **Risks**: Logic that assumes at least two thread siblings may mis-detect SMT state.
- **Study notes**: Combined with multi-entry `core_siblings_list`, this distinguishes thread-level vs core-level sibling domains clearly.

