# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu112/topology/thread_siblings_list

Source group: `group-030998-b5e146623c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu112/topology/core_id`

- **Purpose:** Fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `112` in libvirt host CPU data tests.
- **Important symbol/config:** `2160` (core identifier as exposed by kernel topology).
- **Dependencies:** Consumed with sibling/package topology files under the same `cpu112/topology/` directory; parser behavior depends on Linux sysfs semantics.
- **Integration role:** Helps test libvirt’s ability to ingest non-trivial core IDs (not small/contiguous) from captured host data.
- **Risks:** Code that assumes core IDs are dense, small, or tied to logical CPU index can mis-map topology.
- **Study notes:** Treat this as an opaque kernel-provided ID; validate joins by package/sibling data rather than numeric proximity.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu112/topology/core_siblings_list`

- **Purpose:** Fixture for CPUs sharing the same physical package as CPU `112`.
- **Important symbol/config:** `104,112` (list format from sysfs).
- **Dependencies:** Interpreted together with `physical_package_id`; parser must handle list/range syntax consistently.
- **Integration role:** Exercises package-scope sibling parsing in deconfigured/partial CPU visibility scenarios.
- **Risks:** Misreading this as thread siblings or assuming large/full package sets may produce incorrect socket topology.
- **Study notes:** In Linux topology, `core_siblings_list` is package-level, not per-core SMT-level.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu112/topology/physical_package_id`

- **Purpose:** Fixture for socket/package ID of CPU `112`.
- **Important symbol/config:** `16` (physical package/socket identifier).
- **Dependencies:** Must be coherent with `core_siblings_list` and cross-CPU topology files in the same dataset.
- **Integration role:** Anchors socket grouping during libvirt host topology reconstruction.
- **Risks:** Assumptions that package IDs start at `0` or are contiguous can break grouping.
- **Study notes:** Use as a grouping key only; avoid imposing normalization unless explicitly required by higher-level logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu112/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT/thread-level siblings of CPU `112`.
- **Important symbol/config:** `112` (self-only sibling list in this captured state).
- **Dependencies:** Should be interpreted alongside `core_id` and other CPUs’ thread sibling files.
- **Integration role:** Validates handling of cores with no visible SMT peer (e.g., disabled/deconfigured/offline sibling in dataset).
- **Risks:** Logic that expects at least two entries for SMT systems may fail or misclassify topology.
- **Study notes:** Self-only thread sibling lists are valid in constrained fixtures; parser should not treat them as malformed.

