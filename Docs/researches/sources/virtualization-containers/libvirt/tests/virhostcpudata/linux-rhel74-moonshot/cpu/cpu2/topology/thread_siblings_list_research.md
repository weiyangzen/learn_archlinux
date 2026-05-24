# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031216-f374bd602248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu2/topology/core_id`

- **Purpose:** Test fixture value for CPU2’s core identifier, mirroring Linux sysfs topology layout.
- **Important symbol/config:** `2` (core ID).
- **Dependencies:** Interpreted alongside sibling/package files in the same `cpu2/topology/` directory.
- **Integration role:** Helps libvirt host-CPU-data tests validate parser behavior for per-CPU core mapping.
- **Risks:** By itself, `core_id=2` is ambiguous unless correlated with package/thread sibling metadata.
- **Study notes:** Compare with `cpu*/topology/core_id` across this fixture set to confirm numbering consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu2/topology/core_siblings_list`

- **Purpose:** Encodes CPUs in the same physical package as CPU2.
- **Important symbol/config:** `0-7` (cpulist range format).
- **Dependencies:** Requires cpulist parsing logic and correlation with `physical_package_id`.
- **Integration role:** Exercises libvirt topology parsing for package-wide sibling masks/lists.
- **Risks:** Parsing bugs around range syntax (`0-7`) could miscompute package affinity.
- **Study notes:** Validate whether all CPUs `0..7` in this dataset share the same package ID.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu2/topology/physical_package_id`

- **Purpose:** Fixture for socket/package assignment of CPU2.
- **Important symbol/config:** `0` (package/socket ID).
- **Dependencies:** Should align with `core_siblings_list=0-7` and peer CPU package IDs.
- **Integration role:** Used by tests that reconstruct host NUMA/socket topology from sysfs-like inputs.
- **Risks:** If inconsistent with sibling lists, tests may pass/fail for the wrong reason (fixture incoherence).
- **Study notes:** Cross-check package IDs across all CPUs in this host snapshot.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu2/topology/thread_siblings_list`

- **Purpose:** Defines SMT thread siblings for CPU2.
- **Important symbol/config:** `2` (only itself listed).
- **Dependencies:** Interacts with `core_id` semantics and any SMT-detection logic in tests.
- **Integration role:** Indicates this fixture models CPU2 as single-threaded at core level (no sibling thread listed).
- **Risks:** Could hide SMT-related parser bugs if most fixtures are non-SMT or single-entry sibling lists.
- **Study notes:** Compare with other `cpu*/thread_siblings_list` files to see whether the dataset includes mixed SMT cases.

