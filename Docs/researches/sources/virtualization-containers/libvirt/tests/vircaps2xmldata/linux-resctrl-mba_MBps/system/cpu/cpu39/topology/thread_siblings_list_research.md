# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/thread_siblings_list

Source group: `group-030764-e7962740098a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/cluster_cpus`
- Purpose: Hex CPU mask for the cluster containing logical CPU 39.
- Important symbols/config: `0080,00008000` encodes CPUs `15` and `39`.
- Dependencies: Linux sysfs topology mask format (`/sys/devices/system/cpu/.../topology`).
- Integration role: Parsed by libvirt test input harvesting to build host CPU topology for `vircaps2xml` fixture.
- Risks: Bitmask endianness/chunk-order misread can map wrong CPUs.
- Study notes: Should match `cluster_cpus_list` exactly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/cluster_cpus_list`
- Purpose: Human-readable CPU list for CPU39’s cluster.
- Important symbols/config: `15,39`.
- Dependencies: Kernel-generated list view corresponding to `cluster_cpus`.
- Integration role: Cross-check path for parsers preferring list format over hex mask.
- Risks: Parser differences on comma/range handling; divergence from mask would signal bad fixture.
- Study notes: Here it is a 2-thread grouping, consistent with SMT pair behavior in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/cluster_id`
- Purpose: Numeric cluster identifier for CPU39.
- Important symbols/config: `132`.
- Dependencies: Kernel topology exposure; platform-specific meaning.
- Integration role: Lets topology consumers distinguish cluster domains beyond core/package.
- Risks: Semantics vary by architecture/kernel; tests must avoid over-assuming meaning.
- Study notes: Treat as opaque ID, not ordinal index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/core_cpus`
- Purpose: Hex mask of CPUs in the same core as CPU39.
- Important symbols/config: `0080,00008000` (CPUs 15 and 39).
- Dependencies: Sysfs core topology attributes.
- Integration role: Drives SMT/core-thread relationship in capability XML generation tests.
- Risks: Wrong decode breaks thread-per-core detection.
- Study notes: Equal to `thread_siblings` in this sample, which is expected on many kernels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/core_cpus_list`
- Purpose: List form of same-core CPUs.
- Important symbols/config: `15,39`.
- Dependencies: Kernel list rendering.
- Integration role: Alternate parse source for core sibling grouping.
- Risks: Inconsistency with `core_cpus` would create ambiguous parser outcomes.
- Study notes: Confirms CPU39 is sibling-threaded with CPU15.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/core_id`
- Purpose: Core identifier within package/die context.
- Important symbols/config: `2`.
- Dependencies: Kernel core indexing policy.
- Integration role: Used to group logical CPUs under one core identity in generated capabilities.
- Risks: IDs are not globally unique across packages; consumers must scope correctly.
- Study notes: Must be interpreted with package/die IDs for uniqueness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/core_siblings`
- Purpose: Hex mask of CPUs sharing the same physical package/socket domain.
- Important symbols/config: `aaaa,aaaaaaaa` (odd-numbered CPUs pattern in this fixture).
- Dependencies: Sysfs `core_siblings` mask semantics.
- Integration role: Provides package-level affinity boundary to topology conversion logic.
- Risks: `0xaaaaaaaa` pattern can be misread if CPU numbering assumptions differ.
- Study notes: Should align with `core_siblings_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/core_siblings_list`
- Purpose: List form of package/core-sibling domain for CPU39.
- Important symbols/config: `1,3,5,...,47` (all odd CPUs up to 47).
- Dependencies: Kernel list serialization of sibling mask.
- Integration role: Verifies package membership shape in the test topology.
- Risks: Gaps or off-by-one errors materially alter NUMA/topology interpretation.
- Study notes: Implies package split by parity in this synthetic dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/die_cpus`
- Purpose: Hex mask of CPUs in the same die as CPU39.
- Important symbols/config: `aaaa,aaaaaaaa`.
- Dependencies: Kernel die-topology support.
- Integration role: Supplies die-level grouping for parsers that model die separately.
- Risks: On kernels without die support this may differ or be absent; fixtures must mirror target behavior.
- Study notes: Here die scope equals package/core_siblings scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/die_cpus_list`
- Purpose: List form of CPUs in CPU39’s die.
- Important symbols/config: `1,3,5,...,47`.
- Dependencies: Sysfs list output.
- Integration role: Redundant/validation view for die grouping in tests.
- Risks: Divergence from `die_cpus` may hide parser bugs if only one path is used.
- Study notes: Same set as package in this fixture, suggesting 1 die per package here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/die_id`
- Purpose: Die identifier for CPU39.
- Important symbols/config: `1`.
- Dependencies: Kernel die ID assignment.
- Integration role: Enables die-level identity in resulting topology model.
- Risks: Non-unique across packages if not namespaced by socket/package.
- Study notes: Pair with `physical_package_id` for safe grouping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/package_cpus`
- Purpose: Hex mask of CPUs in the same physical package as CPU39.
- Important symbols/config: `aaaa,aaaaaaaa`.
- Dependencies: Sysfs package topology attribute.
- Integration role: Defines socket boundary used by capability generation logic.
- Risks: Misparsed mask can corrupt socket count and CPU placement.
- Study notes: Matches die/core_siblings masks in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/package_cpus_list`
- Purpose: List form of package CPUs.
- Important symbols/config: `1,3,5,...,47`.
- Dependencies: Kernel list expansion from mask.
- Integration role: Human-readable package membership for parser tests and fixture validation.
- Risks: Range/list parser edge cases.
- Study notes: Consistent odd-CPU partitioning across package-level files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/physical_package_id`
- Purpose: Physical socket/package ID for CPU39.
- Important symbols/config: `1`.
- Dependencies: Sysfs package ID export.
- Integration role: Socket identity key used in host topology/capability XML construction.
- Risks: Assuming contiguous IDs can break on real hardware.
- Study notes: Should be treated as opaque integer label.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/thread_siblings`
- Purpose: Hex mask of SMT thread siblings for CPU39.
- Important symbols/config: `0080,00008000` (CPU15 + CPU39).
- Dependencies: Kernel SMT topology reporting.
- Integration role: Critical for determining threads-per-core in capability output.
- Risks: Wrong decode flips SMT on/off interpretation.
- Study notes: Same as `core_cpus`, common on Linux topology exports.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/topology/thread_siblings_list`
- Purpose: List form of SMT sibling threads for CPU39.
- Important symbols/config: `15,39`.
- Dependencies: Sysfs list rendering.
- Integration role: Alternate/verification input for thread sibling parsing.
- Risks: If list and mask disagree, test intent becomes unclear.
- Study notes: Confirms 2-way SMT pairing for this logical CPU.

