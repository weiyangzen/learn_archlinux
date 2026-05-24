# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/physical_line_partition

Source group: `group-030154-11801d2dbcb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/coherency_line_size`
- Purpose: Captures sysfs L2 cache coherency line size for CPU21 in a libvirt test fixture.
- Important symbols/config: Value `64` (bytes), a key cache geometry parameter.
- Dependencies: Read by libvirt capability parsing logic that consumes Linux-like sysfs trees.
- Integration role: Contributes to generated CPU/cache capability XML fidelity.
- Risks: Unit ambiguity if parser assumes non-byte units; fixture drift if kernel/sysfs format changes.
- Study notes: Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` for consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/id`
- Purpose: Provides cache ID for this cache index entry.
- Important symbols/config: Value `49`, likely unique cache instance identifier in sysfs context.
- Dependencies: Parser support for optional/arch-specific cache IDs.
- Integration role: Helps distinguish cache objects when building topology/capability output.
- Risks: ID semantics can be platform-specific; assuming global uniqueness may be unsafe.
- Study notes: Compare with sibling CPUs/indexes to verify shared-cache grouping behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/level`
- Purpose: Declares cache hierarchy level.
- Important symbols/config: Value `2` (L2).
- Dependencies: Consumed with `type` and `size` to label cache layer in capabilities.
- Integration role: Drives XML hierarchy placement and cache reporting accuracy.
- Risks: Misread level causes incorrect topology representation.
- Study notes: Validate that `index2` consistently maps to L2 in this fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/number_of_sets`
- Purpose: Records cache set count.
- Important symbols/config: Value `2048`.
- Dependencies: Used with line size and associativity for derived capacity checks.
- Integration role: Supplies low-level cache geometry details for feature/capability modeling.
- Risks: Numeric parsing/overflow bugs in consumers (less likely here but still parser-sensitive).
- Study notes: Geometry check: `2048 * 8 * 64 = 1,048,576` bytes, matching `1024K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/physical_line_partition`
- Purpose: Exposes physical line partition factor from sysfs.
- Important symbols/config: Value `1`.
- Dependencies: Linux cacheinfo semantics; parser may treat as optional detail.
- Integration role: Part of complete cache descriptor used by capability translation.
- Risks: Field may be ignored by some code paths, creating silent divergence from real sysfs.
- Study notes: Value `1` indicates no extra partitioning in line allocation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/shared_cpu_list`
- Purpose: Human-readable list of logical CPUs sharing this cache.
- Important symbols/config: `21,53`.
- Dependencies: CPU topology parsing and list tokenizer logic.
- Integration role: Establishes cache sharing domain for topology-aware capabilities.
- Risks: Parser bugs around ranges/lists could mis-map sharing; SMT assumptions may leak in.
- Study notes: Pairing suggests likely SMT siblings sharing L2 in this AMD fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/shared_cpu_map`
- Purpose: Bitmap form of shared CPU set.
- Important symbols/config: `00200000,00200000`.
- Dependencies: Bitmask parsing logic and CPU index/endianness handling.
- Integration role: Alternative authoritative source for shared-cache CPU membership.
- Risks: High risk of off-by-one/bit-order mistakes in consumers.
- Study notes: Should resolve to same membership as `shared_cpu_list` (`21,53`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/size`
- Purpose: Cache capacity field.
- Important symbols/config: `1024K` (1 MiB).
- Dependencies: Size string parser with `K` suffix handling.
- Integration role: Reported in capability XML as cache size for L2 unified cache.
- Risks: Decimal-vs-binary interpretation differences if parser is inconsistent.
- Study notes: Matches computed geometry from sets/ways/line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/type`
- Purpose: Cache type classification.
- Important symbols/config: `Unified`.
- Dependencies: Enum/string mapping in capability generator.
- Integration role: Determines whether instruction/data/unified cache flags appear in output.
- Risks: Case-sensitive parsing or unexpected type strings can break mapping.
- Study notes: Consistent with typical AMD L2 design being unified.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/uevent`
- Purpose: Placeholder for sysfs uevent payload in this fixture.
- Important symbols/config: Empty content.
- Dependencies: Consumer behavior for absent/empty optional sysfs files.
- Integration role: Validates parser robustness when non-essential metadata is missing.
- Risks: Code that assumes non-empty file may fail or emit noisy warnings.
- Study notes: Treat as intentional empty fixture data, not corruption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/cache/index2/ways_of_associativity`
- Purpose: Captures cache associativity.
- Important symbols/config: Value `8`.
- Dependencies: Numeric parsing plus cache geometry interpretation.
- Integration role: Contributes to full L2 characteristics in generated capabilities.
- Risks: Incorrect associativity handling distorts derived capacity/topology checks.
- Study notes: Coherent with `number_of_sets=2048`, `line_size=64`, `size=1024K`.

