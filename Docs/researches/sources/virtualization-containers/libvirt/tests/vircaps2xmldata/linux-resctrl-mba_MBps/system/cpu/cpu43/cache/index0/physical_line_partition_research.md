# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/cache/index0/physical_line_partition

Source group: `group-030795-2df3bf674ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/cache/index0/coherency_line_size`
- **Purpose**: Snapshot of sysfs cache line size for CPU43 `index0` cache.
- **Key value/symbol**: `64` (bytes per cache line).
- **Dependencies**: Interpreted with `number_of_sets`, `ways_of_associativity`, `physical_line_partition` to validate cache capacity.
- **Integration role**: Feeds libvirt capability parsing tests that reconstruct cache topology in XML.
- **Risks**: Unit assumptions (bytes) must stay consistent; parser bugs can mis-scale cache calculations.
- **Study notes**: With other fields, size check is consistent: `64 * 64 * 12 * 1 = 49152` bytes (`48K`).

### `.../index0/id`
- **Purpose**: Kernel cache identifier for this cache instance.
- **Key value/symbol**: `67`.
- **Dependencies**: Used alongside `level`/`type` to distinguish cache objects.
- **Integration role**: Helps preserve stable cache-node identity in test fixtures.
- **Risks**: ID is platform/kernel-specific; treating it as globally stable across hosts is unsafe.
- **Study notes**: Best treated as opaque metadata, not semantic ordering.

### `.../index0/level`
- **Purpose**: Cache hierarchy level.
- **Key value/symbol**: `1` (L1).
- **Dependencies**: Must align with `type=Data` for L1D interpretation.
- **Integration role**: Validates that libvirt emits correct cache level in capabilities XML.
- **Risks**: Misparsed level causes wrong topology representation.
- **Study notes**: Confirms this entry is L1 data cache, not unified L2/L3.

### `.../index0/number_of_sets`
- **Purpose**: Number of cache sets.
- **Key value/symbol**: `64`.
- **Dependencies**: Multiplies with line size and associativity for total size.
- **Integration role**: Structural cache parameter used by parser and regression tests.
- **Risks**: Numeric parsing errors can silently distort reported cache size.
- **Study notes**: Combined formula matches `size=48K`.

### `.../index0/physical_line_partition`
- **Purpose**: Physical line partition factor.
- **Key value/symbol**: `1`.
- **Dependencies**: Included in cache size formula.
- **Integration role**: Ensures parser handles full kernel cache schema, even when neutral (`1`).
- **Risks**: Ignoring this field may break correctness on systems where value differs.
- **Study notes**: Here it has no scaling effect.

### `.../index0/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Key value/symbol**: `19,43`.
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Integration role**: Critical for cache-sharing topology exported by libvirt.
- **Risks**: List/map mismatch handling is a parser edge case.
- **Study notes**: Indicates cache shared by exactly two logical CPUs.

### `.../index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Key value/symbol**: `0800,00080000`.
- **Dependencies**: Alternative encoding of `shared_cpu_list`.
- **Integration role**: Tests mask parsing and CPU affinity topology logic.
- **Risks**: Endianness/chunk-order mistakes can map wrong CPUs.
- **Study notes**: Should decode to the same CPU pair as the list (`19` and `43`).

### `.../index0/size`
- **Purpose**: Kernel-reported cache capacity string.
- **Key value/symbol**: `48K`.
- **Dependencies**: Must be consistent with derived size from line/sets/ways/partition fields.
- **Integration role**: Direct value consumed/compared in XML capability output tests.
- **Risks**: String-unit parsing (`K`) can vary by implementation if not normalized.
- **Study notes**: Matches computed `49152` bytes.

### `.../index0/type`
- **Purpose**: Cache function category.
- **Key value/symbol**: `Data`.
- **Dependencies**: Interpreted together with `level` and index path.
- **Integration role**: Ensures libvirt identifies this as L1 data cache in capabilities.
- **Risks**: Type misclassification affects scheduling/topology consumers.
- **Study notes**: Confirms `index0` here is L1D, not instruction cache.

### `.../index0/uevent`
- **Purpose**: Sysfs uevent metadata placeholder for this node.
- **Key value/symbol**: empty content.
- **Dependencies**: None in this fixture.
- **Integration role**: Verifies parser tolerates empty auxiliary files.
- **Risks**: Code assuming non-empty text may fail on real sysfs snapshots.
- **Study notes**: Treat as optional/ignorable in capability extraction.

### `.../index0/ways_of_associativity`
- **Purpose**: Cache associativity (ways).
- **Key value/symbol**: `12`.
- **Dependencies**: Used with sets and line size for total cache size.
- **Integration role**: Core cache-geometry attribute for vircaps test output.
- **Risks**: Incorrect integer handling breaks geometry and derived metrics.
- **Study notes**: Non-power-of-two associativity (`12`) is valid and should not be rejected by parser.

