# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/physical_line_partition

Source group: `group-030357-a5c4b167b7bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/coherency_line_size`
- **Purpose:** Captures L2 cache line size for `cpu48`/`index2` in the sysfs fixture.
- **Important config:** `64` bytes, a key unit for cache geometry and bandwidth/false-sharing reasoning.
- **Dependencies/integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` by libvirt capability parsing tests.
- **Risks/study notes:** Parser must treat this as bytes (integer). Unit mistakes would break derived-size checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/id`
- **Purpose:** Provides cache instance identifier for this cache index.
- **Important config:** `32` (kernel/sysfs cache ID, not cache level).
- **Dependencies/integration:** Used to distinguish cache objects when multiple CPUs expose shared caches.
- **Risks/study notes:** ID semantics are platform/kernel-defined; tests should avoid over-assuming global ordering beyond fixture expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config:** `2` => L2 cache.
- **Dependencies/integration:** Interpreted jointly with `type=Unified` and `size` when building CPU/cache capabilities XML.
- **Risks/study notes:** Must parse as numeric level; confusing with `index2` path token would be a bug.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/number_of_sets`
- **Purpose:** Encodes set count for cache geometry.
- **Important config:** `2048` sets.
- **Dependencies/integration:** Combined with line size (`64`) and associativity (`8`) to validate total size.
- **Risks/study notes:** Geometry consistency check: `2048 * 8 * 64 = 1,048,576` bytes (matches `1024K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/physical_line_partition`
- **Purpose:** Reports physical line partitioning factor.
- **Important config:** `1` (no extra partition multiplier).
- **Dependencies/integration:** Part of Linux cacheinfo schema; included in cache size derivation formulas on some tooling paths.
- **Risks/study notes:** If ignored, usually harmless here (`1`), but non-`1` systems could expose parser gaps.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this L2.
- **Important config:** `16,48` indicates this cache is shared by CPUs 16 and 48.
- **Dependencies/integration:** Correlates topology/thread pairing in capability generation and resctrl-related logic.
- **Risks/study notes:** Parser must handle list/range formats generally; this fixture uses comma-separated discrete IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config:** `00010000,00010000` (hex mask segments matching `16,48`).
- **Dependencies/integration:** Alternative machine-readable topology source; should align with `shared_cpu_list`.
- **Risks/study notes:** Endianness/chunk ordering bugs are common in bitmap parsing; cross-check against list is important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/size`
- **Purpose:** Exposes total cache capacity.
- **Important config:** `1024K` (1 MiB L2).
- **Dependencies/integration:** Compared against derived geometry from sets/ways/line size.
- **Risks/study notes:** Unit suffix parsing (`K`) must be correct; here it is consistent with geometry (1,048,576 bytes).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/type`
- **Purpose:** Identifies cache content type.
- **Important config:** `Unified` (shared instruction+data cache at this level).
- **Dependencies/integration:** Affects capability representation and potentially scheduling/placement interpretation.
- **Risks/study notes:** Enum parsing should be robust to expected kernel strings (`Data`, `Instruction`, `Unified`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Important config:** Empty content.
- **Dependencies/integration:** Usually non-essential for cache capability extraction; retained for faithful sysfs tree shape.
- **Risks/study notes:** Test code must tolerate empty files without treating as missing/corrupt input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu48/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important config:** `8` ways.
- **Dependencies/integration:** Core geometry input with sets and line size; supports consistency checks and capability detail.
- **Risks/study notes:** Must parse as integer; together with other fields confirms this fixture models a coherent 1 MiB unified L2 shared by CPUs 16/48.

