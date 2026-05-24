# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/thread_siblings_list

Source group: `group-030107-6d9edc20ad45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/cluster_cpus`
- **Purpose:** Fixture value for `cpu15` cluster membership mask in a sysfs-like topology tree.
- **Important symbols/configuration:** `00008000,00008000` is a CPU bitmask; it maps to CPUs `15` and `47`.
- **Dependencies:** Should match `cluster_cpus_list`, and be coherent with `thread_siblings`/`core_cpus`.
- **Integration role:** Used by libvirt capability parsing tests to validate mask parsing and topology export.
- **Risks:** Mask/list mismatch would silently invalidate expected topology behavior in tests.
- **Study notes:** On this AMD fixture, cluster scope appears equivalent to this core’s SMT pair.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list form of `cluster_cpus`.
- **Important symbols/configuration:** `15,47` (same membership as bitmap form).
- **Dependencies:** Must stay in sync with `cluster_cpus` and parser expectations for list syntax.
- **Integration role:** Exercises list-based topology parsing path in tests.
- **Risks:** Divergence from bitmap representation can cause false test assumptions.
- **Study notes:** Confirms a two-CPU cluster view for this logical CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu15`.
- **Important symbols/configuration:** `65535` (`0xFFFF`) typically acts as a sentinel/“no concrete cluster id”.
- **Dependencies:** Interpreted alongside `cluster_cpus*`; semantics depend on kernel topology conventions.
- **Integration role:** Tests how libvirt handles sentinel cluster IDs while still parsing cluster masks.
- **Risks:** Misinterpreting sentinel as a real ID can produce wrong topology grouping.
- **Study notes:** Important edge case: valid membership mask with “special” cluster ID.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/core_cpus`
- **Purpose:** Core-level CPU mask for `cpu15`.
- **Important symbols/configuration:** `00008000,00008000` => CPUs `15,47` in this core.
- **Dependencies:** Must align with `core_cpus_list`, `core_id`, and `thread_siblings*`.
- **Integration role:** Verifies core mask decoding in the capability conversion pipeline.
- **Risks:** Inconsistent core/thread data can confuse SMT topology expectations.
- **Study notes:** Here core membership equals thread siblings, indicating 2-thread SMT core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/core_cpus_list`
- **Purpose:** List-form core membership for `cpu15`.
- **Important symbols/configuration:** `15,47`.
- **Dependencies:** Redundant with `core_cpus`; both should represent identical CPU set.
- **Integration role:** Supports tests for parsers that prefer list form over bitmask form.
- **Risks:** Parser regressions may appear only in one representation if fixtures drift.
- **Study notes:** Reinforces cross-CCD/NUMA-like numbering offset pattern (`+32` sibling).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/core_id`
- **Purpose:** Numeric core ID for `cpu15`.
- **Important symbols/configuration:** `11`.
- **Dependencies:** Should be consistent with other CPUs sharing `core_cpus` set (`15,47`).
- **Integration role:** Used in core grouping and exported host CPU topology fields.
- **Risks:** If IDs are non-unique or mismatched, grouping logic may split/merge cores incorrectly.
- **Study notes:** Core ID is local identifier; membership masks are the authoritative grouping signal.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/core_siblings`
- **Purpose:** Package-level sibling mask (often same socket/package peers).
- **Important symbols/configuration:** `0000ffff,0000ffff` => CPUs `0-15,32-47`.
- **Dependencies:** Must match `core_siblings_list` and `package_cpus*`.
- **Integration role:** Tests upper-level sibling scope parsing in libvirt.
- **Risks:** Incorrect mask width/endian handling can break larger CPU-index fixtures.
- **Study notes:** This fixture maps one package with 32 logical CPUs in two index ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/core_siblings_list`
- **Purpose:** List-form of `core_siblings`.
- **Important symbols/configuration:** `0-15,32-47`.
- **Dependencies:** Should equal `package_cpus_list` in this dataset.
- **Integration role:** Validates parsing of ranged CPU list syntax.
- **Risks:** Off-by-one range parsing bugs are common in topology import code.
- **Study notes:** Indicates this CPU’s core siblings span the whole package set here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/die_cpus`
- **Purpose:** Die-level CPU membership mask for `cpu15`.
- **Important symbols/configuration:** `0000f000,0000f000` => CPUs `12-15,44-47`.
- **Dependencies:** Must match `die_cpus_list` and `die_id`.
- **Integration role:** Exercises intermediate topology layer (die between core and package).
- **Risks:** If die boundaries are parsed wrongly, cache/NUMA assumptions may be distorted.
- **Study notes:** Die contains 4 cores x 2 threads in this fixture segment.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important symbols/configuration:** `12-15,44-47`.
- **Dependencies:** Paired with `die_cpus`.
- **Integration role:** Verifies list parser handles discontiguous ranges split across index blocks.
- **Risks:** Range normalization bugs could reorder or collapse segments incorrectly.
- **Study notes:** Useful cross-check against bitmap conversion logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/die_id`
- **Purpose:** Die identifier for `cpu15`.
- **Important symbols/configuration:** `1`.
- **Dependencies:** Should align with CPUs in `die_cpus*` sharing same die.
- **Integration role:** Used when serializing physical topology (socket/die/core/thread hierarchy).
- **Risks:** Mis-labeled die IDs can pass basic CPU-count checks but fail hierarchical checks.
- **Study notes:** Non-zero die ID confirms multi-die package modeling in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/package_cpus`
- **Purpose:** Package (socket) CPU mask for `cpu15`.
- **Important symbols/configuration:** `0000ffff,0000ffff` => CPUs `0-15,32-47`.
- **Dependencies:** Should match `package_cpus_list`, `core_siblings*`, and `physical_package_id`.
- **Integration role:** Validates socket-level grouping consumed by capability XML generation.
- **Risks:** Package mask errors can cascade into vCPU pinning/topology exposure mismatches.
- **Study notes:** Same mask as `core_siblings` in this topology snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important symbols/configuration:** `0-15,32-47`.
- **Dependencies:** Equivalent to `package_cpus` bitmap.
- **Integration role:** Provides canonical text form for test fixture readability and parser checks.
- **Risks:** If edited independently from bitmap form, test intent becomes ambiguous.
- **Study notes:** Confirms one socket subset represented in this fixture tree.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/physical_package_id`
- **Purpose:** Socket ID of `cpu15`.
- **Important symbols/configuration:** `0`.
- **Dependencies:** Should correspond with `package_cpus*` set and other CPUs in same package.
- **Integration role:** Anchor field for package grouping in exported capabilities.
- **Risks:** Wrong package ID breaks hierarchy even if masks look valid.
- **Study notes:** Indicates this CPU belongs to package/socket 0.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/ppin`
- **Purpose:** Processor package identifier value fixture.
- **Important symbols/configuration:** `0x2b63d75919c4014` (hex PPIN-like identifier).
- **Dependencies:** Optional/feature-dependent in kernels; consumer code must tolerate absence on other systems.
- **Integration role:** Tests handling of package-identity metadata when present.
- **Risks:** Real PPINs can be sensitive in production data; fixtures should remain synthetic/sanitized.
- **Study notes:** Presence in test tree suggests parser path includes optional topology identity fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/thread_siblings`
- **Purpose:** SMT thread sibling bitmap for `cpu15`.
- **Important symbols/configuration:** `00008000,00008000` => sibling pair `15,47`.
- **Dependencies:** Must match `thread_siblings_list` and generally `core_cpus*` on SMT systems.
- **Integration role:** Critical for correct thread/core distinction in capability output.
- **Risks:** Misread sibling masks can over/under-report SMT threads.
- **Study notes:** Two-thread sibling set confirms SMT enabled in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu15/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling data.
- **Important symbols/configuration:** `15,47`.
- **Dependencies:** Should be exact list equivalent of `thread_siblings`.
- **Integration role:** Completes dual-representation coverage (bitmap + list) for parser tests.
- **Risks:** If this diverges from bitmap, tests may only validate one parser path.
- **Study notes:** Final cross-check field tying this logical CPU to its hyperthread partner.

