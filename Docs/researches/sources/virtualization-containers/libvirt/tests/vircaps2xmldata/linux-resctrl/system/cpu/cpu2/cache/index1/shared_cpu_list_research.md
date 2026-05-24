# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/shared_cpu_list

Source group: `group-030921-74abc6711e50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/id`

- **Purpose:** Test-fixture leaf mirroring Linux sysfs cache metadata for `cpu2/cache/index1`.
- **Important symbol/config:** Value `2` (cache ID), used to identify this cache object within topology.
- **Dependencies:** Interpreted together with sibling files (`level`, `type`, `shared_cpu_*`, `size`) by libvirt test code that parses sysfs-like trees.
- **Integration role:** Helps validate that capability/XML generation preserves cache identity for resctrl-related host capabilities.
- **Risks:** If `id` is inconsistent with other fixture entries, tests may pass/fail for wrong reason (topology mismatch rather than parser behavior).
- **Study notes:** Treat as raw scalar input; no unit suffix, newline-terminated text file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/level`

- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Important symbol/config:** Value `1` (L1 cache).
- **Dependencies:** Must align with `type=Instruction` and `size=32K` for a coherent L1I fixture.
- **Integration role:** Drives parser logic that maps cache entries into structured capabilities/XML.
- **Risks:** Wrong level can silently shift interpretation (e.g., L2 vs L1) and invalidate expected XML semantics.
- **Study notes:** Minimal numeric field; correctness depends on cross-file consistency, not standalone parsing complexity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/shared_cpu_list`

- **Purpose:** Declares which logical CPUs share this cache, in list form.
- **Important symbol/config:** Value `2` (only CPU 2 shares this cache).
- **Dependencies:** Should match bitmask representation in `shared_cpu_map` (`004`) and CPU directory context (`cpu2`).
- **Integration role:** Validates topology-sharing extraction in capability generation.
- **Risks:** Divergence from `shared_cpu_map` can create ambiguous fixture intent and brittle assertions.
- **Study notes:** Single-CPU sharing suggests private cache behavior in this synthetic topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/shared_cpu_map`

- **Purpose:** Bitmask form of shared CPUs for this cache entry.
- **Important symbol/config:** Value `004` (hex-style mask indicating CPU 2).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list=2`.
- **Integration role:** Exercises parser support for map-format CPU sharing fields alongside list-format fields.
- **Risks:** Formatting assumptions (padding/hex width) can cause parser edge cases if test expectations are strict.
- **Study notes:** Useful for verifying bitmask-to-CPU-set conversion logic and consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/size`

- **Purpose:** Provides cache capacity text for this cache node.
- **Important symbol/config:** Value `32K`.
- **Dependencies:** Parsed with unit handling; should align with `level=1` and `type=Instruction` to model a plausible L1I cache.
- **Integration role:** Confirms size parsing and XML emission preserve expected cache capacity representation.
- **Risks:** Unit parsing bugs (`K` handling, normalization) may surface here.
- **Study notes:** Keep attention on whether downstream code stores raw string vs normalized bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index1/type`

- **Purpose:** Identifies cache kind for the fixture entry.
- **Important symbol/config:** Value `Instruction`.
- **Dependencies:** Combined with `level` and `size` to define an L1 instruction cache record.
- **Integration role:** Tests cache-type mapping in vircaps/resctrl capability transformation.
- **Risks:** Case/enum mapping sensitivity (`Instruction` vs expected internal token) can break parser compatibility.
- **Study notes:** This field is key for distinguishing I-cache from data/unified caches in generated capabilities.

