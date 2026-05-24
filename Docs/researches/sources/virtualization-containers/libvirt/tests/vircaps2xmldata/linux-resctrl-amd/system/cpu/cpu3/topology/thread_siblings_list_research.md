# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/thread_siblings_list

Source group: `group-030219-779e039d5fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/cluster_cpus`
Purpose: Hex cpumask fixture for CPUs in `cpu3`’s cluster scope.  
Key data: `00000008,00000008` (same bits as CPU 3 and 35).  
Dependencies/Integration: Must align with `cluster_cpus_list`; consumed by libvirt capability/topology parsing tests.  
Risks/Study notes: Mask parsing across comma-separated words is error-prone (word order/bit index assumptions).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/cluster_cpus_list`
Purpose: Human-readable CPU list for cluster membership.  
Key data: `3,35`.  
Dependencies/Integration: Cross-check target for `cluster_cpus` mask decoding in test expectations.  
Risks/Study notes: Any parser mismatch between list and hex mask formats can hide topology bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/cluster_id`
Purpose: Cluster identifier fixture for `cpu3`.  
Key data: `65535` (commonly a sentinel/unset-like value in kernel topology exports).  
Dependencies/Integration: Interacts with cluster-level topology handling in vircaps2xml tests.  
Risks/Study notes: Sentinel-like IDs can be misinterpreted as real cluster IDs if unsigned handling is naive.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/core_cpus`
Purpose: Hex cpumask for CPUs sharing the same core as `cpu3`.  
Key data: `00000008,00000008`.  
Dependencies/Integration: Must match `core_cpus_list` and `thread_siblings*`; validates SMT/core mapping logic.  
Risks/Study notes: Duplicate semantic sources (`core_cpus` vs `thread_siblings`) can drift if fixtures are edited inconsistently.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/core_cpus_list`
Purpose: List form of same-core CPUs.  
Key data: `3,35`.  
Dependencies/Integration: Used to validate decoded cpumask behavior and thread pairing assumptions.  
Risks/Study notes: Indicates a 2-thread core in this fixture; changes would affect many topology assertions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/core_id`
Purpose: Core index for `cpu3`.  
Key data: `3`.  
Dependencies/Integration: Correlates with package/die maps and sibling masks in topology synthesis.  
Risks/Study notes: Core numbering is platform/kernel-dependent; tests relying on exact IDs are brittle across datasets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/core_siblings`
Purpose: Hex cpumask for full core-sibling domain (often package-level SMT core set).  
Key data: `0000ffff,0000ffff` (CPUs `0-15,32-47`).  
Dependencies/Integration: Must match `core_siblings_list`; used by capability logic for topology breadth.  
Risks/Study notes: Wide masks test high-bit handling; truncation bugs are a common failure mode.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/core_siblings_list`
Purpose: List representation of core sibling domain.  
Key data: `0-15,32-47`.  
Dependencies/Integration: Reference for validating parsed `core_siblings` mask.  
Risks/Study notes: Non-contiguous ranges imply holes in CPU numbering; parsers must not assume dense IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/die_cpus`
Purpose: Hex cpumask for die-local CPUs containing `cpu3`.  
Key data: `0000000f,0000000f` (`0-3,32-35`).  
Dependencies/Integration: Must align with `die_cpus_list`; informs die boundary logic.  
Risks/Study notes: Die grouping is key for cache/QoS models; mask/list mismatch would skew resctrl capability interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/die_cpus_list`
Purpose: List form of die-local CPU set.  
Key data: `0-3,32-35`.  
Dependencies/Integration: Paired with `die_cpus` for parser consistency checks.  
Risks/Study notes: Small domain helps catch off-by-one and range parsing errors clearly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/die_id`
Purpose: Numeric die identifier for `cpu3`.  
Key data: `0`.  
Dependencies/Integration: Combined with package/core data to build hierarchical topology.  
Risks/Study notes: Single-die-looking ID in fixture may not generalize; avoid overfitting parser logic to `0`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/package_cpus`
Purpose: Hex cpumask for CPUs in the same physical package/socket.  
Key data: `0000ffff,0000ffff` (`0-15,32-47`).  
Dependencies/Integration: Must match `package_cpus_list`; supports socket-level capability modeling.  
Risks/Study notes: Package-wide masks are often reused in placement logic; bit-width assumptions are critical.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/package_cpus_list`
Purpose: List representation of package CPU membership.  
Key data: `0-15,32-47`.  
Dependencies/Integration: Comparator for decoded `package_cpus`; also consistent with `core_siblings_list` here.  
Risks/Study notes: Equality with core_siblings in this fixture may be topology-specific, not a universal rule.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/physical_package_id`
Purpose: Socket/package ID for `cpu3`.  
Key data: `0`.  
Dependencies/Integration: Used with package masks to place CPU in socket hierarchy.  
Risks/Study notes: Multi-socket scenarios are not represented in this single value; test coverage may miss cross-socket edge cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/ppin`
Purpose: Processor/package identifier value exported by topology.  
Key data: `0x2b63d75919c4014`.  
Dependencies/Integration: Part of raw sysfs snapshot fidelity for vircaps test inputs.  
Risks/Study notes: Hardware-unique-style identifiers can be sensitive in real data; fixtures should remain synthetic/sanitized where needed.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/thread_siblings`
Purpose: Hex cpumask for SMT thread siblings of `cpu3`.  
Key data: `00000008,00000008` (`3,35`).  
Dependencies/Integration: Should match `thread_siblings_list` and effectively `core_cpus*` in this dataset.  
Risks/Study notes: Confirms 2-way SMT pairing in fixture; parser must preserve exact sibling sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu3/topology/thread_siblings_list`
Purpose: List form of SMT sibling set for `cpu3`.  
Key data: `3,35`.  
Dependencies/Integration: Readable counterpart to `thread_siblings` for cross-validation in tests.  
Risks/Study notes: Strong anchor for verifying topology extraction correctness from both list and mask representations.

