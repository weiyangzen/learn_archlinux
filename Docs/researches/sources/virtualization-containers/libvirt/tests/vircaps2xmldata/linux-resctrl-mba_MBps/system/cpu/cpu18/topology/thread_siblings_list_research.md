# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/thread_siblings_list

Source group: `group-030603-7091cfddf604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/cluster_cpus`
- **Purpose:** CPU18’s `cluster_cpus` cpumask fixture entry from Linux sysfs topology.
- **Important value:** `0400,00040000` (hex mask form).
- **Dependencies/Integration:** Should match `cluster_cpus_list`; consumed by libvirt capability parsing tests (`vircaps2xml` path).
- **Risks/Study notes:** Comma-separated hex mask chunk ordering is parser-sensitive; validate mask/list equivalence against `18,42`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for CPU18’s cluster membership.
- **Important value:** `18,42`.
- **Dependencies/Integration:** Companion to `cluster_cpus` mask; used to verify list parsing logic.
- **Risks/Study notes:** Any divergence from mask file can cause false topology expectations in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU18.
- **Important value:** `14`.
- **Dependencies/Integration:** Tied to cluster grouping logic in topology synthesis.
- **Risks/Study notes:** ID meaning is platform/kernel-specific; tests should treat it as fixture data, not universal numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU18.
- **Important value:** `0400,00040000`.
- **Dependencies/Integration:** Expected to align with `core_cpus_list` and thread-sibling data.
- **Risks/Study notes:** Here it equals cluster/thread mask, implying a 2-thread core representation in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/core_cpus_list`
- **Purpose:** List form of CPUs in CPU18’s core.
- **Important value:** `18,42`.
- **Dependencies/Integration:** Cross-check target for `core_cpus` mask parsing.
- **Risks/Study notes:** Ordering/format assumptions (comma-separated) should remain stable in parser tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/core_id`
- **Purpose:** Core index/ID for CPU18.
- **Important value:** `7`.
- **Dependencies/Integration:** Combined with package/die IDs to build hierarchical CPU topology in capabilities XML.
- **Risks/Study notes:** Core IDs are not guaranteed globally unique across packages on all systems; fixture context matters.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/core_siblings`
- **Purpose:** Socket/package sibling mask visible from CPU18.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Must match `core_siblings_list`; often used by topology/cell construction logic.
- **Risks/Study notes:** Large masks stress cpumap parsing and bit-width handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings` membership.
- **Important value:** `0,2,4,...,46` (all even CPUs up to 46).
- **Dependencies/Integration:** Indicates CPU18 shares package-level sibling set with all listed CPUs.
- **Risks/Study notes:** Pattern suggests one SMT thread lane (evens only); good fixture for validating non-contiguous/thread-filtered sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/die_cpus`
- **Purpose:** Die-level cpumask for CPU18.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Should correspond to `die_cpus_list`; used in die-aware topology emission if supported.
- **Risks/Study notes:** Same value as package/core siblings here, so parser must not assume these scopes always differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/die_cpus_list`
- **Purpose:** List of CPUs in CPU18’s die.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** List twin of `die_cpus`; feeds die grouping checks.
- **Risks/Study notes:** Repeated membership across topology layers tests consistency handling rather than uniqueness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/die_id`
- **Purpose:** Die ID for CPU18.
- **Important value:** `0`.
- **Dependencies/Integration:** Combined with package ID to place CPU in die hierarchy.
- **Risks/Study notes:** `0` can mean single-die package in fixture; do not overgeneralize beyond this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/package_cpus`
- **Purpose:** Package/socket cpumask for CPU18.
- **Important value:** `5555,55555555`.
- **Dependencies/Integration:** Must align with `package_cpus_list`; foundational for socket topology in capabilities XML.
- **Risks/Study notes:** Parser must correctly interpret multi-word masks and preserve CPU count.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies/Integration:** Mirrors package mask and likely equals die/sibling sets in this fixture.
- **Risks/Study notes:** Equality with other scope lists is valid fixture behavior; code should not force differentiation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for CPU18.
- **Important value:** `0`.
- **Dependencies/Integration:** Primary package key in many topology parsers.
- **Risks/Study notes:** ID normalization assumptions can break multi-socket fixtures; keep as raw integer.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU18.
- **Important value:** `0400,00040000`.
- **Dependencies/Integration:** Should map to `thread_siblings_list` and be consistent with core mask for this host model.
- **Risks/Study notes:** Critical for detecting SMT pairing; bit-order mistakes can invert sibling mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu18/topology/thread_siblings_list`
- **Purpose:** Explicit SMT sibling list for CPU18.
- **Important value:** `18,42`.
- **Dependencies/Integration:** Verifies thread-level topology extraction and XML emission.
- **Risks/Study notes:** Strong consistency check target: should match `thread_siblings`, `core_cpus`, and `cluster_cpus` in this fixture.

