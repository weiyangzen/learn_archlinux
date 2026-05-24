# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/thread_siblings_list

Source group: `group-030338-d048f2ed3caf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask fixture for CPUs in CPU45’s cluster.
- **Key value:** `00002000,00002000` (bitmask form).
- **Dependencies/Integration:** Must match `cluster_cpus_list` (`13,45`); consumed by topology parsing in `vircaps2xml` test data.
- **Risks/Study notes:** Easy to misread multiword masks (32-bit chunks); validate bit ordering against list form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster CPU membership for CPU45.
- **Key value:** `13,45`.
- **Dependencies/Integration:** Cross-check companion mask file `cluster_cpus`; provides parser-friendly canonical list form.
- **Risks/Study notes:** Drift between list and mask would create false test failures or hide parser bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for CPU45.
- **Key value:** `65535`.
- **Dependencies/Integration:** Interpreted with other topology IDs (`core_id`, `die_id`, `physical_package_id`) to build hierarchy.
- **Risks/Study notes:** `65535` is typically a sentinel/invalid-style value; parser handling of “no cluster ID” is important.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU45’s core siblings.
- **Key value:** `00002000,00002000`.
- **Dependencies/Integration:** Must align with `core_cpus_list` (`13,45`); likely same SMT pair representation as thread siblings in this fixture.
- **Risks/Study notes:** On some systems core/thread files differ; this dataset intentionally tests equality case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/core_cpus_list`
- **Purpose:** Readable list of CPUs in CPU45’s core.
- **Key value:** `13,45`.
- **Dependencies/Integration:** Mirror of `core_cpus`; compared by tests that normalize cpumasks/lists.
- **Risks/Study notes:** Confirms 2-way SMT/paired logical CPUs across numbering gaps (13 and 45).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/core_id`
- **Purpose:** Numeric core index within higher topology scopes.
- **Key value:** `9`.
- **Dependencies/Integration:** Used with package/die IDs to reconstruct CPU placement in generated capabilities XML.
- **Risks/Study notes:** Core IDs are not guaranteed globally contiguous; avoid assumptions in parser logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/core_siblings`
- **Purpose:** Socket/package-level sibling cpumask visible from CPU45.
- **Key value:** `0000ffff,0000ffff`.
- **Dependencies/Integration:** Must match `core_siblings_list` (`0-15,32-47`) and `package_cpus*` in this fixture.
- **Risks/Study notes:** Indicates sparse numbering with a hole (`16-31` absent); good case for non-contiguous CPU sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/core_siblings_list`
- **Purpose:** Readable core-sibling CPU range list.
- **Key value:** `0-15,32-47`.
- **Dependencies/Integration:** Companion to `core_siblings`; exercised by list-range parsing paths.
- **Risks/Study notes:** Range parsing must preserve disjoint segments and ordering semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/die_cpus`
- **Purpose:** Die-level cpumask for CPU45.
- **Key value:** `0000f000,0000f000`.
- **Dependencies/Integration:** Must match `die_cpus_list` (`12-15,44-47`) and `die_id=1`.
- **Risks/Study notes:** Useful to verify die scoping narrower than package scoping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/die_cpus_list`
- **Purpose:** Human-readable die membership for CPU45.
- **Key value:** `12-15,44-47`.
- **Dependencies/Integration:** Checks consistency against `die_cpus`; used in topology reconstruction tests.
- **Risks/Study notes:** Non-contiguous ranges across high/low CPU number bands test robust range handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/die_id`
- **Purpose:** Die identifier for CPU45.
- **Key value:** `1`.
- **Dependencies/Integration:** Combined with package and core info to map hierarchical CPU topology.
- **Risks/Study notes:** Multi-die assumptions should rely on IDs + masks, not hardcoded die counts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/package_cpus`
- **Purpose:** Package/socket cpumask for CPU45.
- **Key value:** `0000ffff,0000ffff`.
- **Dependencies/Integration:** Equivalent to `core_siblings` in this data; must match `package_cpus_list`.
- **Risks/Study notes:** Equality with core_siblings is architecture/kernel-behavior dependent; parser shouldn’t require inequality.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/package_cpus_list`
- **Purpose:** Readable CPU list for physical package containing CPU45.
- **Key value:** `0-15,32-47`.
- **Dependencies/Integration:** Mirrors `package_cpus` mask; used to confirm package-level affinity parsing.
- **Risks/Study notes:** Dataset encodes 32 logical CPUs in package with numbering gap, good edge case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID.
- **Key value:** `0`.
- **Dependencies/Integration:** Top-level placement anchor for all sibling and die/core relationships.
- **Risks/Study notes:** Package ID may be non-zero/non-contiguous on other hosts; tests should avoid overfitting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/ppin`
- **Purpose:** Processor inventory/identification value fixture.
- **Key value:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** Optional topology-adjacent attribute; may flow into capability reporting if enabled.
- **Risks/Study notes:** Hardware-unique identifier can be sensitive; in fixtures it should remain synthetic/safe for redistribution.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask for CPU45.
- **Key value:** `00002000,00002000`.
- **Dependencies/Integration:** Must match `thread_siblings_list` (`13,45`); aligns with `core_cpus*` in this AMD fixture.
- **Risks/Study notes:** Confirms two-thread sibling mapping across distant CPU indices, not adjacent numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Key value:** `13,45`.
- **Dependencies/Integration:** Companion to `thread_siblings`; used for list-vs-mask parser consistency.
- **Risks/Study notes:** Critical sanity check for SMT topology extraction and XML emission correctness.

