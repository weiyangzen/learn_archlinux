# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/topology/thread_siblings_list

Source group: `group-031083-1ad48452b0a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/topology/core_id`

- **Purpose:** Test fixture value mirroring Linux sysfs CPU topology for `cpu40`; identifies the core ID used by libvirt host CPU data parsing tests.
- **Important symbols/config:** `160` (core identifier within the package’s topology namespace).
- **Dependencies:** Consumed together with sibling/package files under the same `cpu40/topology/` directory.
- **Integration role:** Helps validate that libvirt correctly reads and maps per-CPU core identity from sysfs-like input.
- **Risks:** As a raw scalar fixture, drift/inconsistency with related topology files can cause subtle test false positives/negatives.
- **Study notes:** Core IDs are not required to be contiguous or globally unique across packages; interpret relative to package/topology context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/topology/core_siblings_list`

- **Purpose:** Encodes CPUs that share the same physical core cluster/domain as `cpu40` in this fixture set.
- **Important symbols/config:** `40,48,72` (comma-separated CPU list format used by sysfs topology files).
- **Dependencies:** Must be coherent with `thread_siblings_list`, `core_id`, and broader CPU directory fixtures.
- **Integration role:** Exercises libvirt parsing of sibling masks/lists used for topology and scheduling-related host capability logic.
- **Risks:** Non-matching sibling relationships across CPUs can break topology graph assumptions in tests.
- **Study notes:** List includes `40` itself, matching common Linux topology list conventions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/topology/physical_package_id`

- **Purpose:** Fixture for socket/package membership of `cpu40`.
- **Important symbols/config:** `1` (package/socket ID).
- **Dependencies:** Interpreted jointly with core/thread sibling data to reconstruct full topology.
- **Integration role:** Supports validation that libvirt assigns CPUs to the correct physical package when ingesting host CPU data.
- **Risks:** Package ID mismatches can misrepresent NUMA/socket layout in tests and downstream capability expectations.
- **Study notes:** Package IDs are numeric labels from kernel topology, not guaranteed to start at zero in all systems/fixtures.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/topology/thread_siblings_list`

- **Purpose:** Defines SMT thread siblings for `cpu40` in this dataset.
- **Important symbols/config:** `40` (single-entry list indicates no sibling thread exposed for this CPU in fixture context).
- **Dependencies:** Should align with `core_siblings_list` semantics and CPU-level SMT modeling across fixture tree.
- **Integration role:** Lets tests verify libvirt behavior for CPUs with effectively single-thread sibling visibility.
- **Risks:** If other CPUs imply SMT pairs but this entry stays singleton, interpretation can diverge unless intentionally modeled.
- **Study notes:** Singleton thread-sibling lists commonly represent non-SMT cores or isolated/disabled sibling scenarios in captured topology data.

