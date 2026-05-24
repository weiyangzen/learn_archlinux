# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/shared_cpu_list

Source group: `group-030904-1ad5875aa667`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/id`

- **Purpose**: Test-fixture value for cache instance identifier under a mocked `/sys` CPU cache topology.
- **Important symbol/config**: `1` means this cache object belongs to cache ID 1 (kernel-exported cache grouping ID).
- **Dependencies**: Read together with sibling files in the same `index2/` directory (`level`, `type`, `shared_cpu_*`, `size`) to form one cache descriptor.
- **Integration role**: Consumed by libvirt test logic that converts sysfs/resctrl topology into capabilities XML; helps validate cache grouping semantics.
- **Risks**: If ID mapping is inconsistent with `shared_cpu_list/map`, tests may encode impossible topology and hide parser bugs.
- **Study notes**: In Linux cacheinfo, `id` is mainly useful for grouping logically same cache across CPUs.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/level`

- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: `2` indicates L2 cache.
- **Dependencies**: Interpreted alongside `type=Unified` and `size=256K` as the L2 characteristics for `cpu1/index2`.
- **Integration role**: Lets vircaps-to-XML logic emit correct cache level metadata in generated capability output.
- **Risks**: Wrong level would cause topology misclassification (e.g., L2 vs L3), affecting NUMA/cache scheduling feature expectations.
- **Study notes**: `index2` path name is not guaranteed to equal L2 generally; the explicit `level` file is authoritative.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/shared_cpu_list`

- **Purpose**: Human-readable CPU sharing set for this cache instance.
- **Important symbol/config**: `1` means only logical CPU 1 shares this cache.
- **Dependencies**: Should match bitmask form in `shared_cpu_map` (`002`), and be consistent with `id`.
- **Integration role**: Used by tests to ensure parser handles per-CPU-private cache scopes correctly.
- **Risks**: Divergence from `shared_cpu_map` can create ambiguous fixture intent and parser behavior differences.
- **Study notes**: Single-CPU list implies private (or effectively private) cache at this topology granularity.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/shared_cpu_map`

- **Purpose**: Hex CPU bitmask representation of the sharing set.
- **Important symbol/config**: `002` corresponds to CPU1 bit set.
- **Dependencies**: Must be equivalent to `shared_cpu_list=1`; parser may accept one or both representations depending on code path.
- **Integration role**: Validates mask parsing and normalization in capability discovery tests.
- **Risks**: Endianness/bit-order misunderstandings in code under test can silently mis-map CPUs.
- **Study notes**: Keep in mind kernel formatting can include comma-separated groups on larger systems; this fixture is minimal.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/size`

- **Purpose**: Declares cache capacity for this cache entry.
- **Important symbol/config**: `256K` (kernel-style unit suffix).
- **Dependencies**: Paired with `level=2` and `type=Unified` to define L2 cache properties.
- **Integration role**: Ensures conversion logic correctly parses sized strings and emits normalized cache size in capabilities XML.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can skew reported capacity and downstream scheduling heuristics.
- **Study notes**: Linux cacheinfo strings are textual; robust parsers should handle uppercase suffix patterns as shown.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index2/type`

- **Purpose**: Defines cache functional type.
- **Important symbol/config**: `Unified` means combined instruction/data cache.
- **Dependencies**: Interacts with `level=2` to indicate a unified L2 cache model for CPU1.
- **Integration role**: Drives XML attribute/classification for cache type in vircaps output tests.
- **Risks**: Mis-typing (`Data`, `Instruction`, `Unified`) changes semantics and can invalidate feature expectations in consumers.
- **Study notes**: Unified L2 is common on many architectures, so this fixture likely models a typical private L2 case.

