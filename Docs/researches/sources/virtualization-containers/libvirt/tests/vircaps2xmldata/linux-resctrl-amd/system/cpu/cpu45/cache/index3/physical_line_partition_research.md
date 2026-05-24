# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/physical_line_partition

Source group: `group-030337-c51ddda71c31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/coherency_line_size`
- Purpose: Captures the L3 cache coherency line size for `cpu45` in this sysfs fixture.
- Important symbols/configuration: Value `64` (bytes per cache line).
- Dependencies: Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- Integration role: Used by libvirt test parsing logic that mirrors Linux `/sys/devices/system/cpu/.../cache`.
- Risks: Unit confusion (bytes vs KiB) can break derived-size validation.
- Study notes: With `64B` lines and `16` ways, the provided `size` is internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/id`
- Purpose: Stores cache identifier for this cache index entry.
- Important symbols/configuration: Value `2` (cache ID, not CPU ID).
- Dependencies: Meaningful when correlated with `shared_cpu_list/map` and other CPUs’ `index3/id`.
- Integration role: Helps group logically shared last-level cache domains across CPUs.
- Risks: Misreading as “index number” or “socket ID” can cause wrong topology grouping.
- Study notes: Repeated IDs across CPUs typically indicate shared LLC domain membership.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/level`
- Purpose: Declares cache hierarchy level.
- Important symbols/configuration: Value `3` (L3 cache).
- Dependencies: Interpreted with `type=Unified` and large `size` to classify LLC.
- Integration role: Drives capability XML generation for cache hierarchy in tests.
- Risks: Wrong level would distort topology and scheduling assumptions.
- Study notes: `index3` naming is file-path index; `level` is authoritative for hierarchy depth.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/number_of_sets`
- Purpose: Encodes set count for this cache.
- Important symbols/configuration: Value `16384`.
- Dependencies: Combines with line size, associativity, and partition to derive total size.
- Integration role: Validates geometry realism in synthetic sysfs fixture.
- Risks: Parser integer handling or overflow issues in derived-size calculations.
- Study notes: `16384 * 64 * 16 * 1 = 16,777,216 bytes` matches `16384K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/physical_line_partition`
- Purpose: Records physical line partition factor.
- Important symbols/configuration: Value `1` (no extra partition multiplier effect).
- Dependencies: Multiplicative term in cache size formula with sets/line/ways.
- Integration role: Preserves Linux sysfs fidelity even when value is trivial.
- Risks: Ignoring this field can produce wrong size on systems where it is not `1`.
- Study notes: Here it confirms straightforward geometry without partition complexity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU list sharing this cache.
- Important symbols/configuration: `12-15,44-47` (8 logical CPUs share this LLC slice/domain).
- Dependencies: Must align with `shared_cpu_map`; also expected to match peer CPU fixtures.
- Integration role: Critical for topology and cache-sharing relationships in capability output.
- Risks: Range parsing bugs and off-by-one errors; mismatch with bitmap can hide fixture defects.
- Study notes: Pattern suggests SMT/cross-core pairing across two CPU ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/shared_cpu_map`
- Purpose: Bitmap form of CPUs sharing this cache.
- Important symbols/configuration: `0000f000,0000f000`.
- Dependencies: Must be semantically equivalent to `shared_cpu_list`.
- Integration role: Exercises parser support for Linux cpumap formatting (comma-separated masks).
- Risks: Endianness/chunk-order interpretation mistakes can mis-map CPUs.
- Study notes: Mask corresponds to CPUs 12–15 and 44–47, matching list representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/size`
- Purpose: Total cache capacity string as exposed by sysfs.
- Important symbols/configuration: `16384K` (16 MiB).
- Dependencies: Should match computed geometry from sets/line/ways/partition.
- Integration role: Surface value likely consumed directly by XML conversion tests.
- Risks: `K` suffix parsing ambiguity (KiB vs KB) can cause subtle mismatches.
- Study notes: Geometry check confirms this is coherent with companion numeric files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/type`
- Purpose: Declares cache function type.
- Important symbols/configuration: `Unified` (instruction + data).
- Dependencies: Interacts with `level` and `size` for capability semantics.
- Integration role: Affects generated cache descriptors and guest-visible CPU model details.
- Risks: Enum/string normalization issues (`Unified` vs parser expected casing).
- Study notes: Consistent with typical modern L3 behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/uevent`
- Purpose: Placeholder for kernel uevent metadata file in sysfs mirror.
- Important symbols/configuration: Empty content.
- Dependencies: None functionally in this fixture, but path presence may be expected by directory walkers.
- Integration role: Ensures test tree structurally resembles real sysfs even when data absent.
- Risks: Code assuming non-empty `uevent` could fail; empty-file handling should be explicit.
- Study notes: Good sentinel for robustness tests around optional/blank sysfs entries.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/cache/index3/ways_of_associativity`
- Purpose: Captures cache associativity.
- Important symbols/configuration: Value `16` (16-way associative).
- Dependencies: Used with sets/line/partition to validate `size`.
- Integration role: Contributes to cache geometry used in capabilities conversion.
- Risks: Misparsed as string or wrong integer base can distort capacity/topology checks.
- Study notes: Value is typical for large shared L3 and aligns with `16384K` total size.

