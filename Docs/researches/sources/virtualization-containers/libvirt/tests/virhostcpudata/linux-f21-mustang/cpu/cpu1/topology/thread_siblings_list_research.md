# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu1/topology/thread_siblings_list

Source group: `group-031159-0d080918f3fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu1/topology/core_id`
- **Purpose:** Fixture value for CPU1’s core identifier in a sysfs-like topology tree used by libvirt host-CPU data tests.
- **Important symbol/config:** Value is `1` (CPU1 belongs to core ID 1).
- **Dependencies:** Consumed with sibling/package topology files in the same `cpu1/topology` directory.
- **Integration role:** Helps test logic that maps logical CPUs to cores when reconstructing host topology.
- **Risks:** If paired files are inconsistent, topology inference in tests can be misleading.
- **Study notes:** Compare against CPU0’s `core_id` in the same dataset to confirm expected core numbering model.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu1/topology/core_siblings_list`
- **Purpose:** Encodes CPUs sharing the same physical package (socket-level sibling mask/list) for CPU1.
- **Important symbol/config:** Value is `0-1`, indicating CPUs 0 and 1 are in the same package-level sibling set.
- **Dependencies:** Interpreted alongside `physical_package_id` and per-CPU topology entries.
- **Integration role:** Exercises parser handling of range-formatted CPU lists (`0-1`) in topology fixtures.
- **Risks:** Range parsing bugs can mis-detect package width/affinity in host capability tests.
- **Study notes:** Cross-check with CPU0’s equivalent file to verify symmetric sibling reporting.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu1/topology/physical_package_id`
- **Purpose:** Socket/package ID fixture for CPU1.
- **Important symbol/config:** Value is `0` (CPU1 is on package/socket 0).
- **Dependencies:** Should align with `core_siblings_list` and other CPUs’ package IDs in this test dataset.
- **Integration role:** Supports test coverage for package grouping and NUMA/topology derivation paths.
- **Risks:** Incorrect package ID would skew expected host topology during capability generation tests.
- **Study notes:** Validate consistency across all CPUs in `linux-f21-mustang/cpu/*/topology/physical_package_id`.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/cpu1/topology/thread_siblings_list`
- **Purpose:** SMT/thread-level sibling set for CPU1.
- **Important symbol/config:** Value is `1`, implying CPU1 has no separate hyperthread sibling in this fixture.
- **Dependencies:** Interacts with `core_id` and global CPU layout assumptions in test expectations.
- **Integration role:** Tests behavior for non-SMT or single-thread-per-core representation at thread-sibling level.
- **Risks:** If test code assumes multi-entry thread sibling lists, single-value handling bugs may surface.
- **Study notes:** Compare with CPU0’s `thread_siblings_list`; if both are singletons, fixture models 2 cores / 2 threads total (no SMT).

