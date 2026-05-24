# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index2/physical_line_partition

Source group: `group-030615-6e195e4a394c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu2/cache/index2/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache metadata used by libvirt `vircaps2xml` test input.
- **Important data**: `64` (bytes per cache line).
- **Dependencies/Integration**: Parsed alongside `size`, `ways_of_associativity`, `number_of_sets` to model cache geometry in capabilities XML generation.
- **Risks**: Parser/unit assumptions about units (bytes vs strings) can break derived calculations.
- **Study notes**: With other files, this is consistent with a normal x86 L2 line size.

### `.../cpu2/cache/index2/id`
- **Purpose**: Cache instance identifier in the sysfs snapshot fixture.
- **Important data**: `6`.
- **Dependencies/Integration**: Used to distinguish cache objects when multiple caches exist per CPU.
- **Risks**: ID is platform-specific; tests must not treat it as globally stable across hosts.
- **Study notes**: Best treated as opaque label, not semantic level/type info.

### `.../cpu2/cache/index2/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important data**: `2` (L2).
- **Dependencies/Integration**: Critical for mapping cache entries into topology/capabilities output.
- **Risks**: Misread level causes wrong cache classification in generated XML.
- **Study notes**: Matches other geometry values suggesting a private/core-level L2.

### `.../cpu2/cache/index2/number_of_sets`
- **Purpose**: Provides set count for cache geometry.
- **Important data**: `2048`.
- **Dependencies/Integration**: Combined with line size, associativity, and partition to validate/derive size.
- **Risks**: Numeric parsing errors or overflow in derived-size code paths.
- **Study notes**: `2048 sets * 64B * 16 ways * 1 partition = 2,097,152B` (2 MiB), consistent with `size`.

### `.../cpu2/cache/index2/physical_line_partition`
- **Purpose**: Sysfs cache attribute for physical line partitioning factor.
- **Important data**: `1`.
- **Dependencies/Integration**: Used in cache-size derivation formulas in topology tools.
- **Risks**: Often constant; code may ignore it and fail on non-`1` systems.
- **Study notes**: Here it does not alter derived size.

### `.../cpu2/cache/index2/shared_cpu_list`
- **Purpose**: Declares CPUs sharing this cache.
- **Important data**: `2,26`.
- **Dependencies/Integration**: Feeds cache-sharing topology in capability detection.
- **Risks**: Parser must handle list/range formats; topology logic must not assume contiguous IDs.
- **Study notes**: Indicates this L2 is shared by exactly two logical CPUs in this fixture.

### `.../cpu2/cache/index2/shared_cpu_map`
- **Purpose**: Bitmap form of cache-sharing CPU set.
- **Important data**: `0000,04000004`.
- **Dependencies/Integration**: Alternative representation to `shared_cpu_list`; useful for cross-checking parser behavior.
- **Risks**: Endianness/word-order interpretation bugs are common with CPU bitmaps.
- **Study notes**: Should correspond to CPUs 2 and 26, matching `shared_cpu_list`.

### `.../cpu2/cache/index2/size`
- **Purpose**: Human-readable cache size attribute in fixture.
- **Important data**: `2048K`.
- **Dependencies/Integration**: Parsed for capabilities output and consistency checks with geometry fields.
- **Risks**: Unit parsing (`K` vs KiB) can cause subtle mismatches in tests.
- **Study notes**: Aligns with computed 2 MiB from sets/ways/line-size.

### `.../cpu2/cache/index2/type`
- **Purpose**: Cache type classification.
- **Important data**: `Unified`.
- **Dependencies/Integration**: Used in XML capability modeling (instruction/data/unified distinctions).
- **Risks**: String normalization/case handling can affect parser robustness.
- **Study notes**: Unified L2 is typical for many modern x86 CPUs.

### `.../cpu2/cache/index2/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture tree.
- **Important data**: Empty file.
- **Dependencies/Integration**: Confirms code can tolerate absent/empty optional metadata.
- **Risks**: Parsers that require non-empty content may fail unexpectedly.
- **Study notes**: Good edge case coverage for “file exists but empty”.

### `.../cpu2/cache/index2/ways_of_associativity`
- **Purpose**: Associativity degree for cache geometry.
- **Important data**: `16`.
- **Dependencies/Integration**: Combined with line size/set count/partition for derived-size validation.
- **Risks**: Treated as integer; bad parsing propagates into topology inaccuracies.
- **Study notes**: Consistent with a 16-way, 2 MiB L2 cache profile in this test dataset.

