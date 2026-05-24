# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu158/topology/thread_siblings_list

Source group: `group-031692-bbbb552ac040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu158/topology/core_id`
- **Purpose:** Fixture value for Linux CPU topology, representing `cpu158`’s core identifier.
- **Important data/config:** `2288` (core ID namespace is system-wide/logical, not a small per-socket index).
- **Dependencies:** Consumed by libvirt host CPU topology parsing tests that read sysfs-like files.
- **Integration role:** Helps verify mapping from logical CPU (`cpu158`) to core grouping in the `linux-subcores3` dataset.
- **Risks:** Test fragility if code assumes contiguous/small core IDs; mismatch with sibling files would invalidate topology consistency.
- **Study notes:** Compare with `thread_siblings_list` and `core_siblings_list` to confirm this core ID participates in the expected sibling cluster.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu158/topology/core_siblings_list`
- **Purpose:** Fixture for package-level sibling CPUs visible to `cpu158`.
- **Important data/config:** `128,136,152-159` (mixed singletons + range format).
- **Dependencies:** Parser must support Linux list syntax (comma-separated IDs and ranges).
- **Integration role:** Validates how libvirt reconstructs higher-level CPU/package topology and affinity domains.
- **Risks:** Parsing bugs around mixed list/range tokens; inconsistency with `physical_package_id` can cause incorrect package modeling.
- **Study notes:** Ensure this list is a superset context versus thread siblings; check cross-file coherence for all CPUs in this package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu158/topology/physical_package_id`
- **Purpose:** Fixture for socket/package assignment of `cpu158`.
- **Important data/config:** `17` (physical package ID).
- **Dependencies:** Used alongside sibling/core files to assemble full topology graph.
- **Integration role:** Anchor for grouping CPUs by package in test reconstruction logic.
- **Risks:** If package ID conflicts with sibling lists, tests may pass/fail for the wrong reason depending on validation strictness.
- **Study notes:** Cross-check that all CPUs in `core_siblings_list` map to package `17` in corresponding fixture entries.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu158/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread-level siblings of `cpu158`.
- **Important data/config:** `152-159` (thread sibling set expressed as a contiguous range).
- **Dependencies:** Requires correct parsing of range syntax and interpretation as same-core SMT peers.
- **Integration role:** Critical for validating libvirt’s thread/core distinction in host topology detection.
- **Risks:** Ambiguity if code conflates thread siblings with package/core siblings; off-by-one range parsing errors.
- **Study notes:** Relationship expected: this should be narrower than `core_siblings_list` and align with the same core/subcore modeling assumptions in `linux-subcores3`.

