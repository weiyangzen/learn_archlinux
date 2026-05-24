# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/thread_siblings_list

Source group: `group-030261-0d324cc4899c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/cluster_cpus`
- **Purpose:** Hex cpumask fixture for `cpu35` cluster membership.
- **Key data:** `00000008,00000008` encodes CPUs `{3,35}` (matches list form).
- **Dependencies/integration:** Must stay consistent with `cluster_cpus_list`, and with related `core_*`/`thread_*` files in this fixture set.
- **Risks/study notes:** Parser bugs often appear around comma-separated mask word ordering and bit index interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership for `cpu35`.
- **Key data:** `3,35`.
- **Dependencies/integration:** Should be the list-equivalent of `cluster_cpus`; likely used as easier oracle in tests.
- **Risks/study notes:** Any mismatch vs hex mask indicates fixture drift or parser conversion defect.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for `cpu35`.
- **Key data:** `65535` (all-ones 16-bit sentinel-style value).
- **Dependencies/integration:** Consumed with cluster membership files to build topology model.
- **Risks/study notes:** Sentinel-like IDs can be misread as valid numeric IDs if code does not special-case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/core_cpus`
- **Purpose:** Hex cpumask for CPUs in same core context as `cpu35`.
- **Key data:** `00000008,00000008` => `{3,35}`.
- **Dependencies/integration:** Must match `core_cpus_list` and expected SMT pairing.
- **Risks/study notes:** Core-vs-thread semantics can be conflated; this fixture checks correct handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/core_cpus_list`
- **Purpose:** List-form core cpuset for `cpu35`.
- **Key data:** `3,35`.
- **Dependencies/integration:** Cross-check value for `core_cpus`.
- **Risks/study notes:** Good file to assert list parsing path independently of mask parsing path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/core_id`
- **Purpose:** Numeric core ID for `cpu35`.
- **Key data:** `3`.
- **Dependencies/integration:** Should align with package/die placement and sibling sets.
- **Risks/study notes:** ID uniqueness is package-local in many topologies; avoid global uniqueness assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/core_siblings`
- **Purpose:** Hex cpumask of same-package/LLC-level siblings (Linux topology naming).
- **Key data:** `0000ffff,0000ffff` => `{0-15,32-47}`.
- **Dependencies/integration:** Must match `core_siblings_list`; also mirrors `package_cpus` in this dataset.
- **Risks/study notes:** Large masks test parser correctness beyond single-word cpusets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `cpu35`.
- **Key data:** `0-15,32-47`.
- **Dependencies/integration:** List oracle for `core_siblings`.
- **Risks/study notes:** Range parsing (`a-b`) is another common failure mode in capability readers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/die_cpus`
- **Purpose:** Hex cpumask for die-local CPUs containing `cpu35`.
- **Key data:** `0000000f,0000000f` => `{0-3,32-35}`.
- **Dependencies/integration:** Must match `die_cpus_list` and `die_id`.
- **Risks/study notes:** Validates multi-level containment: die subset of package.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/die_cpus_list`
- **Purpose:** List-form die-local cpuset.
- **Key data:** `0-3,32-35`.
- **Dependencies/integration:** Cross-check for `die_cpus`.
- **Risks/study notes:** Useful to verify that libvirt preserves die boundaries in exported caps XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/die_id`
- **Purpose:** Die identifier for `cpu35`.
- **Key data:** `0`.
- **Dependencies/integration:** Interpreted with `die_cpus*` and package ID to construct hierarchical topology.
- **Risks/study notes:** Must not be confused with package/core IDs; each namespace is separate.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/package_cpus`
- **Purpose:** Hex cpumask for physical package membership.
- **Key data:** `0000ffff,0000ffff` => `{0-15,32-47}`.
- **Dependencies/integration:** Should match `package_cpus_list`; here equals `core_siblings` domain.
- **Risks/study notes:** Confirms package-wide visibility for cpu35 in test fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/package_cpus_list`
- **Purpose:** List-form package cpuset.
- **Key data:** `0-15,32-47`.
- **Dependencies/integration:** Oracle for `package_cpus`.
- **Risks/study notes:** If this diverges from `core_siblings_list`, parser assumptions about equivalence may break.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu35`.
- **Key data:** `0`.
- **Dependencies/integration:** Root grouping key for package-level topology in caps conversion.
- **Risks/study notes:** Keep package ID semantics distinct from NUMA node IDs (not shown here).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/ppin`
- **Purpose:** Processor Package Identifier fixture.
- **Key data:** `0x2b63d75919c4014`.
- **Dependencies/integration:** Optional hardware identifier input; may be absent/unsupported on some systems.
- **Risks/study notes:** Sensitive-like hardware fingerprint; code should treat as opaque string/integer and handle missing cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of `cpu35`.
- **Key data:** `00000008,00000008` => `{3,35}`.
- **Dependencies/integration:** Must match `thread_siblings_list`; also consistent with core cpuset in this topology.
- **Risks/study notes:** Distinguishing thread sibling vs broader sibling sets is key for vCPU pinning logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set for `cpu35`.
- **Key data:** `3,35`.
- **Dependencies/integration:** List oracle for `thread_siblings`.
- **Risks/study notes:** Small two-CPU set is a clear fixture for validating SMT pair detection.

