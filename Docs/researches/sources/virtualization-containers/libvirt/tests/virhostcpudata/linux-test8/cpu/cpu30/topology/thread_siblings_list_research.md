# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu30/topology/thread_siblings_list

Source group: `group-032077-9b97c6b00c73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu30/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs CPU topology for logical CPU `30`; this file encodes that CPU’s core index.
- **Important symbol/config**: Value is `7` (core ID).
- **Dependencies**: Consumed with sibling topology files under the same CPU directory (`physical_package_id`, `thread_siblings_list`, etc.) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt correctly maps logical CPUs to cores when reconstructing host topology from captured test data.
- **Risks**: A mismatched `core_id` versus sibling/package files can cause subtle topology assertions to fail or mask parser bugs.
- **Study notes**: Core IDs are not necessarily globally unique across sockets; interpret together with package/socket ID.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu30/topology/physical_package_id`

- **Purpose**: Fixture for the socket/package assignment of logical CPU `30`.
- **Important symbol/config**: Value is `2` (physical package/socket ID).
- **Dependencies**: Works jointly with `core_id` and thread sibling metadata to model multi-socket layout in tests.
- **Integration role**: Enables tests to verify libvirt’s socket/core/thread grouping logic from sysfs-like input.
- **Risks**: If package ID is inconsistent with neighboring CPUs in this dataset, NUMA/socket-related topology expectations may become invalid.
- **Study notes**: Linux `physical_package_id` is platform/kernel-reported; tests using captured data should preserve internal consistency rather than assume contiguous numbering semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu30/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT thread siblings for logical CPU `30`.
- **Important symbol/config**: Value is `26,30`, indicating CPUs `26` and `30` share one physical core.
- **Dependencies**: Must align with corresponding sibling lists for CPU `26` and with `core_id`/`physical_package_id` for both CPUs.
- **Integration role**: Used by topology parsers/tests to validate hyperthread pairing detection and CPU set interpretation.
- **Risks**: Asymmetric or inconsistent sibling lists can break parser assumptions and produce misleading thread-count/core-count results.
- **Study notes**: `thread_siblings_list` is a cpulist-format string; parsers must handle commas/ranges robustly across fixtures.

