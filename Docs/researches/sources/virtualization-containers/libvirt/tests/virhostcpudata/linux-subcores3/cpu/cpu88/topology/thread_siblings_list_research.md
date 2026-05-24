# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu88/topology/thread_siblings_list

Source group: `group-031782-4421db97baa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu88/topology/core_id`
- **Purpose:** Test fixture value representing Linux CPU topology `core_id` for logical CPU `88`.
- **Important symbol/config:** `2096` (core identifier as exposed via sysfs-style topology data).
- **Dependencies:** Consumed with sibling/package topology files in the same `cpu88/topology/` directory.
- **Integration role:** Helps libvirt host CPU data parsing tests validate per-CPU core mapping in the `linux-subcores3` scenario.
- **Risks:** If this value is inconsistent with sibling/package fixtures, tests may fail for reasons unrelated to parser logic (bad fixture coherence).
- **Study notes:** `core_id` is not the logical CPU index; it is a topology label used to group threads belonging to the same core.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu88/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs sharing the same physical core grouping domain for CPU `88`.
- **Important symbol/config:** `80,88,96,104,112` (comma-separated sibling logical CPU list).
- **Dependencies:** Should align with `core_id` and package-level topology for all listed CPUs in this dataset.
- **Integration role:** Used by tests to verify libvirt interprets Linux `core_siblings_list` masks/lists correctly in subcore/topology handling.
- **Risks:** Mis-specified sibling sets can mask regressions or create false negatives in CPU topology validation.
- **Study notes:** This list suggests multi-way sibling relationships beyond simple SMT-2 patterns, useful for stressing parser assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu88/topology/physical_package_id`
- **Purpose:** Fixture for socket/package membership of logical CPU `88`.
- **Important symbol/config:** `16` (physical package/socket identifier).
- **Dependencies:** Must be consistent with other CPUs expected in package `16` across the same test dataset.
- **Integration role:** Supports validation of socket-level grouping logic in host CPU topology collection/parsing.
- **Risks:** Incoherent package IDs can break NUMA/socket mapping expectations in tests and confuse root-cause analysis.
- **Study notes:** Package IDs are platform labels and may be sparse/non-zero-based in captured environments.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu88/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT thread siblings of logical CPU `88`.
- **Important symbol/config:** `88` (self-only thread sibling list).
- **Dependencies:** Should be interpreted alongside `core_siblings_list`; indicates no separate SMT peer exposed for this logical CPU.
- **Integration role:** Exercises code paths where a CPU appears single-threaded at thread-sibling level even within broader core sibling groupings.
- **Risks:** If parser/test logic assumes at least 2 thread siblings for all cores, this fixture can reveal or trigger edge-case bugs.
- **Study notes:** Self-only `thread_siblings_list` is a meaningful edge case in topology data and should be preserved in regression coverage.

