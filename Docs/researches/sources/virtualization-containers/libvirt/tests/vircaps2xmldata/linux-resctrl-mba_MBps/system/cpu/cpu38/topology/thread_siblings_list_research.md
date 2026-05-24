# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/thread_siblings_list

Source group: `group-030757-b2d6f9aef870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in `cpu38`’s cluster.
- **Important value:** `0040,00004000` (hex mask form), matching CPUs `14` and `38`.
- **Dependencies:** Interpreted with `cluster_cpus_list` and kernel topology mask parsing rules.
- **Integration role:** Input fixture for libvirt capability parsing (`vircaps2xml`) under the `linux-resctrl-mba_MBps` scenario.
- **Risks / study notes:** Hex mask formatting (comma-separated 32-bit chunks, trimmed zeros) is easy to misread; verify mask/list consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster membership of `cpu38`.
- **Important value:** `14,38`.
- **Dependencies:** Should match `cluster_cpus` bitmask.
- **Integration role:** Lets tests validate parser behavior for list-based topology fields.
- **Risks / study notes:** Any divergence from mask file can cause false-negative parser tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu38`.
- **Important value:** `18`.
- **Dependencies:** Used with cluster CPU mask/list files to define cluster topology semantics.
- **Integration role:** Tests whether libvirt preserves/exposes cluster IDs when present.
- **Risks / study notes:** Cluster IDs are platform-specific and not guaranteed contiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/core_cpus`
- **Purpose:** Cpumask of logical CPUs in the same core as `cpu38`.
- **Important value:** `0040,00004000` (same pair as cluster/thread siblings here).
- **Dependencies:** Cross-check with `core_cpus_list`, `thread_siblings*`, and `core_id`.
- **Integration role:** Verifies that core-level topology is parsed from mask form.
- **Risks / study notes:** This fixture implies 2-thread core mapping (`14,38`), which is non-sequential and should not be normalized away.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs for `cpu38`.
- **Important value:** `14,38`.
- **Dependencies:** Must align with `core_cpus`.
- **Integration role:** Provides redundancy for parser tests expecting both list and mask sysfs styles.
- **Risks / study notes:** Duplicate semantic sources require consistency checks in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/core_id`
- **Purpose:** Core index for `cpu38`.
- **Important value:** `9`.
- **Dependencies:** Interpreted with `core_cpus*`/`thread_siblings*`.
- **Integration role:** Supports mapping from logical CPU to core object in generated capabilities.
- **Risks / study notes:** Core ID does not encode sibling CPUs by itself; parser must combine fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/core_siblings`
- **Purpose:** Cpumask of CPUs in the same physical package (Linux `core_siblings` semantics).
- **Important value:** `5555,55555555`.
- **Dependencies:** Matches `core_siblings_list`; overlaps with package/die masks in this fixture.
- **Integration role:** Tests socket/package affinity parsing from bitmask inputs.
- **Risks / study notes:** Patterned mask suggests synthetic fixture data; avoid assuming real hardware numbering patterns.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/core_siblings_list`
- **Purpose:** List form of package-level sibling CPUs for `cpu38`.
- **Important value:** `0,2,4,...,46` (all even CPUs in range).
- **Dependencies:** Should correspond to `core_siblings` mask.
- **Integration role:** Confirms parser handles sparse/non-contiguous CPU sets.
- **Risks / study notes:** Even-only topology can expose bugs in code that assumes dense CPU IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/die_cpus`
- **Purpose:** Cpumask of CPUs within the same die as `cpu38`.
- **Important value:** `5555,55555555`.
- **Dependencies:** Mirrors `die_cpus_list`; consistent with `die_id`.
- **Integration role:** Exercises die-level topology extraction.
- **Risks / study notes:** Here die/package/core-sibling sets are identical; parser must still preserve distinct topology levels.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/die_cpus_list`
- **Purpose:** List representation of die membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies:** Must match `die_cpus`.
- **Integration role:** Used as alternate source form for die parsing tests.
- **Risks / study notes:** Identical list across multiple topology layers may hide layer-mapping mistakes unless IDs are also checked.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/die_id`
- **Purpose:** Die identifier for `cpu38`.
- **Important value:** `0`.
- **Dependencies:** Coupled with `die_cpus*`.
- **Integration role:** Allows libvirt tests to assert die index serialization.
- **Risks / study notes:** Single-die value in fixture means multi-die edge cases are not covered here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/package_cpus`
- **Purpose:** Cpumask for CPUs in same package/socket.
- **Important value:** `5555,55555555`.
- **Dependencies:** Should align with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Socket topology source for capability generation.
- **Risks / study notes:** Same set as die/core_siblings in this dataset; parser must not collapse semantic categories.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies:** Mirrors `package_cpus`.
- **Integration role:** Validates list parsing for package topology.
- **Risks / study notes:** Sparse set tests bit/list conversion correctness for higher CPU IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu38`.
- **Important value:** `0`.
- **Dependencies:** Interpreted with `package_cpus*`.
- **Integration role:** Identifies socket grouping in emitted capabilities XML/data.
- **Risks / study notes:** Only package `0` represented; no cross-socket differentiation in this file subset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for `cpu38`.
- **Important value:** `0040,00004000`.
- **Dependencies:** Must match `thread_siblings_list`; related to `core_cpus*`.
- **Integration role:** Tests thread-topology parsing (core-level SMT grouping).
- **Risks / study notes:** Non-adjacent sibling IDs (`14`, `38`) can catch assumptions that sibling threads are numerically close.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings for `cpu38`.
- **Important value:** `14,38`.
- **Dependencies:** Consistency with `thread_siblings` and `core_cpus_list`.
- **Integration role:** Readable topology fixture for validating sibling-list parsing paths.
- **Risks / study notes:** Key invariant in this fixture: `thread_siblings_list == core_cpus_list == cluster_cpus_list`; useful quick sanity check during study/debug.

