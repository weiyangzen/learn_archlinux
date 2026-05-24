# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/thread_siblings_list

Source group: `group-030254-29dded2e582c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/cluster_cpus`
- Purpose: Bitmap-form CPU cluster membership for logical CPU 34 in a sysfs-fixture test tree.
- Important value: `00000004,00000004` (matches CPUs `2,34`).
- Dependencies: Linux topology bitmap format; should align with `cluster_cpus_list`.
- Integration role: Input for libvirt capability parsing tests that consume kernel-like topology files.
- Risks/study notes: Must stay consistent with list form; parser bugs can appear if bitmap width/chunk ordering is misread.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/cluster_cpus_list`
- Purpose: Human-readable cluster membership list for CPU 34.
- Important value: `2,34`.
- Dependencies: Paired with `cluster_cpus` bitmap.
- Integration role: Cross-check path used by codepaths preferring `_list` over bitmap.
- Risks/study notes: Inconsistency with bitmap would invalidate fixture realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/cluster_id`
- Purpose: Cluster identifier for CPU 34.
- Important value: `65535` (commonly a sentinel/“no valid cluster id” style value).
- Dependencies: Kernel topology semantics for `cluster_id`.
- Integration role: Exercises parser handling of non-standard/max cluster ID values.
- Risks/study notes: Code assuming small/contiguous cluster IDs may mis-handle this.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/core_cpus`
- Purpose: Bitmap-form core membership for CPU 34.
- Important value: `00000004,00000004` (same pair as thread siblings here).
- Dependencies: Must match `core_cpus_list`.
- Integration role: Validates core-level grouping parsing.
- Risks/study notes: Easy to confuse with package/die scope if masks are not interpreted correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/core_cpus_list`
- Purpose: List-form core membership.
- Important value: `2,34`.
- Dependencies: Consistency with `core_cpus`, `core_id`, and thread-sibling data.
- Integration role: Supports tests that read list ABI files.
- Risks/study notes: Indicates SMT pairing across CPU IDs 2 and 34 in this fixture layout.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/core_id`
- Purpose: Core index for CPU 34.
- Important value: `2`.
- Dependencies: Should align with `core_cpus_list` membership pattern.
- Integration role: Used to map logical CPUs to core numbering in capability XML generation.
- Risks/study notes: Duplicate/shifted IDs across fixture CPUs would affect topology reconstruction.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/core_siblings`
- Purpose: Bitmap of all CPUs in the same package/socket domain.
- Important value: `0000ffff,0000ffff`.
- Dependencies: Must match `core_siblings_list`.
- Integration role: Provides higher-level sibling scope for NUMA/package topology parsing.
- Risks/study notes: Broad mask scope differs from core/thread masks; parser must respect file meaning, not just mask shape.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/core_siblings_list`
- Purpose: List-form package-level sibling CPUs.
- Important value: `0-15,32-47`.
- Dependencies: Paired with `core_siblings` bitmap.
- Integration role: Tests range parsing (`a-b,c-d`) and discontiguous CPU ID sets.
- Risks/study notes: Range parsing errors can silently distort package topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/die_cpus`
- Purpose: Bitmap of CPUs in same die as CPU 34.
- Important value: `0000000f,0000000f`.
- Dependencies: Must align with `die_cpus_list`.
- Integration role: Exercises die-level topology extraction.
- Risks/study notes: Die scope is narrower than package scope; wrong hierarchy handling can collapse levels.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/die_cpus_list`
- Purpose: List-form die membership.
- Important value: `0-3,32-35`.
- Dependencies: Consistency with `die_cpus` and `die_id`.
- Integration role: Validates die grouping and range decoding in parser/test output.
- Risks/study notes: Discontiguous numbering suggests multi-node logical indexing; assumptions of contiguous IDs are risky.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/die_id`
- Purpose: Die index of CPU 34.
- Important value: `0`.
- Dependencies: Interpreted together with `physical_package_id` and die membership files.
- Integration role: Anchor value for die-level XML topology nodes.
- Risks/study notes: If multiple dies exist elsewhere in fixture, ID collisions/ordering matter.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/package_cpus`
- Purpose: Bitmap of all CPUs in the same physical package.
- Important value: `0000ffff,0000ffff`.
- Dependencies: Must match `package_cpus_list`.
- Integration role: Package boundary input for capability generation.
- Risks/study notes: Same mask as `core_siblings` here; code must still treat sources semantically, not as aliases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/package_cpus_list`
- Purpose: List-form package CPU set.
- Important value: `0-15,32-47`.
- Dependencies: Paired with `package_cpus`.
- Integration role: Confirms package-level set parsing with ranged/disjoint notation.
- Risks/study notes: Any mismatch with sibling/package files can cause inconsistent topology trees.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/physical_package_id`
- Purpose: Physical socket/package ID for CPU 34.
- Important value: `0`.
- Dependencies: Interacts with `package_cpus*` for package grouping logic.
- Integration role: Used by libvirt to place CPUs under correct package in generated capabilities.
- Risks/study notes: Hardcoded single-package fixture may not expose multi-socket edge cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/ppin`
- Purpose: Processor Package Identifier value exposed by sysfs.
- Important value: `0x2b63d75919c4014`.
- Dependencies: Kernel support for PPIN exposure; parser may treat as opaque string/hex.
- Integration role: Allows tests to cover optional package-identity attributes.
- Risks/study notes: Sensitive/host-specific in real systems; fixtures should remain synthetic/stable.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/thread_siblings`
- Purpose: Bitmap of thread siblings (SMT peers) for CPU 34.
- Important value: `00000004,00000004`.
- Dependencies: Must match `thread_siblings_list`; related to `core_cpus*`.
- Integration role: Tests SMT topology parsing and thread-to-core mapping.
- Risks/study notes: If SMT is disabled/assumed differently in code, this pairing can be misinterpreted.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu34/topology/thread_siblings_list`
- Purpose: List-form SMT sibling set.
- Important value: `2,34`.
- Dependencies: Consistent with `thread_siblings` bitmap.
- Integration role: Verifies list-based SMT parsing path.
- Risks/study notes: Clear signal that CPU 34’s sibling is CPU 2; useful checkpoint when validating reconstructed topology.

