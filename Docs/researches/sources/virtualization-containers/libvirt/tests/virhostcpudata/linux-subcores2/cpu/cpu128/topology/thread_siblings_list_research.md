# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu128/topology/thread_siblings_list

Source group: `group-031470-4ff21c4aa736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu128/topology/core_id`
- **Purpose:** Test fixture value for Linux CPU topology (`sysfs`-style) for logical CPU `128`.
- **Important symbol/config:** `2216` is the per-package core identifier exposed as `core_id`.
- **Dependencies:** Consumed with sibling/package topology files in the same fixture tree (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`).
- **Integration role:** Helps libvirt topology parsing/normalization tests validate how a logical CPU maps to a core identity.
- **Risks:** `core_id` uniqueness is platform-dependent (often scoped to package), so tests must avoid assuming global uniqueness unless intended.
- **Study notes:** Compare against other `cpu*/topology/core_id` entries in this dataset to confirm expected grouping behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu128/topology/core_siblings_list`
- **Purpose:** Fixture for CPUs that share the same physical core grouping domain (kernel `core_siblings_list` format).
- **Important symbol/config:** `128,136` indicates CPU 128 is grouped with CPU 136 in this sibling domain.
- **Dependencies:** Interpreted alongside `physical_package_id` and `thread_siblings_list` to distinguish package/core/thread relationships.
- **Integration role:** Drives libvirt test expectations for sibling-mask/list parsing and host topology modeling.
- **Risks:** Meaning can be misread if one assumes this is SMT-only; naming suggests broader core-sibling domain semantics from Linux topology export.
- **Study notes:** Verify reciprocal entry for CPU 136 to ensure fixture consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu128/topology/physical_package_id`
- **Purpose:** Fixture value for socket/package mapping of logical CPU 128.
- **Important symbol/config:** `17` designates package (socket) ID.
- **Dependencies:** Correlates with `core_id` and sibling lists for full hierarchical topology reconstruction.
- **Integration role:** Used by libvirt tests to validate package-level grouping in host CPU inventory.
- **Risks:** Package IDs are not guaranteed contiguous/low across systems; tests should compare equality/grouping, not numeric assumptions.
- **Study notes:** Check all CPUs in package `17` within the fixture to understand topology spread.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu128/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT thread siblings of logical CPU 128.
- **Important symbol/config:** `128` (singleton) indicates no additional SMT sibling is presented for this CPU in this dataset.
- **Dependencies:** Must be interpreted with `core_siblings_list` (`128,136`) to understand that core-level grouping exists even when thread sibling list is single-entry.
- **Integration role:** Supports libvirt test coverage for non-SMT or SMT-disabled-like topology cases.
- **Risks:** Easy to overgeneralize singleton as “no sibling at all”; only guarantees no extra thread sibling in this fixture view.
- **Study notes:** Cross-check nearby CPUs’ `thread_siblings_list` to see whether singleton behavior is consistent or selective.

