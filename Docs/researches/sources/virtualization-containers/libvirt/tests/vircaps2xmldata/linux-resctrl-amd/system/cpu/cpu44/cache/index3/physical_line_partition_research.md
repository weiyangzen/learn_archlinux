# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/physical_line_partition

Source group: `group-030330-aa0ccdfa00d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache coherency line size for `cpu44` `cache/index3`.
- **Important config/symbol**: `64` (bytes per cache line).
- **Dependencies**: Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role**: Used by `vircaps2xmldata` test inputs to model cache geometry from Linux sysfs.
- **Risks**: Unit assumptions (bytes) must match parser expectations.
- **Study note**: Combined geometry check: `64 * 16384 * 16 * 1 = 16 MiB`, matching `size=16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/id`
- **Purpose**: Cache instance identifier for this cache index fixture.
- **Important config/symbol**: `2`.
- **Dependencies**: Meaning is kernel/sysfs-defined; parser should treat as metadata, not compute from it.
- **Integration role**: Helps preserve source-faithful cache descriptors in capability conversion tests.
- **Risks**: Over-interpreting `id` as globally unique or topology rank can cause incorrect logic.
- **Study note**: Keep this as opaque numeric data unless code explicitly documents semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Important config/symbol**: `3` (L3).
- **Dependencies**: Interacts with `type=Unified`, sharing mask/list, and sizing fields.
- **Integration role**: Critical for mapping host cache topology into generated capabilities XML.
- **Risks**: Mis-typing level can misclassify last-level cache behavior in downstream logic.
- **Study note**: `index3` path name is not itself a guarantee of L3; value file is authoritative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/number_of_sets`
- **Purpose**: Provides set count for cache geometry.
- **Important config/symbol**: `16384`.
- **Dependencies**: Must align with line size, associativity, partitioning, and reported total size.
- **Integration role**: Supports validation/parsing of realistic sysfs cache metrics in tests.
- **Risks**: Numeric parsing mistakes (int width/base) could silently distort capacity calculations.
- **Study note**: With current fixture values, set math is internally consistent with 16 MiB.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/physical_line_partition`
- **Purpose**: Physical line partition factor in cache size formula.
- **Important config/symbol**: `1`.
- **Dependencies**: Multiplies with line size, set count, and ways to derive capacity.
- **Integration role**: Ensures parser handles this sysfs field even when trivial.
- **Risks**: Code that ignores non-1 values may pass this fixture but fail on other systems.
- **Study note**: This dataset is a baseline case; add non-1 coverage elsewhere if missing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing topology for this cache.
- **Important config/symbol**: `12-15,44-47`.
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Integration role**: Used to validate CPU-to-cache sharing interpretation in capability generation.
- **Risks**: Range parsing bugs (inclusive bounds, comma segments) can break topology mapping.
- **Study note**: Indicates an 8-CPU sharing group spanning two CPU-number regions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important config/symbol**: `0000f000,0000f000`.
- **Dependencies**: Must map consistently to `shared_cpu_list`.
- **Integration role**: Exercises parser handling of comma-separated multiword hex CPU masks.
- **Risks**: Endianness/word-order assumptions can invert CPU affinity interpretation.
- **Study note**: `0x0000f000` corresponds to CPUs 12–15 per 32-bit word; two words explain `12-15,44-47`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/size`
- **Purpose**: Reported cache capacity.
- **Important config/symbol**: `16384K` (kernel-style unit suffix).
- **Dependencies**: Should match derived size from geometry fields.
- **Integration role**: Tests unit-suffixed size parsing and consistency with other cache attributes.
- **Risks**: Parsers may mishandle `K` suffix or decimal-vs-binary assumptions.
- **Study note**: Here it equals 16 MiB, consistent with geometry inputs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/type`
- **Purpose**: Cache usage class.
- **Important config/symbol**: `Unified`.
- **Dependencies**: Interpreted with `level=3` as a unified last-level cache fixture.
- **Integration role**: Affects how cache is represented in exported capabilities schema.
- **Risks**: Case-sensitive comparisons or enum mismatches may reject valid sysfs strings.
- **Study note**: Useful contrast fixture versus `Data`/`Instruction` cache types elsewhere.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/uevent`
- **Purpose**: Placeholder for kernel uevent metadata file under sysfs cache entry.
- **Important config/symbol**: Empty content.
- **Dependencies**: Parser should tolerate empty optional/auxiliary files.
- **Integration role**: Ensures test tree mirrors real sysfs layout, including minimally useful nodes.
- **Risks**: Code assuming non-empty file could fail or emit noisy warnings.
- **Study note**: Treat as optional metadata, not topology-defining input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index3/ways_of_associativity`
- **Purpose**: Cache associativity for geometry.
- **Important config/symbol**: `16`.
- **Dependencies**: Combined with sets/line/partition to compute total capacity.
- **Integration role**: Validates associativity parsing in sysfs-to-capabilities conversion tests.
- **Risks**: Confusing this with replacement policy or misparsing numeric text can skew derived stats.
- **Study note**: With current fixture values, indicates a 16-way associative L3 cache.

