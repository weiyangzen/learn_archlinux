# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/physical_line_partition

Source group: `group-030791-d22e84674ca1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache line size used by libvirt capability parsing tests.
- **Important symbol/config**: `64` (bytes per cache line).
- **Dependencies**: Linux sysfs cache topology format (`/sys/devices/system/cpu/.../cache/...`).
- **Integration role**: Contributes to reconstructed cache geometry in `vircaps2xml` test expectations.
- **Risks**: Wrong unit interpretation (bytes vs bits) would distort derived cache math.
- **Study notes**: Matches common x86 line size and is consistent with other index3 geometry files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/id`
- **Purpose**: Identifies cache instance within sysfs fixture.
- **Important symbol/config**: `0`.
- **Dependencies**: Kernel-provided cache indexing conventions.
- **Integration role**: Helps group CPUs sharing the same cache object.
- **Risks**: Treating `id` as globally unique across levels/packages can cause incorrect grouping.
- **Study notes**: Should be interpreted alongside `shared_cpu_list`/`shared_cpu_map`, not alone.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this index.
- **Important symbol/config**: `3` (L3).
- **Dependencies**: Kernel cache level semantics.
- **Integration role**: Critical for mapping LLC properties in capabilities XML and resctrl-related logic.
- **Risks**: Mislabeling level changes topology interpretation and could break NUMA/cache scheduling assumptions.
- **Study notes**: `index3` being level 3 aligns with LLC-focused test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/number_of_sets`
- **Purpose**: Supplies cache geometry field for capacity calculations.
- **Important symbol/config**: `32768` sets.
- **Dependencies**: Parsed with line size, partitions, and associativity.
- **Integration role**: Used to validate/derive cache size consistency in parser behavior.
- **Risks**: Integer parsing/overflow bugs in derived size computation.
- **Study notes**: With sibling files, computes to expected `30720K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/physical_line_partition`
- **Purpose**: Encodes cache partition factor in geometry.
- **Important symbol/config**: `1`.
- **Dependencies**: Linux cacheinfo attribute definitions.
- **Integration role**: Multiplier in cache size derivation.
- **Risks**: Parsers that assume this is always `1` may fail on other architectures.
- **Study notes**: Here it is neutral; size math depends mostly on sets × line size × ways.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbol/config**: `0,2,4,...,46` (24 logical CPUs, even IDs).
- **Dependencies**: Must correlate with `shared_cpu_map`.
- **Integration role**: Defines cache-sharing domain, relevant to LLC and resource-control topology.
- **Risks**: List/map mismatch or parser handling of long comma lists can corrupt sharing groups.
- **Study notes**: Pattern suggests one SMT thread per core in this sharing domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of cache-sharing CPUs.
- **Important symbol/config**: `5555,55555555`.
- **Dependencies**: Kernel cpumap encoding and parser endianness/segment handling.
- **Integration role**: Machine-friendly equivalent to `shared_cpu_list`; parser should produce same CPU set from both.
- **Risks**: Hex mask parsing is error-prone (chunk order, width assumptions).
- **Study notes**: Useful cross-check target against the explicit CPU list fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/size`
- **Purpose**: Declared total cache size for this cache object.
- **Important symbol/config**: `30720K` (~30 MiB).
- **Dependencies**: Should match geometry attributes (`sets`, `line_size`, `associativity`, `partition`).
- **Integration role**: Directly consumed by capability conversion outputs and validation.
- **Risks**: Unit normalization (`K` vs KiB) inconsistencies can cause subtle output diffs.
- **Study notes**: Geometry check: `32768 * 64 * 1 * 15 = 31,457,280 bytes = 30,720 KiB`, consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/type`
- **Purpose**: Specifies cache data/instruction scope.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Kernel cache type taxonomy (`Data`, `Instruction`, `Unified`).
- **Integration role**: Influences how libvirt represents cache capability semantics.
- **Risks**: Incorrect enum mapping can misclassify cache behavior in exported capabilities.
- **Study notes**: Typical for L3 on many x86 systems.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture tree.
- **Important symbol/config**: Empty file.
- **Dependencies**: Test harness behavior regarding optional/empty sysfs attributes.
- **Integration role**: Verifies parser robustness when non-essential files are present but blank.
- **Risks**: Code that assumes non-empty uevent payload may fail or mis-handle EOF.
- **Study notes**: Presence itself can matter in directory traversal tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index3/ways_of_associativity`
- **Purpose**: Provides associativity factor for cache geometry.
- **Important symbol/config**: `15` ways.
- **Dependencies**: Combined with sets/line size/partition for capacity logic.
- **Integration role**: Important for validating cache-detail extraction in capabilities conversion.
- **Risks**: Assuming power-of-two associativity would break on values like 15.
- **Study notes**: Non-power-of-two here is a good edge case for parser correctness.

