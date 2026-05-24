# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index1/physical_line_partition

Source group: `group-030188-574473df1620`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index1/coherency_line_size`
- **Purpose**: Fixture value mirroring Linux sysfs cache metadata for CPU26 `index1`.
- **Important config/symbol**: `64` (bytes per cache line).
- **Dependencies / integration role**: Consumed with sibling cache files when libvirt test code synthesizes host capabilities (`vircaps2xml`) from fake sysfs trees.
- **Risks**: Unit mismatch (bytes vs string parsing) or inconsistent line size vs other cache geometry fields can skew derived cache calculations.
- **Study note**: Combined with `ways_of_associativity`, `number_of_sets`, and partitioning, this should mathematically match `size` (`32K`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index1/id`
- **Purpose**: Identifies the cache instance in sysfs-like topology data.
- **Important config/symbol**: `58` (cache ID, not CPU ID).
- **Dependencies / integration role**: Used alongside sharing fields (`shared_cpu_list/map`) to model which logical CPUs reference this cache object.
- **Risks**: Confusing cache ID with CPU index can cause bad topology grouping in parsers.
- **Study note**: Validate uniqueness/consistency of `id` across other CPUs’ `index1` entries in this fixture set.

### FILE: `.../level`
- **Purpose**: Declares cache hierarchy level.
- **Important config/symbol**: `1` (L1 cache).
- **Dependencies / integration role**: Interpreted jointly with `type=Instruction` to classify this as L1I.
- **Risks**: Wrong level would mislabel cache in generated capabilities XML and test expectations.
- **Study note**: Check that sibling `index0/index2/...` represent expected other levels/types for AMD topology realism.

### FILE: `.../number_of_sets`
- **Purpose**: Cache geometry input.
- **Important config/symbol**: `64` sets.
- **Dependencies / integration role**: With line size, associativity, and partition, enables size cross-checks by parser/tests.
- **Risks**: Parsing as string without numeric validation may miss impossible geometries.
- **Study note**: `64 sets * 8 ways * 64B * 1 partition = 32768B (32K)` matches `size`.

### FILE: `.../physical_line_partition`
- **Purpose**: Hardware partition factor in cache-size geometry.
- **Important config/symbol**: `1`.
- **Dependencies / integration role**: Multiplier in size derivation logic where implemented.
- **Risks**: Ignoring this field is usually harmless for `1`, but becomes a latent bug for non-`1` fixtures/hardware.
- **Study note**: Good baseline fixture value for common CPUs; keep parser path covered with additional non-1 tests elsewhere.

### FILE: `.../shared_cpu_list`
- **Purpose**: Human-readable CPU-sharing topology for this cache.
- **Important config/symbol**: `26,58`.
- **Dependencies / integration role**: Should align with `shared_cpu_map`; influences how libvirt groups per-core/thread cache sharing.
- **Risks**: Divergence from `shared_cpu_map` can expose parser precedence/consistency issues.
- **Study note**: Pattern suggests SMT siblings sharing L1I (CPU26 with CPU58).

### FILE: `.../shared_cpu_map`
- **Purpose**: Bitmask form of shared CPU topology.
- **Important config/symbol**: `04000000,04000000` (multiword CPU mask representation).
- **Dependencies / integration role**: Alternative to `shared_cpu_list`; parsers may prefer one format or validate both.
- **Risks**: Endianness/word-order bugs are common when decoding comma-separated hex CPU masks.
- **Study note**: Cross-check decoded mask corresponds exactly to CPUs `26` and `58`.

### FILE: `.../size`
- **Purpose**: Exposes cache capacity string as reported by sysfs.
- **Important config/symbol**: `32K`.
- **Dependencies / integration role**: Directly serialized/parsed in capability generation; also sanity-checked against geometry fields.
- **Risks**: Suffix parsing (`K`) and base-2 vs base-10 interpretation can cause subtle test mismatches.
- **Study note**: Here it is consistent with geometry-derived 32 KiB.

### FILE: `.../type`
- **Purpose**: Classifies cache function.
- **Important config/symbol**: `Instruction`.
- **Dependencies / integration role**: Combined with `level` to label cache node (L1 instruction cache) in generated XML topology.
- **Risks**: Case-sensitive parsing or enum mapping bugs (`Instruction` vs `Data`/`Unified`).
- **Study note**: Ensure tests cover all type variants, not only `Instruction`.

### FILE: `.../uevent`
- **Purpose**: Placeholder for sysfs uevent metadata in fixture tree.
- **Important config/symbol**: Empty content.
- **Dependencies / integration role**: Signals parser should tolerate missing/empty uevent data for cache nodes.
- **Risks**: Code assuming non-empty file may fail on realistic minimal sysfs snapshots.
- **Study note**: Useful negative-path fixture; retain to prevent regressions in robust file-reading logic.

### FILE: `.../ways_of_associativity`
- **Purpose**: Cache associativity parameter.
- **Important config/symbol**: `8` ways.
- **Dependencies / integration role**: Part of cache geometry used for size verification and topology reporting.
- **Risks**: Integer parsing and validation gaps can allow invalid/non-numeric values through tests.
- **Study note**: With current sibling values, this confirms an 8-way 32K L1I configuration shared by CPUs 26/58.

