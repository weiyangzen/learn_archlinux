# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/physical_line_partition

Source group: `group-030162-e20a8ad4ebbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/coherency_line_size`
- Purpose: Test fixture value for L3 cache line size in sysfs-style CPU cache metadata.
- Important value: `64` bytes.
- Dependencies/integration: Combines with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate derived cache capacity parsing.
- Risks: Unit confusion (bytes vs bits) or hardcoded assumptions for non-64B architectures.
- Study notes: Here, `64 * 16384 * 16 * 1 = 16,777,216` bytes, matching `size=16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/id`
- Purpose: Fixture cache identifier for this cache index entry.
- Important value: `12`.
- Dependencies/integration: Used with `level/type` to distinguish this cache object from other index entries during capability XML generation.
- Risks: Treating IDs as globally stable across systems can be wrong; this is test-data-specific.
- Study notes: Should be parsed as integer metadata, not topology on its own.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/level`
- Purpose: Declares cache hierarchy level.
- Important value: `3` (L3).
- Dependencies/integration: Interpreted together with `type=Unified` and sharing fields to model last-level cache scope.
- Risks: Mislabeling level can break NUMA/cache-domain reasoning in higher-level capability output.
- Study notes: Confirms `index3` is an L3 fixture, not necessarily that all index numbers map uniformly on every platform.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/number_of_sets`
- Purpose: Provides cache set count for associativity geometry.
- Important value: `16384`.
- Dependencies/integration: Multiplies with line size, partition, and ways to cross-check `size`.
- Risks: Parsing as decimal is expected; format changes would affect computed capacity validation.
- Study notes: Large set count aligns with a large shared L3 design.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/physical_line_partition`
- Purpose: Physical line partition factor in cache size formula.
- Important value: `1`.
- Dependencies/integration: Included in sysfs capacity formula; neutral multiplier here.
- Risks: Ignoring this field may be harmless in this fixture but wrong on hardware where it differs.
- Study notes: With value `1`, effective capacity depends only on line size, sets, and ways.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU list sharing this L3 cache.
- Important value: `20-23,52-55`.
- Dependencies/integration: Should correspond to `shared_cpu_map`; used for cache-sharing topology in capability conversion tests.
- Risks: Parser bugs around ranges/commas or mismatch with bitmap representation.
- Study notes: Indicates one LLC shared across 8 logical CPUs (likely SMT siblings across cores).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/shared_cpu_map`
- Purpose: Bitmap form of CPUs sharing this cache.
- Important value: `00f00000,00f00000`.
- Dependencies/integration: Must be semantically consistent with `shared_cpu_list`; validates parser support for comma-separated hex masks.
- Risks: Endianness/bit-order interpretation errors are common in cpumask handling.
- Study notes: Useful for testing canonicalization from bitmap to list forms.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/size`
- Purpose: Declared cache capacity string from sysfs.
- Important value: `16384K` (16 MiB).
- Dependencies/integration: Should match derived geometry from line size/sets/ways/partition.
- Risks: `K` suffix parsing (KiB vs KB) can cause off-by-factor errors.
- Study notes: This fixture is internally consistent with computed 16,777,216 bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/type`
- Purpose: Cache type classification.
- Important value: `Unified`.
- Dependencies/integration: Combined with `level=3` to represent LLC containing both instruction/data.
- Risks: Enum mapping issues if code expects specific casing or limited type set.
- Study notes: Important for capability XML correctness where instruction/data split caches are modeled differently.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/uevent`
- Purpose: Placeholder for sysfs `uevent` content in fixture tree.
- Important value: empty file.
- Dependencies/integration: Ensures parser/test path tolerates missing/empty optional metadata.
- Risks: Code that assumes non-empty text may crash or produce noisy warnings.
- Study notes: Negative/edge-case coverage value is likely the main reason this file exists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index3/ways_of_associativity`
- Purpose: Cache associativity metadata.
- Important value: `16` ways.
- Dependencies/integration: Final multiplier in cache geometry; needed to validate `size`.
- Risks: Mishandling sentinel values (seen on some systems) would break generic parser robustness.
- Study notes: Together with sets and line size, confirms a plausible 16 MiB shared L3 fixture for AMD test topology.

