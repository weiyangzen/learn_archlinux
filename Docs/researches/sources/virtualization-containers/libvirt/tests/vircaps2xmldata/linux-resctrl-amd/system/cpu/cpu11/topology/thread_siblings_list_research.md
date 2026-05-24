# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/thread_siblings_list

Source group: `group-030079-2b15daf85a58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/cluster_cpus`
- Purpose: Hex CPU mask fixture for `cpu11` cluster membership in the libvirt capability-conversion test dataset.
- Important value: `00000800,00000800` (bitmask representation; aligns with CPUs 11 and 43).
- Dependencies: Linux sysfs topology mask format and paired `_list` file consistency.
- Integration role: Consumed by test logic that parses topology masks into capability XML.
- Risks: Mask/list mismatch or endian/bit-order parsing bugs can silently corrupt topology inference.
- Study notes: Compare directly with `cluster_cpus_list` and `thread_siblings` for consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/cluster_cpus_list`
- Purpose: Human-readable CPU-list form of cluster membership for `cpu11`.
- Important value: `11,43`.
- Dependencies: Must match `cluster_cpus` hex mask.
- Integration role: Alternate input path for parsers preferring list notation.
- Risks: Parser assumptions about ordering/ranges (`x-y` vs comma list) can break on different fixtures.
- Study notes: Here it mirrors SMT sibling pairing, suggesting cluster granularity equals thread pair on this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/cluster_id`
- Purpose: Cluster identifier for `cpu11`.
- Important value: `65535`.
- Dependencies: Kernel topology export semantics for unsupported/unspecified cluster IDs.
- Integration role: Tests whether libvirt handles sentinel-like cluster IDs without misclassification.
- Risks: Treating `65535` as a valid dense ID instead of “none/unknown” can create bogus topology levels.
- Study notes: Validate how conversion code maps high sentinel IDs in generated XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/core_cpus`
- Purpose: Hex mask of CPUs in the same core domain as `cpu11`.
- Important value: `00000800,00000800`.
- Dependencies: Consistency with `core_cpus_list`, `thread_siblings`, and `core_id`.
- Integration role: Drives core-level grouping in capabilities output.
- Risks: If parser conflates `core_cpus` with package/die masks, topology depth becomes incorrect.
- Study notes: Identical to thread-sibling mask in this dataset, indicating 2-thread core pairing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/core_cpus_list`
- Purpose: List notation for core domain membership.
- Important value: `11,43`.
- Dependencies: Must align with `core_cpus`.
- Integration role: Cross-validates list-based parsing path.
- Risks: Small list can hide bugs that appear only with range-heavy lists.
- Study notes: Same set as `thread_siblings_list`; useful for checking equivalence handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/core_id`
- Purpose: Numeric core identifier containing `cpu11`.
- Important value: `27`.
- Dependencies: Mapping between logical CPU index and core numbering scheme in fixture.
- Integration role: Used when emitting per-core topology IDs into capabilities XML.
- Risks: Code assuming contiguous/zero-based core IDs may fail across architectures/firmware.
- Study notes: Pair this with sibling set (`11,43`) to verify shared `core_id` handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/core_siblings`
- Purpose: Hex mask of CPUs sharing a higher-level sibling domain (typically package/LLC group in sysfs naming).
- Important value: `0000ffff,0000ffff`.
- Dependencies: Must correspond to `core_siblings_list`.
- Integration role: Provides broader topology boundary for scheduler/capability grouping tests.
- Risks: Misinterpreting this as only “same core” (name ambiguity) would over-collapse topology.
- Study notes: Mask indicates a 32-CPU domain spanning `0-15,32-47`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/core_siblings_list`
- Purpose: List form of the broader sibling mask.
- Important value: `0-15,32-47`.
- Dependencies: Must match `core_siblings` and package-level files.
- Integration role: Exercises range parsing and sparse-domain representation.
- Risks: Range parsing regressions (`0-15`) can drastically alter computed topology.
- Study notes: Domain equals package scope in this fixture, useful for alias/equivalence testing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/die_cpus`
- Purpose: Hex mask of CPUs in the same die as `cpu11`.
- Important value: `00000f00,00000f00`.
- Dependencies: Must align with `die_cpus_list` and `die_id`.
- Integration role: Enables die-level topology emission in vircaps conversion.
- Risks: Incorrect bitmask width handling may drop upper-half CPUs (e.g., CPU 40+).
- Study notes: Encodes 8 CPUs total (`8-11,40-43`) for die 3 in this package.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/die_cpus_list`
- Purpose: Readable die membership list for `cpu11`.
- Important value: `8-11,40-43`.
- Dependencies: Must match `die_cpus`.
- Integration role: Tests parser support for split ranges across lower and upper CPU-number blocks.
- Risks: Naive normalization might incorrectly merge/discard discontinuous ranges.
- Study notes: Good fixture for validating non-contiguous but symmetric SMT-aware die grouping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/die_id`
- Purpose: Die identifier for `cpu11`.
- Important value: `3`.
- Dependencies: Expected to be consistent with `die_cpus(_list)` domain.
- Integration role: Used in structured topology hierarchy (package -> die -> core/thread).
- Risks: If die IDs are interpreted globally instead of per-package, cross-socket confusion can occur.
- Study notes: Check whether generated XML preserves die granularity for AMD fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/package_cpus`
- Purpose: Hex mask for CPUs in the same physical package as `cpu11`.
- Important value: `0000ffff,0000ffff`.
- Dependencies: Must match `package_cpus_list`, `physical_package_id`.
- Integration role: Defines socket/package boundary in capabilities output.
- Risks: Incorrect package scope affects NUMA/scheduling capability interpretation downstream.
- Study notes: Equals `core_siblings` mask in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/package_cpus_list`
- Purpose: List representation of package membership.
- Important value: `0-15,32-47`.
- Dependencies: Consistency with `package_cpus`.
- Integration role: Exercises range parsing for socket-level grouping.
- Risks: Assumptions of contiguous CPU numbering per package are invalidated by this split layout.
- Study notes: Useful case for verifying sparse logical CPU maps inside one socket.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/physical_package_id`
- Purpose: Numeric socket/package ID for `cpu11`.
- Important value: `0`.
- Dependencies: Should align with package mask/list scope.
- Integration role: Primary package index used in emitted topology metadata.
- Risks: Hardcoded single-socket assumptions in consumers may pass here but fail multi-socket fixtures.
- Study notes: Combine with `package_cpus_list` to verify full package membership mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/ppin`
- Purpose: Processor Package Identification Number fixture value.
- Important value: `0x2b63d75919c4014`.
- Dependencies: Kernel exposure of `ppin` and parser handling of hex string format.
- Integration role: Tests whether optional hardware identifiers are read/ignored safely in conversion flows.
- Risks: Treating PPIN as always present or stable can cause portability/privacy issues.
- Study notes: Ensure code path is robust when PPIN is absent on other systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/thread_siblings`
- Purpose: Hex mask of SMT thread siblings for `cpu11`.
- Important value: `00000800,00000800`.
- Dependencies: Must match `thread_siblings_list`, often consistent with `core_cpus`.
- Integration role: Establishes thread topology for vCPU pinning/capabilities representation.
- Risks: SMT-off assumptions or single-bit-only logic can break when sibling count varies.
- Study notes: Two-thread pairing here is explicit via bits for CPUs 11 and 43.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/topology/thread_siblings_list`
- Purpose: List form of SMT sibling set.
- Important value: `11,43`.
- Dependencies: Paired with `thread_siblings` mask.
- Integration role: Validates list-based sibling parsing and conversion fidelity.
- Risks: If list/mask precedence rules are inconsistent, generated topology may be nondeterministic.
- Study notes: Critical cross-check anchor against `core_cpus_list` in this fixture.

