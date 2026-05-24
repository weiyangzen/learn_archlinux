# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/topology/thread_siblings_list

Source group: `group-029866-3387289551ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs `core_id` of logical CPU 0.
- **Important symbol/config**: `0` means CPU0 belongs to core index 0 (within its package).
- **Dependencies**: Consumed by libvirt test code that reads sysfs-like topology files and emits capabilities XML.
- **Integration role**: Part of the `vircaps2xml` input dataset; helps validate core/thread/socket topology mapping.
- **Risks**: If `core_id` conflicts with thread sibling data, topology reconstruction can be wrong.
- **Study notes**: Value is plausible with SMT when paired with `thread_siblings_list` including another CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package (socket) as CPU0.
- **Important symbol/config**: `0-7` (range syntax) indicates CPUs 0 through 7 are socket siblings.
- **Dependencies**: Parser must handle Linux cpulist formats (`N-M`, comma-separated sets).
- **Integration role**: Drives socket-level topology in generated libvirt capabilities XML.
- **Risks**: Range parsing bugs or mismatch with `physical_package_id` can produce incorrect NUMA/socket reporting.
- **Study notes**: Implies a single package containing 8 logical CPUs in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of CPU0.
- **Important symbol/config**: `0` means CPU0 is in package/socket 0.
- **Dependencies**: Used with sibling lists and core IDs for full topology inference.
- **Integration role**: Anchors package grouping in test-generated host capability data.
- **Risks**: Inconsistency with `core_siblings_list` would signal broken fixture or parser assumptions.
- **Study notes**: Combined with `core_siblings_list=0-7`, indicates a one-socket test scenario.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread siblings of CPU0 (logical CPUs sharing one physical core).
- **Important symbol/config**: `0,4` indicates CPU0 and CPU4 are hyperthreads of the same core.
- **Dependencies**: Requires cpulist parsing for comma-separated entries.
- **Integration role**: Validates libvirt’s thread-per-core detection and XML thread topology output.
- **Risks**: If thread sibling sets are asymmetric or incompatible with `core_id`, thread topology may be misreported.
- **Study notes**: Together with `core_siblings_list=0-7`, suggests likely 4 physical cores × 2 threads in one package (inference from provided files only).

