# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/thread_siblings_list

Source group: `group-030652-94873415dec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/cluster_cpus`
- Purpose: Fixture value for Linux `sysfs` topology mask of CPUs in the same cluster as `cpu24`.
- Important data: `0000,01000001` (hex cpumask format).
- Dependencies/integration: Consumed by libvirt `vircaps2xml` test inputs that emulate `/sys/devices/system/cpu/.../topology`.
- Risks: Hex mask parsing/bit-order mistakes can mis-detect cluster membership.
- Study notes: This mask aligns with the list file (`0,24`), so bits for CPUs 0 and 24 are set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/cluster_cpus_list`
- Purpose: Human-readable companion to `cluster_cpus`.
- Important data: `0,24`.
- Dependencies/integration: Should match decoded `cluster_cpus` mask exactly in test expectations.
- Risks: Mask/list divergence would indicate inconsistent fixture data.
- Study notes: Suggests `cpu24` shares a cluster with `cpu0`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/cluster_id`
- Purpose: Numeric cluster identifier for `cpu24`.
- Important data: `0`.
- Dependencies/integration: Parsed with other topology IDs when libvirt builds host CPU topology capabilities.
- Risks: If IDs and sibling masks disagree, topology reconstruction becomes ambiguous.
- Study notes: Single cluster ID in this view; no multi-cluster evidence in this file alone.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/core_cpus`
- Purpose: Mask for CPUs in the same core as `cpu24` (newer naming in Linux topology ABI).
- Important data: `0000,01000001`.
- Dependencies/integration: Cross-checks with `core_cpus_list` and `thread_siblings*` during parser validation.
- Risks: Confusing `core_cpus` with `core_siblings` (package-level legacy naming) can cause logic bugs.
- Study notes: Same mask as cluster/thread siblings here, indicating a 2-CPU core grouping in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/core_cpus_list`
- Purpose: List form of same-core CPUs.
- Important data: `0,24`.
- Dependencies/integration: Must remain consistent with `core_cpus`.
- Risks: Parsing list ranges vs explicit IDs is a common edge case elsewhere; here it is explicit IDs only.
- Study notes: Reinforces that logical CPUs 0 and 24 are thread-paired within one core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/core_id`
- Purpose: Core index for `cpu24`.
- Important data: `0`.
- Dependencies/integration: Used with package/die/cluster IDs to produce hierarchical topology.
- Risks: Duplicate core IDs across packages are valid only when paired with package context.
- Study notes: Core ID matches thread sibling pattern pointing to core “0” lineage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/core_siblings`
- Purpose: Legacy sysfs mask (historically package-level sibling set).
- Important data: `5555,55555555`.
- Dependencies/integration: Often equivalent to `package_cpus`; libvirt tests need compatibility with both names.
- Risks: Legacy/new attribute semantic confusion can regress capability parsing.
- Study notes: Hex `5` pattern means alternating bits; matches even CPU IDs listed in companion file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/core_siblings_list`
- Purpose: List representation for `core_siblings`.
- Important data: `0,2,4,...,46` (even CPUs only).
- Dependencies/integration: Should decode from `5555,55555555`.
- Risks: Any off-by-one in cpumask decode would show up as missing/shifted even IDs.
- Study notes: Fixture models a restricted sibling domain (even-numbered logical CPUs) for `cpu24`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/die_cpus`
- Purpose: Mask of CPUs in same die as `cpu24`.
- Important data: `5555,55555555`.
- Dependencies/integration: Parsed alongside `die_id`; compared with package-level sets in topology construction.
- Risks: If die/package masks collapse unintentionally, tests may miss real multi-die behavior bugs.
- Study notes: Same mask as `core_siblings`/`package_cpus` in this fixture slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/die_cpus_list`
- Purpose: List form of die-local CPUs.
- Important data: Even IDs `0..46`.
- Dependencies/integration: Mirrors `die_cpus` and provides parser-friendly text form.
- Risks: Divergence from mask would invalidate the fixture as a reliable oracle.
- Study notes: Indicates one die domain containing the same even-ID set used elsewhere.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/die_id`
- Purpose: Die identifier for `cpu24`.
- Important data: `0`.
- Dependencies/integration: Key for grouping CPUs by die in generated capabilities XML.
- Risks: Single-ID fixtures can under-test multi-die code paths.
- Study notes: No evidence of multiple dies in this provided subset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/package_cpus`
- Purpose: Mask of CPUs in same physical package/socket as `cpu24`.
- Important data: `5555,55555555`.
- Dependencies/integration: Modern companion to `core_siblings` legacy naming; both appear for compatibility.
- Risks: Parser precedence rules between legacy/new fields must be stable.
- Study notes: Identical to `core_siblings` and `die_cpus` here, implying collapsed domains in test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/package_cpus_list`
- Purpose: List representation of `package_cpus`.
- Important data: Even IDs `0..46`.
- Dependencies/integration: Used by tests that read list-form topology attributes.
- Risks: Inconsistent ordering/formatting could break strict text-based assertions.
- Study notes: Confirms package domain matches die/core_siblings domain in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/physical_package_id`
- Purpose: Socket/package ID for `cpu24`.
- Important data: `0`.
- Dependencies/integration: Anchors package grouping when transforming sysfs fixture into libvirt capabilities.
- Risks: If package ID and `package_cpus*` disagree, topology hierarchy becomes internally inconsistent.
- Study notes: Single package shown in this sample.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/thread_siblings`
- Purpose: Mask of SMT thread siblings for `cpu24`.
- Important data: `0000,01000001`.
- Dependencies/integration: Critical for mapping threads-per-core in capability generation and pinning logic tests.
- Risks: Wrong SMT sibling mapping can cause CPU pinning and scheduling regressions.
- Study notes: Same bitset as `core_cpus` and `cluster_cpus`, indicating two-thread core membership `{0,24}`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/topology/thread_siblings_list`
- Purpose: Human-readable SMT sibling list.
- Important data: `0,24`.
- Dependencies/integration: Verifies `thread_siblings` decode path and text parsing path produce identical sets.
- Risks: If list and mask disagree, tests may pass one parser path but fail another.
- Study notes: Most direct signal in this chunk that `cpu24` is hyperthread-paired with `cpu0`.

