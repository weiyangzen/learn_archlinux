# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu128/topology/thread_siblings_list

Source group: `group-031285-3282b38397ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu128/topology/core_id`
- **Purpose**: Fixture value for Linux sysfs `core_id` of logical CPU `128` in a libvirt host-CPU topology test dataset.
- **Important symbol/config**: `2216` (core identifier as exposed by kernel topology sysfs).
- **Dependencies**: Parsed by libvirt test code that emulates/reads `/sys/devices/system/cpu/cpu*/topology/*`.
- **Integration role**: Helps validate how libvirt maps logical CPUs to cores, especially in `linux-subcores1` scenarios.
- **Risks**: Large/non-sequential core IDs may break code that incorrectly assumes dense numbering.
- **Study notes**: Treat as opaque kernel-provided ID; compare with sibling CPUs in same fixture to confirm grouping logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu128/topology/core_siblings_list`
- **Purpose**: Fixture list of CPUs sharing the same physical core complex/domain (kernel “core siblings” view) for CPU `128`.
- **Important symbol/config**: `120,128,136,144,152`.
- **Dependencies**: Consumers must parse Linux CPU-list syntax (comma-separated ranges/lists).
- **Integration role**: Used by topology-detection tests to validate socket/core relationship and sibling expansion.
- **Risks**: Parser bugs around list handling (ordering, deduplication, range support) can misclassify topology.
- **Study notes**: This list implies a multi-CPU sibling group; useful for checking subcore/SMT-adjacent logic in tests.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu128/topology/physical_package_id`
- **Purpose**: Fixture package/socket ID for logical CPU `128`.
- **Important symbol/config**: `17` (physical package identifier).
- **Dependencies**: Read alongside `core_id` and sibling lists to build full host topology model.
- **Integration role**: Verifies libvirt’s socket-level grouping and NUMA/topology reporting consistency.
- **Risks**: Code assuming package IDs start at 0 or are contiguous may fail on realistic datasets.
- **Study notes**: Keep interpretation strict: this is a package label, not necessarily ordinal index in test assertions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu128/topology/thread_siblings_list`
- **Purpose**: Fixture list of hardware threads for CPU `128`’s core.
- **Important symbol/config**: `128` (singleton thread sibling list).
- **Dependencies**: Same CPU-list parser path as other topology list files.
- **Integration role**: Tests behavior for no-SMT-or-single-thread-visible cases within the broader `linux-subcores1` fixture.
- **Risks**: Implementations that assume at least 2 SMT siblings can mis-handle singleton lists.
- **Study notes**: Singleton value is significant; indicates this logical CPU has no additional thread sibling exposed in this dataset.

