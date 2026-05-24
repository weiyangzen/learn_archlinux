# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/thread_siblings_list

Source group: `group-030771-53169ae86b9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in `cpu4`’s cluster.
- **Important value:** `0000,10000010` (hex mask), matching `core_cpus` and `thread_siblings`.
- **Dependencies/Integration:** Consumed with `cluster_cpus_list` to validate mask/list normalization in libvirt topology parsing.
- **Risks/Study notes:** Hex mask parsing (endianness/bit order) is a common failure point; cross-check with list form (`4,28`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list form of `cluster_cpus`.
- **Important value:** `4,28` (two logical CPUs in same cluster).
- **Dependencies/Integration:** Should round-trip with `cluster_cpus` bitmask.
- **Risks/Study notes:** Parser must handle sparse pairs and keep list/mask consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu4`.
- **Important value:** `8`.
- **Dependencies/Integration:** Linked with cluster CPU masks/lists to group logical CPUs.
- **Risks/Study notes:** ID is local topology metadata; avoid assuming global uniqueness beyond this fixture context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/core_cpus`
- **Purpose:** Cpumask of logical CPUs in `cpu4`’s core.
- **Important value:** `0000,10000010`, same as cluster/thread siblings.
- **Dependencies/Integration:** Compared against `core_cpus_list` and `thread_siblings` by capability conversion tests.
- **Risks/Study notes:** Equality with thread siblings suggests a 2-thread core representation in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important value:** `4,28`.
- **Dependencies/Integration:** Validates list parsing and core grouping logic.
- **Risks/Study notes:** Large sibling distance (`24`) is intentional topology data; don’t assume adjacent CPU numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/core_id`
- **Purpose:** Core identifier within package/die context.
- **Important value:** `4`.
- **Dependencies/Integration:** Used with `physical_package_id` and sibling masks to build CPU topology graph.
- **Risks/Study notes:** Core ID meaning is scope-dependent; avoid treating as absolute across packages.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/core_siblings`
- **Purpose:** Cpumask of CPUs sharing higher-level core sibling domain (package-level sibling set in this fixture).
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Must align with `core_siblings_list`; also matches die/package masks here.
- **Risks/Study notes:** Repeating hex pattern stresses parser correctness for larger masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important value:** `0,2,4,...,46` (even CPUs only).
- **Dependencies/Integration:** Cross-checked against `core_siblings` and often reused in package/die validation.
- **Risks/Study notes:** Non-contiguous/even-only topology can expose buggy assumptions about dense CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as `cpu4`.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Should match `die_cpus_list`; equals package/core-sibling masks in this dataset.
- **Risks/Study notes:** Identical masks across hierarchy levels are valid in fixtures and should not be deduplicated away incorrectly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** Used to verify die scope during vircaps2xml conversion.
- **Risks/Study notes:** Same list as package/core siblings indicates a single-die package in this mock topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/die_id`
- **Purpose:** Die identifier for `cpu4`.
- **Important value:** `0`.
- **Dependencies/Integration:** Works with die masks and package ID to establish hierarchy.
- **Risks/Study notes:** `0` often appears in single-die fixtures; parser should still support non-zero cases elsewhere.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/package_cpus`
- **Purpose:** Cpumask for CPUs in same physical package.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Checked with `package_cpus_list`; equals die/core-sibling masks in this test.
- **Risks/Study notes:** Hierarchy collapse (same package/die masks) is realistic and should preserve semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** Validates package-scope CPU enumeration in capability XML generation.
- **Risks/Study notes:** Even-only set may represent filtered/online CPUs in fixture; conversion logic must not fabricate missing IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu4`.
- **Important value:** `0`.
- **Dependencies/Integration:** Combined with package masks to assign socket in generated capabilities.
- **Risks/Study notes:** Socket ID alone is insufficient; must be interpreted with sibling masks/lists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for `cpu4`.
- **Important value:** `0000,10000010`.
- **Dependencies/Integration:** Should match `thread_siblings_list`; equals core/cluster masks here.
- **Risks/Study notes:** Equivalence to core mask reflects topology model where one core contains exactly these SMT threads.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings.
- **Important value:** `4,28`.
- **Dependencies/Integration:** Key input for vCPU thread-topology inference in tests.
- **Risks/Study notes:** Sparse sibling IDs help catch simplistic “neighbor CPU” SMT assumptions.

