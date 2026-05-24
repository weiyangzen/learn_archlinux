# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/cache/index3/physical_line_partition

Source group: `group-030148-8d3dbd5d7920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu20/cache/index3/coherency_line_size`)
- Purpose: Captures cache line size for CPU20 `index3` cache entry in the sysfs fixture.
- Important symbols/configuration: `64` bytes line size.
- Dependencies: Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size`.
- Integration role: Used by `vircaps2xmldata` tests to emulate host cache topology input from `/sys/devices/system/cpu/.../cache`.
- Risks: Unit confusion (bytes vs KiB) can break derived-capacity validation.
- Study notes: `64` is a typical modern x86 cache line size and should align with derived size math.

### `id` (`.../cpu20/cache/index3/id`)
- Purpose: Provides cache instance identifier for this cache object.
- Important symbols/configuration: `12`.
- Dependencies: Cross-referenced with sharing fields (`shared_cpu_list`, `shared_cpu_map`) and cache index path.
- Integration role: Helps test parser behavior where cache IDs are nontrivial/nonzero.
- Risks: Assuming ID uniqueness semantics incorrectly across sockets/CCX may cause fragile expectations.
- Study notes: Treat as kernel-reported label, not necessarily a globally stable logical index.

### `level` (`.../cpu20/cache/index3/level`)
- Purpose: Declares cache hierarchy level.
- Important symbols/configuration: `3` (L3).
- Dependencies: Combined with `type` and `size` to classify capability output.
- Integration role: Drives XML generation for cache-level reporting in capability conversion tests.
- Risks: Misclassifying level affects topology and resctrl-related feature interpretation.
- Study notes: `index3` path and `level=3` are consistent with L3 fixture intent.

### `number_of_sets` (`.../cpu20/cache/index3/number_of_sets`)
- Purpose: Stores number of cache sets for this L3 entry.
- Important symbols/configuration: `16384`.
- Dependencies: Works with line size and associativity to validate reported `size`.
- Integration role: Supports realistic sysfs data for parser/normalizer correctness checks.
- Risks: Numeric parsing errors (string-to-int, overflow assumptions) could skew derived cache capacity.
- Study notes: Capacity check: `16384 sets * 16 ways * 64 bytes = 16 MiB`.

### `physical_line_partition` (`.../cpu20/cache/index3/physical_line_partition`)
- Purpose: Reports physical line partitioning factor.
- Important symbols/configuration: `1`.
- Dependencies: Included in full cache-size derivation formula in Linux cacheinfo semantics.
- Integration role: Ensures tests cover presence of this attribute even when neutral (`1`).
- Risks: Ignoring this field is usually safe here, but incorrect formula handling can matter on other hardware.
- Study notes: With value `1`, it does not alter effective capacity.

### `shared_cpu_list` (`.../cpu20/cache/index3/shared_cpu_list`)
- Purpose: Human-readable CPU list sharing this cache.
- Important symbols/configuration: `20-23,52-55`.
- Dependencies: Must align with `shared_cpu_map`; both represent same mask in different formats.
- Integration role: Validates parser handling of discontiguous ranges and multi-cluster sharing.
- Risks: Range parsing bugs can corrupt cache-domain topology in generated capabilities.
- Study notes: Indicates L3 shared by 8 logical CPUs in two numeric ranges.

### `shared_cpu_map` (`.../cpu20/cache/index3/shared_cpu_map`)
- Purpose: Hex bitmask form of CPUs sharing this cache.
- Important symbols/configuration: `00f00000,00f00000`.
- Dependencies: Should be equivalent to `shared_cpu_list`.
- Integration role: Exercises code paths that parse bitmap-style CPU masks from sysfs.
- Risks: Endianness/word-order assumptions in mask parsing can mismatch CPU lists.
- Study notes: Two comma-separated words imply a wider CPU-space bitmap representation.

### `size` (`.../cpu20/cache/index3/size`)
- Purpose: Reports cache capacity as exposed by kernel cacheinfo.
- Important symbols/configuration: `16384K` (16 MiB).
- Dependencies: Should be internally consistent with sets/ways/line size/partition.
- Integration role: Key output field for capability XML cache descriptors.
- Risks: Parsing suffix `K` incorrectly (decimal vs KiB interpretation) can cause subtle test failures.
- Study notes: Matches derived 16 MiB from other attributes.

### `type` (`.../cpu20/cache/index3/type`)
- Purpose: Declares cache type classification.
- Important symbols/configuration: `Unified`.
- Dependencies: Interpreted with `level=3` to model L3 behavior.
- Integration role: Affects capability serialization of instruction/data/unified cache traits.
- Risks: Treating all L3 as unified by assumption could hide architecture-specific exceptions.
- Study notes: Expected for mainstream x86 L3 in this AMD fixture.

### `uevent` (`.../cpu20/cache/index3/uevent`)
- Purpose: Placeholder for sysfs uevent content for this node.
- Important symbols/configuration: empty file.
- Dependencies: None functionally in this fixture, but parser must tolerate empties.
- Integration role: Tests robustness when optional sysfs files exist but contain no payload.
- Risks: Code assuming non-empty content may fail unexpectedly.
- Study notes: Empty `uevent` appears intentional in many synthetic test trees.

### `ways_of_associativity` (`.../cpu20/cache/index3/ways_of_associativity`)
- Purpose: Stores cache associativity (number of ways).
- Important symbols/configuration: `16`.
- Dependencies: Used with sets/line size/partition and checked against `size`.
- Integration role: Supports realistic L3 geometry in capability conversion tests.
- Risks: Misreading as string/sentinel (e.g., fully associative special values on other systems) can break generalized logic.
- Study notes: Here it is a concrete integer and consistent with 16 MiB unified L3 geometry.

