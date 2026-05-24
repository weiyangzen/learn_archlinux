# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu1/topology/thread_siblings_list

Source group: `group-032167-1422390d0418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus_list`
- **Purpose:** Sysfs-style topology fixture describing which logical CPUs belong to `cpu1`’s cluster.
- **Important value/symbols:** `0-1` (Linux CPU list range syntax).
- **Dependencies/integration role:** Read together with `cluster_id`; used by libvirt host CPU topology parsing tests for clustered topologies.
- **Risks/study notes:** Parsers must correctly expand range syntax and tolerate small cluster membership (2 CPUs).

### `cluster_id`
- **Purpose:** Cluster identifier for `cpu1`.
- **Important value/symbols:** `0`.
- **Dependencies/integration role:** Coupled with `cluster_cpus_list`; validates mapping from per-CPU node to cluster grouping.
- **Risks/study notes:** Test ensures code handles explicit cluster IDs, even when equal to core ID (possible ambiguity if logic conflates domains).

### `core_cpus_list`
- **Purpose:** Logical CPUs sharing the same core as `cpu1`.
- **Important value/symbols:** `0-1`.
- **Dependencies/integration role:** Paired with `core_id` and `thread_siblings_list`; indicates SMT siblings on one core.
- **Risks/study notes:** Must not confuse “core CPUs” with package-wide sibling masks.

### `core_id`
- **Purpose:** Core identifier for `cpu1`.
- **Important value/symbols:** `0`.
- **Dependencies/integration role:** Used with `core_cpus_list` to reconstruct core topology.
- **Risks/study notes:** Same numeric ID as `cluster_id` in this fixture; code should keep hierarchy levels distinct.

### `core_siblings_list`
- **Purpose:** CPUs considered core siblings at package scope (shared socket/package domain).
- **Important value/symbols:** `0-3`.
- **Dependencies/integration role:** Should align with `package_cpus_list` in this fixture; informs higher-level affinity/topology modeling.
- **Risks/study notes:** If parser assumes this always differs from package list, this dataset would expose that bug.

### `package_cpus_list`
- **Purpose:** All CPUs in the same physical package as `cpu1`.
- **Important value/symbols:** `0-3`.
- **Dependencies/integration role:** Interpreted with `physical_package_id`; defines socket-level CPU membership.
- **Risks/study notes:** Range parsing and consistency checks versus `core_siblings_list` are key.

### `physical_package_id`
- **Purpose:** Physical package/socket ID for `cpu1`.
- **Important value/symbols:** `36`.
- **Dependencies/integration role:** Anchors package grouping for `package_cpus_list`; tests handling of non-small/non-zero package IDs.
- **Risks/study notes:** Code must not assume package IDs are contiguous or start at 0.

### `thread_siblings_list`
- **Purpose:** SMT thread siblings for `cpu1`.
- **Important value/symbols:** `0-1`.
- **Dependencies/integration role:** Should match `core_cpus_list` in this fixture, reinforcing 2-thread core modeling.
- **Risks/study notes:** Distinguishing thread siblings from broader sibling masks is essential for correct vCPU pinning/topology export.

