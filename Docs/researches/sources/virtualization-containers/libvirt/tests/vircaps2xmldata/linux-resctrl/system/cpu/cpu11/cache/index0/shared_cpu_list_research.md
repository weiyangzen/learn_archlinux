# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/shared_cpu_list

Source group: `group-030914-c4d11180c940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/id`
- **Purpose**: Fixture value for sysfs-like cache ID of `cpu11` cache `index0`.
- **Important symbol/config**: `13` (cache identifier).
- **Dependencies**: Consumed by libvirt test logic that parses cache topology from the fixture tree.
- **Integration role**: Helps represent cache-instance identity when converting host capabilities to XML.
- **Risks**: If mismatched with other cache fields, tests may model an impossible topology.
- **Study notes**: In Linux cacheinfo, `id` is used to correlate shared cache instances across CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: `1` (L1 cache).
- **Dependencies**: Interpreted together with `type` and `size`.
- **Integration role**: Lets capability conversion distinguish L1 vs higher-level cache entries.
- **Risks**: Wrong level can skew topology output and invalidate expectations for cache sharing.
- **Study notes**: `index0` commonly maps to L1 on many systems, but tests depend on exact fixture values.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbol/config**: `11` (only CPU 11 shares this cache in fixture).
- **Dependencies**: Should be consistent with `shared_cpu_map` and cache `id`.
- **Integration role**: Drives parsing of cache-sharing relationships in capability modeling.
- **Risks**: Divergence from bitmask/map representation can create ambiguous or brittle tests.
- **Study notes**: Single-CPU sharing here is consistent with private L1 data cache behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `800` (hex-style CPU mask text from sysfs fixture).
- **Dependencies**: Must align with `shared_cpu_list` (`11`).
- **Integration role**: Exercises parser handling of CPU map format, not just list format.
- **Risks**: Encoding/endianness assumptions in parser could misread mask and break topology tests.
- **Study notes**: For CPU 11, a mask with bit 11 set is expected; this file is key for validating that mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/size`
- **Purpose**: Cache capacity for this cache object.
- **Important symbol/config**: `32K`.
- **Dependencies**: Used alongside `level=1` and `type=Data`.
- **Integration role**: Contributes quantitative cache info in generated capability XML.
- **Risks**: Unit parsing (`K`) must be handled correctly; wrong normalization affects output comparisons.
- **Study notes**: Typical L1D size, useful as a sanity anchor when reading this fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index0/type`
- **Purpose**: Cache function/type classification.
- **Important symbol/config**: `Data`.
- **Dependencies**: Interpreted with `level` and `size`; separate entries may exist for Instruction/Unified caches at other indexes.
- **Integration role**: Ensures capability conversion preserves cache-type semantics.
- **Risks**: Type mislabeling can produce incorrect XML semantics even if size/level are correct.
- **Study notes**: `Data` at L1 is expected on split L1I/L1D architectures; check sibling index files for full picture.

