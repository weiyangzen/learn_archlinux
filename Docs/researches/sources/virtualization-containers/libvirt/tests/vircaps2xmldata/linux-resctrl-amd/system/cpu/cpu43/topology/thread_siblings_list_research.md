# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/thread_siblings_list

Source group: `group-030324-4535c09326d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/cluster_cpus`
- **Purpose:** Fixture snapshot of Linux topology mask for CPUs in `cpu43`’s cluster.
- **Key value:** `00000800,00000800` (cpumask bits for CPUs 11 and 43).
- **Dependencies/Integration:** Should align with `cluster_cpus_list`; used by libvirt `vircaps2xml` test parsing.
- **Risks/Study notes:** Mask-chunk ordering must be interpreted correctly (32-bit segments).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for `cpu43`.
- **Key value:** `11,43`.
- **Dependencies/Integration:** Text equivalent of `cluster_cpus`; cross-check target for parser consistency.
- **Risks/Study notes:** If mask/list diverge, tests may pass/fail for the wrong reason depending on parser path.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu43`.
- **Key value:** `65535` (commonly a sentinel for “no cluster ID exposed”).
- **Dependencies/Integration:** Interacts with cluster-level topology modeling in libvirt capability generation.
- **Risks/Study notes:** Sentinel handling is a parser edge case (must not be treated as a real cluster index).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/core_cpus`
- **Purpose:** Cpumask for CPUs sharing the same core as `cpu43`.
- **Key value:** `00000800,00000800` (CPUs 11 and 43).
- **Dependencies/Integration:** Should match `core_cpus_list` and `thread_siblings*`; validates core/thread mapping.
- **Risks/Study notes:** Incorrect mask decoding can break SMT topology in generated capabilities.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/core_cpus_list`
- **Purpose:** Readable list form of same-core CPUs.
- **Key value:** `11,43`.
- **Dependencies/Integration:** List counterpart to `core_cpus`; useful for parser validation paths that prefer lists.
- **Risks/Study notes:** Confirms `cpu43` is hyperthread-paired with `cpu11`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/core_id`
- **Purpose:** Core ID value for `cpu43`.
- **Key value:** `27`.
- **Dependencies/Integration:** Combined with `physical_package_id`/`die_id` to reconstruct hierarchical topology.
- **Risks/Study notes:** Core IDs are not guaranteed contiguous; parser should treat as labels, not array indexes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/core_siblings`
- **Purpose:** Cpumask of all CPUs sharing higher-level core-sibling domain (typically package scope).
- **Key value:** `0000ffff,0000ffff` (CPUs 0–15 and 32–47).
- **Dependencies/Integration:** Should match `core_siblings_list` and `package_cpus*`.
- **Risks/Study notes:** Large masks test multi-word cpumask handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Key value:** `0-15,32-47`.
- **Dependencies/Integration:** Equivalent to `core_siblings` mask; used for readable fixture verification.
- **Risks/Study notes:** Non-contiguous range indicates sparse logical CPU numbering across siblings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/die_cpus`
- **Purpose:** Cpumask for CPUs in same die as `cpu43`.
- **Key value:** `00000f00,00000f00` (CPUs 8–11 and 40–43).
- **Dependencies/Integration:** Should map to `die_cpus_list` and `die_id`.
- **Risks/Study notes:** Useful for validating die-level topology support (not just socket/core/thread).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Key value:** `8-11,40-43`.
- **Dependencies/Integration:** Text equivalent of `die_cpus`; cross-validates die parsing logic.
- **Risks/Study notes:** Range pairing suggests mirrored SMT group layout within die.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/die_id`
- **Purpose:** Die identifier for `cpu43`.
- **Key value:** `3`.
- **Dependencies/Integration:** Combined with package/core/thread data to form full host topology in capabilities XML.
- **Risks/Study notes:** Parser must support die IDs even when cluster ID is sentinel/invalid.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/package_cpus`
- **Purpose:** Cpumask for CPUs in same physical package/socket.
- **Key value:** `0000ffff,0000ffff` (CPUs 0–15 and 32–47).
- **Dependencies/Integration:** Should equal `package_cpus_list`; may overlap with `core_siblings` domain here.
- **Risks/Study notes:** Important for NUMA/socket exposure in virtualization capabilities.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Key value:** `0-15,32-47`.
- **Dependencies/Integration:** Direct list equivalent for package cpumask parsing tests.
- **Risks/Study notes:** Sparse numbering again stresses conversion between list and bitmask formats.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu43`.
- **Key value:** `0`.
- **Dependencies/Integration:** Anchors this CPU to package 0 in generated host capability topology.
- **Risks/Study notes:** Single-package fixture behavior may hide multi-socket parser bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/ppin`
- **Purpose:** Processor Package Identifier fixture value.
- **Key value:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** Hardware identity metadata; may be optional/opaque in higher-level modeling.
- **Risks/Study notes:** Should be treated as opaque string/integer, not topology-derivation input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for `cpu43`.
- **Key value:** `00000800,00000800` (CPUs 11 and 43).
- **Dependencies/Integration:** Should match `thread_siblings_list` and core-level sibling files.
- **Risks/Study notes:** Confirms 2-thread SMT pairing in this fixture; critical for vCPU pinning logic tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list for `cpu43`.
- **Key value:** `11,43`.
- **Dependencies/Integration:** List counterpart to `thread_siblings`; checks parser parity between formats.
- **Risks/Study notes:** Central consistency point: should remain synchronized with `core_cpus_list` in this dataset.

