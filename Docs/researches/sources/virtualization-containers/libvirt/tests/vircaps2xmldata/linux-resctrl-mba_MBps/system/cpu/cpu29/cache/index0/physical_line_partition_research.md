# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/physical_line_partition

Source group: `group-030683-d97f0780b84c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/coherency_line_size)
- **Purpose:** Captures L1 data-cache coherence granularity for `cpu29/index0`.
- **Key config:** `64` (bytes per cache line).
- **Dependencies/Integration:** Used with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry in `vircaps2xml` fixture parsing.
- **Risks:** Unit assumptions (bytes vs bits) can break derived-size checks.
- **Study note:** `64B` is typical x86 cache-line size and should align with other CPUs in the same topology.

### [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/id)
- **Purpose:** Kernel-exported identifier for this cache instance.
- **Key config:** `73`.
- **Dependencies/Integration:** Primarily metadata; may be used to distinguish cache objects in parsing/debug output.
- **Risks:** ID stability is platform/kernel dependent; tests should not overfit exact ID unless fixture intentionally pins it.
- **Study note:** Treat as opaque identifier, not semantic level/type data.

### [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/level)
- **Purpose:** Indicates cache hierarchy level.
- **Key config:** `1` (L1).
- **Dependencies/Integration:** Must be interpreted together with `type=Data` to model this as L1D.
- **Risks:** Misclassification (e.g., assuming unified) can distort guest capability XML.
- **Study note:** `index0` + `level=1` commonly maps to L1D in Linux sysfs layouts.

### [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/number_of_sets)
- **Purpose:** Reports set count for this cache.
- **Key config:** `64` sets.
- **Dependencies/Integration:** Combined with line size and associativity for capacity validation.
- **Risks:** Parsing as string without numeric normalization can break arithmetic checks.
- **Study note:** With `64B` lines and `12` ways, computed size matches `48K`.

### [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/physical_line_partition)
- **Purpose:** Partition count per physical line.
- **Key config:** `1`.
- **Dependencies/Integration:** Included in capacity formula: `sets * ways * line_size * partition`.
- **Risks:** Ignoring this field is usually harmless when `1`, but wrong on platforms where it differs.
- **Study note:** Here it is neutral (no multiplier effect beyond 1x).

### [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/shared_cpu_list)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config:** `5,29`.
- **Dependencies/Integration:** Critical for SMT/core-sharing topology in libvirt capabilities.
- **Risks:** Bad list parsing (ranges, commas) can mis-map sibling relationships.
- **Study note:** Suggests this L1D is shared by logical siblings (likely SMT pair).

### [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/shared_cpu_map)
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key config:** `0000,20000020`.
- **Dependencies/Integration:** Machine-friendly counterpart to `shared_cpu_list`; parsers should keep both representations consistent.
- **Risks:** Endianness/segment-order mistakes in mask decoding can produce wrong CPU sets.
- **Study note:** Should decode to same membership as `5,29`; good cross-check target in tests.

### [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/size)
- **Purpose:** Declared cache capacity string.
- **Key config:** `48K`.
- **Dependencies/Integration:** Compared against computed geometry from sets/ways/line/partition.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024 errors.
- **Study note:** Geometry check: `64 * 12 * 64 * 1 = 49152` bytes (`48 KiB`), internally consistent.

### [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/type)
- **Purpose:** Identifies cache function.
- **Key config:** `Data`.
- **Dependencies/Integration:** Together with `level=1`, defines this node as L1 data cache (not instruction/unified).
- **Risks:** If parser collapses types, guest XML cache descriptors may lose fidelity.
- **Study note:** Expect sibling entry (often `index1`) for L1 instruction cache in full sysfs trees.

### [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/uevent)
- **Purpose:** Placeholder for kernel uevent metadata.
- **Key config:** Empty content.
- **Dependencies/Integration:** Usually non-essential for capability derivation; fixture preserves filesystem realism.
- **Risks:** Code assuming non-empty `uevent` may fail on valid empty files.
- **Study note:** Good edge case for robust file-reading logic.

### [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/cache/index0/ways_of_associativity)
- **Purpose:** Reports cache associativity.
- **Key config:** `12` ways.
- **Dependencies/Integration:** Core input for cache geometry and performance/topology reporting.
- **Risks:** Special values like fully-associative are possible on other systems; parser should not assume small fixed set.
- **Study note:** Uncommon but valid L1D associativity; matches declared `48K` with provided sets/line size.

