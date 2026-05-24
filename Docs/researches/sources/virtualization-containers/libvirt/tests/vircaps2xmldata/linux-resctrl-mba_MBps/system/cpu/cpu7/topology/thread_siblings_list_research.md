# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/thread_siblings_list

Source group: `group-030848-c71386ada556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/cluster_cpus`
- Purpose: Fixture value for CPU7’s cluster membership mask in a mocked `/sys` topology tree.
- Important symbols/configuration: `0000,80000080` is a hex CPU mask that matches CPUs `7` and `31`.
- Dependencies: Linux sysfs `topology/*_cpus` mask format; libvirt test parser that reads mask strings.
- Integration role: Cross-checks with `cluster_cpus_list` to validate mask/list normalization.
- Risks: Mask chunk ordering mistakes can silently map to wrong CPU IDs.
- Study notes: Decode alongside `cluster_cpus_list` to confirm parser endianness/bit index assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/cluster_cpus_list`
- Purpose: Human-readable cluster membership for CPU7.
- Important symbols/configuration: `7,31` (two logical CPUs in same cluster).
- Dependencies: Linux cpulist syntax handling in test code.
- Integration role: Reference form paired with `cluster_cpus` mask for consistency tests.
- Risks: If list and mask diverge, tests may fail or hide parser bugs depending on precedence.
- Study notes: Treat as authoritative readability check against the hex mask.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/cluster_id`
- Purpose: Identifies CPU7’s cluster index in this fixture.
- Important symbols/configuration: `130` (nontrivial/high ID, good for parser robustness).
- Dependencies: Kernel-style numeric topology IDs; integer parsing.
- Integration role: Ensures libvirt can carry non-small cluster IDs into capabilities output.
- Risks: Code assuming dense/small IDs may mis-handle this value.
- Study notes: Useful edge-ish value compared to typical `0/1` IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/core_cpus`
- Purpose: Core-sharing CPU mask for CPU7.
- Important symbols/configuration: `0000,80000080` (same pair as cluster/thread siblings: CPUs `7,31`).
- Dependencies: Sysfs mask parsing.
- Integration role: Validates SMT/core grouping extraction for capability generation.
- Risks: Inconsistent sibling topology across files can produce contradictory XML.
- Study notes: Equality with `thread_siblings` suggests 2-thread core model in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/core_cpus_list`
- Purpose: List form of core-sharing CPUs.
- Important symbols/configuration: `7,31`.
- Dependencies: cpulist parser.
- Integration role: Paired verification target for `core_cpus`.
- Risks: Parser bugs around comma-separated non-range lists are exercised here.
- Study notes: Simple two-element list complements bitmask decoding tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/core_id`
- Purpose: Core identifier for CPU7.
- Important symbols/configuration: `1`.
- Dependencies: Integer topology field parsing.
- Integration role: Used to map logical CPU to core in generated capabilities.
- Risks: If combined incorrectly with package/die IDs, topology grouping may collapse.
- Study notes: Compare with `die_id=1` and `physical_package_id=1` for hierarchy mapping behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/core_siblings`
- Purpose: Package-level sibling mask (all CPUs sharing socket/package with CPU7).
- Important symbols/configuration: `aaaa,aaaaaaaa` (alternating-bit mask).
- Dependencies: Hex mask parsing for >32 CPUs.
- Integration role: Drives socket-level CPU set in capability topology.
- Risks: Large mask parsing errors (chunk split/count) can corrupt many CPU associations.
- Study notes: Pattern corresponds to odd CPUs `1..47`, confirmed by list file.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/core_siblings_list`
- Purpose: List form of package siblings for CPU7.
- Important symbols/configuration: `1,3,5,...,47` (all odd CPUs).
- Dependencies: cpulist list parser (long sequence).
- Integration role: Validates expansion/serialization of wide sibling sets.
- Risks: Off-by-one/range compression issues in cpulist handling.
- Study notes: Good fixture for alternating topology layouts rather than contiguous ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/die_cpus`
- Purpose: CPU mask for die membership of CPU7.
- Important symbols/configuration: `aaaa,aaaaaaaa` (same set as core/package siblings in this synthetic topology).
- Dependencies: sysfs die topology support in parser.
- Integration role: Tests die-level topology path in capability conversion.
- Risks: Some environments lack die files; fixture may mask portability assumptions.
- Study notes: Here die scope equals package scope, which is valid but non-universal.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/die_cpus_list`
- Purpose: List representation of die CPU set.
- Important symbols/configuration: `1,3,5,...,47`.
- Dependencies: cpulist parser.
- Integration role: Consistency pair for `die_cpus`.
- Risks: If parser treats die and package differently, mismatch bugs may appear.
- Study notes: Redundancy with package/core_siblings is intentional for hierarchy consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/die_id`
- Purpose: Numeric die ID for CPU7.
- Important symbols/configuration: `1`.
- Dependencies: integer field parsing.
- Integration role: Distinguishes die grouping in exported CPU topology.
- Risks: Code paths that assume die IDs start at 0 may misbehave.
- Study notes: Keep in mind this fixture uses non-zero identifiers across multiple hierarchy levels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/package_cpus`
- Purpose: Package CPU mask for CPU7.
- Important symbols/configuration: `aaaa,aaaaaaaa`.
- Dependencies: sysfs package mask conventions.
- Integration role: Input for socket/package CPU set in capabilities XML.
- Risks: Duplicate-looking masks across topology levels can hide logic bugs if only equality is checked.
- Study notes: Should match `package_cpus_list`; compare with `physical_package_id`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/package_cpus_list`
- Purpose: List form of package membership.
- Important symbols/configuration: `1,3,5,...,47`.
- Dependencies: cpulist parsing/normalization.
- Integration role: Readable companion to package mask for parser verification.
- Risks: Long explicit lists can expose tokenization limits/whitespace handling bugs.
- Study notes: Same odd-CPU domain appears across package/die/core_siblings by design.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/physical_package_id`
- Purpose: Socket/package ID for CPU7.
- Important symbols/configuration: `1`.
- Dependencies: integer parsing and topology object model.
- Integration role: Anchors CPU7 to package 1 in generated capabilities.
- Risks: Misread package IDs can break NUMA/socket reporting in downstream consumers.
- Study notes: Combined with odd-CPU package set, implies CPU7 is on second package index in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/thread_siblings`
- Purpose: SMT thread sibling mask for CPU7.
- Important symbols/configuration: `0000,80000080` (CPUs `7` and `31` are thread siblings).
- Dependencies: thread topology sysfs semantics.
- Integration role: Tests per-core thread count detection and sibling linkage.
- Risks: Wrong mask interpretation affects vCPU pinning/topology output correctness.
- Study notes: Mirrors `core_cpus`, consistent with common Linux topology exposure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/topology/thread_siblings_list`
- Purpose: List form of SMT siblings for CPU7.
- Important symbols/configuration: `7,31`.
- Dependencies: cpulist parser.
- Integration role: Verifies thread sibling extraction in list path and mask/list agreement.
- Risks: If list parsing differs from mask parsing, sibling count may be inconsistent.
- Study notes: Minimal 2-thread example is useful baseline for SMT-aware logic.

