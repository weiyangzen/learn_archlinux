# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu64/topology/thread_siblings_list

Source group: `group-031383-6ef9e323f3f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu64/topology/core_id`
- **Purpose:** Sysfs fixture value for `/sys/devices/system/cpu/cpu64/topology/core_id` in the `subcores1` PPC64 host-topology test.
- **Important symbols/config:** Read by `virHostCPUGetCore()` (`src/util/virhostcpu.c`) via `virFileReadValueUint(.../core_id)`.
- **Dependencies:** Interpreted together with CPU present/online maps and socket mapping in `virHostCPUParseNode()`.
- **Integration role:** Feeds per-socket core bitmaps; unique `core_id` values determine computed `Cores:` in host capability output (`linux-ppc64-subcores1.expected`).
- **Risks:** Non-numeric/missing-corrupt data can fail topology parsing; high/sparse IDs (e.g., `224`) stress bitmap expansion paths.
- **Study notes:** In this fixture set, `core_id` is intentionally not equal to CPU index, helping test non-trivial POWER topology mapping.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu64/topology/core_siblings_list`
- **Purpose:** Sysfs realism fixture for `/sys/devices/system/cpu/cpu64/topology/core_siblings_list` (`40,48,56,64,72`).
- **Important symbols/config:** No direct consumer found in libvirt source/test parsing paths for this dataset (no `core_siblings_list` read in current `virhostcpu.c`).
- **Dependencies:** Semantically tied to package/core affinity in kernel topology files, but not used by current libvirt host-CPU topology logic here.
- **Integration role:** Acts as completeness/context data in the mock sysfs tree rather than an active input.
- **Risks:** Can drift from actually consumed files without breaking tests, which may hide fixture inconsistency until future code starts reading it.
- **Study notes:** Differs from `thread_siblings_list`; this is broader affinity, while libvirt’s current thread count logic uses `thread_siblings_list`.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu64/topology/physical_package_id`
- **Purpose:** Sysfs fixture value for `/sys/devices/system/cpu/cpu64/topology/physical_package_id` (`1`).
- **Important symbols/config:** Read by `virHostCPUGetSocket()`; missing/`-1` is normalized to socket `0`.
- **Dependencies:** Used with online CPU scan and internal socket-ID remapping hash in `virHostCPUParseNode()`.
- **Integration role:** Drives socket grouping and `Sockets:` calculation in host topology/capability generation.
- **Risks:** Inconsistent package IDs across related CPUs can distort socket/core aggregation; parse/read failures abort host topology detection.
- **Study notes:** Non-zero package ID is useful to verify libvirt’s normalization/remapping does not assume socket numbering starts at zero.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu64/topology/thread_siblings_list`
- **Purpose:** Sysfs fixture for `/sys/devices/system/cpu/cpu64/topology/thread_siblings_list` with singleton `64`.
- **Important symbols/config:** Read by `virHostCPUGetSiblingsList()` and counted by `virHostCPUCountThreadSiblings()`.
- **Dependencies:** Combined with POWER subcore handling (`threads_per_subcore`) in `virHostCPUParseNode()`; if subcores are valid, counted siblings are multiplied.
- **Integration role:** Primary input for thread-topology detection (`Threads:` field) in host CPU summary/capabilities.
- **Risks:** Bad bitmap format returns no sibling map and can fail parsing; missing file falls back to self-only sibling, potentially masking data loss.
- **Study notes:** Singleton sibling list models “only primary thread online” behavior used in POWER subcore scenarios; final expected thread count can still be >1 via subcore multiplier logic.

