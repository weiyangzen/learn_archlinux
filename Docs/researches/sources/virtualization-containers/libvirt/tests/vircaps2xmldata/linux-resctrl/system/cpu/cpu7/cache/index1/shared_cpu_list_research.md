# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/shared_cpu_list

Source group: `group-030951-520b6c8eb56b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/id`

- **Purpose**: Test-fixture value for sysfs cache ID of `cpu7` `index1`.
- **Important symbol/config**: `9` (cache identifier).
- **Dependencies**: Consumed by libvirt test logic that emulates/reads Linux cache topology under `vircaps2xmldata`.
- **Integration role**: Helps correlate this cache entry with other CPUs/cache indices when building capability XML.
- **Risks**: If parser assumes contiguous/small IDs, nontrivial ID values like `9` may expose mapping bugs.
- **Study notes**: Treat as opaque identifier; avoid semantic assumptions beyond identity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/level`

- **Purpose**: Declares cache hierarchy level for this cache node.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Used with `type`, `size`, and sharing fields to classify cache in generated capabilities.
- **Integration role**: Distinguishes L1 characteristics from higher-level shared caches in topology output.
- **Risks**: Incorrect level interpretation would misreport cache hierarchy in XML/capability consumers.
- **Study notes**: Validate level parsing as integer and ensure consistent formatting in output model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing set for this cache.
- **Important symbol/config**: `7` (only CPU 7 shares it).
- **Dependencies**: Should align with `shared_cpu_map`.
- **Integration role**: Confirms this L1 cache is private to one logical CPU in the fixture.
- **Risks**: Divergence from bitmap file (`shared_cpu_map`) can cause inconsistent topology behavior in tests.
- **Study notes**: Cross-check list/map parity is a key validation point.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/shared_cpu_map`

- **Purpose**: Bitmap-form CPU sharing mask for this cache.
- **Important symbol/config**: `080` (hex-style mask indicating CPU7 bit).
- **Dependencies**: Must semantically match `shared_cpu_list` (`7`).
- **Integration role**: Exercises bitmap parsing path used by topology detection.
- **Risks**: Parsing bugs around leading zeros, width, or base handling can miscompute sharing sets.
- **Study notes**: Confirm parser treats mask format exactly as Linux sysfs emits it.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/size`

- **Purpose**: Capacity value for this cache entry.
- **Important symbol/config**: `32K`.
- **Dependencies**: Parsed alongside `level/type` to report cache properties.
- **Integration role**: Represents typical L1 instruction-cache size in capability output.
- **Risks**: Unit parsing (`K`) and numeric conversion errors can produce wrong byte sizes.
- **Study notes**: Verify normalization rules (e.g., KiB vs KB assumptions) in parser/tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index1/type`

- **Purpose**: Cache content type descriptor.
- **Important symbol/config**: `Instruction`.
- **Dependencies**: Interpreted with `level` to classify as L1I cache.
- **Integration role**: Enables split I-cache vs D-cache modeling in generated capabilities.
- **Risks**: Case-sensitive/string-enum mismatches may misclassify or reject valid sysfs values.
- **Study notes**: Ensure enum mapping includes exact Linux spelling for instruction cache type.

