# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/shared_cpu_list

Source group: `group-030963-ef7a265eafc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/id`
- **Purpose**: Test fixture value for cache ID in a mocked sysfs tree used by libvirt capability/resctrl parsing tests.
- **Important symbol/config**: `11` (cache identifier for this cache index).
- **Dependencies**: Consumed with sibling files under the same `index1/` directory (`level`, `type`, `size`, sharing fields).
- **Integration role**: Helps libvirt map cache instances consistently when building capability XML from Linux cache topology.
- **Risks**: If ID is inconsistent with other fixture entries, tests may validate wrong cache-group relationships.
- **Study notes**: Treat as data-only; meaning depends on parser expectations in vircaps2xml test code.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/level`
- **Purpose**: Encodes cache hierarchy level for `cpu9/index1` fixture.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Interpreted jointly with `type` and `size` to classify cache (e.g., L1I/L1D style distinctions).
- **Integration role**: Affects how generated capabilities represent per-level cache topology.
- **Risks**: Wrong level can misclassify cache in output XML and break topology assertions.
- **Study notes**: In Linux sysfs cache schema, `level` is numeric and parser-sensitive.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache entry.
- **Important symbol/config**: `9` (only CPU 9 shares this cache in fixture data).
- **Dependencies**: Should align with `shared_cpu_map` bitmask representation.
- **Integration role**: Used to validate cache-sharing domain parsing and serialization.
- **Risks**: Divergence from `shared_cpu_map` creates ambiguous fixture intent and parser test fragility.
- **Study notes**: Single-CPU sharing here implies private cache behavior in this synthetic topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Important symbol/config**: `200` (hex-style cpumap text in sysfs format).
- **Dependencies**: Must correspond to `shared_cpu_list` (`9`) and CPU numbering conventions in fixture parser.
- **Integration role**: Exercises parser handling of cpumap encoding, not just list format.
- **Risks**: Misinterpreting base/endianness/bit position can cause subtle topology mismatches.
- **Study notes**: Verify parser logic for cpumask string decoding against Linux sysfs conventions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/size`
- **Purpose**: Cache capacity attribute for this mocked cache entry.
- **Important symbol/config**: `32K`.
- **Dependencies**: Paired with `level=1` and `type=Instruction` to model a specific L1 cache instance.
- **Integration role**: Influences exported cache-size fields in capability XML expected outputs.
- **Risks**: Unit parsing (`K`) errors can produce incorrect numeric sizes in generated capabilities.
- **Study notes**: Keep unit-normalization behavior under test coverage when converting to bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index1/type`
- **Purpose**: Cache function/type marker in sysfs fixture.
- **Important symbol/config**: `Instruction`.
- **Dependencies**: Interpreted with `level` and `size`; distinguishes instruction cache from data/unified caches.
- **Integration role**: Ensures capability conversion preserves cache type semantics (important for topology accuracy).
- **Risks**: Case/enum mapping mismatches in parser can collapse distinct cache types.
- **Study notes**: Validate accepted string values against Linux cache `type` vocabulary in parsing code.

