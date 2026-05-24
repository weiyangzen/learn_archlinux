# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-029891-90d442f894a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs `core_id` for logical CPU 5.
- **Important symbol/config**: Value is `1` (CPU5 belongs to core index 1 within its package).
- **Dependencies**: Interpreted together with sibling/package topology files in the same fixture tree.
- **Integration role**: Used by `vircaps2xmldata` tests to validate libvirt’s host CPU topology parsing and XML emission.
- **Risks**: If `core_id` disagrees with thread sibling mapping, tests may encode impossible topology and hide parser bugs.
- **Study notes**: Cross-check with `thread_siblings_list` (`1,5`) to confirm SMT threads share the same core identity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/topology/core_siblings_list`

- **Purpose**: Fixture for Linux `core_siblings_list` mask/list for CPU5.
- **Important symbol/config**: `0-7` means CPUs 0 through 7 are in the same physical package scope.
- **Dependencies**: Must align with `physical_package_id` and other CPUs’ sibling lists in this dataset.
- **Integration role**: Drives package/socket-level topology expectations during capability-to-XML conversion tests.
- **Risks**: Over-broad or inconsistent sibling ranges can distort socket boundaries and NUMA/cache interpretation in tests.
- **Study notes**: Treat as package-wide affinity, not per-core SMT pairing (that is covered by `thread_siblings_list`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/topology/physical_package_id`

- **Purpose**: Fixture for Linux `physical_package_id` of CPU5.
- **Important symbol/config**: Value `0` places CPU5 in socket/package 0.
- **Dependencies**: Should be consistent with all CPUs listed in `core_siblings_list` (`0-7`).
- **Integration role**: Supports libvirt logic that groups CPUs into sockets when generating capabilities XML.
- **Risks**: Mismatch vs sibling masks can cause ambiguous socket modeling in tests.
- **Study notes**: This value is a primary anchor for socket grouping; verify consistency across peer CPU fixture directories.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu5/topology/thread_siblings_list`

- **Purpose**: Fixture for Linux SMT/thread sibling relation for CPU5.
- **Important symbol/config**: `1,5` indicates logical CPUs 1 and 5 are hyperthreads of the same core.
- **Dependencies**: Must align with `core_id=1` for CPU5 and corresponding data under CPU1.
- **Integration role**: Validates libvirt’s detection of threads-per-core and correct topology serialization.
- **Risks**: Asymmetry (CPU5 lists CPU1 but CPU1 fixture does not reciprocate) would indicate broken test data quality.
- **Study notes**: This is the key per-core threading signal; combine with package/core data to reconstruct full CPU hierarchy.

