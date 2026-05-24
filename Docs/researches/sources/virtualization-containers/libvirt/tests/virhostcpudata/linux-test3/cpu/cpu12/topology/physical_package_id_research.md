# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu12/topology/physical_package_id

Source group: `group-031823-9dc83a200188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu12/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs CPU topology for logical CPU `cpu12`; specifically its `core_id`.
- **Important symbol/configuration**: Value is `3`, meaning this logical CPU is mapped to core index `3` (within the package/node scope used by Linux topology reporting).
- **Dependencies**: Consumed by libvirt host CPU data parsing/tests that read sysfs-like topology trees under `tests/virhostcpudata/...`.
- **Integration role**: Helps validate that libvirt correctly reconstructs CPU topology (thread/core/package relationships) from per-CPU files.
- **Risks**: On its own, this scalar is ambiguous; correctness depends on consistency with sibling topology files (e.g., thread siblings, package IDs for other CPUs). Fixture drift can cause subtle false negatives/positives in topology tests.
- **Study notes**: Cross-check against other `cpu*/topology/core_id` entries in the same dataset to confirm expected repetition pattern for SMT/hyperthreaded pairs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu12/topology/physical_package_id`

- **Purpose**: Test fixture value for Linux sysfs `physical_package_id` for logical CPU `cpu12`.
- **Important symbol/configuration**: Value is `0`, indicating CPU12 belongs to socket/package `0`.
- **Dependencies**: Used with other topology fields (`core_id`, possible `die_id`/NUMA mappings in dataset) by libvirt test logic.
- **Integration role**: Contributes to validating socket/package detection in host topology parsing; needed for accurate vCPU pinning and topology exposure behavior in libvirt.
- **Risks**: If package IDs are inconsistent across fixture files, socket-count and placement logic tests may fail or mask real parser bugs.
- **Study notes**: Verify all CPUs in `linux-test3` that should be same socket also report `physical_package_id=0`; compare with any multi-socket fixture sets to understand parser edge coverage.

