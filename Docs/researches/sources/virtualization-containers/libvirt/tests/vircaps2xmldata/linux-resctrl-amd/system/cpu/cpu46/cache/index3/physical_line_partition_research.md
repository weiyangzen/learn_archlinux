# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/physical_line_partition

Source group: `group-030344-06828b7ed58d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/coherency_line_size`

- Purpose: Fixture value mirroring Linux sysfs cache attribute for CPU46 L3 cache line size.
- Important value/config: `64` bytes.
- Dependencies: Interpreted with `number_of_sets`, `ways_of_associativity`, `physical_line_partition`, and `size`.
- Integration role: Used by libvirt `vircaps2xml` test data to model host cache topology consistently.
- Risks: If mismatched with other cache fields, generated capabilities/XML may be internally inconsistent.
- Study notes: `64 * 16384 * 16 * 1 = 16,777,216 B` (`16384K`), so this aligns with the `size` fixture.

### `id`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/id`

- Purpose: Fixture for Linux cache `id` of this cache instance.
- Important value/config: `2`.
- Dependencies: Related to kernel cache indexing/identification semantics.
- Integration role: Helps preserve realistic per-cache identity in synthetic sysfs tree used by tests.
- Risks: Ambiguity across CPUs if IDs are inconsistent with other fixture directories.
- Study notes: Treat as opaque identifier unless test logic explicitly depends on ID ordering.

### `level`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/level`

- Purpose: Declares cache hierarchy level for this index.
- Important value/config: `3` (L3).
- Dependencies: Must align with `type=Unified` and large `size`.
- Integration role: Drives capability parsing that distinguishes L1/L2/L3 behavior.
- Risks: Wrong level can misclassify cache in generated XML and resctrl-related capability output.
- Study notes: `index3` here is directory naming; true hierarchy comes from `level`.

### `number_of_sets`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/number_of_sets`

- Purpose: Captures cache geometry (set count).
- Important value/config: `16384`.
- Dependencies: Combined with line size, ways, partition to derive total cache size.
- Integration role: Supports realistic topology data for parser/formatter tests.
- Risks: Geometry mismatch can expose/trigger parser assumptions or invalid size calculations.
- Study notes: Consistent with `size=16384K` given other geometry fields.

### `physical_line_partition`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/physical_line_partition`

- Purpose: Sysfs cache partition factor fixture.
- Important value/config: `1`.
- Dependencies: Part of size derivation formula with sets/ways/line size.
- Integration role: Keeps fixture faithful to kernel cacheinfo schema.
- Risks: Non-`1` values are rarer; parsers sometimes under-tested there.
- Study notes: Here it acts as neutral multiplier in capacity math.

### `shared_cpu_list`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/shared_cpu_list`

- Purpose: Human-readable CPU sharing mask for this L3 cache slice/domain.
- Important value/config: `12-15,44-47`.
- Dependencies: Should match `shared_cpu_map`.
- Integration role: Lets tests validate cache sharing topology across SMT/NUMA-like groupings.
- Risks: If list/map disagree, code paths choosing one representation may diverge.
- Study notes: Indicates 8 logical CPUs share this cache.

### `shared_cpu_map`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/shared_cpu_map`

- Purpose: Bitmask form of shared CPUs for this cache.
- Important value/config: `0000f000,0000f000`.
- Dependencies: Must correspond to `shared_cpu_list`.
- Integration role: Exercises parser handling of kernel-style CPU mask strings.
- Risks: Endianness/word-splitting assumptions can cause subtle topology bugs.
- Study notes: Encodes same sharing domain as `12-15,44-47` in mask representation.

### `size`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/size`

- Purpose: Declares total cache capacity.
- Important value/config: `16384K` (16 MiB).
- Dependencies: Should be consistent with geometry fields (`line`, `sets`, `ways`, `partition`).
- Integration role: Key exported attribute for capability XML generation/verification.
- Risks: Unit parsing (`K`) bugs or decimal/binary confusion in consumers.
- Study notes: Matches computed capacity from other fixture attributes.

### `type`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/type`

- Purpose: Cache function classification.
- Important value/config: `Unified`.
- Dependencies: Interacts with `level` and size when mapping cache descriptors.
- Integration role: Affects how libvirt reports cache capabilities (data/instruction/unified).
- Risks: Mis-typed value can alter guest-facing capability semantics.
- Study notes: Typical for L3 on many x86 systems.

### `uevent`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/uevent`

- Purpose: Placeholder for sysfs `uevent` content in fixture tree.
- Important value/config: empty file.
- Dependencies: None obvious unless parser scans all files blindly.
- Integration role: Improves realism of mocked sysfs directory layout.
- Risks: Consumers that assume non-empty `uevent` could fail if not robust.
- Study notes: Empty here likely intentional; test focuses on cacheinfo, not hotplug metadata.

### `ways_of_associativity`
**File:** `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index3/ways_of_associativity`

- Purpose: Cache associativity fixture value.
- Important value/config: `16`.
- Dependencies: Used with sets/line/partition for total size consistency checks.
- Integration role: Represents realistic L3 geometry for AMD resctrl/caps test scenario.
- Risks: If changed without updating `size`, fixture validity degrades.
- Study notes: 16-way associativity is consistent with provided 16 MiB unified L3 profile.

