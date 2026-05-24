# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/physical_line_partition

Source group: `group-030446-df27de113ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` of CPU6 cache `index0`.
- **Important symbol/config:** `64` bytes cache line.
- **Dependencies:** Consumed by libvirt test code that reads mock sysfs cache topology data.
- **Integration role:** Helps validate cache geometry parsing and any XML emission depending on line size.
- **Risks/study notes:** If parser assumes different units or missing value handling, test behavior may diverge from real kernels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/id`
- **Purpose:** Provides cache instance identifier for this cache index.
- **Important symbol/config:** `18` (kernel-exposed cache ID, not the directory index).
- **Dependencies:** Cross-checked with other cache metadata fields in the same index directory.
- **Integration role:** Supports stable cache identity in topology/capability modeling.
- **Risks/study notes:** Confusing `id` with `index0` can cause incorrect grouping logic in consumers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Interpreted together with `type`, `size`, and sharing fields.
- **Integration role:** Drives hierarchy placement in generated capability structures/XML.
- **Risks/study notes:** Incorrect level mapping would distort topology (e.g., L1 vs L2 classification).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/number_of_sets`
- **Purpose:** Supplies cache set count for associativity/size geometry.
- **Important symbol/config:** `64` sets.
- **Dependencies:** Mathematically related to `ways_of_associativity`, `coherency_line_size`, and `size`.
- **Integration role:** Enables validation that cache shape is internally coherent.
- **Risks/study notes:** Geometry inconsistencies across files can reveal parser tolerance/strictness gaps.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/physical_line_partition`
- **Purpose:** Exposes partitioning factor for physical cache lines.
- **Important symbol/config:** `1` (no extra partitioning).
- **Dependencies:** Used with line size/set/ways for full cache parameter interpretation.
- **Integration role:** Completes kernel-style cache attribute set in test fixture.
- **Risks/study notes:** Often ignored by higher-level tooling; verify whether libvirt parser preserves or discards it.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important symbol/config:** `6,38` indicates cache shared by logical CPUs 6 and 38.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Validates SMT/core sharing interpretation in topology extraction.
- **Risks/study notes:** Mismatch with bitmask format (`shared_cpu_map`) is a common fixture integrity issue.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `00000040,00000040` (matches CPUs 6 and 38 across mask words).
- **Dependencies:** Must be consistent with `shared_cpu_list`.
- **Integration role:** Exercises bitmask parsing path, not just list parsing.
- **Risks/study notes:** Endianness/word-order assumptions are a potential parser bug surface.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/size`
- **Purpose:** Declares cache capacity.
- **Important symbol/config:** `32K`.
- **Dependencies:** Should agree with derived size from sets × ways × line size.
- **Integration role:** Used for reported cache sizing in generated capabilities.
- **Risks/study notes:** Unit suffix parsing (`K`) can be locale/format sensitive if parsing is brittle.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/type`
- **Purpose:** Identifies cache type.
- **Important symbol/config:** `Data` (L1D).
- **Dependencies:** Interacts with `level` to distinguish L1D vs L1I fixtures.
- **Integration role:** Ensures capability output distinguishes instruction/data/unified caches.
- **Risks/study notes:** Case-sensitive string handling may affect parser compatibility.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs-style tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** None functionally for cache geometry; may still be traversed by generic file walkers.
- **Integration role:** Tests that empty-but-present files do not break parsing.
- **Risks/study notes:** Consumers that require non-empty content may fail unless empties are explicitly tolerated.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index0/ways_of_associativity`
- **Purpose:** Provides associativity for cache structure.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Complements `number_of_sets`, `coherency_line_size`, and `size`.
- **Integration role:** Important for complete cache characterization in capability translation tests.
- **Risks/study notes:** Associativity interpretation (`0`/fully-associative edge cases) is not covered by this specific fixture value.

