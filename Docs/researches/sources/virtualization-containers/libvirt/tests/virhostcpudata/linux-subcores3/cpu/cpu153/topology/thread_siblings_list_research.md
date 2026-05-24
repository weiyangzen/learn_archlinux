# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu153/topology/thread_siblings_list

Source group: `group-031682-bbb0b09dbe6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu153/topology/core_id`
- **Purpose:** Fixture value for Linux CPU topology attribute `core_id` for logical CPU `153`.
- **Important symbol/config:** `2288` (large, non-local core identifier).
- **Dependencies:** Parsed using Linux sysfs-style single-value integer semantics.
- **Integration role:** Helps libvirt tests verify topology parsing does not assume small/contiguous core IDs.
- **Risks:** Parsers or assertions that expect compact core numbering may fail.
- **Study notes:** Compare with other `cpu*/topology/core_id` entries to confirm expected sharing pattern for siblings.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu153/topology/core_siblings_list`
- **Purpose:** Fixture for `core_siblings_list` (logical CPUs considered in the same package/topology sibling domain).
- **Important symbol/config:** `128,136,152-159` (mixed singletons + range syntax).
- **Dependencies:** Requires correct parsing of kernel list grammar (`N`, `N-M`, comma-separated).
- **Integration role:** Exercises list parser and sibling-domain handling in libvirt host CPU data collection tests.
- **Risks:** Bugs in range expansion or dedup/order handling; assumptions of contiguous masks can break.
- **Study notes:** Cross-check that listed CPUs share matching package/domain fields in this dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu153/topology/physical_package_id`
- **Purpose:** Fixture for socket/package identity of CPU `153`.
- **Important symbol/config:** `17` (package ID).
- **Dependencies:** Integer parsing; semantic linkage with sibling-list files.
- **Integration role:** Validates libvirt mapping from per-CPU topology files to package-level grouping.
- **Risks:** If tests implicitly expect low socket counts/IDs, high package IDs may expose logic issues.
- **Study notes:** Verify other CPUs in `core_siblings_list` report the same `physical_package_id`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu153/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling set of CPU `153`.
- **Important symbol/config:** `152-159` (8 logical CPUs in same thread-sibling group).
- **Dependencies:** Same Linux CPU-list parser as other topology list files.
- **Integration role:** Tests whether libvirt correctly groups threads sharing a core and reconciles with `core_id`.
- **Risks:** Off-by-one/range parsing errors; incorrect assumptions about SMT width (here appears wider than 2-way).
- **Study notes:** Expect identical `thread_siblings_list` for each CPU in `152-159`; inconsistency would indicate fixture or parser issues.

