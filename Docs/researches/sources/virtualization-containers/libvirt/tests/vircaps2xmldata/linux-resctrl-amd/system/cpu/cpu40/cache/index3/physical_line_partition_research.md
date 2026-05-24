# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/physical_line_partition

Source group: `group-030302-1e1004e3ab06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/coherency_line_size`
- Purpose: Fixture value for sysfs cache line size of `cpu40` `index3` cache.
- Important symbol/config: `64` bytes line size.
- Dependencies: Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- Integration role: Helps libvirt test logic derive/validate cache geometry in `vircaps2xml` flows.
- Risks: Parser must treat as plain integer bytes; unit confusion (bytes vs KiB) would corrupt derived totals.
- Study notes: `64` is typical modern x86 cache line size and aligns with the other geometry fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/id`
- Purpose: Provides cache ID for this cache instance.
- Important symbol/config: `6`.
- Dependencies: Correlates with kernel/sysfs cache indexing and shared-cache grouping.
- Integration role: Used by capability parsing to identify/cache-map entries consistently.
- Risks: Treating ID as globally stable across hosts can be wrong; this is fixture-specific.
- Study notes: In tests, ID consistency across CPUs sharing the cache is typically what matters.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/level`
- Purpose: Encodes cache hierarchy level.
- Important symbol/config: `3` (L3).
- Dependencies: Must align with `type=Unified`, `size`, and shared CPU mask semantics.
- Integration role: Drives XML capability representation of cache tiers.
- Risks: Misreading as index rather than hierarchy level causes wrong topology output.
- Study notes: `index3` path name is not the cache level; `level` file is authoritative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/number_of_sets`
- Purpose: Cache geometry component.
- Important symbol/config: `16384` sets.
- Dependencies: Combined with line size and associativity to validate `size`.
- Integration role: Supports correctness checks in parser/tests for cache math.
- Risks: Integer parsing/overflow edge cases in generic tooling.
- Study notes: `16384 sets * 64 bytes * 16 ways = 16,777,216 bytes` (`16384K`), matching fixture size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/physical_line_partition`
- Purpose: Exposes physical line partition factor from sysfs.
- Important symbol/config: `1`.
- Dependencies: Part of Linux cacheinfo schema; usually multiplied in size formulas conceptually.
- Integration role: Ensures parser handles this field even when value is neutral.
- Risks: Some implementations ignore it; future non-`1` fixtures could reveal latent bugs.
- Study notes: Here it is effectively no-op for geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU list sharing this cache.
- Important symbol/config: `8-11,40-43`.
- Dependencies: Should correspond to `shared_cpu_map` bitmask.
- Integration role: Critical for cache-sharing topology in capabilities/resctrl-related logic.
- Risks: Range parsing bugs, ordering assumptions, and mismatch with map parsing.
- Study notes: Indicates this L3 is shared by 8 logical CPUs in two ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/shared_cpu_map`
- Purpose: Bitmask form of CPUs sharing the cache.
- Important symbol/config: `00000f00,00000f00`.
- Dependencies: Must semantically match `shared_cpu_list`.
- Integration role: Exercises parser support for comma-separated multiword CPU masks.
- Risks: Endianness/word-order interpretation errors are common in mask handling.
- Study notes: Value shape suggests two 32-bit chunks; parser should avoid host-specific assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/size`
- Purpose: Declared cache capacity string.
- Important symbol/config: `16384K`.
- Dependencies: Should be consistent with sets/line size/ways.
- Integration role: Used directly in capability output and indirectly for validation.
- Risks: Unit suffix parsing (`K`) and KiB-vs-kB interpretation mistakes.
- Study notes: Consistent with 16 MiB total capacity for this L3 entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/type`
- Purpose: Cache type classification.
- Important symbol/config: `Unified`.
- Dependencies: Interpreted with level to represent L3 behavior in capabilities.
- Integration role: Affects XML attributes and feature reporting.
- Risks: Case-sensitive parsing or enum mapping bugs.
- Study notes: Unified L3 is expected on this AMD test fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/uevent`
- Purpose: Placeholder for sysfs uevent payload.
- Important symbol/config: empty content.
- Dependencies: Optional in practice; parser should tolerate empties.
- Integration role: Confirms test path includes files that may be present but blank.
- Risks: Code that assumes non-empty file content may fail.
- Study notes: Empty here appears intentional for fixture realism.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/cache/index3/ways_of_associativity`
- Purpose: Cache associativity parameter.
- Important symbol/config: `16` ways.
- Dependencies: Works with line size and sets to define capacity.
- Integration role: Important for topology/capability fidelity and consistency checks.
- Risks: Misparsed as string token rather than integer; wrong math if ignored.
- Study notes: With other geometry values, confirms a 16 MiB 16-way L3 fixture.

