# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/thread_siblings_list

Source group: `group-030359-7cd8840931ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for `cpu48` cluster CPU mask in libvirt topology parsing tests.
- **Key data:** `00010000,00010000` (hex cpumask), matching CPUs `16,48`.
- **Dependencies/Integration:** Must stay consistent with `cluster_cpus_list`; consumed by vircaps test input emulating Linux `/sys/devices/system/cpu/.../topology`.
- **Risks/Study notes:** Bitmap parsing (comma-separated 32-bit chunks) is easy to misread; verify mask/list equivalence.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for `cpu48`.
- **Key data:** `16,48`.
- **Dependencies/Integration:** Paired with `cluster_cpus` bitmap; parser regression checks often compare both formats.
- **Risks/Study notes:** Non-contiguous IDs can expose parser assumptions about sequential CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/cluster_id`
- **Purpose:** Cluster identifier fixture.
- **Key data:** `65535` (commonly a sentinel/invalid-style value in topology contexts).
- **Dependencies/Integration:** Interpreted alongside cluster mask files to decide whether cluster topology is meaningful.
- **Risks/Study notes:** Sentinel handling is a likely edge case; wrong interpretation can create fake cluster structure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/core_cpus`
- **Purpose:** Core-level cpumask for logical CPUs sharing the same core as `cpu48`.
- **Key data:** `00010000,00010000` => CPUs `16,48`.
- **Dependencies/Integration:** Must align with `core_cpus_list` and `thread_siblings*`; supports SMT/core topology derivation.
- **Risks/Study notes:** Cross-check with `core_id=0`; mismatches would indicate malformed fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/core_cpus_list`
- **Purpose:** List representation of core sibling set.
- **Key data:** `16,48`.
- **Dependencies/Integration:** Read by code paths preferring list over bitmap (or used for validation).
- **Risks/Study notes:** Confirms this core spans two logical CPUs (SMT pair-like relationship).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/core_id`
- **Purpose:** Numeric core ID for `cpu48`.
- **Key data:** `0`.
- **Dependencies/Integration:** Combined with package/die IDs during topology graph creation in capabilities output.
- **Risks/Study notes:** Core IDs may repeat across packages/dies; must not be treated as globally unique.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/core_siblings`
- **Purpose:** Cpumask of CPUs in the same package/socket-level sibling domain.
- **Key data:** `ffff0000,ffff0000` => `16-31,48-63`.
- **Dependencies/Integration:** Should mirror `package_cpus`; used to define higher-level CPU grouping.
- **Risks/Study notes:** Large masks test parser width and range handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Key data:** `16-31,48-63`.
- **Dependencies/Integration:** Expected to be mask-equivalent to `core_siblings`.
- **Risks/Study notes:** Split ranges across numbering gaps are useful for catching simplistic range parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/die_cpus`
- **Purpose:** Cpumask for CPUs in the same die as `cpu48`.
- **Key data:** `000f0000,000f0000` => `16-19,48-51`.
- **Dependencies/Integration:** Interpreted with `die_id`; contributes to package->die->core layout in generated capabilities.
- **Risks/Study notes:** Subset relationship should hold: `die_cpus` ⊂ `package_cpus`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/die_cpus_list`
- **Purpose:** List representation of same-die CPUs.
- **Key data:** `16-19,48-51`.
- **Dependencies/Integration:** Must match `die_cpus` bitmask exactly.
- **Risks/Study notes:** Range compression/expansion logic is a frequent parser test surface.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/die_id`
- **Purpose:** Die identifier for `cpu48`.
- **Key data:** `4`.
- **Dependencies/Integration:** Used with package/core IDs to build hierarchical CPU topology.
- **Risks/Study notes:** Like core IDs, die IDs may be package-local; global uniqueness assumptions are risky.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/package_cpus`
- **Purpose:** Cpumask for CPUs sharing physical package with `cpu48`.
- **Key data:** `ffff0000,ffff0000` => `16-31,48-63`.
- **Dependencies/Integration:** Should be consistent with `physical_package_id=1` and `package_cpus_list`.
- **Risks/Study notes:** Equality with `core_siblings` reflects kernel-exported semantics in this fixture; parser should tolerate that.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/package_cpus_list`
- **Purpose:** List form of package-level CPU membership.
- **Key data:** `16-31,48-63`.
- **Dependencies/Integration:** Paired with `package_cpus` for dual-format topology validation.
- **Risks/Study notes:** High CPU indices validate multiword cpumask decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu48`.
- **Key data:** `1`.
- **Dependencies/Integration:** Primary key for grouping CPUs into sockets in libvirt capabilities XML.
- **Risks/Study notes:** ID namespace is host-specific; tests must assert relative grouping, not absolute portability.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/ppin`
- **Purpose:** Fixture for package PPIN (processor/package identifier number).
- **Key data:** `0x2b63d75919c401b`.
- **Dependencies/Integration:** Optional topology/identity field; may be surfaced or ignored depending on kernel/features.
- **Risks/Study notes:** Hardware-unique-like data can be sensitive in real dumps; fixture use avoids runtime dependency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/thread_siblings`
- **Purpose:** Cpumask of thread siblings for `cpu48`.
- **Key data:** `00010000,00010000` => `16,48`.
- **Dependencies/Integration:** Should align with `core_cpus` in SMT systems; informs thread topology in capabilities conversion.
- **Risks/Study notes:** If `thread_siblings` diverges from `core_cpus`, parser logic must define precedence.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/topology/thread_siblings_list`
- **Purpose:** List-form thread sibling set.
- **Key data:** `16,48`.
- **Dependencies/Integration:** List/bitmap parity check against `thread_siblings`.
- **Risks/Study notes:** Confirms two-thread sibling model for this core in the AMD test fixture.



