# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu32/topology/thread_siblings_list

Source group: `group-031344-418e91e80f8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu32/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology `core_id` of logical CPU `32`.
- **Important symbol/value**: `104` (core identifier as exposed by sysfs).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that read sysfs-like topology trees.
- **Integration role**: Helps validate that libvirt preserves non-trivial core numbering (not necessarily contiguous or small).
- **Risks**: If parser code assumes dense/sequential core IDs, this fixture can expose mapping bugs.
- **Study notes**: Compare with sibling-list fixtures to understand whether `core_id` is unique per hardware core in this scenario.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu32/topology/core_siblings_list`

- **Purpose**: Fixture for CPU `32`’s `core_siblings_list` (CPUs sharing the same package/socket-level sibling domain).
- **Important symbol/value**: `0,8,16,24,32`.
- **Dependencies**: Parsed alongside `physical_package_id` and thread/core sibling data by topology detection logic.
- **Integration role**: Verifies libvirt’s handling of comma-separated CPU lists and multi-CPU sibling sets.
- **Risks**: Misparsing list formats (ranges vs comma lists) could produce incorrect socket/core grouping.
- **Study notes**: This list aligns with package-level affinity expectations; useful for testing scheduler pinning assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu32/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of logical CPU `32`.
- **Important symbol/value**: `0`.
- **Dependencies**: Used with sibling/core/thread topology files to reconstruct NUMA/socket layout in tests.
- **Integration role**: Anchors CPU `32` to package `0`, validating package association logic.
- **Risks**: If code conflates package ID with NUMA node ID or assumes multiple packages, topology may be misrepresented.
- **Study notes**: Correlate with `core_siblings_list` to confirm all listed siblings are expected to share this package.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu32/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of logical CPU `32`.
- **Important symbol/value**: `32` (singleton thread sibling set).
- **Dependencies**: Parsed by libvirt CPU topology code that determines SMT/hyperthreading relationships.
- **Integration role**: Tests behavior when a CPU has no additional SMT sibling (effectively single-threaded core view for this CPU).
- **Risks**: Code that assumes at least two thread siblings on SMT-capable systems may fail or overcount threads.
- **Study notes**: Contrast with `core_siblings_list`; singleton thread list plus larger core sibling set is a key topology edge case.

