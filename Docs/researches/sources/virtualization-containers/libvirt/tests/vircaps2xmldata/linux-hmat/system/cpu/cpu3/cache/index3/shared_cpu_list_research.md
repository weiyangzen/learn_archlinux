# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/shared_cpu_list

Source group: `group-029993-872dffb93d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/id`

- **Purpose**: Provides the cache ID for `cpu3` cache `index3` in the synthetic Linux sysfs test fixture.
- **Important symbol/config**: Value `3` (cache identifier).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) under the same `index3` directory.
- **Integration role**: Feeds libvirt capability conversion tests (`vircaps2xml`) that model CPU cache topology.
- **Risks**: ID uniqueness assumptions can be fragile across platforms; test data here is intentionally simple and may not reflect real-world irregular IDs.
- **Study notes**: Treat this as fixture metadata, not a computed value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/level`

- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `3` (L3 cache).
- **Dependencies**: Must be interpreted with `type` and `size` to describe the cache meaningfully.
- **Integration role**: Validates that libvirt parses and emits correct cache-level information in generated capabilities XML.
- **Risks**: Parser logic must not hardcode only L1/L2 patterns; L3 and beyond should be handled generically.
- **Study notes**: In Linux cache sysfs, `level` is numeric text; this fixture follows that format exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/shared_cpu_list`

- **Purpose**: Indicates which logical CPUs share this cache instance.
- **Important symbol/config**: Value `3` (only CPU 3 shares it in this fixture).
- **Dependencies**: Semantically tied to CPU topology data and cache `id`; real systems may show ranges/lists (e.g., `0-3,8-11`).
- **Integration role**: Exercises cache-sharing parsing and XML topology mapping in tests.
- **Risks**: This single-value case is minimal; it may not catch parser bugs around list/range syntax.
- **Study notes**: Good fixture anchor for “private cache” behavior, but insufficient alone for complex sharing scenarios.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/size`

- **Purpose**: Supplies cache capacity for this cache entry.
- **Important symbol/config**: Value `16384K` (16 MiB-class textual Linux format).
- **Dependencies**: Depends on parser unit handling (`K` suffix) and conversion to internal numeric representation.
- **Integration role**: Confirms that size strings from sysfs are correctly normalized in vircaps-to-XML output.
- **Risks**: Unit parsing/normalization bugs (KiB vs KB assumptions) can cause subtle mismatches in expected XML.
- **Study notes**: Keep track of whether libvirt preserves original units or stores canonical bytes/KiB internally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu3/cache/index3/type`

- **Purpose**: Defines cache type/classification.
- **Important symbol/config**: Value `Unified` (combined instruction+data cache).
- **Dependencies**: Interacts with `level` and `size` to form complete cache descriptor semantics.
- **Integration role**: Tests type mapping from Linux sysfs strings to libvirt’s capability model/XML.
- **Risks**: Case-sensitivity or enum-mapping issues if parser expects specific spellings; fixture uses standard kernel spelling.
- **Study notes**: Complementary to other possible types (`Data`, `Instruction`) that should be covered in broader fixture sets.

