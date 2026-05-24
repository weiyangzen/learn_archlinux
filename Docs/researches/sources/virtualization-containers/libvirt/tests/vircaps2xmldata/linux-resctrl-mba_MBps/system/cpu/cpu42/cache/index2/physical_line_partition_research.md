# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/cache/index2/physical_line_partition

Source group: `group-030790-4fac9f33c04d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu42/cache/index2/coherency_line_size`
- **Purpose**: Captures cache line size for CPU42 `index2`.
- **Key value**: `64` bytes (coherency granularity).
- **Dependencies/Integration**: Read by libvirt’s sysfs capability parsing path when building CPU/cache topology in `vircaps2xml` test fixtures.
- **Risks/Study notes**: Must stay consistent with `size`, `ways_of_associativity`, and `number_of_sets`; mismatch would indicate broken fixture realism.

### FILE: `.../cpu42/cache/index2/id`
- **Purpose**: Cache identifier within kernel sysfs cache descriptors.
- **Key value**: `7`.
- **Dependencies/Integration**: Used to distinguish cache instances when multiple CPUs share last-level cache.
- **Risks/Study notes**: ID is kernel-assigned metadata, not a stable cross-machine semantic; tests should not overfit to this exact number beyond fixture expectations.

### FILE: `.../cpu42/cache/index2/level`
- **Purpose**: Declares cache hierarchy level.
- **Key value**: `2` (L2 cache).
- **Dependencies/Integration**: Combined with `type` and `size` to generate cache entries in capabilities XML.
- **Risks/Study notes**: If interpreted as LLC by mistake, topology and resctrl-related expectations become invalid.

### FILE: `.../cpu42/cache/index2/number_of_sets`
- **Purpose**: Set count for cache geometry.
- **Key value**: `2048`.
- **Dependencies/Integration**: Geometry sanity links with line size/associativity/partition fields.
- **Risks/Study notes**: With current fixture values, `64 * 2048 * 16 * 1 = 2,097,152` bytes, matching `size=2048K`; good internal consistency check.

### FILE: `.../cpu42/cache/index2/physical_line_partition`
- **Purpose**: Physical partitions per line.
- **Key value**: `1`.
- **Dependencies/Integration**: Part of cache geometry exported from sysfs.
- **Risks/Study notes**: Non-1 values are rare; parser assumptions hardcoding `1` could break portability.

### FILE: `.../cpu42/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache.
- **Key value**: `18,42`.
- **Dependencies/Integration**: Correlates with `shared_cpu_map`; indicates this L2 is shared by CPUs 18 and 42 in fixture topology.
- **Risks/Study notes**: Cpulist parsing must handle ranges/commas generally, even though this fixture is simple.

### FILE: `.../cpu42/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Key value**: `0400,00040000`.
- **Dependencies/Integration**: Machine-parseable counterpart to `shared_cpu_list`; parser should reconcile both views.
- **Risks/Study notes**: Bit ordering and comma-separated mask chunk parsing are common bug sources.

### FILE: `.../cpu42/cache/index2/size`
- **Purpose**: Cache capacity field.
- **Key value**: `2048K` (2 MiB).
- **Dependencies/Integration**: Unit-suffixed string consumed by libvirt parsing/normalization logic.
- **Risks/Study notes**: Unit parsing (`K` vs KiB assumptions) must be correct; cross-checks cleanly with geometry fields here.

### FILE: `.../cpu42/cache/index2/type`
- **Purpose**: Cache content type classification.
- **Key value**: `Unified`.
- **Dependencies/Integration**: Affects how cache is represented in capabilities (vs `Data`/`Instruction`).
- **Risks/Study notes**: Incorrect type mapping can distort guest-visible topology modeling.

### FILE: `.../cpu42/cache/index2/uevent`
- **Purpose**: Placeholder for kernel uevent metadata file in sysfs snapshot.
- **Key value**: empty.
- **Dependencies/Integration**: Presence verifies directory completeness, but value is not used for cache geometry.
- **Risks/Study notes**: Parsers must tolerate empty files without treating them as missing/corrupt.

### FILE: `.../cpu42/cache/index2/ways_of_associativity`
- **Purpose**: Associativity of this cache.
- **Key value**: `16` (16-way set associative).
- **Dependencies/Integration**: Combined with line size/set count/partition to validate cache size and describe topology.
- **Risks/Study notes**: Associativity may be reported as `0`/special values on some systems; tests based only on fixed numeric expectations may be brittle.

