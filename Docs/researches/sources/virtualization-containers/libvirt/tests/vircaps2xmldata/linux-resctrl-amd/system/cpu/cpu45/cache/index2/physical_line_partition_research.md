# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index2/physical_line_partition

Source group: `group-030336-256a79d2dae9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu45/cache/index2/coherency_line_size`)
- Purpose: Captures L2 cache coherency line size from sysfs fixture data.
- Important value: `64` bytes (cache line width used for coherency and transfer granularity).
- Dependencies: Interpreted alongside `size`, `number_of_sets`, and `ways_of_associativity`.
- Integration role: Used by libvirt `vircaps2xml` test input to emulate host cache topology for AMD + resctrl scenarios.
- Risks: Unit confusion (bytes vs KB) or parser assumptions could skew derived cache geometry.
- Study notes: `64` is common on x86_64; good anchor for validating cache math in tests.

### `id` (`.../cpu45/cache/index2/id`)
- Purpose: Provides cache instance identifier for this cache index entry.
- Important value: `9`.
- Dependencies: Correlates with other `index2/*` fields for the same cache object.
- Integration role: Helps distinguish cache objects when enumerating multi-cache/topology data.
- Risks: Treating `id` as globally stable across systems can cause brittle expectations.
- Study notes: In fixtures, `id` is best treated as data-point identity, not semantic level/type.

### `level` (`.../cpu45/cache/index2/level`)
- Purpose: Declares cache hierarchy level.
- Important value: `2` (L2).
- Dependencies: Must align with `type=Unified` and size/associativity fields.
- Integration role: Critical for capability XML generation that models per-level cache details.
- Risks: Mislabeling level would invalidate topology interpretation and downstream scheduling assumptions.
- Study notes: Confirms `index2` here maps to an L2 entry for CPU45.

### `number_of_sets` (`.../cpu45/cache/index2/number_of_sets`)
- Purpose: Stores count of cache sets.
- Important value: `2048`.
- Dependencies: Combined with line size, associativity, and partitioning for capacity checks.
- Integration role: Enables parser/test logic to reconstruct or validate cache geometry.
- Risks: Integer parsing errors or wrong type width can silently break computed cache size checks.
- Study notes: With given values, geometry is internally consistent with `1024K` total size.

### `physical_line_partition` (`.../cpu45/cache/index2/physical_line_partition`)
- Purpose: Indicates physical line partition factor.
- Important value: `1`.
- Dependencies: Used in cache size formula with sets/ways/line size.
- Integration role: Part of complete sysfs cache metadata expected by topology readers.
- Risks: Ignoring this field is usually harmless at `1`, but harmful if fixtures/system use other values.
- Study notes: Here it is neutral (no extra partition multiplier effect).

### `shared_cpu_list` (`.../cpu45/cache/index2/shared_cpu_list`)
- Purpose: Human-readable CPU list sharing this cache.
- Important value: `13,45`.
- Dependencies: Should correspond to `shared_cpu_map`.
- Integration role: Important for modeling cache sharing domains (SMT/core/package relationships).
- Risks: List/map mismatch can expose parser bugs or fixture inconsistencies.
- Study notes: Indicates CPU45’s L2 is shared with CPU13 in this synthetic topology.

### `shared_cpu_map` (`.../cpu45/cache/index2/shared_cpu_map`)
- Purpose: Bitmask form of CPUs sharing this cache.
- Important value: `00002000,00002000`.
- Dependencies: Alternate encoding of `shared_cpu_list`.
- Integration role: Exercises parsers that consume cpumask format rather than list format.
- Risks: Endianness/segment-order interpretation bugs are common with cpumask strings.
- Study notes: Verify test code keeps list/map equivalence rather than trusting one source only.

### `size` (`.../cpu45/cache/index2/size`)
- Purpose: Declares cache capacity.
- Important value: `1024K` (1 MiB).
- Dependencies: Must match derived geometry from line/sets/ways/partition.
- Integration role: Surface-level cache capacity shown in generated capabilities/topology outputs.
- Risks: Suffix parsing (`K`) and KiB-vs-kB assumptions can cause off-by-factor errors.
- Study notes: Consistent with `64 * 2048 * 8 * 1 = 1,048,576` bytes.

### `type` (`.../cpu45/cache/index2/type`)
- Purpose: Declares cache type classification.
- Important value: `Unified`.
- Dependencies: Interpreted with `level=2`; affects how instruction/data cache modeling is emitted.
- Integration role: Guides whether libvirt reports split I/D caches or unified cache node.
- Risks: Incorrect type mapping can distort guest-visible topology decisions.
- Study notes: Unified L2 is expected on many modern AMD CPUs.

### `uevent` (`.../cpu45/cache/index2/uevent`)
- Purpose: Placeholder for kernel uevent metadata for this sysfs node.
- Important value: empty content.
- Dependencies: None in this fixture unless parser expects optional key-value data.
- Integration role: Ensures tests handle empty optional sysfs files safely.
- Risks: Parsers that assume non-empty text may fail or mis-handle EOF.
- Study notes: Good negative-case input for robust file-read logic.

### `ways_of_associativity` (`.../cpu45/cache/index2/ways_of_associativity`)
- Purpose: Records cache associativity (number of ways).
- Important value: `8`.
- Dependencies: Used with sets and line size to validate total cache size.
- Integration role: Required detail for accurate cache topology/capability representation.
- Risks: Treating it as decorative rather than structural can miss consistency errors.
- Study notes: Together with other fields, confirms an 8-way, 1 MiB L2 geometry.

