# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu17/topology/physical_package_id

Source group: `group-031997-915e59db95eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu17/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`cpu17`’s core index within its socket/package) used by libvirt host-CPU data tests.
- **Important symbol/config**: Raw scalar `5` (newline-terminated), matching Linux sysfs style files under `.../cpu*/topology/`.
- **Dependencies**: Consumed by libvirt test logic that parses synthetic sysfs trees (`virhostcpudata` tests). Interpretation depends on related topology files (e.g., package/socket and sibling mappings).
- **Integration role**: Helps validate that libvirt correctly reconstructs host topology (socket/core/thread relationships) from kernel-exposed data.
- **Risks**: If `core_id` is inconsistent with sibling/thread lists or other CPUs in the same fixture, tests may silently model impossible hardware or fail in non-obvious ways.
- **Study notes**: Treat as a **local identifier**, not a global CPU number. Cross-check against other `cpu*/topology/*` entries when auditing fixture correctness.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu17/topology/physical_package_id`

- **Purpose**: Fixture value for `cpu17`’s physical package/socket assignment in the same libvirt topology test dataset.
- **Important symbol/config**: Raw scalar `1`, indicating socket/package ID 1.
- **Dependencies**: Parsed together with `core_id`, `thread_siblings*`, and broader CPU fixture data to build full host topology expectations.
- **Integration role**: Drives multi-socket placement logic in tests; ensures libvirt handles package boundaries correctly when reading Linux-like host CPU metadata.
- **Risks**: Socket ID mismatches across related fixture files can distort expected NUMA/socket layout and invalidate test assumptions.
- **Study notes**: In Linux sysfs semantics, package IDs are topology labels, not guaranteed contiguous physical numbering across all platforms; fixture should remain internally consistent rather than universally “realistic.”

