# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/thread_siblings_list

Source group: `group-030722-ec205979fab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/cluster_cpus`
- **Purpose:** Fixture cpumask for CPUs in `cpu33`’s cluster.
- **Key data:** `0002,00000200` (hex cpumap), consistent with list form `9,33`.
- **Dependencies/Integration:** Consumed with `cluster_cpus_list` by topology parsers used in `vircaps2xml` test generation.
- **Risks/Notes:** Cpumask chunk ordering and parsing assumptions (comma-separated words) are easy to mis-handle.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership for `cpu33`.
- **Key data:** `9,33` (two logical CPUs share cluster).
- **Dependencies/Integration:** Cross-check companion mask file `cluster_cpus`.
- **Risks/Notes:** Any mismatch with mask form would indicate fixture inconsistency or parser bug.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu33`.
- **Key data:** `136`.
- **Dependencies/Integration:** Used with cluster membership files to validate cluster grouping in capability extraction.
- **Risks/Notes:** ID semantics are platform/kernel-defined; tests should not overinterpret numeric meaning beyond equality/grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/core_cpus`
- **Purpose:** Cpumask of CPUs sharing the same core as `cpu33`.
- **Key data:** `0002,00000200` (same pair as cluster/thread siblings).
- **Dependencies/Integration:** Should align with `core_cpus_list` and `thread_siblings*`.
- **Risks/Notes:** In this fixture, “core siblings” equals two SMT threads; parser must support this topology shape.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs for `cpu33`.
- **Key data:** `9,33`.
- **Dependencies/Integration:** Redundant representation for parser validation against mask file.
- **Risks/Notes:** Duplicate semantic paths (mask/list) are useful for test robustness but must remain synchronized.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/core_id`
- **Purpose:** Core ID for `cpu33`.
- **Key data:** `4`.
- **Dependencies/Integration:** Combined with package/die IDs and sibling maps to build full CPU topology in tests.
- **Risks/Notes:** Core IDs are not necessarily globally unique across packages/dies; code should scope appropriately.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/core_siblings`
- **Purpose:** Cpumask of all CPUs in same package-level core-sibling domain.
- **Key data:** `aaaa,aaaaaaaa` (pattern mapping to odd CPUs in list file).
- **Dependencies/Integration:** Must correspond exactly to `core_siblings_list`.
- **Risks/Notes:** Hex pattern parsing is a common bug source (bit order, width, separators).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/core_siblings_list`
- **Purpose:** List form of core sibling domain.
- **Key data:** `1,3,5,...,47` (all odd logical CPUs in this domain).
- **Dependencies/Integration:** Mirrors `core_siblings`; influences NUMA/topology exposure in capability XML.
- **Risks/Notes:** Large explicit lists help catch truncation/parsing errors in test code.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as `cpu33`.
- **Key data:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Should match `die_cpus_list`; used to validate die-level topology handling.
- **Risks/Notes:** If die and package masks are identical (as here), code must still preserve level distinctions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/die_cpus_list`
- **Purpose:** List form of same-die CPUs.
- **Key data:** `1,3,5,...,47`.
- **Dependencies/Integration:** Paired with `die_cpus`, and compared with package/core domain files.
- **Risks/Notes:** Equality across hierarchy levels in fixtures can hide bugs unless assertions check each level explicitly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/die_id`
- **Purpose:** Die ID for `cpu33`.
- **Key data:** `1`.
- **Dependencies/Integration:** Used with `physical_package_id` and sibling sets for hierarchical topology.
- **Risks/Notes:** Test logic should treat missing/constant die IDs carefully across kernels/platforms.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in `cpu33`’s physical package.
- **Key data:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Paired with `package_cpus_list`; drives socket/package representation in capabilities.
- **Risks/Notes:** Same-value masks across die/package/core-sibling domains can stress disambiguation logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/package_cpus_list`
- **Purpose:** List form of package CPU set.
- **Key data:** `1,3,5,...,47`.
- **Dependencies/Integration:** Consistency target with `package_cpus`.
- **Risks/Notes:** Any accidental reordering/format changes in fixtures can break strict parser expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/physical_package_id`
- **Purpose:** Physical package (socket) ID for `cpu33`.
- **Key data:** `1`.
- **Dependencies/Integration:** Core identifier for grouping CPUs by socket in generated host capabilities XML.
- **Risks/Notes:** ID-only grouping without sibling-map validation can misclassify topology in edge fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for `cpu33`.
- **Key data:** `0002,00000200`.
- **Dependencies/Integration:** Must align with `thread_siblings_list`; also expected to mirror `core_cpus*` in SMT systems.
- **Risks/Notes:** Thread/core equivalence is architecture-dependent; parser should not assume it universally outside fixture context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu33/topology/thread_siblings_list`
- **Purpose:** List form of thread siblings for `cpu33`.
- **Key data:** `9,33`.
- **Dependencies/Integration:** Final redundancy check for cpumask/list conversion and sibling topology extraction.
- **Risks/Notes:** Small two-CPU sibling sets are useful for verifying exact bit placement in cpumap parsers.

