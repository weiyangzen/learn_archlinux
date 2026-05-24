# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu41/topology/thread_siblings_list

Source group: `group-032101-b7b1b6e9300b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu41/topology/core_id`

- **Purpose**: Fixture value for CPU topology in a libvirt host CPU data test set; records logical CPU `41`’s core index within a package.
- **Important symbol/config**: Raw value is `2` (core ID).
- **Dependencies**: Interpreted together with sibling and package topology files under the same `cpu41/topology/` directory.
- **Integration role**: Contributes to synthetic `/sys`-like input used by libvirt tests that parse Linux CPU topology and reconstruct socket/core/thread relationships.
- **Risks**: If `core_id` is inconsistent with sibling lists or other CPUs’ topology files, test expectations can become misleading or mask parser bugs.
- **Study notes**: Check whether CPU `45` (listed as sibling elsewhere) also reports `core_id=2` and same package to confirm SMT pair consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu41/topology/physical_package_id`

- **Purpose**: Fixture value representing the socket/package assignment for logical CPU `41`.
- **Important symbol/config**: Raw value is `1` (physical package/socket ID).
- **Dependencies**: Must align with related topology fields (`core_id`, `thread_siblings_list`) and peer CPU entries in package `1`.
- **Integration role**: Enables test code to verify package-level grouping logic when libvirt consumes host CPU topology.
- **Risks**: Package-ID drift across files can break topology reconstruction or produce false negatives/positives in host capability tests.
- **Study notes**: Cross-check all CPUs in `linux-test8` to ensure package boundaries are coherent (especially around sibling pairs and NUMA expectations if present).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu41/topology/thread_siblings_list`

- **Purpose**: Fixture list of SMT sibling logical CPUs for CPU `41`.
- **Important symbol/config**: Raw value is `41,45`, indicating CPU `41` shares a core with CPU `45`.
- **Dependencies**: Semantically tied to matching `core_id` and `physical_package_id` for both CPUs in the sibling set.
- **Integration role**: Used by libvirt topology parsing tests to detect hyperthread pairs and validate thread-to-core mapping behavior.
- **Risks**: Asymmetric sibling declarations (e.g., `cpu45` not listing `41`) or mismatch with core/package IDs can create subtle test-data corruption.
- **Study notes**: Verify reciprocity in `cpu45/topology/thread_siblings_list` and consistency with any `thread_siblings` bitmask file if included in this fixture set.

