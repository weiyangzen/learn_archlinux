# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/physical_line_partition

Source group: `group-030825-ff3aa2da9235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/coherency_line_size`

- **Purpose:** Captures cache line granularity for CPU47 cache `index2`.
- **Important symbol/config:** `64` bytes line size.
- **Dependencies & integration role:** Read by libvirt test sysfs parsers to populate cache topology/capability XML; must align with other cache geometry files.
- **Risks:** Wrong line size would distort derived cache behavior assumptions.
- **Study notes:** `64B` is typical on x86 and should be consistent across sibling CPUs/caches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/id`

- **Purpose:** Stable kernel cache ID for this cache instance.
- **Important symbol/config:** `70`.
- **Dependencies & integration role:** Used with other per-index files to distinguish shared cache objects during topology reconstruction.
- **Risks:** ID collisions or mismatches can merge/split cache entities incorrectly in generated capabilities.
- **Study notes:** Cache `id` is not the same as `index2`; `index*` is per-CPU listing order, `id` is global-ish identifier.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/level`

- **Purpose:** Declares cache hierarchy depth.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies & integration role:** Combined with `type`, `size`, sharing info to build per-level cache descriptions in test output.
- **Risks:** Incorrect level breaks hierarchy modeling (e.g., L2 vs L3 scheduling assumptions).
- **Study notes:** Confirms `index2` here maps to L2 for this CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/number_of_sets`

- **Purpose:** Records cache set count.
- **Important symbol/config:** `2048` sets.
- **Dependencies & integration role:** Works with line size, associativity, and partitions to validate/derive cache size.
- **Risks:** Inconsistent geometry may indicate malformed fixture data.
- **Study notes:** With current values, geometry implies `2048 * 64 * 16 = 2 MiB`, matching `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/physical_line_partition`

- **Purpose:** Indicates physical line partitioning factor.
- **Important symbol/config:** `1` (no extra partition multiplier).
- **Dependencies & integration role:** Part of cache geometry tuple in Linux sysfs cacheinfo model.
- **Risks:** Non-1 values can be mishandled if parser assumes default.
- **Study notes:** Here it keeps size math straightforward (`sets * line * ways`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/shared_cpu_list`

- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `23,47`.
- **Dependencies & integration role:** Critical for constructing cache sharing/topology (likely SMT pair sharing L2 in this fixture).
- **Risks:** If inconsistent with `shared_cpu_map`, parser/test may produce contradictory topology.
- **Study notes:** Useful cross-check against cpuset bitmask representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/shared_cpu_map`

- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `8000,00800000`.
- **Dependencies & integration role:** Machine-parsable sharing map used by topology code; should represent same CPUs as `shared_cpu_list`.
- **Risks:** Bit ordering/endianness parsing bugs are common; fixture helps catch that.
- **Study notes:** Serves as a parser robustness case for multi-word CPU masks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/size`

- **Purpose:** Declares cache capacity.
- **Important symbol/config:** `2048K` (2 MiB).
- **Dependencies & integration role:** Exported into capabilities XML and validated against geometry fields.
- **Risks:** Unit parsing (`K` vs KiB) differences can cause subtle size errors.
- **Study notes:** Consistent with `number_of_sets=2048`, `line=64`, `ways=16`, `partition=1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/type`

- **Purpose:** Cache functional type.
- **Important symbol/config:** `Unified`.
- **Dependencies & integration role:** Affects cache classification in output (vs `Data`/`Instruction`).
- **Risks:** Misclassification can alter guest tuning heuristics or reported host capabilities.
- **Study notes:** Typical for L2 on many architectures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/uevent`

- **Purpose:** Placeholder for kernel uevent metadata file under sysfs cache entry.
- **Important symbol/config:** Empty content.
- **Dependencies & integration role:** Tests parser behavior when optional/non-essential sysfs file exists but has no payload.
- **Risks:** Code assuming non-empty text may fail or mis-handle EOF.
- **Study notes:** Empty fixture value is useful for defensive parsing coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index2/ways_of_associativity`

- **Purpose:** Captures cache associativity.
- **Important symbol/config:** `16` ways.
- **Dependencies & integration role:** Completes geometry model with sets/line/partitions and informs capability rendering.
- **Risks:** Parser assumptions about numeric range or fully-associative sentinel values can break on other fixtures.
- **Study notes:** Here it supports exact reconstruction of 2 MiB L2 size.

