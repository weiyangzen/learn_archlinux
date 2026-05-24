# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/physical_line_partition

Source group: `group-030453-6238e369bf2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/coherency_line_size`
- Purpose: Captures the cache line size exported by Linux sysfs for `cpu60` `index0`.
- Important value: `64` (bytes), consistent with typical L1D line size.
- Dependencies: Linux cache sysfs ABI (`.../cache/index*/coherency_line_size`) and libvirt test parser expecting numeric text.
- Integration role: Contributes to cache geometry used when converting host capabilities into XML in `vircaps2xml` test data.
- Risks: Unit assumptions (bytes) must remain explicit; parser must tolerate trailing newline-only files.
- Study notes: Cross-check with `number_of_sets` and `ways_of_associativity` to validate total size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/id`
- Purpose: Stores kernel-reported cache ID for this cache instance.
- Important value: `40` (opaque identifier, not a level/type).
- Dependencies: Linux sysfs cache ID semantics; consumer should treat as identifier, not compute from it.
- Integration role: Helps distinguish shared cache instances when mapping topology.
- Risks: ID stability across kernels/hosts is not guaranteed; tests using literal IDs can be brittle.
- Study notes: Useful mainly for correlation with other CPUs sharing this cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/level`
- Purpose: Declares cache hierarchy level.
- Important value: `1` (L1 cache).
- Dependencies: Linux sysfs `level` file and parser mapping level to XML schema fields.
- Integration role: Drives placement in cache hierarchy output.
- Risks: Misclassification if parser infers level from index instead of this file.
- Study notes: Combined with `type=Data` indicates L1D specifically.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/number_of_sets`
- Purpose: Exposes cache set count.
- Important value: `64`.
- Dependencies: Sysfs ABI and arithmetic with `coherency_line_size`, `ways_of_associativity`, `physical_line_partition`.
- Integration role: Part of cache geometry reconstruction.
- Risks: Treating this as string-only metadata misses validation opportunities.
- Study notes: `64 sets * 8 ways * 64B * 1 partition = 32768B`, matching `size=32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/physical_line_partition`
- Purpose: Reports physical line partition factor.
- Important value: `1` (no extra partition multiplier beyond line size).
- Dependencies: Linux cacheinfo semantics; geometry formula consumers.
- Integration role: Needed for accurate size/shape calculations in capability export.
- Risks: Some implementations ignore this field; that can break non-`1` platforms.
- Study notes: Here it is neutral but still important for parser completeness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/shared_cpu_list`
- Purpose: Human-readable CPU list sharing this cache.
- Important value: `28,60`.
- Dependencies: CPU topology enumeration and list parser handling commas/ranges.
- Integration role: Establishes cache-sharing relationships for topology in generated XML.
- Risks: Parsers that only handle ranges or only single IDs may fail.
- Study notes: Suggests this L1D is shared by SMT siblings (inference from pair pattern only).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/shared_cpu_map`
- Purpose: Bitmask form of CPUs sharing this cache.
- Important value: `10000000,10000000`.
- Dependencies: Kernel cpumask formatting rules and parser endianness/chunk-order handling.
- Integration role: Machine-friendly alternative to `shared_cpu_list`; useful for robust topology parsing tests.
- Risks: High risk of misread due to cpumask word order assumptions.
- Study notes: Should correspond to the same CPUs as `shared_cpu_list` (`28,60`) and is good for cross-validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/size`
- Purpose: Kernel-reported cache size string.
- Important value: `32K`.
- Dependencies: Parser support for suffixed units (`K`).
- Integration role: Directly emitted or normalized into capability XML cache size fields.
- Risks: `K` vs `KB/KiB` interpretation differences if parser is inconsistent.
- Study notes: Numerically consistent with other geometry fields in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/type`
- Purpose: Declares cache type.
- Important value: `Data`.
- Dependencies: Mapping of Linux type strings (`Data`, `Instruction`, `Unified`) to libvirt internal/XML representation.
- Integration role: Distinguishes L1D from L1I in topology export and tests.
- Risks: Case-sensitive parsing or incomplete enum handling can cause drop/mislabel.
- Study notes: With `level=1`, this entry is L1 data cache (`index0` commonly L1D, inferred).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/uevent`
- Purpose: Placeholder for kernel uevent metadata for this sysfs node.
- Important value: empty content.
- Dependencies: File existence handling in parsers.
- Integration role: Confirms test fixture includes optional/empty sysfs files without breaking conversion.
- Risks: Code that assumes non-empty content may fail or emit noise.
- Study notes: Empty here appears intentional and should be treated as benign.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/cache/index0/ways_of_associativity`
- Purpose: Reports associativity (number of ways).
- Important value: `8`.
- Dependencies: Geometry parsing and optional validation with `size`.
- Integration role: Completes cache shape for capability modeling.
- Risks: Mishandling special values seen on some systems (e.g., fully associative markers) could generalize poorly.
- Study notes: Together with sets/line size confirms a 32K, 8-way L1D layout in this fixture.

