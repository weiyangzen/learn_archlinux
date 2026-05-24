# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu68/topology/thread_siblings_list

Source group: `group-031756-c43c2335c2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu68/topology/core_id`

- **Purpose**: Fixture value representing `cpu68`’s Linux topology `core_id` in a libvirt host CPU data test dataset.
- **Important symbol/value**: `224` (core identifier as exposed by sysfs-like topology data).
- **Dependencies**: Consumed by libvirt test code that parses per-CPU topology files under `virhostcpudata`.
- **Integration role**: Helps validate libvirt’s CPU-topology interpretation (mapping logical CPU to core identity).
- **Risks**: If this value is inconsistent with sibling lists or package IDs, tests may fail in ways that look like parser bugs rather than fixture drift.
- **Study notes**: Compare with neighboring CPUs in `linux-subcores3` to confirm expected core-ID progression and subcore grouping behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu68/topology/core_siblings_list`

- **Purpose**: Defines CPUs considered in the same core-sibling domain for `cpu68`.
- **Important symbol/value**: `40,48,56,68,72`.
- **Dependencies**: Parsed alongside `core_id`, `thread_siblings_list`, and `physical_package_id`.
- **Integration role**: Exercises libvirt logic for sibling-mask/list handling, especially nontrivial sibling sets (more than typical SMT pairings).
- **Risks**: List-format assumptions (ordering, delimiter handling) and cross-file consistency issues can cause fragile tests.
- **Study notes**: Verify whether this dataset models subcore/complex topology where “core siblings” is broader than thread siblings.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu68/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of `cpu68`.
- **Important symbol/value**: `1` (package/socket ID).
- **Dependencies**: Interpreted with sibling and core IDs to build full topology hierarchy.
- **Integration role**: Confirms libvirt correctly groups CPUs by physical package in this synthetic/recorded host dataset.
- **Risks**: Package ID mismatches across related CPUs may silently invalidate topology expectations in higher-level tests.
- **Study notes**: Cross-check all CPUs in the same sibling lists for consistent package membership where expected.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu68/topology/thread_siblings_list`

- **Purpose**: Captures SMT thread siblings for logical CPU 68.
- **Important symbol/value**: `68` (self-only thread sibling set).
- **Dependencies**: Compared against `core_siblings_list` and `core_id` during topology parsing.
- **Integration role**: Tests behavior for CPUs without additional SMT siblings (or dataset intentionally modeling single-thread-per-core at this level).
- **Risks**: Ambiguity between “no SMT” vs. malformed/incomplete fixture if other CPUs in same core show different thread sibling patterns.
- **Study notes**: Inspect other `cpu*/topology/thread_siblings_list` entries in `linux-subcores3` to determine if self-only is global or localized.

