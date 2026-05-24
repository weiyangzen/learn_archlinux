# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/thread_siblings_list

Source group: `group-030666-44327093a9f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/cluster_cpus`
- **Purpose:** Sysfs-style hex CPU mask for CPUs in `cpu26`’s cluster.
- **Important data:** `0000,04000004` (bitmask form).
- **Dependencies/Integration:** Paired with `cluster_cpus_list`; consumed by libvirt test input parsing for topology/capabilities conversion.
- **Risks/Study notes:** Hex mask parsing (comma-separated 32-bit chunks, endian/bit-order assumptions) is easy to mishandle.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster as above.
- **Important data:** `2,26`.
- **Dependencies/Integration:** Must match `cluster_cpus` mask; used to validate list-vs-mask consistency.
- **Risks/Study notes:** Any divergence from mask file can expose parser or fixture drift.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu26`.
- **Important data:** `12`.
- **Dependencies/Integration:** Correlates CPU membership to a cluster bucket in topology modeling.
- **Risks/Study notes:** IDs are platform/fixture specific; do not treat as globally meaningful.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/core_cpus`
- **Purpose:** Hex CPU mask for CPUs sharing the same core as `cpu26`.
- **Important data:** `0000,04000004`.
- **Dependencies/Integration:** Mirrors thread pairing and core grouping in libvirt capability generation.
- **Risks/Study notes:** Same decoding caveats as other mask files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important data:** `2,26`.
- **Dependencies/Integration:** Cross-check for `core_cpus` and `thread_siblings_list`.
- **Risks/Study notes:** If list/mask disagree, topology inference may become ambiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/core_id`
- **Purpose:** Core index for `cpu26`.
- **Important data:** `6`.
- **Dependencies/Integration:** Helps map CPUs into per-core objects in generated capability XML.
- **Risks/Study notes:** Core IDs may be sparse/non-sequential on real systems; parser must not assume compact numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/core_siblings`
- **Purpose:** Hex mask for CPUs sharing package/socket-level sibling domain with `cpu26`.
- **Important data:** `5555,55555555`.
- **Dependencies/Integration:** Corresponds to `core_siblings_list` and package/die scope in this fixture.
- **Risks/Study notes:** Patterned mask indicates synthetic/fixed fixture; useful for parser determinism tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/core_siblings_list`
- **Purpose:** List form of package sibling domain.
- **Important data:** `0,2,4,...,46` (even CPUs only).
- **Dependencies/Integration:** Should align with `core_siblings`, `die_cpus_list`, and `package_cpus_list`.
- **Risks/Study notes:** Even-only topology is atypical in full host views; likely intentional reduced fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/die_cpus`
- **Purpose:** Hex mask for CPUs in the same die as `cpu26`.
- **Important data:** `5555,55555555`.
- **Dependencies/Integration:** Compared with `die_cpus_list`; feeds die-level topology in conversion tests.
- **Risks/Study notes:** Identical to core/package sibling masks here; code must tolerate equal domains.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important data:** `0,2,4,...,46`.
- **Dependencies/Integration:** Must stay consistent with `die_cpus` mask.
- **Risks/Study notes:** Validates that die-level and package-level scopes collapse in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/die_id`
- **Purpose:** Die identifier for `cpu26`.
- **Important data:** `0`.
- **Dependencies/Integration:** Used when generating die-aware CPU topology.
- **Risks/Study notes:** Some kernels/platforms omit or vary die semantics; fixture ensures explicit value path is tested.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/package_cpus`
- **Purpose:** Hex mask for CPUs in same physical package.
- **Important data:** `5555,55555555`.
- **Dependencies/Integration:** Counterpart to `package_cpus_list`; ties into socket/package modeling.
- **Risks/Study notes:** Package and die domains are identical here; consumers must not assume they differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important data:** `0,2,4,...,46`.
- **Dependencies/Integration:** Should match `package_cpus` and `physical_package_id`.
- **Risks/Study notes:** Good fixture for validating large comma-separated CPU ranges and ordering stability.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/physical_package_id`
- **Purpose:** Physical socket/package ID.
- **Important data:** `0`.
- **Dependencies/Integration:** Anchors package-level grouping for CPU 26.
- **Risks/Study notes:** Multi-socket logic should still be robust even though this fixture uses a single package ID.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for `cpu26`.
- **Important data:** `0000,04000004`.
- **Dependencies/Integration:** Should align with `thread_siblings_list` and `core_cpus`.
- **Risks/Study notes:** Distinguishing thread siblings vs broader siblings is key to correct vCPU topology export.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important data:** `2,26`.
- **Dependencies/Integration:** Confirms 2-way thread sibling relationship for this CPU in the fixture.
- **Risks/Study notes:** Useful sentinel pair for asserting parser correctness across list and mask representations.

