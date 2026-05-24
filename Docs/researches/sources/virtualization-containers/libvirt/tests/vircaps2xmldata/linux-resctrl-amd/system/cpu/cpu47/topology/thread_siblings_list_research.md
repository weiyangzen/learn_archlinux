# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/thread_siblings_list

Source group: `group-030352-976be9239873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in `cpu47`’s cluster from Linux sysfs topology fixture.
- **Important value:** `00008000,00008000` (two 32-bit groups; bit pattern aligns with CPUs `15` and `47`).
- **Dependencies/Integration:** Must match `cluster_cpus_list`; consumed by libvirt test parsing for capability/XML generation.
- **Risks/Study notes:** Mask-splitting/order assumptions (comma-separated chunks) are easy parser bug points.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list form of cluster membership.
- **Important value:** `15,47`.
- **Dependencies/Integration:** Should be semantically equivalent to `cluster_cpus`; cross-checked by tests or parser logic.
- **Risks/Study notes:** Mixed singletons/ranges handling should be validated uniformly across all `*_list` files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu47`.
- **Important value:** `65535` (commonly “no valid cluster” sentinel on some systems).
- **Dependencies/Integration:** Interpreted alongside cluster membership files; may affect whether cluster topology is emitted.
- **Risks/Study notes:** Sentinel interpretation is critical; treating it as a real cluster ID would mis-model topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/core_cpus`
- **Purpose:** Hex mask of CPUs sharing the same core as `cpu47`.
- **Important value:** `00008000,00008000`.
- **Dependencies/Integration:** Must match `core_cpus_list`; likely SMT sibling set for this core.
- **Risks/Study notes:** Same encoding pitfalls as other mask files; ensure parser reusability across topology levels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs.
- **Important value:** `15,47`.
- **Dependencies/Integration:** Equivalent of `core_cpus`; used for consistency in topology interpretation.
- **Risks/Study notes:** Confirms core has two logical CPUs; useful fixture for SMT-aware parsing tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/core_id`
- **Purpose:** Numeric core ID for `cpu47`.
- **Important value:** `11`.
- **Dependencies/Integration:** Combined with sibling masks/lists to map logical CPU to core identity in generated capabilities.
- **Risks/Study notes:** Core ID uniqueness scope is package/die-dependent; avoid assuming global uniqueness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/core_siblings`
- **Purpose:** Hex mask of CPUs in same package (legacy sysfs “core siblings” naming).
- **Important value:** `0000ffff,0000ffff`.
- **Dependencies/Integration:** Must align with `core_siblings_list` and package files.
- **Risks/Study notes:** Terminology can mislead; here it represents a broad sibling domain, not just SMT sibling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/core_siblings_list`
- **Purpose:** List form for `core_siblings`.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Should match `package_cpus_list`; verifies package-level membership.
- **Risks/Study notes:** Non-contiguous ranges imply absent CPUs (`16-31`) in this fixture; parser should not assume dense numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/die_cpus`
- **Purpose:** Hex mask for CPUs in same die as `cpu47`.
- **Important value:** `0000f000,0000f000`.
- **Dependencies/Integration:** Must match `die_cpus_list`; used for die topology in capabilities.
- **Risks/Study notes:** Encodes a subset within package; good case for validating nested-domain consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important value:** `12-15,44-47`.
- **Dependencies/Integration:** Equivalent to `die_cpus`; interpreted with `die_id`.
- **Risks/Study notes:** Shows die-local grouping spanning two numbering blocks; range parser correctness matters.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/die_id`
- **Purpose:** Die identifier for `cpu47`.
- **Important value:** `1`.
- **Dependencies/Integration:** Pairs with `die_cpus*` to place CPU in die hierarchy.
- **Risks/Study notes:** ID is local to package topology context; avoid cross-package assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/package_cpus`
- **Purpose:** Hex mask of CPUs in same physical package/socket.
- **Important value:** `0000ffff,0000ffff`.
- **Dependencies/Integration:** Should mirror `core_siblings` domain in this fixture.
- **Risks/Study notes:** Useful for checking that package and sibling-domain derivations stay consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Equivalent to `package_cpus`; used by topology-capability generation tests.
- **Risks/Study notes:** Sparse logical-CPU space again highlights need for robust list normalization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu47`.
- **Important value:** `0`.
- **Dependencies/Integration:** Anchors package-level grouping with `package_cpus*`.
- **Risks/Study notes:** Scope is hardware topology; don’t conflate with NUMA node ID without separate evidence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/ppin`
- **Purpose:** Processor package identifier value exposed by sysfs.
- **Important value:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** May be parsed/preserved for host CPU identity metadata in tests.
- **Risks/Study notes:** Potentially sensitive/stable hardware identifier; tests should avoid environment-dependent comparisons.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for `cpu47`.
- **Important value:** `00008000,00008000`.
- **Dependencies/Integration:** Must match `thread_siblings_list`; should also align with `core_cpus*` in this fixture.
- **Risks/Study notes:** Important cross-check: SMT domain equals core membership here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/topology/thread_siblings_list`
- **Purpose:** List form of thread sibling set.
- **Important value:** `15,47`.
- **Dependencies/Integration:** Equivalent to `thread_siblings`; drives SMT topology representation in libvirt tests.
- **Risks/Study notes:** Confirms 2-way SMT pairing across numbering gap; validates parser behavior on split CPU index spaces.

