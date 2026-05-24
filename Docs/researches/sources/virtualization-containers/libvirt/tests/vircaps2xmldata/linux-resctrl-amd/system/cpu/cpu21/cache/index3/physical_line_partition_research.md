# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/physical_line_partition

Source group: `group-030155-4f8f76c4e34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/coherency_line_size`
- Purpose: Fixture value mirroring Linux sysfs cache metadata for CPU21 `index3` in a libvirt capability-conversion test dataset.
- Important symbol/config: `64` (bytes per cache coherency line).
- Dependencies: Kernel/sysfs cache reporting format expected by libvirt test parsers.
- Integration role: Contributes to reconstructed cache geometry during `vircaps2xml` test input ingestion.
- Risks/study notes: Unit assumptions matter; parser must treat this as numeric bytes, not KiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/id`
- Purpose: Cache instance identifier fixture for this cache index.
- Important symbol/config: `12` (cache ID as exposed by sysfs).
- Dependencies: Stable interpretation of sysfs `id` semantics across kernels.
- Integration role: Helps correlate shared cache objects across CPUs in topology reconstruction.
- Risks/study notes: ID is platform-specific; tests should avoid overgeneralizing absolute ID values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/level`
- Purpose: Encodes cache hierarchy level for this cache entry.
- Important symbol/config: `3` (L3).
- Dependencies: Sysfs level numbering conventions.
- Integration role: Drives hierarchy mapping in generated capabilities XML.
- Risks/study notes: Misread level breaks cache topology and resctrl-related capability interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/number_of_sets`
- Purpose: Provides set count for cache geometry.
- Important symbol/config: `16384` sets.
- Dependencies: Parser combining sets with line size and associativity.
- Integration role: Used to validate/derive effective cache size consistency.
- Risks/study notes: Large integer parsing must be robust; geometry cross-checks can detect fixture drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/physical_line_partition`
- Purpose: Records physical line partition factor from sysfs.
- Important symbol/config: `1`.
- Dependencies: Kernel exposure of partition metric.
- Integration role: Part of complete cache attribute set consumed by capability logic.
- Risks/study notes: Often constant but still semantically relevant in size/partition calculations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU-sharing mask for this cache.
- Important symbol/config: `20-23,52-55`.
- Dependencies: CPU-list parser compatible with Linux range syntax.
- Integration role: Defines which logical CPUs share this L3, crucial for NUMA/cache topology modeling.
- Risks/study notes: Range parsing bugs are high impact; list should align with `shared_cpu_map`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/shared_cpu_map`
- Purpose: Bitmask form of sharing relation for the same cache.
- Important symbol/config: `00f00000,00f00000`.
- Dependencies: Hex mask parsing and endian/word-order handling.
- Integration role: Machine-friendly companion to `shared_cpu_list` for topology verification.
- Risks/study notes: Mask/list mismatch is a key validation target; parser must handle comma-separated segments.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/size`
- Purpose: Cache capacity fixture for this cache level.
- Important symbol/config: `16384K` (16 MiB nominal).
- Dependencies: String-to-size parsing with `K` suffix handling.
- Integration role: Core capacity attribute in produced capabilities data.
- Risks/study notes: Binary-vs-decimal interpretation and suffix parsing can cause subtle test regressions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/type`
- Purpose: Identifies cache type category.
- Important symbol/config: `Unified`.
- Dependencies: Enum/string mapping in libvirt parsing logic.
- Integration role: Affects how instruction/data cache distinctions are represented in output XML.
- Risks/study notes: Case/keyword normalization should be explicit to avoid brittle comparisons.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/uevent`
- Purpose: Placeholder for uevent metadata file in sysfs snapshot.
- Important symbol/config: Empty content.
- Dependencies: Reader behavior for optional/empty sysfs files.
- Integration role: Ensures test coverage includes empty-node handling paths.
- Risks/study notes: Must not treat empty as missing/error unless code explicitly requires non-empty content.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index3/ways_of_associativity`
- Purpose: Associativity fixture for cache geometry.
- Important symbol/config: `16` ways.
- Dependencies: Numeric parsing and geometry consistency checks.
- Integration role: Along with sets and line size, defines full cache structure used by capability generation.
- Risks/study notes: Good sanity check: `16384 sets * 64B * 16 ways = 16 MiB`, matching `size`.

