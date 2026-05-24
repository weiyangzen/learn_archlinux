# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/thread_siblings_list

Source group: `group-030065-36faf1e833a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/cluster_cpus`
- **Purpose:** Sysfs fixture value for CPUs in the same cluster as `cpu1` (hex cpumask form).
- **Important data:** `00000002,00000002` => CPUs `1` and `33` set.
- **Dependencies/Integration:** Paired with `cluster_cpus_list`; consumed by libvirt capability/topology parsing tests.
- **Risks/Study notes:** Must stay consistent with list form and with thread/core grouping, or test expectations drift.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/cluster_cpus_list`
- **Purpose:** Human-readable list version of `cluster_cpus`.
- **Important data:** `1,33`.
- **Dependencies/Integration:** Cross-validates mask decoding logic in test code.
- **Risks/Study notes:** Any edit must be mirrored in hex mask files to avoid false parser regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for `cpu1`.
- **Important data:** `65535` (commonly sentinel-like “no cluster id / undefined” in some topologies).
- **Dependencies/Integration:** Used with cluster siblings files to model AMD topology behavior in tests.
- **Risks/Study notes:** Sentinel semantics are kernel/arch-sensitive; changing it can alter libvirt branch coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/core_cpus`
- **Purpose:** Hex cpumask of logical CPUs sharing `cpu1`’s core.
- **Important data:** `00000002,00000002` => `1,33` (SMT pair).
- **Dependencies/Integration:** Should align with `thread_siblings` in this fixture.
- **Risks/Study notes:** Inconsistency with `core_id`/siblings files can break topology normalization tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important data:** `1,33`.
- **Dependencies/Integration:** Used to validate parser handling of list format versus bitmask format.
- **Risks/Study notes:** Keep in lockstep with `core_cpus` and `thread_siblings_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/core_id`
- **Purpose:** Core index for `cpu1` within package/die context.
- **Important data:** `1`.
- **Dependencies/Integration:** Interpreted together with `core_cpus*` and die/package membership.
- **Risks/Study notes:** Reindexing impacts expected XML CPU topology mapping in vircaps2xml tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/core_siblings`
- **Purpose:** Hex cpumask of CPUs in same package/socket-level sibling domain.
- **Important data:** `0000ffff,0000ffff` => `0-15,32-47`.
- **Dependencies/Integration:** Mirrors `package_cpus`; indicates package-wide visibility for `cpu1`.
- **Risks/Study notes:** Large-domain masks are easy to mis-edit; verify with list file before committing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important data:** `0-15,32-47`.
- **Dependencies/Integration:** Confirms parser support for range lists.
- **Risks/Study notes:** Must remain consistent with both `core_siblings` and `package_cpus_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/die_cpus`
- **Purpose:** Hex cpumask of CPUs in same die as `cpu1`.
- **Important data:** `0000000f,0000000f` => `0-3,32-35`.
- **Dependencies/Integration:** Bridges core-level and package-level grouping in topology tests.
- **Risks/Study notes:** Die boundaries are critical for NUMA/cache topology interpretation; keep aligned with `die_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/die_cpus_list`
- **Purpose:** List form of `die_cpus`.
- **Important data:** `0-3,32-35`.
- **Dependencies/Integration:** Used by list parser path in capability extraction.
- **Risks/Study notes:** Range compression hides mistakes; expand mentally when validating edits.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/die_id`
- **Purpose:** Die identifier for `cpu1`.
- **Important data:** `0`.
- **Dependencies/Integration:** Must match membership shown in `die_cpus*`.
- **Risks/Study notes:** Changing die id without cpumask updates creates contradictory fixture state.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/package_cpus`
- **Purpose:** Hex cpumask of CPUs in same physical package.
- **Important data:** `0000ffff,0000ffff` => `0-15,32-47`.
- **Dependencies/Integration:** Package-level anchor for libvirt CPU topology serialization.
- **Risks/Study notes:** Must align with `physical_package_id` and package list file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/package_cpus_list`
- **Purpose:** List form of `package_cpus`.
- **Important data:** `0-15,32-47`.
- **Dependencies/Integration:** Supports parser verification for package domain.
- **Risks/Study notes:** Keep synchronized with `core_siblings_list` (same domain in this fixture).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for `cpu1`.
- **Important data:** `0`.
- **Dependencies/Integration:** Correlates with package cpumask files for socket mapping.
- **Risks/Study notes:** Multi-socket test behavior depends on this remaining coherent across CPUs in fixture tree.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/ppin`
- **Purpose:** Processor serial-like identifier fixture (PPIN).
- **Important data:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** May be read by code paths exposing per-package/core identity metadata.
- **Risks/Study notes:** PPIN values can be sensitive in real dumps; for fixtures, ensure deterministic value and format.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/thread_siblings`
- **Purpose:** Hex cpumask of SMT thread siblings for `cpu1`.
- **Important data:** `00000002,00000002` => `1,33`.
- **Dependencies/Integration:** Should match `core_cpus` for SMT-on-core topology.
- **Risks/Study notes:** Divergence from `thread_siblings_list` or `core_cpus` causes ambiguous SMT modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important data:** `1,33`.
- **Dependencies/Integration:** Validates parser path for sibling lists and impacts generated XML `<topology>` expectations.
- **Risks/Study notes:** Small but high-impact field; wrong pairing can silently alter vCPU pinning/topology decisions in tests.

