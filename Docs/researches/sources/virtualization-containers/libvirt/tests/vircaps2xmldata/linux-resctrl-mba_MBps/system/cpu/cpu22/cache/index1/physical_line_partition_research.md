# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/physical_line_partition

Source group: `group-030635-19f02d58521f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/coherency_line_size`
- **Purpose**: Captures sysfs cache line size for `cpu22` cache `index1` in this libvirt test fixture.
- **Important value**: `64` bytes.
- **Dependencies / integration**: Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to derive cache geometry.
- **Risk**: Unit is implicit (bytes). Parsers must treat as integer, not string with suffix.
- **Study note**: `64` is typical x86 cache-line size and is often assumed in performance-sensitive logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/id`
- **Purpose**: Provides cache instance ID from sysfs.
- **Important value**: `3`.
- **Dependencies / integration**: Used to distinguish this cache from other cache objects at same/different levels.
- **Risk**: IDs are platform/kernel-enumeration artifacts; do not assume stable ordering across machines.
- **Study note**: In fixtures, this helps preserve deterministic expected XML output for that host snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/level`
- **Purpose**: Encodes cache hierarchy level.
- **Important value**: `1` (L1).
- **Dependencies / integration**: Must align with `type=Instruction` to represent L1I cache.
- **Risk**: Misread level would skew capability modeling (e.g., treating L1 as shared LLC).
- **Study note**: This file is central to topology classification logic in capability conversion tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/number_of_sets`
- **Purpose**: Records cache set count.
- **Important value**: `64`.
- **Dependencies / integration**: Combined with line size, associativity, and partitions to validate/compute cache size.
- **Risk**: Integer parsing and overflow handling in generic parsers (less likely here, still a validation point).
- **Study note**: With related files, expected size is `64 * 64 * 8 * 1 = 32768` bytes (`32K`), consistent with `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/physical_line_partition`
- **Purpose**: Stores physical line partition count for this cache.
- **Important value**: `1`.
- **Dependencies / integration**: Part of cache geometry formula and consistency checking.
- **Risk**: Some tooling ignores this field; that can break generalized size reconstruction on non-`1` systems.
- **Study note**: Here it acts as neutral multiplier, simplifying size derivation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU-sharing topology for this cache.
- **Important value**: `22,46`.
- **Dependencies / integration**: Should match `shared_cpu_map`; indicates this L1I is shared by SMT siblings.
- **Risk**: List-format parsing (ranges vs commas) must be robust across fixtures.
- **Study note**: Reveals thread pairing (`cpu22` with `cpu46`) for this core-local instruction cache domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Important value**: `4000,00400000`.
- **Dependencies / integration**: Cross-checks `shared_cpu_list`; consumers may prefer map for fast bit operations.
- **Risk**: Endianness/chunk-order handling can be error-prone in custom parsers.
- **Study note**: Encodes the same sharing relation as list form, useful for parser parity tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/size`
- **Purpose**: Exposes cache capacity in kernel-presented string form.
- **Important value**: `32K`.
- **Dependencies / integration**: Should be consistent with computed geometry from other files.
- **Risk**: Suffix parsing (`K`, `M`) must be handled explicitly; avoid locale-sensitive parsing.
- **Study note**: Matches the derived 32 KiB geometry for this L1 instruction cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/type`
- **Purpose**: Declares cache function type.
- **Important value**: `Instruction`.
- **Dependencies / integration**: Combined with `level=1` identifies this object as L1I; should be separate from L1D entry at another index.
- **Risk**: Case-sensitive string matching can break normalization if parser is strict.
- **Study note**: Critical for capability XML fields that distinguish instruction vs data/unified caches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/uevent`
- **Purpose**: Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value**: Empty content.
- **Dependencies / integration**: Usually non-essential for cache topology extraction in this test context.
- **Risk**: Parsers that assume non-empty file content may fail or emit noise.
- **Study note**: Empty fixture value usefully tests tolerant file-reading behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu22/cache/index1/ways_of_associativity`
- **Purpose**: Stores cache associativity.
- **Important value**: `8`.
- **Dependencies / integration**: Required for cache geometry validation with sets/line size/partition.
- **Risk**: Must treat as numeric; special values (on some systems) may need separate handling, though not present here.
- **Study note**: Confirms 8-way L1I design in this captured platform profile.

