# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/physical_line_partition

Source group: `group-030413-0392f5be23b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/coherency_line_size`
- Purpose: Fixture value for Linux sysfs cache metadata used by libvirt `vircaps2xml` test input.
- Important symbol/config: `64` bytes cache line size.
- Dependencies/integration: Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` when reconstructing cache geometry.
- Risks: If parser assumes non-64-byte lines across architectures, test portability could break.
- Study notes: Typical x86 cache line size; validates expected unit handling (bytes, not KB).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/id`
- Purpose: Cache instance identifier in sysfs fixture.
- Important symbol/config: `51` (cache ID).
- Dependencies/integration: Used to distinguish cache objects when multiple CPUs/indices are aggregated.
- Risks: Treating this as globally stable across hosts is unsafe; IDs are topology-dependent.
- Study notes: In tests, this should be treated as data to preserve, not semantically normalized.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/level`
- Purpose: Declares cache hierarchy level for this cache index.
- Important symbol/config: `2` (L2 cache).
- Dependencies/integration: Drives mapping into capability XML cache-level fields.
- Risks: Mislabeling level changes topology interpretation and may affect resctrl-related expectations.
- Study notes: `index2` here is file-index naming; actual hierarchy is defined by `level`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/number_of_sets`
- Purpose: Cache geometry input for test fixture.
- Important symbol/config: `2048` sets.
- Dependencies/integration: Combined with line size, associativity, and partition to compute total cache size.
- Risks: Parser integer/overflow bugs if assumptions are hardcoded for smaller values.
- Study notes: Cross-check: `2048 * 8 * 64 * 1 = 1,048,576` bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/physical_line_partition`
- Purpose: Sysfs cache geometry field in fixture.
- Important symbol/config: `1` physical line partition.
- Dependencies/integration: Multiplier in cache size calculation logic.
- Risks: Some codepaths ignore this field; that can silently miscompute size on non-`1` systems.
- Study notes: Here it is neutral (`1`), so computed size should match other fields directly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/shared_cpu_list`
- Purpose: Defines CPUs sharing this cache for topology/resctrl modeling.
- Important symbol/config: `23,55`.
- Dependencies/integration: Must align with `shared_cpu_map`; used when building shared-cache relationships.
- Risks: Incorrect parsing of comma/range formats can corrupt sibling mapping.
- Study notes: Indicates this L2 is shared by two logical CPUs (likely SMT pair).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/shared_cpu_map`
- Purpose: Bitmask form of shared CPU topology in fixture.
- Important symbol/config: `00800000,00800000`.
- Dependencies/integration: Alternative representation of `shared_cpu_list`; parser should keep both consistent.
- Risks: Endianness/segment-order parsing mistakes are common in CPU map handling.
- Study notes: Useful to verify map/list round-trip behavior in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/size`
- Purpose: Human-readable cache size field in fixture.
- Important symbol/config: `1024K`.
- Dependencies/integration: Should match geometry-derived size and feed XML cache size output.
- Risks: Unit parsing (`K` vs bytes) can cause off-by-1024 errors.
- Study notes: Consistent with derived size from sets/ways/line/partition (= 1 MiB).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/type`
- Purpose: Cache type classification for capability conversion.
- Important symbol/config: `Unified`.
- Dependencies/integration: Affects XML cache type tags and policy interpretation.
- Risks: Enum/string mapping bugs (`Unified`/`Data`/`Instruction`) can alter guest capability output.
- Study notes: Unified L2 is common on AMD/x86 topologies.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/uevent`
- Purpose: Placeholder for sysfs `uevent` content in fixture.
- Important symbol/config: Empty file.
- Dependencies/integration: Confirms parser/test path tolerates absent optional metadata.
- Risks: Code that assumes non-empty `uevent` may fail unexpectedly.
- Study notes: Good negative/empty-input coverage signal.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu55/cache/index2/ways_of_associativity`
- Purpose: Cache associativity parameter in fixture.
- Important symbol/config: `8` ways.
- Dependencies/integration: Used with sets/line/partition for geometry validation and XML generation.
- Risks: Parsing as string without numeric normalization can break computed checks.
- Study notes: Matches `size=1024K` when combined with other geometry fields.

