# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/shared_cpu_list

Source group: `group-029863-49797b54744d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/id`
- **Purpose**: Fixture value for Linux sysfs cache `id` used by `vircaps2xml` tests.
- **Important symbol/config**: `0` identifies this cache instance within the sampled topology.
- **Dependencies**: Consumed alongside sibling cache attributes (`level`, `type`, `size`, sharing fields) to reconstruct one cache node.
- **Integration role**: Helps libvirt validate cache-node identity handling when converting host capabilities to XML.
- **Risks**: `id` numbering is kernel/platform-dependent; overfitting parser logic to fixed IDs could cause portability issues.
- **Study notes**: Treat as opaque identifier, not semantic ordering.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/level`
- **Purpose**: Provides cache hierarchy level for this fixture entry.
- **Important symbol/config**: `1` means L1 cache.
- **Dependencies**: Interpreted with `type=Instruction` and `size=32K` to represent an L1I cache.
- **Integration role**: Verifies XML generation correctly emits level information for per-CPU cache descriptors.
- **Risks**: Misparsing numeric level as string-only metadata could break sorting/grouping by hierarchy.
- **Study notes**: Level is core to mapping Linux sysfs cache entries to libvirt CPU cache XML structure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing mask fixture.
- **Important symbol/config**: `0-1` indicates this cache is shared by CPUs 0 and 1.
- **Dependencies**: Should align with `shared_cpu_map` (`03`) for consistency checks.
- **Integration role**: Exercises parser behavior for shared-cache topology and CPU set expansion.
- **Risks**: Range parsing edge cases (`0-1`, sparse lists, mixed forms) can introduce incorrect topology in generated capabilities.
- **Study notes**: Useful for testing sibling-thread/shared-L1 scenarios, not only large LLC sharing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/shared_cpu_map`
- **Purpose**: Hex bitmap form of sharing CPUs for same cache object.
- **Important symbol/config**: `03` (bitmask) corresponds to CPUs 0 and 1 set.
- **Dependencies**: Redundant with `shared_cpu_list`; both should decode to same CPU set.
- **Integration role**: Ensures libvirt can consume/normalize kernel bitmap representation in capability conversion tests.
- **Risks**: Endianness/bit-order interpretation mistakes can silently corrupt CPU-sharing topology.
- **Study notes**: Cross-validate map/list decoding in parser tests to catch subtle bitmap bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/size`
- **Purpose**: Cache capacity fixture for this cache index.
- **Important symbol/config**: `32K` indicates 32 KiB-class L1 instruction cache size.
- **Dependencies**: Meaningful only with `level` and `type`; together define L1I 32K shared across CPUs 0-1 in this sample.
- **Integration role**: Validates unit parsing (`K`) and correct XML size emission.
- **Risks**: Unit normalization bugs (`K` vs KiB) or integer conversion errors may produce wrong capability data.
- **Study notes**: Parser should preserve exact capacity semantics expected by existing regression outputs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index1/type`
- **Purpose**: Declares cache functional type for this entry.
- **Important symbol/config**: `Instruction` identifies instruction-only cache (not Data/Unified).
- **Dependencies**: Combined with `level=1` and `size=32K` to model an L1I cache object.
- **Integration role**: Tests type mapping from Linux sysfs strings into libvirt internal/XML cache type enums.
- **Risks**: Case/variant handling (`Instruction`, `Data`, `Unified`) can cause enum mismatches or dropped cache nodes.
- **Study notes**: Important for distinguishing split L1I/L1D topologies versus unified designs.

