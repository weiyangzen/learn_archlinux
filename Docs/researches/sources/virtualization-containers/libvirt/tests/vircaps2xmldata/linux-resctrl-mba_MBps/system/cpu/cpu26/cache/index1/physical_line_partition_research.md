# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/physical_line_partition

Source group: `group-030663-b3e692f061c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/coherency_line_size`
- Purpose: Fixture value for cache-line granularity in this synthetic `sysfs` CPU cache entry.
- Important symbols/configuration: `64` (bytes), typically used in cache geometry calculations.
- Dependencies: Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- Integration role: Helps libvirt test logic reconstruct cache topology in capability XML conversion.
- Risks: Unit assumptions (bytes vs other units) can silently skew computed cache characteristics.
- Study notes: Compare against computed size formula consistency in the parser/tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/id`
- Purpose: Provides cache instance identifier for this `index1` entry.
- Important symbols/configuration: `6` (numeric cache ID).
- Dependencies: Correlates with sibling cache entries across CPUs where IDs may repeat/share.
- Integration role: Supports grouping/dedup behavior when generating host cache capability data.
- Risks: Misinterpreting `id` as globally unique could break shared-cache modeling.
- Study notes: Check how vircaps code treats cache IDs versus `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/level`
- Purpose: Declares cache hierarchy level.
- Important symbols/configuration: `1` (L1 cache).
- Dependencies: Read with `type` to distinguish L1I vs L1D semantics.
- Integration role: Drives XML hierarchy placement and per-level reporting.
- Risks: Level parsing bugs can swap cache tiers and misrepresent CPU capabilities.
- Study notes: Validate expected L1 Instruction representation in test expected-output files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/number_of_sets`
- Purpose: Captures set count for associative cache geometry.
- Important symbols/configuration: `64` sets.
- Dependencies: Combined with line size, partition, and associativity for size cross-check.
- Integration role: Input for consistency checks and structured cache metadata export.
- Risks: Integer parsing or overflow edge cases in generic parser paths.
- Study notes: Geometry here implies a 32K cache when combined with sibling values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/physical_line_partition`
- Purpose: Records physical line partition factor from `sysfs`.
- Important symbols/configuration: `1` (no extra partition multiplier effect).
- Dependencies: Used with sets/ways/line size in cache size derivation logic.
- Integration role: Preserves Linux cacheinfo fidelity in libvirt test fixtures.
- Risks: This field is easy to ignore; omission can break correctness on non-`1` systems.
- Study notes: Keep an eye on portability tests where this value differs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/shared_cpu_list`
- Purpose: Human-readable CPU sharing list for this cache instance.
- Important symbols/configuration: `2,26` (cache shared between logical CPUs 2 and 26).
- Dependencies: Must align with `shared_cpu_map`.
- Integration role: Critical for topology sharing relationships in generated capabilities.
- Risks: Parser handling of ranges/lists and SMT pairing assumptions can regress easily.
- Study notes: This suggests hyperthread sibling sharing for this L1I cache fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/shared_cpu_map`
- Purpose: Bitmask representation of CPUs sharing this cache.
- Important symbols/configuration: `0000,04000004` (hex CPU bitmap).
- Dependencies: Should be semantically equivalent to `shared_cpu_list`.
- Integration role: Exercises parser support for kernel-style cpumap formatting.
- Risks: Endianness/word-order and comma-chunk parsing are common failure points.
- Study notes: Good candidate for parser unit tests that compare list-map equivalence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/size`
- Purpose: Declares total cache capacity string as exposed by `sysfs`.
- Important symbols/configuration: `32K`.
- Dependencies: May be parsed directly and/or cross-validated with geometry fields.
- Integration role: User-visible cache size in capability output.
- Risks: Suffix parsing (`K`, `M`) and normalization can cause subtle mismatches.
- Study notes: Matches geometry from sets/ways/line/partition in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/type`
- Purpose: Labels functional cache type.
- Important symbols/configuration: `Instruction`.
- Dependencies: Interacts with `level` to identify this as L1I.
- Integration role: Ensures capability XML reports correct cache type semantics.
- Risks: Enum/string mapping errors can collapse Instruction/Data/Unified distinctions.
- Study notes: Verify expected output keeps explicit instruction-cache typing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/uevent`
- Purpose: Placeholder for kernel uevent payload in cache sysfs directory.
- Important symbols/configuration: Empty content.
- Dependencies: Parser must tolerate missing/empty optional fields.
- Integration role: Negative/edge-case coverage for robust filesystem ingestion.
- Risks: Code that assumes non-empty file content may fail or produce noisy warnings.
- Study notes: Keep as-is to preserve empty-field behavior in regression tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index1/ways_of_associativity`
- Purpose: Captures associativity degree of this cache.
- Important symbols/configuration: `8` ways.
- Dependencies: Completes cache geometry with sets/line size/partition.
- Integration role: Needed for accurate architectural cache description in capabilities.
- Risks: Special values (fully associative/unknown on some kernels) may need separate handling.
- Study notes: Current values are internally consistent with `32K` L1 Instruction cache.

