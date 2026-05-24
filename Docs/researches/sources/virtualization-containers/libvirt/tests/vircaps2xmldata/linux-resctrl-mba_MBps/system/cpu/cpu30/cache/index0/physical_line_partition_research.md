# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/physical_line_partition

Source group: `group-030697-0c1a48e4b2ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/coherency_line_size`
- **Purpose:** Encodes cache coherency granularity for `cpu30` cache `index0`.
- **Important symbol/config:** `coherency_line_size=64` (bytes), typical cache line size.
- **Dependencies:** Interpreted together with `size`, `ways_of_associativity`, `number_of_sets`, and `type`.
- **Integration role:** Part of libvirt test sysfs fixture used to validate host cache topology parsing in capability-to-XML conversion.
- **Risks:** Unit assumptions (bytes) must stay consistent; parser bugs can appear if numeric parsing or formatting changes.
- **Study notes:** Check whether parser treats this as integer-only and whether non-64 values are covered in other fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/id`
- **Purpose:** Provides cache instance identifier.
- **Important symbol/config:** `id=10`.
- **Dependencies:** Related to sibling cache entries and CPU sharing metadata (`shared_cpu_list/map`).
- **Integration role:** Helps distinguish cache objects during topology reconstruction.
- **Risks:** ID uniqueness/scope may differ by kernel/platform; tests should avoid over-assuming global uniqueness unless parser requires it.
- **Study notes:** Compare handling of `id` vs directory name (`index0`) in parsing logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `level=1` (L1 cache).
- **Dependencies:** Interacts with `type=Data` to represent L1D specifically.
- **Integration role:** Used by capability output to classify cache levels in generated XML.
- **Risks:** Incorrect level interpretation causes topology misreporting (e.g., L1/L2 swaps).
- **Study notes:** Validate parser behavior for multi-digit levels and missing fields in other fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/number_of_sets`
- **Purpose:** Supplies cache geometry parameter.
- **Important symbol/config:** `number_of_sets=64`.
- **Dependencies:** Combined with line size and associativity to define cache organization.
- **Integration role:** Supports detailed cache characterization in capability parsing tests.
- **Risks:** Parser may ignore or mis-handle large values; arithmetic assumptions can overflow in weak code paths.
- **Study notes:** Cross-check whether libvirt computes derived size or trusts `size` directly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/physical_line_partition`
- **Purpose:** Exposes partitioning factor for physical cache lines.
- **Important symbol/config:** `physical_line_partition=1`.
- **Dependencies:** Part of cache geometry set with sets/ways/line size.
- **Integration role:** Included for completeness of sysfs cache attribute coverage in test input.
- **Risks:** Often constant; parser paths may be under-tested for non-1 values.
- **Study notes:** Look for fixtures with non-default partition to confirm robust parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important symbol/config:** `shared_cpu_list=6,30`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Critical for determining cache sharing domains (e.g., hyperthread siblings sharing L1D).
- **Risks:** List/map inconsistency can reveal parser trust assumptions; comma/range formats need correct handling.
- **Study notes:** Verify parser accepts both list ranges (`0-3`) and explicit lists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `shared_cpu_map=0000,40000040`.
- **Dependencies:** Should represent same CPU set as `shared_cpu_list`.
- **Integration role:** Exercises parser handling of kernel cpumask hex format.
- **Risks:** Endianness/chunk-order interpretation mistakes are common in cpumask parsing.
- **Study notes:** Confirm whether libvirt prefers list or map when both exist and how mismatches are handled.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/size`
- **Purpose:** Reports cache capacity.
- **Important symbol/config:** `size=48K`.
- **Dependencies:** Related to geometric fields; may be parsed as string-with-unit.
- **Integration role:** Drives emitted cache size in capabilities XML.
- **Risks:** Unit parsing (`K`, `M`) and case sensitivity can cause regressions.
- **Study notes:** Check tests for unit normalization (KiB vs KB assumptions).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/type`
- **Purpose:** Identifies functional cache type.
- **Important symbol/config:** `type=Data` (data cache).
- **Dependencies:** With `level=1`, indicates L1 data cache specifically.
- **Integration role:** Affects cache classification in output schema (Data/Instruction/Unified).
- **Risks:** String enum handling must be strict enough for validity but tolerant of kernel formatting.
- **Study notes:** Ensure parser behavior is defined for unexpected type strings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file.
- **Important symbol/config:** Empty content.
- **Dependencies:** Typically optional for topology parsing.
- **Integration role:** Confirms parser ignores irrelevant/empty sysfs files in this directory.
- **Risks:** Over-eager file readers may treat empty file as error.
- **Study notes:** Good negative-case fixture element for robustness checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index0/ways_of_associativity`
- **Purpose:** Gives associativity of the cache.
- **Important symbol/config:** `ways_of_associativity=12`.
- **Dependencies:** Works with sets and line size for cache geometry understanding.
- **Integration role:** Supports fine-grained cache topology/capability representation in tests.
- **Risks:** Non-power-of-two values (like 12) can expose parser assumptions.
- **Study notes:** Useful fixture detail to catch simplistic “power-of-two only” logic.

