# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/shared_cpu_list

Source group: `group-030929-eaa4b9723a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/id)
- **Purpose:** Fixture value for sysfs cache identifier at `cpu3/cache/index3`.
- **Important value:** `0` (cache ID within this topology snapshot).
- **Dependencies:** Consumed with sibling cache metadata files (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps libvirt test logic build/verify cache topology serialization in `vircaps2xml` resctrl scenarios.
- **Risks:** ID semantics can differ by kernel/platform; brittle if tests assume global uniqueness beyond fixture scope.
- **Study notes:** Treat as topology key, not performance data.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/level)
- **Purpose:** Encodes cache hierarchy level for this cache index.
- **Important value:** `3` (L3 cache).
- **Dependencies:** Interpreted alongside `type=Unified` and sharing scope fields.
- **Integration role:** Drives expected capability output for last-level cache reporting.
- **Risks:** Assumptions that `index3` always equals L3 can fail on unusual layouts.
- **Study notes:** In fixtures, `level` is the authoritative hierarchy marker.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/shared_cpu_list)
- **Purpose:** Human-readable CPU set sharing this cache.
- **Important value:** `0-5`.
- **Dependencies:** Should match bitmask form in `shared_cpu_map`.
- **Integration role:** Verifies parser handling of list-style CPU masks in topology generation.
- **Risks:** Range parsing bugs (`0-5` expansion) can silently corrupt sharing topology.
- **Study notes:** Cross-check with `shared_cpu_map=03f` for consistency.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/shared_cpu_map)
- **Purpose:** Hex CPU-sharing bitmask representation.
- **Important value:** `03f` (bits 0-5 set).
- **Dependencies:** Semantic pair with `shared_cpu_list`.
- **Integration role:** Exercises parser path for map-style CPU masks.
- **Risks:** Endianness/format assumptions in parsing hex masks can mis-map CPUs.
- **Study notes:** Useful for validating list↔map normalization logic.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/size)
- **Purpose:** Provides cache capacity string for this cache object.
- **Important value:** `15360K` (15 MiB in KiB units).
- **Dependencies:** Interacts with unit parsing and XML numeric conversion logic.
- **Integration role:** Ensures capability output preserves/interprets cache size correctly.
- **Risks:** Unit parsing errors (`K` suffix handling) may produce wrong byte values.
- **Study notes:** Check whether downstream expects KiB vs bytes.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index3/type)
- **Purpose:** Declares cache functional type.
- **Important value:** `Unified`.
- **Dependencies:** Combined with `level=3` to classify LLC behavior in capability modeling.
- **Integration role:** Confirms enum/string mapping for cache type in parser and XML output.
- **Risks:** Case-sensitive or locale-sensitive comparisons could break classification.
- **Study notes:** Keep exact spelling stable in fixtures to avoid false test failures.

