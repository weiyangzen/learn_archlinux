# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu17/topology/thread_siblings_list

Source group: `group-032047-c4dac43f1a34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu17/topology/core_id`
- **Purpose:** Fixture value for Linux CPU topology attribute `core_id` for logical CPU `17`.
- **Important symbol/config:** `4` (CPU 17 belongs to core ID 4 within its package).
- **Dependencies:** Consumed with sibling/package topology files under the same fixture tree; interpreted by libvirt host CPU data parsing tests.
- **Integration role:** Helps reconstruct expected host topology (logical CPU → core mapping) in `virhostcpudata` test scenarios.
- **Risks:** If inconsistent with paired thread entries (e.g., CPU 21) or other core mappings, topology validation tests can fail or mask parser issues.
- **Study notes:** Cross-check that all logical CPUs sharing core ID 4 have consistent `thread_siblings_list` and package IDs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu17/topology/physical_package_id`
- **Purpose:** Fixture value for CPU socket/package membership of logical CPU `17`.
- **Important symbol/config:** `1` (CPU 17 is in physical package/socket 1).
- **Dependencies:** Interpreted together with per-CPU topology files (`core_id`, siblings) and package-level expectations in the same test dataset.
- **Integration role:** Contributes to socket topology modeling used by libvirt test logic for host capability/topology parsing.
- **Risks:** Package ID drift relative to neighboring CPUs in the same sibling/core group can create invalid synthetic topology.
- **Study notes:** Verify package consistency for all CPUs in this sibling/core cluster, especially CPU 21 from the sibling list.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu17/topology/thread_siblings_list`
- **Purpose:** Fixture value listing SMT sibling logical CPUs for CPU `17`.
- **Important symbol/config:** `17,21` (CPU 17 is SMT-paired with CPU 21).
- **Dependencies:** Must align with corresponding sibling file for CPU 21 and with shared `core_id`/`physical_package_id` expectations.
- **Integration role:** Enables tests to validate thread-sibling parsing and SMT topology reconstruction from Linux-style sysfs data.
- **Risks:** Non-reciprocal or malformed sibling lists can break topology assumptions; subtle asymmetry can cause hard-to-debug parser/test failures.
- **Study notes:** Confirm reciprocal entry exists in CPU 21 (`21,17` or normalized equivalent) and that both CPUs map to the same core/package.

