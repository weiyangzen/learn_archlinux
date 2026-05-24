# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu24/topology/thread_siblings_list

Source group: `group-031334-9c0d76766854`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu24/topology/core_id`
- **Purpose:** Test fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `24`.
- **Observed value:** `96`.
- **Important symbol/config meaning:** Core identifier is not tied to logical CPU index; this dataset intentionally uses a high/non-dense core ID.
- **Dependencies:** Consumed by libvirt host CPU topology parsing tests (`virhostcpudata` fixture reader).
- **Integration role:** Helps validate that libvirt handles arbitrary core IDs when reconstructing socket/core/thread layout.
- **Risks:** Code that assumes `core_id == cpuN` or contiguous numbering could misgroup CPUs.
- **Study note:** Treat `core_id` as an opaque grouping key, not an ordinal.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu24/topology/core_siblings_list`
- **Purpose:** Fixture for `core_siblings_list` of logical CPU `24`.
- **Observed value:** `0,8,16,24,32`.
- **Important symbol/config meaning:** CPU24 is in a sibling set spanning these logical CPUs (typically same package-level sibling domain in sysfs terms).
- **Dependencies:** Parsed as a CPU list by topology-reading logic in tests.
- **Integration role:** Cross-checks package/group inference against `physical_package_id` and other CPUs’ sibling lists.
- **Risks:** Parser bugs around comma-separated CPU lists (ordering, sparse IDs) can break topology construction.
- **Study note:** This list is sparse and non-contiguous, useful for testing non-trivial affinity/topology parsing.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu24/topology/physical_package_id`
- **Purpose:** Fixture for socket/package ID for logical CPU `24`.
- **Observed value:** `0`.
- **Important symbol/config meaning:** CPU24 belongs to physical package/socket `0`.
- **Dependencies:** Used with sibling/core IDs to assemble full host topology model.
- **Integration role:** Anchors CPU24 to a package while `core_siblings_list` provides peer set context.
- **Risks:** If package ID parsing/regression occurs, socket-level pinning and topology reporting may be wrong.
- **Study note:** Keep package ID interpretation independent from core/thread assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu24/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling list of logical CPU `24`.
- **Observed value:** `24`.
- **Important symbol/config meaning:** Only itself is listed, indicating no sibling hyperthread for this CPU in this scenario.
- **Dependencies:** Parsed by thread-topology logic in host CPU data tests.
- **Integration role:** Verifies handling of single-entry thread sibling lists (SMT absent/disabled or one thread per core view).
- **Risks:** Logic that assumes at least two thread siblings may mis-handle non-SMT cases.
- **Study note:** This is a key contrast with the broader `core_siblings_list`; thread-level and package-level sibling domains must not be conflated.

