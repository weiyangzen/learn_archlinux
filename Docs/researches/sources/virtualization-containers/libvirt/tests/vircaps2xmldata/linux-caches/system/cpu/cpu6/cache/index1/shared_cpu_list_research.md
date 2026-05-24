# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/shared_cpu_list

Source group: `group-029893-16f53fd34e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/id`
- **Purpose**: Fixture value for cache identifier in a libvirt `vircaps2xml` test input tree (sysfs-style CPU cache data).
- **Important symbol/config**: `3` (cache ID for `cpu6/cache/index1`).
- **Dependencies**: Interpreted together with sibling fields (`level`, `type`, `size`, sharing info) under the same cache index.
- **Integration role**: Helps test whether libvirt correctly reads and preserves cache identity when converting host capabilities to XML.
- **Risks**: If inconsistent with sibling cache metadata, tests may validate unrealistic topology or mask parser issues.
- **Study notes**: In Linux sysfs cache layout, `id` disambiguates cache instances that may be shared across CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Must align with `type=Instruction` and typical L1 sizing/sharing data in neighboring files.
- **Integration role**: Drives XML cache-level output and hierarchy validation in capability conversion tests.
- **Risks**: Wrong level value can misclassify cache in generated XML, causing topology regressions.
- **Study notes**: `index*` ordering is not always semantic by itself; explicit `level` is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: `6-7` (cache shared by CPUs 6 and 7).
- **Dependencies**: Should match `shared_cpu_map` bitmask and cache `id`.
- **Integration role**: Used to verify libvirt’s cache-sharing topology extraction and XML serialization.
- **Risks**: List/map mismatch can create ambiguous expected behavior and brittle tests.
- **Study notes**: Range notation (`a-b`) is standard cpulist format in sysfs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `c0` (hex CPU mask corresponding to CPUs 6 and 7).
- **Dependencies**: Must be consistent with `shared_cpu_list=6-7`.
- **Integration role**: Tests parser handling of cpumask representation alongside list representation.
- **Risks**: Endianness/bit-order assumptions in parsers can misread masks; fixture consistency is critical.
- **Study notes**: For this dataset, mask and list provide cross-checkable redundancy.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/size`
- **Purpose**: Cache capacity for this entry.
- **Important symbol/config**: `32K`.
- **Dependencies**: Semantically tied to `level=1` and `type=Instruction`.
- **Integration role**: Validates libvirt’s size parsing/unit handling during caps-to-XML conversion.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can produce incorrect XML numeric values.
- **Study notes**: Sysfs exposes size as a string with unit suffix, so normalization logic matters in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/cache/index1/type`
- **Purpose**: Declares cache function category.
- **Important symbol/config**: `Instruction` (L1I cache).
- **Dependencies**: Must align with `level`, `size`, and sharing metadata for coherent topology.
- **Integration role**: Ensures libvirt emits correct cache-type fields in host capabilities XML.
- **Risks**: Mis-typed value can collapse instruction/data distinction and hide regressions in XML mapping.
- **Study notes**: Distinguishing `Instruction` vs `Data` vs `Unified` is key to accurate CPU cache modeling.

