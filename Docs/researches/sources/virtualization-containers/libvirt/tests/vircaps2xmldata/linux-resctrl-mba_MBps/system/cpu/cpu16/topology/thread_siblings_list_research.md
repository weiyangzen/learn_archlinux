# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/thread_siblings_list

Source group: `group-030589-35279defbf78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/cluster_cpus`
- Purpose: CPU mask for CPUs in the same cluster as `cpu16`.
- Important data: `0100,00010000` (hex cpumap format used by Linux topology sysfs fixtures).
- Dependencies/integration: Must align with `cluster_cpus_list` and `cluster_id`; consumed by libvirt capability parsing tests.
- Risks/study: Mask/list mismatch would cause topology interpretation regressions in fixture-based tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/cluster_cpus_list`
- Purpose: Human-readable list form of cluster membership for `cpu16`.
- Important data: `16,40` (indicates two logical CPUs in cluster set for this entry).
- Dependencies/integration: List form should be equivalent to `cluster_cpus` bitmask.
- Risks/study: Divergence from bitmask representation can hide parser bugs or create false test failures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/cluster_id`
- Purpose: Numeric cluster identifier of `cpu16`.
- Important data: `2`.
- Dependencies/integration: Interpreted together with `cluster_cpus*`; helps validate cluster-aware topology export.
- Risks/study: ID semantics are platform-dependent; fixture stability matters for deterministic tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/core_cpus`
- Purpose: Cpumask of logical CPUs belonging to the same core as `cpu16`.
- Important data: `0100,00010000`.
- Dependencies/integration: Should match `core_cpus_list`, `core_id`, and thread sibling data.
- Risks/study: Inconsistent core/thread modeling can break vCPU pinning/capability assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/core_cpus_list`
- Purpose: List-form same-core CPU set.
- Important data: `16,40`.
- Dependencies/integration: Paired representation of `core_cpus`.
- Risks/study: Key validation point for parsers that prefer list over mask files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/core_id`
- Purpose: Core index for `cpu16`.
- Important data: `1`.
- Dependencies/integration: Used with `core_cpus*` to map per-core topology in capability XML generation.
- Risks/study: Core numbering may be non-contiguous on some systems; fixture locks expected behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/core_siblings`
- Purpose: Cpumask of CPUs sharing the same physical package/socket scope.
- Important data: `5555,55555555` (broad even-index pattern).
- Dependencies/integration: Should correspond to `core_siblings_list`, and often match die/package sets in this fixture.
- Risks/study: Large-scope masks are easy to misparse (endianness/word ordering issues).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/core_siblings_list`
- Purpose: List-form sibling set at package-level scope.
- Important data: `0,2,4,...,46` (even CPUs).
- Dependencies/integration: Mirrors `core_siblings`; cross-checks with `die_cpus_list` and `package_cpus_list`.
- Risks/study: Patterned synthetic data is useful for catching off-by-one and stride errors.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/die_cpus`
- Purpose: Cpumask of CPUs in the same die as `cpu16`.
- Important data: `5555,55555555`.
- Dependencies/integration: Must align with `die_cpus_list` and `die_id`.
- Risks/study: Here die scope equals sibling/package scope; parser must not assume they always differ.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/die_cpus_list`
- Purpose: List representation of same-die CPUs.
- Important data: even CPUs `0..46`.
- Dependencies/integration: Equivalent to `die_cpus`; supports list-based parsing paths.
- Risks/study: Equality with package list in this fixture may mask bugs that only appear when scopes diverge.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/die_id`
- Purpose: Die identifier for `cpu16`.
- Important data: `0`.
- Dependencies/integration: Used with die CPU set to model intermediate topology level.
- Risks/study: Die IDs can be absent/flat on some kernels; test fixture defines explicit value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/package_cpus`
- Purpose: Cpumask of CPUs in the same physical package as `cpu16`.
- Important data: `5555,55555555`.
- Dependencies/integration: Should match `package_cpus_list` and `physical_package_id`.
- Risks/study: Socket-level scope is critical for NUMA/cache and scheduling capability reporting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/package_cpus_list`
- Purpose: List-form package membership.
- Important data: even CPUs `0..46`.
- Dependencies/integration: Paired with `package_cpus`; compared against sibling/die scopes in topology synthesis.
- Risks/study: Any mismatch can produce incorrect host CPU topology in generated XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/physical_package_id`
- Purpose: Physical socket/package ID for `cpu16`.
- Important data: `0`.
- Dependencies/integration: Anchor ID for package-level grouping with `package_cpus*`.
- Risks/study: Stable IDs are required for deterministic fixture outputs across test runs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/thread_siblings`
- Purpose: Cpumask of SMT thread siblings for `cpu16`.
- Important data: `0100,00010000`.
- Dependencies/integration: Should match `thread_siblings_list`; expected to align with core-level pairing in this dataset.
- Risks/study: SMT sibling interpretation is sensitive to cpumask parsing correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu16/topology/thread_siblings_list`
- Purpose: List-form SMT sibling set.
- Important data: `16,40`.
- Dependencies/integration: Direct list equivalent of `thread_siblings`; used by alternate parser paths.
- Risks/study: Small 2-CPU sibling sets are good checks for exact pair mapping and no extra bits.

