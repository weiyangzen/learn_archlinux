# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/physical_line_partition

Source group: `group-030594-74da06430e35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/coherency_line_size`
- **Purpose**: Fixture value for sysfs cache line size at `cpu17/cache/index2`.
- **Important value**: `64` bytes line size.
- **Dependencies / integration**: Consumed by libvirt capability parsing tests that emulate Linux `/sys/devices/system/cpu/.../cache/...`.
- **Risk**: If parser assumes a different unit or type, cache geometry calculations become wrong.
- **Study note**: This should match other geometry fields; it does (with sets/ways/size below).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/id`
- **Purpose**: Cache identifier for this cache index entry.
- **Important value**: `64` (cache ID, not size).
- **Dependencies / integration**: Used alongside `level`/`type` to distinguish cache objects in topology export.
- **Risk**: Misinterpreting this as a CPU ID or cache size would corrupt topology mapping.
- **Study note**: ID values can be non-sequential and platform-specific.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/level`
- **Purpose**: Indicates cache hierarchy level.
- **Important value**: `2` (L2 cache).
- **Dependencies / integration**: Drives capability XML fields that classify cache as L1/L2/L3.
- **Risk**: Wrong level breaks scheduler/placement assumptions derived from topology.
- **Study note**: Matches typical per-core/shared-with-SMT-peer L2 behavior in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/number_of_sets`
- **Purpose**: Cache geometry component.
- **Important value**: `2048` sets.
- **Dependencies / integration**: Combined with line size, associativity, and partition to validate/cache size.
- **Risk**: Integer parsing errors or overflow in derived-size logic.
- **Study note**: `2048 * 16 * 64 * 1 = 2,097,152 bytes` aligns with `2048K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/physical_line_partition`
- **Purpose**: Sysfs cache geometry field for line partitioning.
- **Important value**: `1`.
- **Dependencies / integration**: Multiplier in size derivation and cache parameter reporting.
- **Risk**: Ignoring this field is usually harmless for `1`, but would break non-1 platforms.
- **Study note**: Here it is neutral, but test coverage keeps parser behavior correct.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing list for this cache.
- **Important value**: `17,41`.
- **Dependencies / integration**: Parsed into CPU mask/list structures for cache sharing topology.
- **Risk**: List parsing bugs (ranges, commas) can misreport shared cache domains.
- **Study note**: Suggests this L2 is shared by SMT siblings 17 and 41 in fixture topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of `shared_cpu_list`.
- **Important value**: `0200,00020000`.
- **Dependencies / integration**: Parser must decode kernel cpumap string format correctly.
- **Risk**: Endianness/chunk-order mistakes can map to wrong CPUs.
- **Study note**: Should correspond to CPUs 17 and 41; useful cross-check against `shared_cpu_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/size`
- **Purpose**: Reported cache capacity.
- **Important value**: `2048K` (2 MiB).
- **Dependencies / integration**: Unit parsing (`K`) feeds capability XML numeric normalization.
- **Risk**: Decimal-vs-binary interpretation inconsistencies across code paths.
- **Study note**: Consistent with geometry-derived size from sets/ways/line/partition.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/type`
- **Purpose**: Cache functional type classification.
- **Important value**: `Unified`.
- **Dependencies / integration**: Influences XML/cache-feature labeling (`Data`/`Instruction`/`Unified`).
- **Risk**: String normalization/case handling bugs could misclassify cache.
- **Study note**: Unified L2 is typical on modern x86.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/uevent`
- **Purpose**: Placeholder for sysfs uevent content in fixture.
- **Important value**: empty file.
- **Dependencies / integration**: Tests parser tolerance for optional/irrelevant sysfs entries.
- **Risk**: Code that assumes non-empty content may fail on realistic empty fixtures.
- **Study note**: Empty here likely intentional; no cache topology data is expected from this node.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index2/ways_of_associativity`
- **Purpose**: Cache associativity parameter.
- **Important value**: `16` ways.
- **Dependencies / integration**: Used in cache geometry and capability reporting.
- **Risk**: Special kernel values (e.g., fully associative markers) need explicit handling; this fixture uses a normal integer.
- **Study note**: Completes a coherent L2 profile with `2048` sets and `64`-byte line size.

