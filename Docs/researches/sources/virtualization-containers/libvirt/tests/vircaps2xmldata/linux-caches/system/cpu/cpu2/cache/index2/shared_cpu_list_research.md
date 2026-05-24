# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/shared_cpu_list

Source group: `group-029874-1513483e33f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/id`

- **Purpose**: Fixture value for Linux sysfs cache `id` at `cpu2/cache/index2`, used by libvirt cache-topology parsing tests.
- **Important symbol/config**: Value is `1` (cache identifier within this CPU’s cache entries).
- **Dependencies**: Interpreted together with sibling cache files (`level`, `type`, `size`, sharing fields).
- **Integration role**: Helps test whether `vircaps2xml` preserves/uses cache identity when building capabilities XML.
- **Risks**: Cache `id` semantics can vary by kernel/platform; tests may be brittle if parser assumes global uniqueness.
- **Study notes**: Treat as fixture data, not universal hardware truth.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/level`

- **Purpose**: Defines cache hierarchy level for this cache index in test input.
- **Important symbol/config**: Value is `2` (L2 cache).
- **Dependencies**: Must align with `type=Unified`, `size=256K`, and sharing mask/list.
- **Integration role**: Verifies level-specific XML emission and topology grouping logic.
- **Risks**: Misinterpretation of level numbering would cause incorrect XML cache classification.
- **Study notes**: In Linux sysfs cache model, `level` is numeric and parser should not hardcode assumptions beyond mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/shared_cpu_list`

- **Purpose**: Human-readable CPU set sharing this cache.
- **Important symbol/config**: Value is `2-3` (CPUs 2 and 3 share this cache).
- **Dependencies**: Should correspond to `shared_cpu_map=0c`.
- **Integration role**: Tests parser handling of list-form CPU affinity for shared cache domains.
- **Risks**: Range parsing bugs (`2-3`) can break cache-sharing topology in output.
- **Study notes**: Good cross-check target against bitmap form in the paired file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/shared_cpu_map`

- **Purpose**: Bitmap form of CPUs sharing this cache.
- **Important symbol/config**: Value is `0c` (binary `1100`, matching CPUs 2 and 3).
- **Dependencies**: Must stay consistent with `shared_cpu_list=2-3`.
- **Integration role**: Exercises parser logic for cpumap decoding and consistency in XML topology.
- **Risks**: Endianness/bit-order assumptions can mis-map CPUs.
- **Study notes**: Validate parser output against both map and list representations if both are consumed.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/size`

- **Purpose**: Cache capacity fixture field.
- **Important symbol/config**: Value is `256K`.
- **Dependencies**: Contextualized by `level=2` and `type=Unified`.
- **Integration role**: Confirms size parsing/unit normalization in capabilities XML generation.
- **Risks**: Unit parsing (`K` suffix) may fail if code expects bytes or different suffix style.
- **Study notes**: Check whether libvirt normalizes to KiB/bytes internally and keeps deterministic formatting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index2/type`

- **Purpose**: Declares cache functional type in fixture data.
- **Important symbol/config**: Value is `Unified` (combined instruction/data cache).
- **Dependencies**: Interacts with `level` and sharing metadata when building cache descriptors.
- **Integration role**: Ensures parser correctly maps sysfs cache type strings to XML schema fields/enums.
- **Risks**: String-matching fragility (case/expected vocabulary) could misclassify cache type.
- **Study notes**: Compare handling with other possible sysfs values (`Data`, `Instruction`) in adjacent tests if available.

