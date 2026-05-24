# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/physical_line_partition

Source group: `group-030351-d8d7f8528904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/coherency_line_size)
- Purpose: Captures Linux sysfs cache coherency line size for `cpu47` `index3`.
- Important value: `64` (bytes per cache line).
- Dependencies: Interpreted with `size`, `number_of_sets`, and `ways_of_associativity`.
- Integration role: Helps libvirt test logic reconstruct cache geometry in `vircaps2xmldata` fixture processing.
- Risks: Unit mismatch (bytes vs KiB fields elsewhere) can break derived-size checks.
- Study notes: Consistent with common x86_64 cache line size.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/id)
- Purpose: Sysfs cache ID for this cache object.
- Important value: `2`.
- Dependencies: Paired with `level`/`type` to disambiguate cache entries.
- Integration role: Stable identifier within fixture tree used by parsers iterating cache indices.
- Risks: Assuming global uniqueness across all CPUs can be wrong; typically scoped by topology.
- Study notes: Treat as metadata, not size/topology capacity data.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/level)
- Purpose: Indicates cache hierarchy level.
- Important value: `3` (L3 cache).
- Dependencies: Works with `type=Unified` and sharing files to describe LLC behavior.
- Integration role: Critical for mapping to last-level cache in capabilities/resctrl modeling.
- Risks: Misclassifying level changes resource-partition semantics in higher layers.
- Study notes: `index3` here maps to level `3`, but parsers should trust file content over index naming.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/number_of_sets)
- Purpose: Number of cache sets.
- Important value: `16384`.
- Dependencies: Used with line size, associativity, and partitioning for capacity math.
- Integration role: Enables structural cache validation in fixture-driven tests.
- Risks: Parsing as string-only and not numeric prevents sanity checks.
- Study notes: With sibling fields, implies 16 MiB total (`64 * 16384 * 16 * 1` bytes).

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/physical_line_partition)
- Purpose: Physical line partition factor for cache capacity calculations.
- Important value: `1`.
- Dependencies: Multiplier in cache-size derivation with sets/ways/line size.
- Integration role: Confirms no extra partition scaling is needed in this fixture entry.
- Risks: Ignoring non-`1` cases elsewhere could under/over-report cache size.
- Study notes: Here it keeps derived size straightforward.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/shared_cpu_list)
- Purpose: Human-readable CPU list sharing this cache.
- Important value: `12-15,44-47` (8 logical CPUs).
- Dependencies: Should match `shared_cpu_map` bitmask representation.
- Integration role: Topology-sharing signal used when grouping LLC domains.
- Risks: Range parsing bugs can silently corrupt topology.
- Study notes: Suggests cache shared across a specific CPU cluster, not system-wide.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/shared_cpu_map)
- Purpose: Bitmask form of CPUs sharing this cache.
- Important value: `0000f000,0000f000`.
- Dependencies: Cross-check target with `shared_cpu_list`.
- Integration role: Machine-oriented topology encoding for parsers that consume masks.
- Risks: Endianness/word-order interpretation errors when converting to CPU IDs.
- Study notes: Appears consistent with CPUs `12-15` and `44-47`.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/size)
- Purpose: Reported cache capacity.
- Important value: `16384K` (16 MiB).
- Dependencies: Should align with derived geometry from line/set/way/partition fields.
- Integration role: Direct capacity field used in capability output generation.
- Risks: `K` suffix parsing differences (`KiB` vs `kB` assumptions).
- Study notes: Numeric consistency with sibling geometry fields is strong.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/type)
- Purpose: Cache type classification.
- Important value: `Unified`.
- Dependencies: Combined with `level=3` for LLC characterization.
- Integration role: Affects how capabilities describe instruction/data cache separation.
- Risks: Incorrect enum mapping can mislabel cache in generated XML.
- Study notes: Unified L3 is expected on many modern AMD systems.

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/uevent)
- Purpose: Placeholder for sysfs `uevent` content.
- Important value: empty file.
- Dependencies: None functional in this fixture unless parser explicitly reads it.
- Integration role: Completes realistic sysfs directory shape for tests.
- Risks: Parsers assuming non-empty `uevent` may fail on valid empty data.
- Study notes: Good edge case for robustness (empty-but-present file).

## [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu47/cache/index3/ways_of_associativity)
- Purpose: Cache associativity (number of ways).
- Important value: `16`.
- Dependencies: Required with sets and line size for cache-size derivation.
- Integration role: Core structural parameter for cache model in test input.
- Risks: Treating as optional can hide topology inconsistencies.
- Study notes: Combined geometry matches reported `size`, reinforcing fixture integrity.

