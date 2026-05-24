# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/thread_siblings_list

Source group: `group-030282-3af8c7210f1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/cluster_cpus`
- Purpose: sysfs fixture for CPU38 cluster membership bitmap in the `resctrl-amd` topology snapshot.
- Important data: `00000040,00000040` (bitmask form of CPUs `6,38`).
- Dependencies/integration: logically paired with `cluster_cpus_list`; mainly realism for the fake sysfs tree.
- Risks/study notes: I did not find a direct libvirt reader for `cluster_cpus` bitmap (list/id files drive topology parsing today).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/cluster_cpus_list`
- Purpose: list-form cluster membership for CPU38.
- Important data: `6,38` (SMT pair).
- Dependencies/integration: consistent with `cluster_cpus`; contributes semantic topology context for this fixture set.
- Risks/study notes: current `virHostCPU*` path uses `cluster_id`, not `cluster_cpus_list`, so this is mostly completeness coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/cluster_id`
- Purpose: sysfs source for CPU38 cluster numeric ID.
- Important data: `65535`.
- Dependencies/integration: directly read by `virHostCPUGetCluster()` during capabilities build; appears in expected XML as `cluster_id='65535'` for CPU 38.
- Risks/study notes: `65535` behaves like a sentinel-style value but is treated as a normal unsigned ID; parser only normalizes missing/negative values.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/core_cpus`
- Purpose: bitmap of CPUs in the same core as CPU38.
- Important data: `00000040,00000040` (CPUs `6,38`).
- Dependencies/integration: paired with `core_cpus_list`; mirror of thread pairing in this AMD fixture.
- Risks/study notes: not directly consumed by the topology functions used in `vircaps2xmltest`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/core_cpus_list`
- Purpose: list-form same-core members for CPU38.
- Important data: `6,38`.
- Dependencies/integration: consistent with `core_cpus` and `thread_siblings_list`; documents SMT pairing.
- Risks/study notes: libvirt currently reads `core_id` + `thread_siblings_list`, not this file, in the host capabilities path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/core_id`
- Purpose: core index for CPU38.
- Important data: `18`.
- Dependencies/integration: directly read by `virHostCPUGetCore()`; lands in capabilities XML as `core_id='18'` for CPU38.
- Risks/study notes: wrong value would shift logical core grouping in output topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/core_siblings`
- Purpose: bitmap of CPUs in the same package-level sibling domain.
- Important data: `0000ffff,0000ffff` (CPUs `0-15,32-47`).
- Dependencies/integration: paired with `core_siblings_list`; consistent with package scope in this node.
- Risks/study notes: not directly used by `virHostCPUGetSiblingsList()` (that uses `thread_siblings_list`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/core_siblings_list`
- Purpose: list-form package/core-sibling domain for CPU38.
- Important data: `0-15,32-47`.
- Dependencies/integration: aligns with `core_siblings` and `package_*` files.
- Risks/study notes: no direct consumer found in this specific capabilities parsing path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/die_cpus`
- Purpose: bitmap of CPUs belonging to CPU38’s die.
- Important data: `000000f0,000000f0` (CPUs `4-7,36-39`).
- Dependencies/integration: paired with `die_cpus_list`; matches `die_id=2` partitioning.
- Risks/study notes: appears fixture-completeness oriented; ID file is what parser reads directly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/die_cpus_list`
- Purpose: list-form die membership for CPU38.
- Important data: `4-7,36-39`.
- Dependencies/integration: consistent with `die_cpus` and expected XML die grouping.
- Risks/study notes: not directly read by `virHostCPUGetDie()`; useful for realistic sysfs emulation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/die_id`
- Purpose: die index for CPU38.
- Important data: `2`.
- Dependencies/integration: directly read by `virHostCPUGetDie()`; expected XML for CPU38 carries `die_id='2'`.
- Risks/study notes: parser falls back to `0` only for missing/negative; positive mismatches alter topology output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/package_cpus`
- Purpose: bitmap of CPUs in physical package containing CPU38.
- Important data: `0000ffff,0000ffff` (`0-15,32-47`).
- Dependencies/integration: paired with `package_cpus_list`; coherent with `physical_package_id=0`.
- Risks/study notes: no direct read in the host-topology getters used by this test flow.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/package_cpus_list`
- Purpose: list-form package membership for CPU38.
- Important data: `0-15,32-47`.
- Dependencies/integration: aligns with `package_cpus`, `core_siblings_list`, and socket/package boundaries in expected XML.
- Risks/study notes: currently auxiliary for realism, not a primary parsed input in this path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/physical_package_id`
- Purpose: socket/package ID for CPU38.
- Important data: `0`.
- Dependencies/integration: directly read by `virHostCPUGetSocket()` (via `physical_package_id`); expected XML has `socket_id='0'`.
- Risks/study notes: parser normalizes missing/negative to `0`, so this file is topology-critical but has forgiving fallback semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/ppin`
- Purpose: processor serial-like identifier fixture (`ppin` sysfs node).
- Important data: `0x2b63d75919c4014`.
- Dependencies/integration: present in fake sysfs tree for fidelity.
- Risks/study notes: no direct consumer found in the `vircaps2xml`/`virresctrl` topology parsing path; likely inert for this test.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/thread_siblings`
- Purpose: bitmap form of SMT siblings for CPU38.
- Important data: `00000040,00000040` (`6,38`).
- Dependencies/integration: paired with `thread_siblings_list`.
- Risks/study notes: parser prefers `thread_siblings_list`; this bitmap is mainly redundant realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/topology/thread_siblings_list`
- Purpose: canonical sibling list used for thread topology of CPU38.
- Important data: `6,38`.
- Dependencies/integration: directly read by `virHostCPUGetSiblingsList()`; becomes `siblings='6,38'` in expected capabilities XML.
- Risks/study notes: this is the most behavior-critical sibling file in the set; malformed list would break topology parsing/output for this CPU.

