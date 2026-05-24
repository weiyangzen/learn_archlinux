# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/cache/index3/physical_line_partition

Source group: `group-030665-67771cac0435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu26/cache/index3/coherency_line_size`
- **Purpose**: Mock sysfs value for L3 cache line size (bytes) for CPU26 in a libvirt capability test dataset.
- **Important config**: `64` implies 64-byte cache lines.
- **Dependencies**: Consumed with other `cache/index3/*` attributes to reconstruct one cache descriptor.
- **Integration role**: Feeds `vircaps2xml` parsing/serialization of cache topology in `linux-resctrl-mba_MBps` tests.
- **Risks**: If parser assumes different units or missing file handling, topology output can diverge.
- **Study notes**: Compare with line-size handling in libvirt’s sysfs cache parsing logic.

### FILE: `.../cpu26/cache/index3/id`
- **Purpose**: Cache instance identifier for this cache index.
- **Important config**: `0` suggests this cache object is in cache-ID group 0.
- **Dependencies**: Interpreted alongside `shared_cpu_list/map` to determine sharing scope.
- **Integration role**: Helps libvirt map per-CPU entries into shared cache objects.
- **Risks**: Ambiguous/duplicate IDs across fixtures can hide dedup bugs.
- **Study notes**: Check whether libvirt keys by `(level,type,id)` or by per-CPU path.

### FILE: `.../cpu26/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Important config**: `3` => L3 cache.
- **Dependencies**: Must align with size/type/sharing data.
- **Integration role**: Drives emitted `<cache level='3'>`-style capability fields.
- **Risks**: Wrong level would misclassify LLC vs private cache behavior in tests.
- **Study notes**: Validate how level affects resctrl-related capability generation.

### FILE: `.../cpu26/cache/index3/number_of_sets`
- **Purpose**: Cache geometry parameter (set count).
- **Important config**: `32768`.
- **Dependencies**: Used with `ways_of_associativity`, `coherency_line_size`, and `physical_line_partition`.
- **Integration role**: Enables derived size/consistency checks by parser logic.
- **Risks**: Geometry may not exactly match rounded `size` string representation.
- **Study notes**: Verify whether libvirt trusts `size` directly or recomputes from geometry.

### FILE: `.../cpu26/cache/index3/physical_line_partition`
- **Purpose**: Cache partitioning geometry parameter.
- **Important config**: `1` physical line partition.
- **Dependencies**: Part of sysfs cache formula inputs.
- **Integration role**: Included for completeness of Linux cache sysfs emulation in test fixture.
- **Risks**: Rarely-used field may be ignored; regressions may go unnoticed.
- **Study notes**: Confirm if this value is parsed or intentionally skipped by libvirt.

### FILE: `.../cpu26/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this L3 cache.
- **Important config**: Even CPUs `0..46` (step 2), 24 logical CPUs sharing.
- **Dependencies**: Should correspond to `shared_cpu_map`.
- **Integration role**: Critical for NUMA/cache sharing topology in capabilities output.
- **Risks**: List/map mismatch can expose parser preference bugs (list vs bitmap source of truth).
- **Study notes**: Check if fixture models one thread per core pattern or filtered CPU online set.

### FILE: `.../cpu26/cache/index3/shared_cpu_map`
- **Purpose**: Bitmap form of CPUs sharing the cache.
- **Important config**: `5555,55555555` (hex-style cpumap encoding with alternating bits).
- **Dependencies**: Must represent same CPU set as `shared_cpu_list`.
- **Integration role**: Tests bitmap parsing and normalization behavior.
- **Risks**: Endianness/segment-order parsing bugs are common with cpumap strings.
- **Study notes**: Cross-check decoded bitmap equals the listed even CPUs.

### FILE: `.../cpu26/cache/index3/size`
- **Purpose**: Reported cache capacity string.
- **Important config**: `30720K` (30 MiB class LLC).
- **Dependencies**: Should be coherent with geometry fields.
- **Integration role**: Directly influences serialized cache size in generated capabilities XML.
- **Risks**: Unit parsing (`K` vs KiB) can cause off-by-1024-style output differences.
- **Study notes**: Compare emitted XML unit conventions against expected golden data.

### FILE: `.../cpu26/cache/index3/type`
- **Purpose**: Cache type classification.
- **Important config**: `Unified`.
- **Dependencies**: Interpreted with `level` to classify LLC behavior.
- **Integration role**: Affects `<cache>` type fields and capability semantics.
- **Risks**: Mis-typing (Instruction/Data/Unified) alters guest tuning decisions in downstream logic.
- **Study notes**: Confirm enum/string mapping robustness in parser.

### FILE: `.../cpu26/cache/index3/uevent`
- **Purpose**: Placeholder for kernel uevent metadata in sysfs cache directory.
- **Important config**: Empty content.
- **Dependencies**: Usually optional for cache topology parsing.
- **Integration role**: Ensures fixture reflects real sysfs structure, including empty/non-essential files.
- **Risks**: Code that assumes non-empty file could fail unexpectedly.
- **Study notes**: Validate empty-file handling paths (read success with zero-length payload).

### FILE: `.../cpu26/cache/index3/ways_of_associativity`
- **Purpose**: Cache associativity parameter.
- **Important config**: `15` ways.
- **Dependencies**: Combined with sets/line size/partition for geometry.
- **Integration role**: Supports full cache attribute parsing in libvirt test coverage.
- **Risks**: Non-power-of-two-looking value can expose assumptions in validation logic.
- **Study notes**: Check whether libvirt treats associativity as opaque integer vs sanity-checked value.

