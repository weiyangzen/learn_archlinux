# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/shared_cpu_list

Source group: `group-030898-ae460db5f69a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/id`

- **Purpose**: Provides the cache instance identifier (`0`) for `cpu0` at cache `index2` in a Linux-like sysfs test fixture.
- **Important symbol/config**: `id=0` indicates this cache object’s logical ID, not its size/type.
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing fields).
- **Integration role**: Input data for libvirt capability parsing tests (`vircaps2xml`) that emulate host cache topology.
- **Risks**: `id` numbering is platform-dependent; tests must avoid assuming globally unique or monotonic IDs across all CPUs.
- **Study notes**: In this fixture, `id=0` aligns with a minimal single-CPU/single-cache-domain scenario.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/level`

- **Purpose**: Declares cache hierarchy level (`2`) for this cache entry.
- **Important symbol/config**: `level=2` means this represents L2 cache.
- **Dependencies**: Meaningful only when combined with `type` and `size` for full cache characterization.
- **Integration role**: Lets libvirt map cache nodes into capability XML with correct hierarchy.
- **Risks**: If test logic hardcodes index→level mapping, it may break on systems where `index2` is not L2.
- **Study notes**: Linux sysfs exposes cache by index directories; level is the authoritative hierarchy value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/shared_cpu_list`

- **Purpose**: Lists CPUs sharing this cache (`0`).
- **Important symbol/config**: `shared_cpu_list=0` denotes only CPU0 shares this cache in the fixture.
- **Dependencies**: Should be consistent with `shared_cpu_map`.
- **Integration role**: Drives cache-sharing topology in capability generation (important for scheduling/NUMA-aware logic).
- **Risks**: Single-CPU sharing here may underrepresent real multi-core sharing behavior and miss parser edge cases.
- **Study notes**: List format is human-readable CPU ranges/IDs; here it’s the minimal case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/shared_cpu_map`

- **Purpose**: Bitmask form of CPUs sharing the cache (`001`).
- **Important symbol/config**: `001` corresponds to CPU0 set in cpumask representation.
- **Dependencies**: Must semantically match `shared_cpu_list=0`.
- **Integration role**: Some parsers/tools prefer mask form; fixture supports validating both forms.
- **Risks**: Cpumask formatting varies (padding/grouping/endian interpretation in readers); brittle parsing can fail.
- **Study notes**: Good cross-check field: list and mask should describe the same sharing set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/size`

- **Purpose**: Advertises cache capacity (`256K`).
- **Important symbol/config**: `size=256K` for this L2 cache object.
- **Dependencies**: Interacts with `level/type` to model realistic cache descriptors.
- **Integration role**: Used by capability XML output and validation of unit parsing (`K` suffix handling).
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can produce incorrect normalized values.
- **Study notes**: Keep an eye on conversion logic in tests: expected bytes should match fixture semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index2/type`

- **Purpose**: Declares cache functional type (`Unified`).
- **Important symbol/config**: `type=Unified` means instruction/data are not split at this level.
- **Dependencies**: Complements `level` and `size` to form complete cache metadata.
- **Integration role**: Affects emitted cache-type fields in libvirt capabilities and associated comparison baselines.
- **Risks**: Case/enum mismatches (`Unified` vs internal constants) can cause subtle test failures.
- **Study notes**: Unified L2 is common; useful baseline before testing split I/D cache scenarios.

