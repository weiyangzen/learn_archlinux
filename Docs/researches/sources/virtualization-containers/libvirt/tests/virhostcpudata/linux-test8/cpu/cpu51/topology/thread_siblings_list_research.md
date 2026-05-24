# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu51/topology/thread_siblings_list

Source group: `group-032123-3efc9f32bef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu51/topology/core_id`

- **Purpose:** Test fixture value for CPU 51’s `core_id` as exposed by Linux sysfs topology.
- **Important symbol/config:** `4` means logical CPU 51 belongs to core ID 4 (within its package namespace).
- **Dependencies:** Consumed with sibling topology files (`physical_package_id`, `thread_siblings_list`, likely other `cpu51/topology/*`) by libvirt host CPU topology parsing tests.
- **Integration role:** Helps verify libvirt correctly reconstructs core/socket/thread relationships from sysfs-like input.
- **Risks:** `core_id` is only unique within a package, not globally; misinterpreting it as global can produce wrong topology mapping.
- **Study notes:** Cross-check with thread siblings (`51,55`) and package ID (`3`) to confirm this core has SMT pairing inside socket/package 3.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu51/topology/physical_package_id`

- **Purpose:** Fixture for Linux `physical_package_id` for logical CPU 51.
- **Important symbol/config:** `3` identifies CPU 51’s physical CPU package/socket.
- **Dependencies:** Interpreted alongside per-CPU topology files across the same dataset (`linux-test8`) to build socket-level grouping.
- **Integration role:** Validates libvirt’s socket/package detection and grouping logic during host capability probing tests.
- **Risks:** Different architectures/kernel setups may expose topology differently; tests relying on fixed IDs must stay aligned with fixture assumptions.
- **Study notes:** Pair with `core_id=4` to form `(package=3, core=4)` identity; then use siblings to infer SMT threads in that core.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu51/topology/thread_siblings_list`

- **Purpose:** Fixture representing Linux SMT sibling list for logical CPU 51.
- **Important symbol/config:** `51,55` indicates CPUs 51 and 55 are thread siblings (same physical core).
- **Dependencies:** Used with `core_id` and package data to validate thread/core/socket topology consistency.
- **Integration role:** Exercises libvirt parsing of Linux CPU-list syntax and correctness of thread sibling relationships in discovered topology.
- **Risks:** Parser bugs around CPU-list formats (ranges, commas, whitespace) can silently corrupt topology; this sample covers comma-separated pair case only.
- **Study notes:** Confirms at least 2-way SMT for this core in fixture data; verify reciprocal entry in `cpu55/topology/thread_siblings_list` during deeper consistency checks.

