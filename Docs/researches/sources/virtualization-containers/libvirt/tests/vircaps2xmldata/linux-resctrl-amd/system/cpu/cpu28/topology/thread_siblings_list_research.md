# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/thread_siblings_list

Source group: `group-030205-b9ea019360fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/cluster_cpus`
- **Purpose:** Kernel topology cpumask for CPUs in the same “cluster” as logical CPU 28.
- **Important value:** `10000000,10000000` (hex bitmask form), matching CPUs 28 and 60.
- **Dependencies/integration:** Should align with `cluster_cpus_list`; consumed by libvirt test data conversion/parsing logic.
- **Risks/study notes:** On this AMD fixture, cluster topology may be effectively absent; verify parser behavior when cluster semantics are weak or synthetic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list counterpart to `cluster_cpus`.
- **Important value:** `28,60`.
- **Dependencies/integration:** Must be consistent with bitmask files (`cluster_cpus`, also mirrors SMT pairing seen in thread/core siblings).
- **Risks/study notes:** Any mismatch between list and mask indicates fixture corruption or parser regression.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU 28.
- **Important value:** `65535` (commonly sentinel/undefined).
- **Dependencies/integration:** Interpreted together with cluster sibling files to determine whether cluster topology should be emitted.
- **Risks/study notes:** Sentinel handling is critical; tests should ensure libvirt does not treat `65535` as a real cluster.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/core_cpus`
- **Purpose:** cpumask of logical CPUs in the same core as CPU 28.
- **Important value:** `10000000,10000000` (CPUs 28 and 60).
- **Dependencies/integration:** Must match `core_cpus_list` and `thread_siblings*` for SMT consistency.
- **Risks/study notes:** Confirms 2-thread SMT core model in fixture; parser should preserve this mapping exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/core_cpus_list`
- **Purpose:** Readable list form of same-core CPUs.
- **Important value:** `28,60`.
- **Dependencies/integration:** Paired with `core_cpus`; compared against thread sibling data during topology synthesis.
- **Risks/study notes:** Divergence from `thread_siblings_list` would be suspicious on x86 SMT fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/core_id`
- **Purpose:** Core index within package/die topology for CPU 28.
- **Important value:** `8`.
- **Dependencies/integration:** Used with package/die IDs and sibling masks to reconstruct hierarchical topology.
- **Risks/study notes:** Core ID numbering is local to kernel view; do not assume global monotonic numbering across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/core_siblings`
- **Purpose:** cpumask of CPUs sharing the same physical package scope (historically “core siblings” in sysfs naming).
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/integration:** Should match `core_siblings_list` and typically `package_cpus*` on this platform.
- **Risks/study notes:** Name can mislead; on Linux topology this often represents package-wide sibling domain, not just one core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/core_siblings_list`
- **Purpose:** CPU list form of `core_siblings`.
- **Important value:** `16-31,48-63`.
- **Dependencies/integration:** Aligns with package membership for socket 1 in this fixture.
- **Risks/study notes:** Range shape implies split numbering/NUMA-style layout; parsers must handle discontinuous ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/die_cpus`
- **Purpose:** cpumask of CPUs in the same die as CPU 28.
- **Important value:** `f0000000,f0000000`.
- **Dependencies/integration:** Must match `die_cpus_list`; informs die-level grouping in capabilities XML.
- **Risks/study notes:** Die granularity is important for cache/NUMA-adjacent policies; wrong parsing changes topology fidelity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/die_cpus_list`
- **Purpose:** Readable die membership for CPU 28.
- **Important value:** `28-31,60-63`.
- **Dependencies/integration:** Cross-check with `die_cpus` and `die_id=5`.
- **Risks/study notes:** Confirms small die subset within package; useful for validating partial-socket grouping logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/die_id`
- **Purpose:** Die identifier of CPU 28.
- **Important value:** `5`.
- **Dependencies/integration:** Used with `die_cpus*` for die hierarchy in test conversion output.
- **Risks/study notes:** ID meaning is platform-local; compare only within same fixture, not across hosts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/package_cpus`
- **Purpose:** cpumask of CPUs in the same physical package/socket as CPU 28.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/integration:** Should mirror `package_cpus_list`; here also equals `core_siblings`, reinforcing package scope.
- **Risks/study notes:** If this differs from `core_siblings` on other kernels, parser assumptions may break.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/package_cpus_list`
- **Purpose:** List representation of package-local CPUs.
- **Important value:** `16-31,48-63`.
- **Dependencies/integration:** Combined with `physical_package_id=1` to map socket topology.
- **Risks/study notes:** Non-contiguous ranges should be preserved exactly in serialized/round-tripped forms.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 28.
- **Important value:** `1`.
- **Dependencies/integration:** Parent key for package sibling masks and higher-level capability structuring.
- **Risks/study notes:** Critical for multi-socket correctness; off-by-one or string/int parse errors would misplace CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/ppin`
- **Purpose:** Protected Processor Inventory Number (hardware identifier) exposed by kernel.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies/integration:** May be surfaced in host capability data depending on feature exposure.
- **Risks/study notes:** Potentially sensitive/stable hardware identifier; test fixtures should avoid accidental leakage from real systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for CPU 28.
- **Important value:** `10000000,10000000` (threads 28 and 60).
- **Dependencies/integration:** Must align with `thread_siblings_list` and `core_cpus*`.
- **Risks/study notes:** Key signal for hyperthreading topology; parser mistakes impact vCPU pinning heuristics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/topology/thread_siblings_list`
- **Purpose:** Readable thread-sibling list for CPU 28.
- **Important value:** `28,60`.
- **Dependencies/integration:** Final consistency check against thread/core masks in this fixture.
- **Risks/study notes:** Good anchor for validating bit-order interpretation in hex cpumask parsing.

