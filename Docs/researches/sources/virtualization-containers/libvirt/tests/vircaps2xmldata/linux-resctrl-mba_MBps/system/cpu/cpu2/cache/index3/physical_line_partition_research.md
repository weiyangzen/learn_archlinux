# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index3/physical_line_partition

Source group: `group-030616-c3714941394f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu2/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache coherency line size from sysfs fixture input.
- **Important value:** `64` bytes (standard cache line width).
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency during `vircaps2xmldata` parsing tests.
- **Risks:** Parser must treat as integer bytes, not KiB or string-with-unit.

### `.../cpu2/cache/index3/id`
- **Purpose:** Cache instance identifier for this `index3` cache object.
- **Important value:** `0`.
- **Dependencies/Integration:** Helps distinguish/package cache identity in topology modeling if parser consumes `id`.
- **Risks:** Some platforms expose different/non-zero IDs; tests tied to `0` can overfit.

### `.../cpu2/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3/LLC).
- **Dependencies/Integration:** Drives capability XML cache-level labeling and resctrl-relevant LLC association.
- **Risks:** Misread as string label instead of numeric level could break sorting/selection logic.

### `.../cpu2/cache/index3/number_of_sets`
- **Purpose:** Defines set count for cache geometry.
- **Important value:** `32768`.
- **Dependencies/Integration:** Combined with line size and associativity to validate reported total cache size.
- **Risks:** Large integer parsing/overflow in weak code paths.

### `.../cpu2/cache/index3/physical_line_partition`
- **Purpose:** Physical line partition factor for cache size math.
- **Important value:** `1`.
- **Dependencies/Integration:** Included in standard Linux cache-size derivation formula.
- **Risks:** Code that assumes constant `1` may fail on uncommon hardware values.

### `.../cpu2/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this LLC.
- **Important value:** `0,2,4,...,46` (even CPUs only; 24 logical CPUs).
- **Dependencies/Integration:** Topology grouping for shared LLC, relevant to NUMA/scheduling/capabilities output.
- **Risks:** Range/list parser bugs (commas, long lists) can mis-group CPUs.

### `.../cpu2/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of LLC sharing set.
- **Important value:** `5555,55555555` (hex pattern for alternating/even CPU bits).
- **Dependencies/Integration:** Alternative to `shared_cpu_list`; parser may normalize one/both forms.
- **Risks:** Endianness/chunk-order assumptions when decoding comma-separated hex masks.

### `.../cpu2/cache/index3/size`
- **Purpose:** Reported total cache capacity.
- **Important value:** `30720K` (30 MiB).
- **Dependencies/Integration:** Must align with geometry fields; here consistent with `64 * 32768 * 15 * 1 = 30720 KiB`.
- **Risks:** Unit suffix parsing (`K`) and KiB-vs-kB interpretation errors.

### `.../cpu2/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Influences capability semantics (unified vs instruction/data split).
- **Risks:** Case-sensitive comparisons or unexpected type strings on other kernels.

### `.../cpu2/cache/index3/uevent`
- **Purpose:** Kernel uevent metadata placeholder file in sysfs snapshot.
- **Important value:** Empty content.
- **Dependencies/Integration:** Typically not needed for capability extraction; presence tests parser robustness around empty files.
- **Risks:** Code assuming non-empty file may emit warnings/errors.

### `.../cpu2/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity (ways) for LLC geometry.
- **Important value:** `15`.
- **Dependencies/Integration:** Multiplies with sets/line size/partition to compute capacity; non-power-of-two associativity tests parser flexibility.
- **Risks:** Implementations that assume power-of-two ways may mishandle valid hardware reports.

### Cross-file study notes
- This fixture models one **L3 unified shared LLC** for `cpu2`, used by libvirt test data under `vircaps2xmldata/linux-resctrl-mba_MBps`.
- The cache geometry is internally coherent and intentionally non-trivial (`15` ways, alternating shared CPUs), making it useful for parser edge coverage.
- Main research focus: how libvirt chooses between `shared_cpu_list` vs `shared_cpu_map`, and how it normalizes `size` units into capability XML.

