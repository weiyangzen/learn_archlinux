# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/thread_siblings_list

Source group: `group-030191-598ba021b1f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/cluster_cpus`
- **Purpose:** Sysfs cpumask for CPUs in the same cluster as logical CPU 26.
- **Important value:** `04000000,04000000` (bitmask form, matching CPUs 26 and 58).
- **Integration/deps:** Must align with `cluster_cpus_list`; consumed by topology readers in libvirt test fixture parsing.
- **Risk/study note:** AMD often has no meaningful cluster topology; mask may mirror thread-level grouping in this dataset.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/cluster_cpus_list`
- **Purpose:** Human-readable cpulist companion to `cluster_cpus`.
- **Important value:** `26,58`.
- **Integration/deps:** Cross-check target for parser behavior between hex masks and list format.
- **Risk/study note:** Any mismatch vs `cluster_cpus` would indicate fixture inconsistency or parser bug.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 26.
- **Important value:** `65535` (commonly a sentinel for “no cluster / undefined”).
- **Integration/deps:** Used to verify libvirt handling of absent/unsupported cluster topology on this AMD sample.
- **Risk/study note:** Parsers must treat this as special, not as a real cluster index.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/core_cpus`
- **Purpose:** Cpumask of logical CPUs in the same core as CPU 26.
- **Important value:** `04000000,04000000` (same pair 26 and 58).
- **Integration/deps:** Should match `core_cpus_list` and `thread_siblings` in SMT systems.
- **Risk/study note:** Confirms 2-thread SMT mapping for this core in fixture data.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/core_cpus_list`
- **Purpose:** Cpulist form of `core_cpus`.
- **Important value:** `26,58`.
- **Integration/deps:** Parser should normalize to same set as mask-based fields.
- **Risk/study note:** Key sanity point for sibling-thread detection logic.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/core_id`
- **Purpose:** Core index for CPU 26.
- **Important value:** `26`.
- **Integration/deps:** Correlates with sibling/thread masks and package/die grouping.
- **Risk/study note:** Core IDs are not always contiguous globally; code should not assume dense numbering.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/core_siblings`
- **Purpose:** Cpumask for CPUs sharing the same physical package scope as CPU 26 (Linux “core_siblings” semantics).
- **Important value:** `ffff0000,ffff0000`.
- **Integration/deps:** Must match `core_siblings_list`; often equals `package_cpus`.
- **Risk/study note:** Easy to confuse with same-core threads; this is broader socket/package scope here.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important value:** `16-31,48-63`.
- **Integration/deps:** Validates package-local CPU set for parser and capability generation.
- **Risk/study note:** Range parsing correctness matters (two disjoint intervals).

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/die_cpus`
- **Purpose:** Cpumask for CPUs in the same die as CPU 26.
- **Important value:** `0f000000,0f000000`.
- **Integration/deps:** Should match `die_cpus_list` and `die_id`.
- **Risk/study note:** Die-level grouping is smaller than package; useful to test nuanced hierarchy parsing.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/die_cpus_list`
- **Purpose:** List form of `die_cpus`.
- **Important value:** `24-27,56-59`.
- **Integration/deps:** Verifies mask/list dual representation at die scope.
- **Risk/study note:** Another interval-based field; parser must preserve exact membership.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/die_id`
- **Purpose:** Die identifier for CPU 26.
- **Important value:** `7`.
- **Integration/deps:** Interpreted alongside `physical_package_id=1` and die CPU masks.
- **Risk/study note:** ID meaning is local to kernel topology exposure; avoid assuming global ordering semantics.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/package_cpus`
- **Purpose:** Cpumask for CPUs in the same socket/package as CPU 26.
- **Important value:** `ffff0000,ffff0000`.
- **Integration/deps:** Should equal `package_cpus_list`; here also equals `core_siblings`.
- **Risk/study note:** Confirms package partitioning in test snapshot; important for NUMA/socket capability output.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/package_cpus_list`
- **Purpose:** List form of `package_cpus`.
- **Important value:** `16-31,48-63`.
- **Integration/deps:** Used by cpulist parsers and topology reconstruction logic.
- **Risk/study note:** Disjoint-range parsing must be stable across tooling versions.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/physical_package_id`
- **Purpose:** Socket/package ID of CPU 26.
- **Important value:** `1`.
- **Integration/deps:** Anchors package-level grouping with `package_cpus*` and sibling masks.
- **Risk/study note:** Multi-socket assumptions in tests depend on consistent package IDs across CPU directories.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/ppin`
- **Purpose:** Processor Package Identifier value exposed by sysfs.
- **Important value:** `0x2b63d75919c401b`.
- **Integration/deps:** Usually auxiliary identity data; may be ignored by many topology consumers.
- **Risk/study note:** Hardware-unique-style identifiers can be privacy-sensitive in real dumps; safe here as fixture data.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for CPU 26.
- **Important value:** `04000000,04000000`.
- **Integration/deps:** Should match `thread_siblings_list` and typically `core_cpus` on SMT systems.
- **Risk/study note:** Critical for vCPU pinning/topology fidelity; mask/list agreement is a key parser check.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/topology/thread_siblings_list`
- **Purpose:** List form of `thread_siblings`.
- **Important value:** `26,58`.
- **Integration/deps:** Final human-readable confirmation of 2-way SMT sibling set for CPU 26.
- **Risk/study note:** If this diverges from `core_cpus_list`, topology interpretation would become ambiguous.

