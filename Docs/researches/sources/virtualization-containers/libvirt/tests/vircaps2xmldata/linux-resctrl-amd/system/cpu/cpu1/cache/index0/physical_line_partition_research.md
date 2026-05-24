# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/physical_line_partition

Source group: `group-030061-d185ea18ab5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache metadata for CPU1, cache `index0`.
- **Important symbol/config:** `64` bytes cache line size.
- **Dependencies & integration role:** Consumed indirectly by libvirt capability parsing tests (`vircaps2xml` path) to validate host cache topology modeling.
- **Risks / study notes:** Must stay consistent with sibling cache geometry fields (`size`, `number_of_sets`, `ways_of_associativity`) to avoid unrealistic topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/id`
- **Purpose:** Identifies this cache instance within sysfs-style fixture data.
- **Important symbol/config:** `1` (cache ID).
- **Dependencies & integration role:** Used with `level/type/index*` context to distinguish cache objects when parser builds capability structures.
- **Risks / study notes:** ID semantics are kernel/sysfs-driven; tests should not over-assume global uniqueness beyond expected scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies & integration role:** Combined with `type=Data` to represent L1D cache in generated XML capability output.
- **Risks / study notes:** Incorrect level would misclassify cache and potentially break resctrl/cache reporting expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/number_of_sets`
- **Purpose:** Captures cache set count for geometry.
- **Important symbol/config:** `64` sets.
- **Dependencies & integration role:** Along with line size, partitions, and associativity defines total capacity used by parsers/tests.
- **Risks / study notes:** Geometry inconsistency can make fixtures internally invalid; here it matches `32K` when combined with other fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/physical_line_partition`
- **Purpose:** Stores physical line partition factor from sysfs.
- **Important symbol/config:** `1` (no extra partitioning multiplier).
- **Dependencies & integration role:** Part of standard Linux cache attribute set read by topology/capability logic.
- **Risks / study notes:** Rarely varying field, but parser regressions can appear if code assumes fixed value without reading it.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `1,33` (cache shared by logical CPUs 1 and 33).
- **Dependencies & integration role:** Validates sibling-thread/core sharing interpretation in capability output.
- **Risks / study notes:** Must align with `shared_cpu_map`; mismatch would indicate broken fixture or parser handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `00000002,00000002` (bitmask encoding for CPUs 1 and 33 across mask words).
- **Dependencies & integration role:** Parser may consume either list or map representations; this helps test correct bitmap decoding.
- **Risks / study notes:** Endianness/word-order assumptions are common bug sources in CPU map parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/size`
- **Purpose:** Declares cache capacity.
- **Important symbol/config:** `32K`.
- **Dependencies & integration role:** User-visible cache size emitted in capabilities; should correlate with geometry fields.
- **Risks / study notes:** Unit parsing (`K`) and normalization are typical parser edge cases.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/type`
- **Purpose:** Classifies cache function.
- **Important symbol/config:** `Data` (data cache, not instruction/unified).
- **Dependencies & integration role:** Critical for emitting correct cache type in libvirt host capability XML.
- **Risks / study notes:** Case/string matching issues can cause misclassification if parser normalization changes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture.
- **Important symbol/config:** Empty file.
- **Dependencies & integration role:** Ensures test dataset includes full directory shape even when attribute has no useful payload.
- **Risks / study notes:** Code should tolerate empty optional files; treating empties as errors could create false test failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index0/ways_of_associativity`
- **Purpose:** Records associativity degree.
- **Important symbol/config:** `8` ways.
- **Dependencies & integration role:** Final geometry component for cache capacity computation and topology realism checks.
- **Risks / study notes:** Non-numeric or special associativity values exist on some systems; parser robustness should be verified beyond fixed integer fixtures.

