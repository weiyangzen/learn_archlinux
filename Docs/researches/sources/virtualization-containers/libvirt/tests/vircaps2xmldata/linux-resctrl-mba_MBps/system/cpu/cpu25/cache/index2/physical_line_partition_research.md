# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/physical_line_partition

Source group: `group-030657-4081fe5fcdde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/coherency_line_size`
- **Purpose:** Provides cache line size for this cache index entry in the sysfs test fixture.
- **Important value:** `64` (bytes), a key cache geometry parameter.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Feeds libvirt’s cache topology parsing for capability XML generation.
- **Risks:** Unit assumptions (bytes) must stay consistent with parser expectations.
- **Study note:** With current geometry, this participates in the 2 MiB size check.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/id`
- **Purpose:** Kernel cache ID for this cache object.
- **Important value:** `71`, used as a stable identifier in cacheinfo.
- **Dependencies:** Meaningful only alongside other cache entries on the host snapshot.
- **Integration role:** Helps distinguish/shared-cache grouping in parsed topology.
- **Risks:** Tests may become brittle if logic incorrectly assumes ID ordering/contiguity.
- **Study note:** Treat as opaque identifier, not a semantic level/type marker.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies:** Cross-checked with `type`, `size`, and sharing fields.
- **Integration role:** Impacts how libvirt emits cache hierarchy in capabilities XML.
- **Risks:** Misclassification of level changes topology interpretation.
- **Study note:** Confirms this index is not LLC (typically higher level).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/number_of_sets`
- **Purpose:** Cache geometry: set count.
- **Important value:** `2048`.
- **Dependencies:** Combines with line size, associativity, partition to derive total size.
- **Integration role:** Enables consistency validation of reported `size`.
- **Risks:** Parser bugs if arithmetic/overflow/unit conversion is wrong.
- **Study note:** `64 * 2048 * 16 * 1 = 2,097,152 bytes` (matches 2048K).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor in cache size geometry.
- **Important value:** `1`.
- **Dependencies:** Multiplier in cache capacity formula.
- **Integration role:** Needed for exact geometry-derived size validation.
- **Risks:** Often overlooked because value is frequently `1`; parser must still honor it.
- **Study note:** Neutral multiplier here, but still semantically part of ABI.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `1,25`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Drives cache-sharing topology (which CPUs share this L2).
- **Risks:** List/map mismatch can cause incorrect cache domain modeling.
- **Study note:** Two-CPU sharing suggests a paired execution context (commonly SMT siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0000,02000002`.
- **Dependencies:** Binary equivalent of `shared_cpu_list`.
- **Integration role:** Machine-friendly source for affinity/topology parsers.
- **Risks:** Endianness/word-splitting mistakes when decoding cpumasks.
- **Study note:** Useful for testing parser correctness against list representation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/size`
- **Purpose:** Reported cache capacity string from sysfs.
- **Important value:** `2048K` (2 MiB).
- **Dependencies:** Should match derived geometry from sets/ways/line/partition.
- **Integration role:** Directly serialized or normalized in capability output.
- **Risks:** `K` suffix parsing differences (KiB vs KB assumptions).
- **Study note:** Consistent with computed 2,097,152 bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/type`
- **Purpose:** Cache functional type.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted with `level` to classify L2 behavior.
- **Integration role:** Affects emitted cache type metadata in XML capabilities.
- **Risks:** Incorrect type mapping can break guest/host cache feature reasoning.
- **Study note:** Unified means both instruction and data share this cache level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/uevent`
- **Purpose:** Optional sysfs uevent payload file for this node.
- **Important value:** Empty content.
- **Dependencies:** None for core cache geometry/topology parsing.
- **Integration role:** Acts as a fixture edge case: parser should tolerate empty file.
- **Risks:** Code that assumes non-empty metadata may fail.
- **Study note:** Good sentinel for robust file-reading logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity field.
- **Important value:** `16` ways.
- **Dependencies:** Participates in derived size calculation.
- **Integration role:** Contributes to detailed cache characterization in capabilities.
- **Risks:** Misread as string/int or mishandled special values on other systems.
- **Study note:** Together with sets and line size, confirms a typical 2 MiB L2 geometry.

