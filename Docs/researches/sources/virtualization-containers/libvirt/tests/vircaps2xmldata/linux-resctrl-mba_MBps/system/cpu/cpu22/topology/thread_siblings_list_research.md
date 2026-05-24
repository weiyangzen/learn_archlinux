# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/thread_siblings_list

Source group: `group-030638-b8de140b2bd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [cluster_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/cluster_cpus)
- Purpose: Sysfs-style CPU mask for CPUs in `cpu22`’s cluster (hex bitmap form).
- Important data: `4000,00400000` (bitmask equivalent of CPUs `22` and `46`).
- Dependencies/integration: Must agree with `cluster_cpus_list`; consumed by libvirt test parsing of Linux topology masks.
- Risks/study notes: If mask/list diverge, vircaps topology normalization tests can fail or hide parser bugs.

### [cluster_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/cluster_cpus_list)
- Purpose: Human-readable cluster membership list for `cpu22`.
- Important data: `22,46` (two SMT siblings in same cluster in this fixture).
- Dependencies/integration: Semantic pair of `cluster_cpus`; cross-checked by parsers that support list format.
- Risks/study notes: Small list is useful for validating conversion logic between list and bitmap encodings.

### [cluster_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/cluster_id)
- Purpose: Numeric cluster identifier for this logical CPU.
- Important data: `6`.
- Dependencies/integration: Combined with cluster masks/lists to group CPUs by cluster in generated capabilities XML.
- Risks/study notes: Cluster ID meaning is platform/kernel dependent; tests should treat it as fixture data, not universal topology truth.

### [core_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/core_cpus)
- Purpose: Bitmap of CPUs in the same core as `cpu22`.
- Important data: `4000,00400000` (same set as cluster/thread siblings here).
- Dependencies/integration: Must align with `core_cpus_list` and `thread_siblings*`; parser uses this to infer SMT layout.
- Risks/study notes: Equality with cluster/thread masks implies this machine model maps cluster==core for this CPU.

### [core_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/core_cpus_list)
- Purpose: List form of same-core membership.
- Important data: `22,46`.
- Dependencies/integration: Redundant validation target against `core_cpus`; helps test list-to-mask compatibility.
- Risks/study notes: Good canary for off-by-one CPU index errors in topology parsing.

### [core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/core_id)
- Purpose: Core index within package/die context.
- Important data: `3`.
- Dependencies/integration: Used with `physical_package_id`/`die_id` to build stable core identity in capabilities output.
- Risks/study notes: Core ID reuse across sockets is normal; tests must pair it with package/die scope.

### [core_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/core_siblings)
- Purpose: Bitmap of CPUs sharing the same package/socket as `cpu22`.
- Important data: `5555,55555555` (even CPUs `0..46`).
- Dependencies/integration: Must match `core_siblings_list`; feeds socket-level topology in libvirt capability generation.
- Risks/study notes: Non-contiguous alternating-bit pattern is useful for testing sparse CPU mask handling.

### [core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/core_siblings_list)
- Purpose: List representation of package sibling set.
- Important data: `0,2,4,...,46` (24 logical CPUs, all even IDs).
- Dependencies/integration: Should decode to same set as `core_siblings`; parser may prefer list for readability checks.
- Risks/study notes: Alternating sequence can expose bugs in range compression/decompression logic.

### [die_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/die_cpus)
- Purpose: Bitmap of CPUs in same die as `cpu22`.
- Important data: `5555,55555555`.
- Dependencies/integration: Must align with `die_cpus_list` and `die_id`; in this fixture die scope equals package scope.
- Risks/study notes: Equality with package/core sibling masks may be architecture-specific; do not overgeneralize.

### [die_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/die_cpus_list)
- Purpose: List form of die membership.
- Important data: `0,2,4,...,46`.
- Dependencies/integration: Consistency check pair for `die_cpus`; used by topology serializers that consume list files.
- Risks/study notes: If die-aware parsing is optional in older kernels, fixture helps validate fallback behavior.

### [die_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/die_id)
- Purpose: Die identifier for `cpu22`.
- Important data: `0`.
- Dependencies/integration: Scopes `core_id` and die-level grouping in capability output.
- Risks/study notes: Single-die value simplifies fixture; multi-die edge cases are not exercised here.

### [package_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/package_cpus)
- Purpose: Package/socket CPU bitmap.
- Important data: `5555,55555555`.
- Dependencies/integration: Must match `package_cpus_list` and `physical_package_id`; critical for socket topology in libvirt tests.
- Risks/study notes: Same value as die/core_siblings indicates a collapsed topology level in this synthetic dataset.

### [package_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/package_cpus_list)
- Purpose: List form of package membership.
- Important data: `0,2,4,...,46`.
- Dependencies/integration: Redundant representation for parser cross-validation with `package_cpus`.
- Risks/study notes: Confirms package contains only even-numbered logical CPUs in this fixture snapshot.

### [physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/physical_package_id)
- Purpose: Socket/package ID for `cpu22`.
- Important data: `0`.
- Dependencies/integration: Joins with `package_*` masks/lists to place CPU in package hierarchy.
- Risks/study notes: Single-package fixture limits coverage for multi-socket capability generation paths.

### [thread_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/thread_siblings)
- Purpose: Bitmap of SMT thread siblings for `cpu22`.
- Important data: `4000,00400000` (CPUs `22` and `46`).
- Dependencies/integration: Must match `thread_siblings_list`; central to SMT topology parsing.
- Risks/study notes: Two-entry sibling set exercises hyperthread-pair modeling in vircaps output.

### [thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/topology/thread_siblings_list)
- Purpose: Readable SMT sibling list.
- Important data: `22,46`.
- Dependencies/integration: Paired with `thread_siblings`; confirms expected thread pairing for `cpu22`.
- Risks/study notes: Any mismatch with `core_cpus_list` would indicate inconsistent core/thread topology in fixture generation.

