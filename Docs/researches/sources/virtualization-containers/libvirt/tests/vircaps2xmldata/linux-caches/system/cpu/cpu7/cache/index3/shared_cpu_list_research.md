# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/shared_cpu_list

Source group: `group-029900-4a9ffb90fc02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/id`

- **Purpose**: Encodes cache instance identifier for `cpu7` `index3`; value `0` likely denotes a package-wide shared cache object in this fixture.
- **Important symbol/config**: `id=0`.
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `shared_cpu_list/map`, `size`).
- **Integration role**: Input to libvirt `vircaps2xml` test data that models Linux sysfs CPU cache topology.
- **Risks**: `id` semantics can vary across kernels/architectures; tests may overfit if parser assumes globally stable meaning.
- **Study notes**: Treat `id` as opaque numeric metadata unless parser contract explicitly defines stronger behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/level`

- **Purpose**: Declares cache hierarchy level for this cache node.
- **Important symbol/config**: `level=3` (L3).
- **Dependencies**: Must align with `type=Unified`, `size=8192K`, and sharing fields for coherent topology.
- **Integration role**: Drives XML capability output for cache level reporting.
- **Risks**: Level numbering assumptions (e.g., non-standard hierarchies) can break portability if hardcoded.
- **Study notes**: In this fixture, `index3` maps to L3 for `cpu7`; index number itself is not guaranteed to equal level in all environments.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/shared_cpu_list`

- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: `shared_cpu_list=0-7`.
- **Dependencies**: Should match bitmap in `shared_cpu_map` (`ff`) and be consistent with per-CPU cache entries.
- **Integration role**: Lets tests verify parser handling of list-form shared CPU topology.
- **Risks**: Parser bugs in range expansion (`0-7`) can misreport cache sharing/NUMA affinity.
- **Study notes**: Indicates this cache is shared across eight logical CPUs in the fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/shared_cpu_map`

- **Purpose**: Bitmask form of cache-sharing CPU set.
- **Important symbol/config**: `shared_cpu_map=ff` (binary `11111111`, CPUs 0–7).
- **Dependencies**: Must correspond to `shared_cpu_list=0-7`; both forms may be parsed/compared.
- **Integration role**: Exercises bitmap parsing path in capability conversion tests.
- **Risks**: Endianness/format interpretation errors (hex chunks, separators) are common in CPU mask parsing.
- **Study notes**: This fixture provides both canonical forms, useful for cross-validation in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/size`

- **Purpose**: Reports cache capacity string for this cache node.
- **Important symbol/config**: `size=8192K` (8 MiB class, unit-suffixed text).
- **Dependencies**: Combined with `level=3` and `type=Unified` to describe L3 characteristics.
- **Integration role**: Validates size parsing/normalization in libvirt capability XML generation.
- **Risks**: Unit parsing (`K` suffix) and integer conversion can cause off-by-1024/1000 issues if mishandled.
- **Study notes**: Keep parsing logic tolerant of sysfs textual units rather than assuming raw bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu7/cache/index3/type`

- **Purpose**: Declares cache function class.
- **Important symbol/config**: `type=Unified`.
- **Dependencies**: Interacts with `level` and `size` to render cache descriptions in output XML.
- **Integration role**: Ensures libvirt test coverage for unified-cache classification (vs instruction/data split).
- **Risks**: Enum mapping mismatches (case sensitivity or unexpected type strings) can break conversion.
- **Study notes**: This value suggests a shared L3 serving both instruction and data paths in the fixture model.

