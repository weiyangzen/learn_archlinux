# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/shared_cpu_list

Source group: `group-030013-68ad0f632082`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/id`
- **Purpose**: Test-fixture leaf representing cache object identity for `cpu7` / `index3` in a sysfs-like tree.
- **Important symbol/config**: Value `7` (cache ID).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) by libvirt test parsing logic.
- **Integration role**: Helps `vircaps2xmldata` tests verify stable mapping of cache instances into generated capability XML.
- **Risks**: ID collisions or mismatch with other fixture entries can cause ambiguous cache topology expectations.
- **Study notes**: Treat as data-only; meaning comes from cross-file consistency within the same `index3` directory.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this cache fixture entry.
- **Important symbol/config**: Value `3` (L3 cache).
- **Dependencies**: Must align with `type=Unified` and `size=16384K` for realistic topology in tests.
- **Integration role**: Drives expected XML cache-level classification in capability conversion tests.
- **Risks**: Wrong level value can silently shift expected topology semantics (e.g., L2 vs L3) and invalidate assertions.
- **Study notes**: In sysfs-style fixtures, level is numeric and parser behavior may depend on strict integer parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/shared_cpu_list`
- **Purpose**: Specifies CPUs sharing this cache instance.
- **Important symbol/config**: Value `7` (only CPU 7 listed).
- **Dependencies**: Should be coherent with CPU directory (`cpu7`) and cache-sharing assumptions in the test scenario.
- **Integration role**: Affects how parser infers cache sharing topology and NUMA/cache relationships in emitted XML.
- **Risks**: Formatting differences (single ID vs ranges/lists) can expose parser edge cases; inconsistency with peer CPU fixtures can create contradictory topology.
- **Study notes**: Useful for testing minimal, non-shared cache cases within a larger HMAT-oriented fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/size`
- **Purpose**: Declares cache capacity in kernel-like textual format.
- **Important symbol/config**: Value `16384K` (16 MiB in KiB notation).
- **Dependencies**: Parsed alongside level/type to populate cache descriptors in capability XML.
- **Integration role**: Validates size parsing/normalization logic in `vircaps2xmldata` test path.
- **Risks**: Unit parsing bugs (`K` suffix handling) can produce incorrect numeric size in output.
- **Study notes**: Keep exact formatting; parser tests often rely on kernel-style unit strings rather than raw integers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu7/cache/index3/type`
- **Purpose**: Indicates cache functional type for this entry.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Interacts with `level=3` and size to model a typical unified L3 cache.
- **Integration role**: Used by capability generation tests to assert correct cache-type serialization/classification.
- **Risks**: String-token sensitivity (case/spelling) may break parser matching or map to wrong enum.
- **Study notes**: Data point is categorical; verify test expectations for accepted type vocabulary match fixture spelling exactly.

