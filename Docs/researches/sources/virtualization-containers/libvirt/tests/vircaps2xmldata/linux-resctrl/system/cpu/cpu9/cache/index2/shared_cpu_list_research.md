# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/shared_cpu_list

Source group: `group-030964-12e3c1feb23c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/id`
- **Purpose:** Fixture value for cache instance identity in a mocked Linux sysfs CPU cache tree used by libvirt tests.
- **Important symbol/config:** `11` (cache ID).
- **Dependencies:** Interpreted together with sibling `index2/*` files (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps test code correlate this cache entry across CPUs/cache indexes when generating capabilities XML.
- **Risks:** If ID semantics differ across kernels/platforms, overly strict test expectations can become brittle.
- **Study notes:** In Linux cacheinfo fixtures, `id` is typically a logical cache identifier, not necessarily globally stable across machines.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/level`
- **Purpose:** Encodes cache hierarchy level for this fixture entry.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Must align with `type=Unified` and `size=256K` for coherent cache description.
- **Integration role:** Used by capability-detection logic to classify cache tiers in output XML.
- **Risks:** Mismatched level/type/size triples can produce misleading topology in tests.
- **Study notes:** `index2` here maps to a cache entry index in sysfs, while `level` provides the architectural level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/shared_cpu_list`
- **Purpose:** Declares CPUs sharing this cache in list form.
- **Important symbol/config:** `9` (only CPU 9 listed).
- **Dependencies:** Should be consistent with `shared_cpu_map=200`.
- **Integration role:** Validates parser handling of cache-sharing topology and per-CPU associations.
- **Risks:** Inconsistency with bitmap/list representation can hide parser bugs or create false failures.
- **Study notes:** Single-value list indicates no cross-core sharing for this cache entry in the fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing metadata for the same cache entry.
- **Important symbol/config:** `200` (sysfs-style hex bitmap text; corresponds to CPU 9 bit).
- **Dependencies:** Must match `shared_cpu_list=9`.
- **Integration role:** Exercises code paths that read cpumasks in map format rather than list format.
- **Risks:** Bitmap parsing edge cases (hex width, commas in larger masks) are not covered by this minimal single-bit value.
- **Study notes:** This is a compact cpumask fixture; useful baseline before testing multi-CPU masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/size`
- **Purpose:** Provides cache capacity for this entry.
- **Important symbol/config:** `256K`.
- **Dependencies:** Interpreted with `level=2` and `type=Unified`.
- **Integration role:** Feeds normalization/serialization of cache size fields in generated capabilities XML.
- **Risks:** Unit parsing assumptions (`K` vs `KB`/`KiB`) can cause conversion mismatches if parser is strict.
- **Study notes:** Fixture uses kernel-like human-readable size token format.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index2/type`
- **Purpose:** Declares functional cache type for this entry.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Expected to be coherent with `level=2` and sharing metadata.
- **Integration role:** Ensures capability extraction differentiates unified vs instruction/data caches.
- **Risks:** Case-sensitivity or enum-mapping errors can break parsing across platforms/locales.
- **Study notes:** Unified L2 with single-CPU sharing suggests a per-core private L2 model in this test fixture.

