# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/thread_siblings_list

Source group: `group-030736-1e145e92f34e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/cluster_cpus`
- Purpose: Sysfs-style cpumask for CPUs in `cpu35`’s cluster.
- Important data: `0008,00000800` (two-word mask; bits correspond to CPUs 11 and 35).
- Dependencies: Should match `cluster_cpus_list` and be internally consistent with `thread_siblings`/`core_cpus` for this fixture.
- Integration role: Consumed by libvirt topology parsing in `vircaps2xml` test input.
- Risks/study notes: Mask/list mismatch would cause incorrect cluster grouping in generated capabilities XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/cluster_cpus_list`
- Purpose: Human-readable CPU list for cluster membership.
- Important data: `11,35`.
- Dependencies: Dual representation of `cluster_cpus`; should align with cluster/thread/core sibling masks.
- Integration role: Parser may prefer list or mask depending on code path; both validate fixture realism.
- Risks/study notes: Any drift from mask form reduces test reliability for cluster parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/cluster_id`
- Purpose: Numeric cluster identifier for `cpu35`.
- Important data: `148`.
- Dependencies: Interpreted alongside `cluster_cpus*` files.
- Integration role: Helps libvirt map CPU-to-cluster hierarchy in capabilities extraction.
- Risks/study notes: Non-unique or inconsistent IDs would break topology grouping assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/core_cpus`
- Purpose: Cpumask for logical CPUs sharing the same core as `cpu35`.
- Important data: `0008,00000800` (same pair: 11 and 35).
- Dependencies: Must match `core_cpus_list`, `thread_siblings*`.
- Integration role: Encodes SMT pair membership for core topology.
- Risks/study notes: If this diverges from thread siblings, parser behavior may vary by kernel-style file priority.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/core_cpus_list`
- Purpose: List representation of core peer CPUs.
- Important data: `11,35`.
- Dependencies: Mirrors `core_cpus` mask and `thread_siblings_list`.
- Integration role: Confirms SMT/core interpretation in test topology.
- Risks/study notes: Inconsistency can produce false negatives/positives in caps regression tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/core_id`
- Purpose: Core index local to package/die.
- Important data: `10`.
- Dependencies: Combined with package/die IDs and sibling masks to reconstruct full topology.
- Integration role: Used for CPU core numbering in generated capabilities.
- Risks/study notes: Ambiguity can arise if core IDs are not unique within expected scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/core_siblings`
- Purpose: Cpumask for CPUs sharing package-level sibling domain (often socket scope).
- Important data: `aaaa,aaaaaaaa` (pattern representing odd-numbered CPUs in this fixture set).
- Dependencies: Must align with `core_siblings_list`, `die_cpus*`, `package_cpus*`.
- Integration role: Contributes to higher-level sibling topology detection.
- Risks/study notes: Hex mask encoding is easy to misread; list file is key cross-check.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/core_siblings_list`
- Purpose: Explicit sibling CPU list for `core_siblings`.
- Important data: `1,3,5,...,47` (all odd CPUs to 47).
- Dependencies: Should decode exactly from `aaaa,aaaaaaaa`.
- Integration role: Defines broad sibling domain used by libvirt’s CPU topology model.
- Risks/study notes: Pattern implies test fixture emulates one socket/die containing odd logical CPUs only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/die_cpus`
- Purpose: Cpumask for CPUs in same die as `cpu35`.
- Important data: `aaaa,aaaaaaaa`.
- Dependencies: Must match `die_cpus_list`; in this fixture also equals package/core sibling masks.
- Integration role: Feeds die-level topology in capabilities.
- Risks/study notes: Equality with package mask suggests 1 die per package in fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/die_cpus_list`
- Purpose: List form of die membership.
- Important data: `1,3,5,...,47`.
- Dependencies: Mirror of `die_cpus`; expected consistency with `die_id=1`.
- Integration role: Supports die grouping verification in test parser behavior.
- Risks/study notes: If parser treats die as optional, this file helps exercise explicit die topology paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/die_id`
- Purpose: Die identifier for `cpu35`.
- Important data: `1`.
- Dependencies: Interacts with `physical_package_id` and `die_cpus*`.
- Integration role: Enables multi-die-aware capability generation (even if single die here).
- Risks/study notes: Fixture likely validates code paths where `die_id` exists and is nonzero.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/package_cpus`
- Purpose: Cpumask for all CPUs in the same physical package/socket.
- Important data: `aaaa,aaaaaaaa`.
- Dependencies: Must match `package_cpus_list`; consistent with `physical_package_id`.
- Integration role: Critical for socket-level topology extraction.
- Risks/study notes: Same mask as die-level files indicates simplified package/die hierarchy in this scenario.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/package_cpus_list`
- Purpose: Socket membership as list.
- Important data: `1,3,5,...,47`.
- Dependencies: List equivalent of `package_cpus`.
- Integration role: Used to validate package parsing and possible mask/list fallback logic.
- Risks/study notes: Strongly suggests fixture models alternating CPU partition across packages.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/physical_package_id`
- Purpose: Physical socket/package ID for `cpu35`.
- Important data: `1`.
- Dependencies: Should align with package mask/list population.
- Integration role: Primary socket identifier in libvirt capability topology.
- Risks/study notes: Incorrect package ID would misplace CPU in NUMA/topology hierarchy.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/thread_siblings`
- Purpose: Cpumask of SMT thread siblings for `cpu35`.
- Important data: `0008,00000800` (CPUs 11 and 35).
- Dependencies: Must align with `thread_siblings_list`, `core_cpus*`.
- Integration role: Directly informs threads-per-core inference.
- Risks/study notes: This pairing implies 2-way SMT for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/topology/thread_siblings_list`
- Purpose: List form of SMT siblings.
- Important data: `11,35`.
- Dependencies: Equivalent to `thread_siblings` mask and consistent with core files.
- Integration role: Confirms thread topology in vircaps test fixture.
- Risks/study notes: Key minimal signal for parser correctness; discrepancies here usually surface as wrong thread/core counts in output XML.

