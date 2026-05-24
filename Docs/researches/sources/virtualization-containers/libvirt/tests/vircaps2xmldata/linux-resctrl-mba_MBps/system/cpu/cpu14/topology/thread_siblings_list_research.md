# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/thread_siblings_list

Source group: `group-030575-1d7bbe270158`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/cluster_cpus`
- Purpose: Fixture for `/sys/devices/system/cpu/cpu14/topology/cluster_cpus` in a libvirt capability test dataset.
- Important symbols/configuration: `0040,00004000` is a CPU bitmap string (hex mask format used by kernel topology files).
- Dependencies: Must align with `cluster_cpus_list`, `cluster_id`, and other topology masks in the same synthetic sysfs tree.
- Integration role: Used by vircaps parsing tests to validate mask-based cluster membership handling.
- Risks: Bit ordering/segment formatting (`xxxx,xxxxxxxx`) is easy to misread; mismatch with list form would break parser expectations.
- Study notes: This mask matches a 2-CPU cluster pairing for logical CPU 14 (paired with 38 in sibling files).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/cluster_cpus_list`
- Purpose: List-format companion to `cluster_cpus`.
- Important symbols/configuration: `14,38` explicitly enumerates CPUs in the cluster.
- Dependencies: Should be equivalent to the bitmap in `cluster_cpus`.
- Integration role: Lets tests exercise list parsing (not only hex mask parsing).
- Risks: Any divergence from bitmap form can create ambiguous expected behavior.
- Study notes: Indicates CPU14 shares its cluster with CPU38.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/cluster_id`
- Purpose: Fixture for cluster identifier of CPU14.
- Important symbols/configuration: `18`.
- Dependencies: Interpreted together with `cluster_cpus*`; ID is topology metadata, not membership by itself.
- Integration role: Helps validate that vircaps emits/uses cluster-level IDs correctly when present.
- Risks: Cluster ID numbering is platform/kernel dependent; tests relying on exact value are environment-specific by design.
- Study notes: Non-zero ID suggests multiple cluster domains in the captured topology model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/core_cpus`
- Purpose: Fixture for core membership mask of CPU14.
- Important symbols/configuration: `0040,00004000`.
- Dependencies: Must match `core_cpus_list`, `core_id`, and `thread_siblings*`.
- Integration role: Drives validation of core/thread topology extraction.
- Risks: Easy confusion between `core_cpus` and `thread_siblings` since values match here.
- Study notes: Same two-CPU pairing implies 2 hardware threads per core in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/core_cpus_list`
- Purpose: List-format core membership for CPU14.
- Important symbols/configuration: `14,38`.
- Dependencies: Equivalent to `core_cpus` mask.
- Integration role: Secondary parse path for core topology in tests.
- Risks: Parser differences between CSV-like ranges/lists and bitmasks can cause subtle regressions.
- Study notes: Core for CPU14 is represented as exactly two logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/core_id`
- Purpose: Core index for CPU14.
- Important symbols/configuration: `9`.
- Dependencies: Should be consistent with sibling CPUs that share the same physical core.
- Integration role: Used when translating Linux topology into libvirt CPU topology/capabilities structures.
- Risks: ID semantics are local to package/die context; treating as global may be incorrect.
- Study notes: With even-only CPU numbering in this fixture, core IDs may not map 1:1 to simple `cpu/2` assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/core_siblings`
- Purpose: Package-level sibling mask for CPU14 (legacy-named kernel file).
- Important symbols/configuration: `5555,55555555` bitmap pattern.
- Dependencies: Must align with `core_siblings_list`, `die_cpus*`, and `package_cpus*` in this dataset.
- Integration role: Validates parsing of broader sibling domains beyond per-core threads.
- Risks: `core_siblings` name is historically confusing; it usually reflects shared package scope, not just same core.
- Study notes: Mask pattern corresponds to even-numbered CPUs from 0 through 46 in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/core_siblings_list`
- Purpose: List-format companion for `core_siblings`.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Should be bitmap-equivalent to `core_siblings`.
- Integration role: Ensures vircaps test coverage for large sibling sets in list form.
- Risks: Long explicit lists are brittle when topology fixtures are edited.
- Study notes: Shows CPU14 belongs to a package/die domain containing all even logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/die_cpus`
- Purpose: Die-level CPU membership mask for CPU14.
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Must match `die_cpus_list` and be coherent with `die_id`.
- Integration role: Supports testing of die-aware topology reporting.
- Risks: On some kernels/hardware die files may differ from package scope; tests assuming equality can be non-portable.
- Study notes: Here die scope equals package/core_siblings scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/die_cpus_list`
- Purpose: List-format die membership for CPU14.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Must correspond to `die_cpus`.
- Integration role: Alternate input form for die topology parser validation.
- Risks: Redundant representations can drift if one file is updated without the other.
- Study notes: Confirms a single large die domain in this fixture slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/die_id`
- Purpose: Die identifier for CPU14.
- Important symbols/configuration: `0`.
- Dependencies: Interpreted with `die_cpus*`; ID defines which die the CPU belongs to.
- Integration role: Allows tests to verify die ID extraction and serialization.
- Risks: Some environments omit/virtualize die IDs; parser must tolerate missing or different values.
- Study notes: Single-die numbering in this package context (at least for represented CPUs).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/package_cpus`
- Purpose: Physical package membership mask for CPU14.
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Must match `package_cpus_list` and `physical_package_id`.
- Integration role: Core input for socket/package topology in vircaps tests.
- Risks: Package/domain masks are architecture-specific; wrong assumptions can break cross-platform handling.
- Study notes: Same scope as `die_cpus` and `core_siblings` in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/package_cpus_list`
- Purpose: List-format package membership.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Must be equivalent to `package_cpus`.
- Integration role: Confirms parser consistency between list and mask representations for socket scope.
- Risks: Manual list maintenance errors are common in synthetic fixtures.
- Study notes: Indicates one represented package containing even-numbered logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/physical_package_id`
- Purpose: Socket/package ID for CPU14.
- Important symbols/configuration: `0`.
- Dependencies: Used with `package_cpus*` to map CPU14 into package topology.
- Integration role: Tested by capability-generation logic that reports sockets.
- Risks: Treating IDs as globally stable across systems is unsafe; fixture-specific only.
- Study notes: CPU14 is in package 0 in this captured topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/thread_siblings`
- Purpose: SMT thread sibling mask for CPU14.
- Important symbols/configuration: `0040,00004000`.
- Dependencies: Should match `thread_siblings_list`; typically equals `core_cpus` on SMT systems.
- Integration role: Validates thread-level topology parsing used for vCPU pinning/capability representation.
- Risks: Systems without SMT or with asymmetric topology can produce different semantics; parser must not over-assume.
- Study notes: Confirms one sibling thread pair for CPU14.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/topology/thread_siblings_list`
- Purpose: List-format SMT siblings for CPU14.
- Important symbols/configuration: `14,38`.
- Dependencies: Equivalent to `thread_siblings`.
- Integration role: Ensures list-based sibling parsing path is covered.
- Risks: Inconsistent sibling ordering could affect fragile string-based comparisons in tests.
- Study notes: CPU14 and CPU38 are hyperthreads of the same core in this fixture model.

