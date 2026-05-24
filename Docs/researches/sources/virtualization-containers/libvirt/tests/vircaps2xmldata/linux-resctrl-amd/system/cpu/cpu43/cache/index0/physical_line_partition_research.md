# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/physical_line_partition

Source group: `group-030320-de358f498ba7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/coherency_line_size`
- **Purpose**: Records cache line size for CPU43 cache `index0`.
- **Important symbol/config**: `64` (bytes).
- **Dependencies**: Interpreted with `size`, `number_of_sets`, `ways_of_associativity`, `physical_line_partition`.
- **Integration role**: Fixture input for libvirt’s sysfs cache parsing in `vircaps2xml` tests.
- **Risks**: Unit assumptions (bytes) must match parser expectations.
- **Study notes**: Consistent with typical x86 L1D line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/id`
- **Purpose**: Provides kernel cache ID for this cache instance.
- **Important symbol/config**: `27`.
- **Dependencies**: Used alongside `shared_cpu_list/map` to identify shared cache instance across CPUs.
- **Integration role**: Helps verify stable cache topology mapping in test conversion output.
- **Risks**: ID meaning is kernel/sysfs-defined; tests should not over-assume global ordering.
- **Study notes**: Numeric ID is not cache level/type by itself.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/level`
- **Purpose**: Declares cache hierarchy level.
- **Important symbol/config**: `1` (L1).
- **Dependencies**: Interpreted with `type=Data` to form “L1 Data cache”.
- **Integration role**: Drives capability/topology reporting in generated XML.
- **Risks**: Parser must correctly combine level+type, not level alone.
- **Study notes**: `index0` here corresponds to L1D in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/number_of_sets`
- **Purpose**: Exposes cache set count.
- **Important symbol/config**: `64`.
- **Dependencies**: Works with line size, associativity, partition to validate total size.
- **Integration role**: Enables computed consistency checks in topology parsers/tests.
- **Risks**: Misread as bytes would break derived-size logic.
- **Study notes**: With current fixture values, `64*64*8*1 = 32768` bytes (32K).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/physical_line_partition`
- **Purpose**: Specifies physical line partition factor.
- **Important symbol/config**: `1`.
- **Dependencies**: Included in cache-size derivation formula.
- **Integration role**: Completes set/way/line metadata for parser correctness.
- **Risks**: Often overlooked field; parser omissions can cause subtle size mismatches.
- **Study notes**: Value `1` means no additional partition multiplier effect.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/shared_cpu_list`
- **Purpose**: Lists logical CPUs sharing this cache.
- **Important symbol/config**: `11,43`.
- **Dependencies**: Should align with `shared_cpu_map`.
- **Integration role**: Critical for cache-sharing topology emitted by libvirt capabilities.
- **Risks**: String parsing of comma-separated lists; ordering assumptions can cause fragile tests.
- **Study notes**: Indicates this L1D is shared between two logical CPUs in fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask representation of CPUs sharing this cache.
- **Important symbol/config**: `00000800,00000800`.
- **Dependencies**: Must correspond to `shared_cpu_list` semantics.
- **Integration role**: Alternative kernel format that parsers may consume/validate.
- **Risks**: Endianness/word-splitting interpretation errors; hex mask parsing bugs.
- **Study notes**: Serves as topology cross-check against list form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/size`
- **Purpose**: Human-readable cache size field.
- **Important symbol/config**: `32K`.
- **Dependencies**: Should match derived size from sets/ways/line/partition.
- **Integration role**: Parsed into capacity values for capability XML.
- **Risks**: Suffix parsing (`K`) and base assumptions can differ across implementations.
- **Study notes**: Consistent with `64 * 64 * 8 * 1 = 32 KiB`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/type`
- **Purpose**: Cache functional type classification.
- **Important symbol/config**: `Data`.
- **Dependencies**: Combined with `level` and size/topology attributes.
- **Integration role**: Influences how cache is labeled in generated capabilities.
- **Risks**: Case-sensitive parsing or unsupported enum mapping.
- **Study notes**: Distinguishes from `Instruction`/`Unified` cache entries at other indexes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/uevent`
- **Purpose**: Placeholder for uevent metadata in sysfs fixture.
- **Important symbol/config**: Empty content.
- **Dependencies**: None for cache geometry parsing.
- **Integration role**: Ensures parser/test behavior is robust when optional sysfs node is empty.
- **Risks**: Parsers that assume non-empty file may fail unexpectedly.
- **Study notes**: Empty `uevent` is valid in synthetic test datasets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu43/cache/index0/ways_of_associativity`
- **Purpose**: Captures cache associativity.
- **Important symbol/config**: `8` (8-way).
- **Dependencies**: Combined with sets/line/partition for total capacity validation.
- **Integration role**: Used in topology richness and correctness checks in capabilities conversion.
- **Risks**: Numeric parsing errors or misinterpretation of `0`/special values in other datasets.
- **Study notes**: Here it aligns exactly with reported `32K` size when combined with sibling fields.

