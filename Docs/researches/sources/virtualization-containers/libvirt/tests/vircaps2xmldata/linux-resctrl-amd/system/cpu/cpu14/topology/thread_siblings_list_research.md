# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/thread_siblings_list

Source group: `group-030100-4114da3dd2dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/cluster_cpus`
- Purpose: Sysfs fixture for CPUs in the same cluster as logical CPU 14.
- Important data: `00004000,00004000` (bitmask for CPUs 14 and 46).
- Dependencies: Should align with `cluster_cpus_list`, `thread_siblings*`, and `core_cpus*` in this dataset.
- Integration role: Consumed by libvirt capability/topology parsing tests (`vircaps2xml` path).
- Risks: Bitmask parsing errors (word order/bit order) can mis-map sibling CPUs.
- Study notes: This fixture models a 2-thread SMT pair represented in both 32-bit mask halves.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/cluster_cpus_list`
- Purpose: Human-readable list variant of `cluster_cpus`.
- Important data: `14,46`.
- Dependencies: Must correspond exactly to bits set in `cluster_cpus`.
- Integration role: Cross-check input for parser paths that prefer list form over hex mask.
- Risks: Drift between mask/list fixtures can hide parser regressions.
- Study notes: Confirms CPU 14 is clustered with CPU 46 only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/cluster_id`
- Purpose: Cluster identifier fixture for CPU 14.
- Important data: `65535`.
- Dependencies: Interpreted alongside `cluster_cpus*`; sentinel-like value likely indicates no meaningful cluster ID.
- Integration role: Tests parser handling of large/edge cluster ID values.
- Risks: Treating `65535` as normal ID vs special/unknown can alter topology output.
- Study notes: Value is max 16-bit unsigned; useful for boundary-condition coverage.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/core_cpus`
- Purpose: Sysfs mask of CPUs in same core as CPU 14.
- Important data: `00004000,00004000`.
- Dependencies: Should match `core_cpus_list`, `thread_siblings*`.
- Integration role: Verifies core-level grouping extraction.
- Risks: Wrong mask width assumptions can collapse/expand core membership.
- Study notes: In this fixture, core membership equals thread sibling set (2-way SMT).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/core_cpus_list`
- Purpose: List form of same-core CPUs.
- Important data: `14,46`.
- Dependencies: Must mirror `core_cpus` bits.
- Integration role: Alternate parser input path for core topology.
- Risks: Formatting/parsing of comma-separated lists.
- Study notes: Reinforces that logical CPU 14 shares core with 46.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/core_id`
- Purpose: Core identifier for CPU 14.
- Important data: `10`.
- Dependencies: Should be stable across both sibling threads (CPU 14 and 46) in full fixture set.
- Integration role: Maps logical CPUs into core index in generated capabilities XML.
- Risks: If sibling CPU has mismatched `core_id`, topology consistency breaks.
- Study notes: Non-sequential vs CPU number, so parser must not infer from logical ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/core_siblings`
- Purpose: Mask of CPUs sharing package-level core sibling domain with CPU 14.
- Important data: `0000ffff,0000ffff`.
- Dependencies: Must align with `core_siblings_list`, `package_cpus*`.
- Integration role: Represents higher-level grouping (often socket/package scope).
- Risks: Misinterpreting this as same-core instead of same-package.
- Study notes: Indicates 32 CPUs in package: 0–15 and 32–47.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/core_siblings_list`
- Purpose: List form of `core_siblings`.
- Important data: `0-15,32-47`.
- Dependencies: Should match `core_siblings` and `package_cpus_list`.
- Integration role: Parser validation for range-form CPU lists.
- Risks: Range parsing edge cases (`x-y,a-b` syntax).
- Study notes: Confirms two disjoint ranges instead of contiguous 0–31.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/die_cpus`
- Purpose: Mask of CPUs in same die as CPU 14.
- Important data: `0000f000,0000f000`.
- Dependencies: Should match `die_cpus_list` and `die_id`.
- Integration role: Exercises die-level topology extraction.
- Risks: Incorrect mask chunk interpretation can map wrong die members.
- Study notes: Corresponds to CPUs 12–15 and 44–47 (8 logical CPUs).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/die_cpus_list`
- Purpose: List representation of die membership.
- Important data: `12-15,44-47`.
- Dependencies: Must mirror `die_cpus`.
- Integration role: Checks list/range parsing for die topology.
- Risks: Off-by-one in range parsing would distort die size.
- Study notes: Places CPU 14 in die containing two 4-CPU ranges across SMT halves.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/die_id`
- Purpose: Numeric die ID for CPU 14.
- Important data: `1`.
- Dependencies: Interpreted with `die_cpus*`.
- Integration role: Used for die grouping in capability XML.
- Risks: If IDs are parsed as strings only, sorting/grouping behavior may differ.
- Study notes: Non-zero die ID indicates multi-die package modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/package_cpus`
- Purpose: Mask of CPUs in same physical package as CPU 14.
- Important data: `0000ffff,0000ffff`.
- Dependencies: Should equal `core_siblings` in this fixture and match `package_cpus_list`.
- Integration role: Socket/package topology boundary for libvirt host caps.
- Risks: Confusing package mask with system-wide online CPU mask.
- Study notes: Package spans 32 logical CPUs in two ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/package_cpus_list`
- Purpose: List form of package CPU membership.
- Important data: `0-15,32-47`.
- Dependencies: Must correspond to `package_cpus` bits.
- Integration role: Ensures package parsing from list syntax.
- Risks: Inconsistency with mask representation can create nondeterministic test outcomes.
- Study notes: Matches `core_siblings_list`, suggesting sibling domain == package domain here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/physical_package_id`
- Purpose: Physical socket/package ID.
- Important data: `0`.
- Dependencies: Consumed with `package_cpus*`.
- Integration role: Assigns CPU 14 to socket 0 in generated topology.
- Risks: Parser assumptions about one-based IDs would be wrong.
- Study notes: Zero-based package indexing expected in Linux sysfs fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/ppin`
- Purpose: Processor Package Identifier fixture.
- Important data: `0x2b63d75919c4014` (hex package identifier).
- Dependencies: Platform/kernel exposure dependent; may be optional in real systems.
- Integration role: Tests handling of extra topology identity fields.
- Risks: Width/format parsing issues (`0x` prefix, large integer handling).
- Study notes: Should be treated as opaque identifier, not arithmetic topology input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/thread_siblings`
- Purpose: Mask of SMT thread siblings for CPU 14.
- Important data: `00004000,00004000`.
- Dependencies: Should match `thread_siblings_list`, `core_cpus*`.
- Integration role: Critical for thread/core mapping in vCPU placement logic tests.
- Risks: Misread mask leads to wrong SMT pairing.
- Study notes: Indicates exactly one sibling thread (CPU 46) plus self.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu14/topology/thread_siblings_list`
- Purpose: List form of SMT sibling set.
- Important data: `14,46`.
- Dependencies: Must match `thread_siblings` mask.
- Integration role: Validates parser consistency for SMT topology from list input.
- Risks: If list and mask diverge, tests may validate one code path but not another.
- Study notes: Final consistency anchor: cluster/core/thread sets all agree for CPU 14.

