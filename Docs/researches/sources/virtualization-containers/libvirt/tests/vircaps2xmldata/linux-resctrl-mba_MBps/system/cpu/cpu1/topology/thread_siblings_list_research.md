# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/topology/thread_siblings_list

Source group: `group-030540-3e158453ad27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu1/topology/cluster_cpus`
- Purpose: Hex CPU mask for CPUs in `cpu1`’s cluster.
- Important symbols/configuration: `0000,02000002` (bitmap form; matches CPUs 1 and 25).
- Dependencies/integration role: Linux sysfs topology fixture consumed by libvirt `vircaps2xml` test input parsing.
- Risks/study notes: Mask parsing must preserve comma-separated 32-bit chunks and bit order; should match `cluster_cpus_list`.

### FILE: `.../cpu1/topology/cluster_cpus_list`
- Purpose: Human-readable CPU list for the same cluster scope.
- Important symbols/configuration: `1,25`.
- Dependencies/integration role: Cross-check companion to `cluster_cpus` in fixture validation.
- Risks/study notes: Any mismatch with mask form indicates fixture corruption or parser bug.

### FILE: `.../cpu1/topology/cluster_id`
- Purpose: Numeric cluster identifier for `cpu1`.
- Important symbols/configuration: `142`.
- Dependencies/integration role: Used with cluster CPU membership files to build hierarchical topology in tests.
- Risks/study notes: ID is platform-specific and non-sequential; tests should not assume small/contiguous IDs.

### FILE: `.../cpu1/topology/core_cpus`
- Purpose: Hex mask of CPUs in the same core as `cpu1`.
- Important symbols/configuration: `0000,02000002` (same pair as cluster/thread siblings here).
- Dependencies/integration role: Feeds SMT/core grouping logic in capability extraction tests.
- Risks/study notes: Core mask equality with thread siblings implies 2-thread core model for this CPU.

### FILE: `.../cpu1/topology/core_cpus_list`
- Purpose: List form of same-core CPUs.
- Important symbols/configuration: `1,25`.
- Dependencies/integration role: Readability/consistency counterpart to `core_cpus`.
- Risks/study notes: Verify parser treats comma-separated single CPUs (not ranges) correctly.

### FILE: `.../cpu1/topology/core_id`
- Purpose: Core index for `cpu1`.
- Important symbols/configuration: `7`.
- Dependencies/integration role: Combined with package/die IDs to reconstruct socket/die/core/thread tree.
- Risks/study notes: Core ID reuse across packages is common; do not treat as globally unique.

### FILE: `.../cpu1/topology/core_siblings`
- Purpose: Hex mask for CPUs sharing the same package/socket as `cpu1`.
- Important symbols/configuration: `aaaa,aaaaaaaa` (alternating-bit pattern).
- Dependencies/integration role: Drives socket-level grouping in libvirt host CPU topology parsing.
- Risks/study notes: Pattern suggests odd-numbered logical CPUs; parser must handle wide masks reliably.

### FILE: `.../cpu1/topology/core_siblings_list`
- Purpose: List form of package siblings.
- Important symbols/configuration: `1,3,5,...,47` (odd CPUs only).
- Dependencies/integration role: Validates `core_siblings` decoding path.
- Risks/study notes: Large explicit list stresses list tokenizer and ordering assumptions.

### FILE: `.../cpu1/topology/die_cpus`
- Purpose: Hex mask for CPUs in same die as `cpu1`.
- Important symbols/configuration: `aaaa,aaaaaaaa`.
- Dependencies/integration role: Input for die-level topology support in capability conversion tests.
- Risks/study notes: Same mask as package/core siblings here implies single-die package in fixture scope.

### FILE: `.../cpu1/topology/die_cpus_list`
- Purpose: List-form die membership.
- Important symbols/configuration: `1,3,5,...,47`.
- Dependencies/integration role: Companion to `die_cpus` for mask/list parity checks.
- Risks/study notes: Confirms die granularity does not reduce CPU set vs package in this dataset.

### FILE: `.../cpu1/topology/die_id`
- Purpose: Die identifier for `cpu1`.
- Important symbols/configuration: `1`.
- Dependencies/integration role: Used with `die_cpus*` and package ID for hierarchy assembly.
- Risks/study notes: Tests should allow die IDs to start at non-zero.

### FILE: `.../cpu1/topology/package_cpus`
- Purpose: Hex mask of all CPUs in `cpu1`’s physical package.
- Important symbols/configuration: `aaaa,aaaaaaaa`.
- Dependencies/integration role: Socket/package topology source in vircaps test fixture.
- Risks/study notes: Equality with die/core siblings in this fixture may hide edge cases with multi-die packages.

### FILE: `.../cpu1/topology/package_cpus_list`
- Purpose: List-form package membership.
- Important symbols/configuration: `1,3,5,...,47`.
- Dependencies/integration role: Sanity pair for `package_cpus`.
- Risks/study notes: Ensure parser accepts long comma lists without range compression.

### FILE: `.../cpu1/topology/physical_package_id`
- Purpose: Physical socket/package ID.
- Important symbols/configuration: `1`.
- Dependencies/integration role: Primary socket key for grouping cores/threads in host capabilities.
- Risks/study notes: Package ID may be sparse across systems; avoid assumptions of `0`-based only.

### FILE: `.../cpu1/topology/thread_siblings`
- Purpose: Hex mask of SMT thread siblings for `cpu1`.
- Important symbols/configuration: `0000,02000002`.
- Dependencies/integration role: Critical for SMT detection and thread pairing in libvirt CPU model generation.
- Risks/study notes: Must match `thread_siblings_list`; incorrect bit interpretation can invert sibling mapping.

### FILE: `.../cpu1/topology/thread_siblings_list`
- Purpose: List-form SMT sibling set.
- Important symbols/configuration: `1,25`.
- Dependencies/integration role: Readable SMT pair used to validate mask decoding in tests.
- Risks/study notes: Indicates two-thread sibling pair with wide CPU index gap; good case for non-contiguous CPU numbering handling.

