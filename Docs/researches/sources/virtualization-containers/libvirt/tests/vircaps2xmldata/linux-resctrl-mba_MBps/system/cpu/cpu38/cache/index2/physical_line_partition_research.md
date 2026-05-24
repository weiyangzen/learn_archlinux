# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu38/cache/index2/physical_line_partition

Source group: `group-030755-31fa698014e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../cpu38/cache/index2/coherency_line_size`
- **Purpose**: Captures cache line size for CPU38 `index2` in the libvirt test fixture.
- **Important symbols/config**: `64` bytes line size.
- **Dependencies**: Kernel sysfs cache topology export (`/sys/devices/system/cpu/.../cache/index2`).
- **Integration role**: Used by `vircaps2xml` test inputs to model cache geometry in generated capabilities XML.
- **Risks**: If line size is mismatched, downstream cache calculations and cache-sharing interpretation can be wrong.
- **Study notes**: Pairs with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.

## FILE: `.../cpu38/cache/index2/id`
- **Purpose**: Identifies this cache instance in sysfs.
- **Important symbols/config**: Cache `id = 9`.
- **Dependencies**: Kernel-assigned cache ID numbering (platform-dependent).
- **Integration role**: Helps distinguish cache objects when multiple CPUs/caches are aggregated in tests.
- **Risks**: IDs are not guaranteed stable across machines/boots; fixture is intentionally host-specific.
- **Study notes**: Treat as fixture metadata, not portable semantic meaning.

## FILE: `.../cpu38/cache/index2/level`
- **Purpose**: Records cache hierarchy level for this entry.
- **Important symbols/config**: `2` (L2 cache).
- **Dependencies**: CPU topology reported by kernel.
- **Integration role**: Drives XML representation of cache levels.
- **Risks**: Wrong level would misclassify cache (e.g., L2 vs L3), affecting scheduling/topology logic in consumers.
- **Study notes**: Cross-check with `size/type/shared_cpu_list` to infer per-core vs shared behavior.

## FILE: `.../cpu38/cache/index2/number_of_sets`
- **Purpose**: Provides set count for cache geometry.
- **Important symbols/config**: `2048` sets.
- **Dependencies**: Hardware cache parameters exposed via sysfs.
- **Integration role**: Used with line size and associativity to validate/derive cache size.
- **Risks**: Geometry inconsistencies can reveal stale/corrupt fixture data.
- **Study notes**: `2048 * 16 ways * 64 B = 2,097,152 B` aligns with `size=2048K`.

## FILE: `.../cpu38/cache/index2/physical_line_partition`
- **Purpose**: Indicates physical line partitioning factor.
- **Important symbols/config**: `1` (no additional partitioning beyond normal line granularity).
- **Dependencies**: Kernel cache metadata export.
- **Integration role**: Completes cache geometry fields consumed by parsers/tests.
- **Risks**: Often overlooked field; parser bugs may appear if non-`1` values occur on other hardware.
- **Study notes**: Good candidate for edge-case testing with synthetic fixtures.

## FILE: `.../cpu38/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbols/config**: `14,38`.
- **Dependencies**: Kernel CPU topology and SMT/core mapping.
- **Integration role**: Establishes cache-sharing relationships in capabilities output.
- **Risks**: Incorrect sharing map can mislead NUMA/cache-aware placement logic.
- **Study notes**: Suggests this L2 is shared by CPUs 14 and 38 (likely sibling threads/paired logical CPUs).

## FILE: `.../cpu38/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbols/config**: `0040,00004000`.
- **Dependencies**: Kernel cpumask serialization format.
- **Integration role**: Machine-parsable equivalent of `shared_cpu_list`.
- **Risks**: Parser endianness/chunk-order mistakes are common when decoding cpumasks.
- **Study notes**: Should correspond exactly to `shared_cpu_list=14,38`; useful for parser validation.

## FILE: `.../cpu38/cache/index2/size`
- **Purpose**: Advertised cache capacity.
- **Important symbols/config**: `2048K` (2 MiB).
- **Dependencies**: Sysfs cache size formatting conventions.
- **Integration role**: Core field in capabilities XML cache descriptors.
- **Risks**: Unit parsing (`K` vs KiB assumptions) can cause subtle size errors.
- **Study notes**: Matches derived geometry from sets/ways/line-size, indicating internally consistent fixture data.

## FILE: `.../cpu38/cache/index2/type`
- **Purpose**: Cache content type classification.
- **Important symbols/config**: `Unified`.
- **Dependencies**: CPU/cache design and kernel reporting.
- **Integration role**: Influences XML attributes for cache type.
- **Risks**: Mis-typing (Instruction/Data/Unified) impacts guest/host feature interpretation.
- **Study notes**: Typical for many L2 caches; check other indexes for L1I/L1D contrast.

## FILE: `.../cpu38/cache/index2/uevent`
- **Purpose**: Placeholder for kernel uevent payload for this sysfs node.
- **Important symbols/config**: Empty file in this fixture.
- **Dependencies**: Sysfs node behavior; test data capture process.
- **Integration role**: Included for filesystem completeness, generally non-essential for cache topology parsing.
- **Risks**: Code assuming non-empty `uevent` content could fail on realistic empty cases.
- **Study notes**: Useful negative/empty-input test coverage point.

## FILE: `.../cpu38/cache/index2/ways_of_associativity`
- **Purpose**: Associativity degree for cache geometry.
- **Important symbols/config**: `16` ways.
- **Dependencies**: Hardware-reported cache configuration.
- **Integration role**: Combined with sets/line size to represent cache structure in tests.
- **Risks**: Incorrect associativity skews derived capacity and modeling.
- **Study notes**: Confirms a 16-way, 2 MiB, 64-byte-line L2 profile for this cache entry.

