# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/topology/thread_siblings_list

Source group: `group-030743-5d1cbec49883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu36/topology/cluster_cpus`
- Purpose: Fixture for Linux sysfs `cluster_cpus` mask for logical CPU 36 in libvirt capability-conversion tests.
- Important symbols/configuration: `0010,00001000` is a hex cpumask (comma-separated 32-bit groups) representing CPUs in the same cluster.
- Dependencies: Interpreted together with `cluster_cpus_list` and `cluster_id`; parser must support Linux cpumask encoding.
- Integration role: Feeds `vircaps2xmldata` test input so libvirt can derive cluster topology from mocked sysfs.
- Risks/study notes: Mask/list mismatch would break topology assumptions; cpumask endianness/chunk ordering is easy to misread.

### FILE: `.../cpu36/topology/cluster_cpus_list`
- Purpose: Human-readable CPU list for the same cluster as CPU 36.
- Important symbols/configuration: `12,36` indicates a 2-thread cluster membership in list form.
- Dependencies: Must correspond exactly to `cluster_cpus` bitmask and align with `cluster_id`.
- Integration role: Cross-check path for parsers that consume list format instead of bitmask.
- Risks/study notes: Inconsistent list vs mask can hide parser bugs if tests validate only one representation.

### FILE: `.../cpu36/topology/cluster_id`
- Purpose: Numeric cluster identifier for CPU 36.
- Important symbols/configuration: `22` identifies cluster index.
- Dependencies: Semantically tied to `cluster_cpus*`; uniqueness/scope depends on kernel topology model.
- Integration role: Lets libvirt map CPUs into cluster groups in generated capabilities XML.
- Risks/study notes: ID meaning is relative (not globally stable across hosts); tests should treat as fixture-local.

### FILE: `.../cpu36/topology/core_cpus`
- Purpose: Core-level sibling mask for CPU 36.
- Important symbols/configuration: `0010,00001000`, same pattern as cluster/thread masks here.
- Dependencies: Should match `core_cpus_list`, `core_id`, and often `thread_siblings*` on SMT systems.
- Integration role: Input for deriving per-core thread membership.
- Risks/study notes: Equality with thread mask is expected in this fixture but not universal across architectures.

### FILE: `.../cpu36/topology/core_cpus_list`
- Purpose: List-form core sibling set for CPU 36.
- Important symbols/configuration: `12,36` (same core peers).
- Dependencies: Must map to `core_cpus` bitmask and `core_id=11`.
- Integration role: Alternate parse path validating list handling in topology ingestion.
- Risks/study notes: List ordering/format assumptions can cause brittle parsing if whitespace or ranges appear in other fixtures.

### FILE: `.../cpu36/topology/core_id`
- Purpose: Core index for CPU 36.
- Important symbols/configuration: `11`.
- Dependencies: Interpreted with `core_cpus*`; may repeat across packages/dies in larger systems.
- Integration role: Used when constructing `<topology>` relationships in capabilities XML.
- Risks/study notes: Core IDs alone are insufficient without package/die context.

### FILE: `.../cpu36/topology/core_siblings`
- Purpose: Package-level sibling mask (all CPUs sharing package/socket with CPU 36).
- Important symbols/configuration: `5555,55555555` (broad even-CPU pattern in this fixture).
- Dependencies: Must match `core_siblings_list`, `die_cpus*`, `package_cpus*`, and `physical_package_id`.
- Integration role: Drives socket/package grouping in capability export.
- Risks/study notes: Pattern-heavy masks are useful for parser coverage but easy to misdecode manually.

### FILE: `.../cpu36/topology/core_siblings_list`
- Purpose: List form of package siblings for CPU 36.
- Important symbols/configuration: `0,2,4,...,46` (24 CPUs, all even IDs).
- Dependencies: Should be equivalent to `core_siblings` mask.
- Integration role: Confirms list-based topology parsing yields same package membership as mask-based parsing.
- Risks/study notes: Regular stride patterns may not represent real heterogeneous hardware but are good deterministic fixtures.

### FILE: `.../cpu36/topology/die_cpus`
- Purpose: Die-level CPU mask for CPU 36.
- Important symbols/configuration: `5555,55555555`, identical to package/core_siblings in this dataset.
- Dependencies: Coupled with `die_cpus_list` and `die_id`.
- Integration role: Tests die topology ingestion path, even when die equals package scope.
- Risks/study notes: Equality with package mask implies single-die package in fixture; code must still handle multi-die hosts.

### FILE: `.../cpu36/topology/die_cpus_list`
- Purpose: List-form die membership.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Must match `die_cpus`.
- Integration role: Provides redundant representation for robust parser testing.
- Risks/study notes: If parser normalizes to ranges, compare semantics not string literal.

### FILE: `.../cpu36/topology/die_id`
- Purpose: Die identifier for CPU 36.
- Important symbols/configuration: `0`.
- Dependencies: Contextual with `die_cpus*` and package ID.
- Integration role: Enables die grouping in generated capability topology.
- Risks/study notes: `die_id=0` may be default/fallback on some kernels; fixture consumers should not overgeneralize.

### FILE: `.../cpu36/topology/package_cpus`
- Purpose: Package/socket CPU mask for CPU 36.
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Aligns with `package_cpus_list` and `physical_package_id`.
- Integration role: Primary source for socket membership in capability extraction.
- Risks/study notes: Multiple similarly named files (`core_siblings`, `package_cpus`) can be conflated; parser mapping must stay explicit.

### FILE: `.../cpu36/topology/package_cpus_list`
- Purpose: List representation of package membership.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Equivalent to `package_cpus` mask.
- Integration role: Supports list-based parsing path and consistency checks.
- Risks/study notes: Fixture assumes stable CPU numbering; hotplug/offline scenarios are not represented here.

### FILE: `.../cpu36/topology/physical_package_id`
- Purpose: Physical socket/package ID for CPU 36.
- Important symbols/configuration: `0`.
- Dependencies: Interpreted with package sibling masks/lists.
- Integration role: Used by libvirt to assign CPUs to sockets in host capabilities.
- Risks/study notes: Single-socket fixture limits coverage of multi-socket edge cases.

### FILE: `.../cpu36/topology/thread_siblings`
- Purpose: SMT thread sibling mask for CPU 36.
- Important symbols/configuration: `0010,00001000`.
- Dependencies: Must match `thread_siblings_list`; in this fixture also matches `core_cpus`.
- Integration role: Supplies hyperthread pairing information during topology conversion.
- Risks/study notes: On non-SMT or asymmetric systems this may differ; tests should avoid assuming universal equivalence.

### FILE: `.../cpu36/topology/thread_siblings_list`
- Purpose: List-form SMT sibling set.
- Important symbols/configuration: `12,36` indicates CPU 36 is paired with CPU 12.
- Dependencies: Equivalent to `thread_siblings` bitmask; should remain consistent with core-level siblings in this fixture.
- Integration role: Final redundancy point for thread topology parsing correctness.
- Risks/study notes: Useful quick check for expected SMT width (2 here); does not cover >2-way SMT cases.

