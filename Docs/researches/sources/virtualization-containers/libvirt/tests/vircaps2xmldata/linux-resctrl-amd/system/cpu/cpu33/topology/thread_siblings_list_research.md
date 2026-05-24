# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/thread_siblings_list

Source group: `group-030247-7a7a446cd18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/cluster_cpus`
- **Purpose:** Kernel cpumask for CPUs in the same cluster as logical CPU 33.
- **Important value:** `00000002,00000002` (bitmask form; maps to CPUs `1,33`).
- **Dependencies:** Must match [`cluster_cpus_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/cluster_cpus_list).
- **Integration role:** Input fixture for libvirt topology parsing in `vircaps2xml` tests.
- **Risks / study notes:** AMD often reports no cluster topology; here mask effectively mirrors SMT sibling pair behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster membership of CPU 33.
- **Important value:** `1,33`.
- **Dependencies:** Must be mask-equivalent to [`cluster_cpus`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/cluster_cpus).
- **Integration role:** Easier verification path in tests vs raw mask parsing.
- **Risks / study notes:** Drift between list and mask is a common fixture-maintenance failure mode.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 33.
- **Important value:** `65535` (sentinel-like “no valid cluster” on many systems).
- **Dependencies:** Interpreted together with `cluster_cpus*`.
- **Integration role:** Lets libvirt test fallback behavior when cluster topology is absent.
- **Risks / study notes:** Sentinel handling bugs can misclassify topology depth.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_cpus`
- **Purpose:** Cpumask of logical CPUs belonging to the same core as CPU 33.
- **Important value:** `00000002,00000002` (CPUs `1,33`).
- **Dependencies:** Must match [`core_cpus_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_cpus_list) and align with `thread_siblings*`.
- **Integration role:** Validates SMT/core relationship extraction.
- **Risks / study notes:** Core mask equals thread sibling mask here; tests should not assume this across all architectures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_cpus_list`
- **Purpose:** List-form core membership for CPU 33.
- **Important value:** `1,33`.
- **Dependencies:** Paired with [`core_cpus`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_cpus).
- **Integration role:** Readability fixture for core topology assertions.
- **Risks / study notes:** Inconsistent list/mask conversion can break deterministic XML outputs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_id`
- **Purpose:** Core index for CPU 33.
- **Important value:** `1`.
- **Dependencies:** Interpreted with `core_cpus*` and package/die IDs.
- **Integration role:** Used to build hierarchical CPU topology in capabilities output.
- **Risks / study notes:** Core IDs are only unique within a package/die context, not globally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_siblings`
- **Purpose:** Cpumask of all CPUs sharing the same package/socket domain as CPU 33.
- **Important value:** `0000ffff,0000ffff` (CPUs `0-15,32-47`).
- **Dependencies:** Must match [`core_siblings_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_siblings_list) and be coherent with `package_cpus*`.
- **Integration role:** Encodes package-level affinity boundaries.
- **Risks / study notes:** Naming can confuse: `core_siblings` is broader than per-core siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_siblings_list`
- **Purpose:** List form of package-level sibling set for CPU 33.
- **Important value:** `0-15,32-47`.
- **Dependencies:** Equivalent to [`core_siblings`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/core_siblings).
- **Integration role:** Supports straightforward expected-value checks.
- **Risks / study notes:** Range formatting differences can create parser edge cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as CPU 33.
- **Important value:** `0000000f,0000000f` (CPUs `0-3,32-35`).
- **Dependencies:** Must align with [`die_cpus_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/die_cpus_list) and `die_id`.
- **Integration role:** Tests die-level grouping for NUMA/cache-related capability logic.
- **Risks / study notes:** Die boundaries are hardware-specific; brittle if reused across machine profiles.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/die_cpus_list`
- **Purpose:** List-form die membership for CPU 33.
- **Important value:** `0-3,32-35`.
- **Dependencies:** Must mirror [`die_cpus`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/die_cpus).
- **Integration role:** Human-readable die topology assertion source.
- **Risks / study notes:** Any mask/list mismatch can hide cpumap parsing regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/die_id`
- **Purpose:** Die identifier for CPU 33.
- **Important value:** `0`.
- **Dependencies:** Interpreted with `die_cpus*` and package IDs.
- **Integration role:** Defines hierarchy node used by topology serialization.
- **Risks / study notes:** ID reuse across packages is possible; context-sensitive uniqueness required.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in same physical package/socket as CPU 33.
- **Important value:** `0000ffff,0000ffff` (CPUs `0-15,32-47`).
- **Dependencies:** Must match [`package_cpus_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/package_cpus_list) and `physical_package_id`.
- **Integration role:** Package-level boundary used by capability and affinity generation.
- **Risks / study notes:** Here equals `core_siblings`; parsers should not assume equivalence universally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/package_cpus_list`
- **Purpose:** List representation of package membership for CPU 33.
- **Important value:** `0-15,32-47`.
- **Dependencies:** Equivalent to [`package_cpus`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/package_cpus).
- **Integration role:** Readable source for expected package topology in tests.
- **Risks / study notes:** Formatting/parsing of disjoint ranges is a common test edge case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 33.
- **Important value:** `0`.
- **Dependencies:** Works with `package_cpus*` for package scoping.
- **Integration role:** Anchors CPU in socket hierarchy during XML capability generation.
- **Risks / study notes:** Must be interpreted with cpumask context; ID alone is not sufficient.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/ppin`
- **Purpose:** Protected Processor Inventory Number (hardware identifier).
- **Important value:** `0x2b63d75919c4014`.
- **Dependencies:** Kernel exposure/config may vary by platform/firmware/security policy.
- **Integration role:** Fixture covers presence of PPIN field for capability ingestion paths.
- **Risks / study notes:** Potentially sensitive hardware fingerprint; static test data avoids runtime leakage concerns.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/thread_siblings`
- **Purpose:** Cpumask of SMT threads sharing the same core as CPU 33.
- **Important value:** `00000002,00000002` (CPUs `1,33`).
- **Dependencies:** Must align with [`thread_siblings_list`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/thread_siblings_list) and `core_cpus*`.
- **Integration role:** Critical for validating hyperthreading topology interpretation.
- **Risks / study notes:** Incorrect sibling mapping can propagate into vCPU pinning/placement decisions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set for CPU 33.
- **Important value:** `1,33`.
- **Dependencies:** Must be consistent with [`thread_siblings`](sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/topology/thread_siblings).
- **Integration role:** Readable sibling expectation for test assertions.
- **Risks / study notes:** Confirms 2-thread SMT core in this fixture; other hosts may differ and should not be generalized.

