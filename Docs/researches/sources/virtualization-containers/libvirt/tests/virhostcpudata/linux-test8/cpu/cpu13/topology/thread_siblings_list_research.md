# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/topology/thread_siblings_list

Source group: `group-032039-a12850f9df9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/topology/core_id`
- **Purpose:** Test fixture value for CPU topology, mirroring Linux sysfs `core_id` for logical CPU 13.
- **Important symbol/config:** Value is `3` (core identifier within a package).
- **Dependencies:** Consumed by libvirt host CPU/topology parsing logic in `virhostcpudata`-related tests; meaningful only with sibling files in the same mock tree.
- **Integration role:** Helps reconstruct mapping `cpu13 -> core 3`, used with package/thread data to validate socket/core/thread discovery.
- **Risks:** If other CPUs in this fixture set disagree on shared core membership, tests may encode inconsistent topology assumptions.
- **Study notes:** `core_id` is not globally unique across sockets; it must be interpreted alongside `physical_package_id`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/topology/physical_package_id`
- **Purpose:** Fixture for CPU socket/package placement of logical CPU 13.
- **Important symbol/config:** Value is `1` (package/socket ID).
- **Dependencies:** Parsed together with `core_id` and sibling-list files to build full host topology model.
- **Integration role:** Establishes `cpu13` as belonging to package 1, enabling socket-level grouping in tests.
- **Risks:** Mismatch with other CPUs’ package assignments can break expected NUMA/socket topology behavior in test expectations.
- **Study notes:** Package IDs are kernel-reported identifiers; tests typically rely on internal consistency, not specific numbering semantics.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/topology/thread_siblings_list`
- **Purpose:** Fixture encoding SMT/hyperthread sibling set for logical CPU 13.
- **Important symbol/config:** Value is `9,13` (CPU 13 is sibling-thread paired with CPU 9).
- **Dependencies:** Must align with corresponding sibling data for `cpu9` and with `core_id`/`physical_package_id` to represent one physical core correctly.
- **Integration role:** Validates parser handling of Linux sibling-list format and thread topology reconstruction.
- **Risks:** Non-reciprocal or format-inconsistent sibling lists (`9,13` vs ranges) can cause subtle parser/test failures.
- **Study notes:** This indicates 2-way SMT for that core in this fixture; useful when verifying thread-per-core calculations.

