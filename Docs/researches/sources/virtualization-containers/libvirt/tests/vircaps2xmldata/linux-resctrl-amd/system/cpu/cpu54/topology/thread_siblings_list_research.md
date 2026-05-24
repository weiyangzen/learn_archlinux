# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/thread_siblings_list

Source group: `group-030408-50b6ccc9dff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/.../cpu54/topology/cluster_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/cluster_cpus)
- Purpose: Sysfs-style cpumask for CPUs in the same `cluster` as logical CPU 54 in this libvirt test fixture.
- Important value: `00400000,00400000` (hex bitmap form).
- Dependencies/integration: Should match `cluster_cpus_list`; consumed by topology/capability parsing tests.
- Risks/study notes: Comma-separated multiword masks are easy to parse incorrectly (word order/endian assumptions).

### [sources/.../cpu54/topology/cluster_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/cluster_cpus_list)
- Purpose: Human-readable CPU list for same cluster membership.
- Important value: `22,54`.
- Dependencies/integration: Text-list counterpart of `cluster_cpus`; parser consistency check target.
- Risks/study notes: Confirms two-thread grouping here; mismatches vs mask would indicate fixture or parser bug.

### [sources/.../cpu54/topology/cluster_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/cluster_id)
- Purpose: Numeric cluster identifier for CPU 54.
- Important value: `65535`.
- Dependencies/integration: Used with cluster membership fields to derive topology hierarchy.
- Risks/study notes: `65535` often acts like sentinel/undefined in Linux topology contexts; code must not treat it as a normal dense ID.

### [sources/.../cpu54/topology/core_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/core_cpus)
- Purpose: Cpumask of logical CPUs sharing the same core as CPU 54.
- Important value: `00400000,00400000`.
- Dependencies/integration: Should align with `core_cpus_list` and `thread_siblings`.
- Risks/study notes: Here core and thread-sibling masks are identical, which is expected for SMT=2 representation.

### [sources/.../cpu54/topology/core_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/core_cpus_list)
- Purpose: List form of same-core CPUs.
- Important value: `22,54`.
- Dependencies/integration: Must round-trip with `core_cpus`.
- Risks/study notes: Verifies that CPU 54’s sibling thread is CPU 22 in this synthetic topology.

### [sources/.../cpu54/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/core_id)
- Purpose: Core index for CPU 54.
- Important value: `18`.
- Dependencies/integration: Combined with package/die IDs for full CPU placement.
- Risks/study notes: Core IDs are not guaranteed globally unique without package/die context.

### [sources/.../cpu54/topology/core_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/core_siblings)
- Purpose: Cpumask of all CPUs in the same package/socket domain (Linux `core_siblings` naming).
- Important value: `ffff0000,ffff0000`.
- Dependencies/integration: Should match `core_siblings_list` and `package_cpus`.
- Risks/study notes: Large mask tests parser handling of wide CPU sets, not just small sibling pairs.

### [sources/.../cpu54/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/core_siblings_list)
- Purpose: List form of package-level sibling domain.
- Important value: `16-31,48-63`.
- Dependencies/integration: List counterpart to `core_siblings`; cross-check with `package_cpus_list`.
- Risks/study notes: Non-contiguous ranges increase chance of off-by-one/range parsing issues.

### [sources/.../cpu54/topology/die_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/die_cpus)
- Purpose: Cpumask of CPUs in same die as CPU 54.
- Important value: `00f00000,00f00000`.
- Dependencies/integration: Must align with `die_cpus_list` and `die_id`.
- Risks/study notes: Die granularity sits between core and package; important for NUMA/cache-resctrl modeling tests.

### [sources/.../cpu54/topology/die_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/die_cpus_list)
- Purpose: List form of same-die membership.
- Important value: `20-23,52-55`.
- Dependencies/integration: Paired with `die_cpus`; validates mid-sized grouping parsing.
- Risks/study notes: Cross-half pattern suggests mirrored SMT/thread indexing in fixture design.

### [sources/.../cpu54/topology/die_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/die_id)
- Purpose: Die identifier for CPU 54.
- Important value: `6`.
- Dependencies/integration: Used with `physical_package_id` to place CPU in socket/die hierarchy.
- Risks/study notes: ID semantics are platform-dependent; treat as opaque label in parsers.

### [sources/.../cpu54/topology/package_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/package_cpus)
- Purpose: Cpumask of CPUs in same physical package/socket.
- Important value: `ffff0000,ffff0000`.
- Dependencies/integration: Mirrors `core_siblings` in this fixture; used by capability export logic.
- Risks/study notes: Alias-like equality with `core_siblings` can hide bugs if code assumes these files always differ.

### [sources/.../cpu54/topology/package_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/package_cpus_list)
- Purpose: List form of package membership.
- Important value: `16-31,48-63`.
- Dependencies/integration: Must agree with `package_cpus`; supports list/mask conversion tests.
- Risks/study notes: Same set as `core_siblings_list`; useful fixture for equivalence validation.

### [sources/.../cpu54/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/physical_package_id)
- Purpose: Socket/package ID for CPU 54.
- Important value: `1`.
- Dependencies/integration: Top-level placement key alongside die/core IDs.
- Risks/study notes: Multi-socket assumptions in consuming code should use this value, not infer from CPU number.

### [sources/.../cpu54/topology/ppin](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/ppin)
- Purpose: Processor PPIN-like identifier exposed in topology fixture.
- Important value: `0x2b63d75919c401b`.
- Dependencies/integration: Optional hardware identity signal; may be read by host capability probes.
- Risks/study notes: PPIN handling is architecture/firmware dependent and privacy-sensitive on real systems; tests should treat as opaque string.

### [sources/.../cpu54/topology/thread_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/thread_siblings)
- Purpose: Cpumask of SMT thread siblings for CPU 54.
- Important value: `00400000,00400000`.
- Dependencies/integration: Should match `thread_siblings_list` and usually `core_cpus`.
- Risks/study notes: Critical for vCPU pinning/topology export correctness in virtualization stacks.

### [sources/.../cpu54/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu54/topology/thread_siblings_list)
- Purpose: List form of SMT sibling set.
- Important value: `22,54`.
- Dependencies/integration: Cross-check target for mask/list conversion and sibling interpretation.
- Risks/study notes: Confirms two-thread SMT pairing in fixture; useful baseline when comparing against non-SMT or SMT>2 fixtures.

