# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/physical_line_partition

Source group: `group-030230-bc2c09b6fc72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache metadata for CPU31 `index1`.
- **Important config/symbol:** `64` (bytes per cache coherency line).
- **Dependencies:** Consumed by libvirt test logic that parses sysfs-like CPU cache trees under `vircaps2xmldata`.
- **Integration role:** Helps validate capability/XML generation against realistic AMD cache geometry.
- **Risks:** Unit ambiguity if parser assumes non-byte units; incorrect line size would skew derived cache calculations.
- **Study notes:** Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` for consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/id`
- **Purpose:** Captures kernel-exposed cache identifier for this cache instance.
- **Important config/symbol:** `43` (cache ID, not CPU ID).
- **Dependencies:** Parser must treat as opaque numeric cache identifier from sysfs.
- **Integration role:** Supports stable cache object mapping/grouping in capability extraction.
- **Risks:** Misinterpreting `id` as sequential local index can break cache-sharing topology logic.
- **Study notes:** Compare with sibling CPUs’ `id` files to understand shared-cache identity behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/level`
- **Purpose:** Declares cache hierarchy depth for this entry.
- **Important config/symbol:** `1` (L1 cache).
- **Dependencies:** Capability parser typically branches behavior by cache level.
- **Integration role:** Ensures XML output tags this cache as L1, influencing topology semantics.
- **Risks:** Wrong level corrupts hierarchy modeling (e.g., L1 vs L2 policy/capability assumptions).
- **Study notes:** Validate against `type=Instruction`, which matches common split L1I/L1D layouts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/number_of_sets`
- **Purpose:** Encodes cache set count for geometry.
- **Important config/symbol:** `64` sets.
- **Dependencies:** Used with line size and associativity in cache-capacity sanity checks.
- **Integration role:** Contributes to realistic hardware profile in parser regression tests.
- **Risks:** Geometry mismatch can reveal or mask parser assumptions about derived cache size.
- **Study notes:** With `64 * 8 * 64 * 1 = 32768`, this aligns with `size=32K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/physical_line_partition`
- **Purpose:** Stores physical line partitioning factor from sysfs.
- **Important config/symbol:** `1` (no extra partition factor).
- **Dependencies:** Included in Linux cache geometry interface; parser should accept and preserve semantics.
- **Integration role:** Completes cache parameter set for faithful fixture emulation.
- **Risks:** Ignoring non-`1` values in other systems could miscompute effective capacity.
- **Study notes:** Here it acts as neutral multiplier in size derivations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing topology for this cache.
- **Important config/symbol:** `31,63` (cache shared between logical CPUs 31 and 63).
- **Dependencies:** Topology parsing logic that maps shared caches to CPU sets.
- **Integration role:** Validates sibling-thread/shared-cache handling in capabilities generation.
- **Risks:** List parsing edge cases (ranges, commas) can misassign sharing domains.
- **Study notes:** Indicates SMT pairing pattern; compare with `shared_cpu_map` for bitmap/list consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/shared_cpu_map`
- **Purpose:** Bitmap-form CPU-sharing topology counterpart to `shared_cpu_list`.
- **Important config/symbol:** `80000000,80000000` (hex CPU bitmask chunks).
- **Dependencies:** Parser must correctly decode kernel CPU mask formatting.
- **Integration role:** Tests compatibility with bitmap-based topology consumers.
- **Risks:** Endianness/chunk-order mistakes can silently invert CPU membership.
- **Study notes:** Should resolve to same membership as `shared_cpu_list` (`31` and `63`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/size`
- **Purpose:** Declares cache capacity string as exported by sysfs.
- **Important config/symbol:** `32K`.
- **Dependencies:** Size-string parser (suffix handling, unit normalization).
- **Integration role:** Ensures generated capabilities reflect L1I size correctly.
- **Risks:** Unit parsing bugs (`K` vs KiB assumptions) can alter reported capacities.
- **Study notes:** Consistent with geometry fields (`line`, `sets`, `ways`, `partition`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/type`
- **Purpose:** Specifies cache functional type.
- **Important config/symbol:** `Instruction` (instruction cache).
- **Dependencies:** Type mapping logic from sysfs strings to libvirt internal/XML enums.
- **Integration role:** Distinguishes I-cache from data/unified caches in exported topology.
- **Risks:** Case/enum mapping errors may collapse split caches into incorrect categories.
- **Study notes:** For L1 on AMD, this matches expected split-cache model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture tree.
- **Important config/symbol:** Empty content.
- **Dependencies:** File-presence handling in fixture walkers; parser should tolerate empty uevent.
- **Integration role:** Improves fidelity of mocked sysfs directory layout.
- **Risks:** Code that assumes non-empty uevent may fail on this fixture.
- **Study notes:** Good sentinel for robustness against optional/unused sysfs payloads.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/cache/index1/ways_of_associativity`
- **Purpose:** Defines cache associativity.
- **Important config/symbol:** `8` ways.
- **Dependencies:** Combined with sets/line/partition in geometry interpretation.
- **Integration role:** Supports realistic L1I cache characterization in test data.
- **Risks:** Hardcoded assumptions about power-of-two associativity may break on unusual hardware.
- **Study notes:** Matches `size=32K` when combined with other geometry attributes.

