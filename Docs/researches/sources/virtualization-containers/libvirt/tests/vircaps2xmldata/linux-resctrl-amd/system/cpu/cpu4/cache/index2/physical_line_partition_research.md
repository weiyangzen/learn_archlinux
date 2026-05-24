# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu4/cache/index2/physical_line_partition

Source group: `group-030294-cd93a0b6c8df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `coherency_line_size` (`.../cpu4/cache/index2/coherency_line_size`)

- **Purpose**: Captures cache line size for CPU4 `index2` cache entry in sysfs fixture data.
- **Key value/config**: `64` bytes.
- **Dependencies**: Interpreted together with `number_of_sets` and `ways_of_associativity` when validating cache geometry.
- **Integration role**: Used by libvirt test inputs that emulate host cache topology for capability/XML conversion.
- **Risks**: Unit confusion (bytes vs bits) can break derived size checks.
- **Study notes**: Typical modern x86 line size; good anchor for consistency checks.

## `id` (`.../cpu4/cache/index2/id`)

- **Purpose**: Cache instance identifier for this sysfs cache object.
- **Key value/config**: `16`.
- **Dependencies**: Correlates with other CPUs’ cache entries to detect shared cache domains.
- **Integration role**: Helps test logic map cache identity across threads/cores.
- **Risks**: Treating `id` as globally stable across machines/kernels can cause brittle assumptions.
- **Study notes**: Use as fixture-local identity, not portable hardware identity.

## `level` (`.../cpu4/cache/index2/level`)

- **Purpose**: Declares cache hierarchy level.
- **Key value/config**: `2` (L2 cache).
- **Dependencies**: Should align with `type=Unified`, `size`, and sharing fields.
- **Integration role**: Drives XML/cache-level representation in vircaps conversion tests.
- **Risks**: Misclassification of level causes wrong topology emission.
- **Study notes**: `index2` here is a sysfs index, not cache level itself; level file is authoritative.

## `number_of_sets` (`.../cpu4/cache/index2/number_of_sets`)

- **Purpose**: Number of cache sets for this cache.
- **Key value/config**: `2048`.
- **Dependencies**: Combined with line size, partition, and associativity to validate total size.
- **Integration role**: Geometry cross-check in parser/test expectations.
- **Risks**: Numeric parsing errors or overflow in derived calculations.
- **Study notes**: With provided fields: `2048 * 64 * 1 * 8 = 1,048,576` bytes (matches `1024K`).

## `physical_line_partition` (`.../cpu4/cache/index2/physical_line_partition`)

- **Purpose**: Physical line partition count per way.
- **Key value/config**: `1`.
- **Dependencies**: Part of cache size formula with sets/line size/ways.
- **Integration role**: Ensures complete cache geometry model in fixture-driven tests.
- **Risks**: Often constant; easy to ignore and accidentally hardcode assumptions.
- **Study notes**: Value `1` simplifies size derivation.

## `shared_cpu_list` (`.../cpu4/cache/index2/shared_cpu_list`)

- **Purpose**: Human-readable CPU list sharing this cache.
- **Key value/config**: `4,36`.
- **Dependencies**: Should match `shared_cpu_map`.
- **Integration role**: Validates cache-sharing topology representation (likely SMT siblings sharing L2 in this fixture).
- **Risks**: Parser bugs around comma/range formats in other fixtures.
- **Study notes**: Good test point for non-singleton shared cache groups.

## `shared_cpu_map` (`.../cpu4/cache/index2/shared_cpu_map`)

- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Key value/config**: `00000010,00000010`.
- **Dependencies**: Binary-equivalent to `shared_cpu_list`.
- **Integration role**: Exercises map parsing path distinct from list parsing.
- **Risks**: Endianness/word-order interpretation mistakes.
- **Study notes**: In this fixture, mask corresponds to CPUs 4 and 36, matching `shared_cpu_list`.

## `size` (`.../cpu4/cache/index2/size`)

- **Purpose**: Reported total cache size string.
- **Key value/config**: `1024K` (1 MiB).
- **Dependencies**: Should reconcile with computed geometry fields.
- **Integration role**: Directly serialized/compared in capability transformation tests.
- **Risks**: `K` parsing ambiguity (KiB vs KB) if parser is inconsistent.
- **Study notes**: Geometry-derived size matches exactly, indicating internally consistent fixture data.

## `type` (`.../cpu4/cache/index2/type`)

- **Purpose**: Cache content type classification.
- **Key value/config**: `Unified`.
- **Dependencies**: Interpreted with `level` for semantic cache description.
- **Integration role**: Impacts emitted cache-type metadata in generated XML/caps.
- **Risks**: Case-sensitive comparisons or unsupported enum handling.
- **Study notes**: Unified L2 is common on AMD systems.

## `uevent` (`.../cpu4/cache/index2/uevent`)

- **Purpose**: Placeholder for kernel uevent metadata in sysfs cache entry.
- **Key value/config**: empty.
- **Dependencies**: None in this fixture unless parser explicitly reads optional uevent data.
- **Integration role**: Confirms test tolerates absent/empty optional sysfs content.
- **Risks**: Code that assumes non-empty file may fail.
- **Study notes**: Useful edge case for robust file-reading logic.

## `ways_of_associativity` (`.../cpu4/cache/index2/ways_of_associativity`)

- **Purpose**: Associativity (number of ways) of the cache.
- **Key value/config**: `8`.
- **Dependencies**: Geometry computation with sets/line size/partition.
- **Integration role**: Required for accurate cache capability modeling in tests.
- **Risks**: Treating as string without numeric normalization can break calculations.
- **Study notes**: Combined values consistently produce 1 MiB L2 fixture.

