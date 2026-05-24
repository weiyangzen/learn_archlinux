# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/shared_cpu_list

Source group: `group-030910-295aafc02ba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/id`
- **Purpose:** Fixture value for cache instance identifier in a sysfs-like test tree.
- **Important symbol/config:** `12` (cache ID).
- **Dependencies:** Interpreted with sibling cache attributes (`level`, `type`, sharing fields) under the same `index2` directory.
- **Integration role:** Helps libvirt test logic map cache objects when generating/parsing capabilities XML.
- **Risks:** If other CPUs that should share this cache do not reuse ID `12`, topology inference can be wrong.
- **Study notes:** Check whether this ID appears on other CPU cache entries expected to be shared.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/level`
- **Purpose:** Encodes cache hierarchy level.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Must be consistent with `size`, `type`, and sharing fields for realistic topology.
- **Integration role:** Used by capability conversion code to classify cache tier in output XML.
- **Risks:** Wrong level value can misplace cache in topology and break scheduler/resource assumptions.
- **Study notes:** Validate that `index2` is expected to represent L2 in this fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `10` (only CPU 10 listed).
- **Dependencies:** Should match `shared_cpu_map` bitmask and cache ID usage across CPUs.
- **Integration role:** Lets parser model cache sharing groups.
- **Risks:** List/map mismatch can cause ambiguous or contradictory topology in tests.
- **Study notes:** Single-CPU share implies effectively private cache at this level for this CPU in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `400` (hex-style sysfs mask; corresponds to CPU 10 bit).
- **Dependencies:** Must align with `shared_cpu_list` (`10`).
- **Integration role:** Alternative machine-readable source for sharing topology in capability probing.
- **Risks:** Parsing assumptions (hex width/endianness/chunking) can differ across implementations.
- **Study notes:** Here it is internally consistent with a single sharer (CPU 10).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/size`
- **Purpose:** Cache capacity metadata.
- **Important symbol/config:** `256K`.
- **Dependencies:** Interpreted with `level=2` and `type=Unified`.
- **Integration role:** Exported into capability descriptions and may influence test expectations around cache reporting.
- **Risks:** Unit parsing errors (`K` vs KiB assumptions) can skew normalized output.
- **Study notes:** Confirm converter keeps original unit semantics expected by libvirt tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu10/cache/index2/type`
- **Purpose:** Declares cache data/instruction behavior class.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Combined with `level` and `size` to build complete cache descriptors.
- **Integration role:** Determines how cache is represented in capabilities XML (unified vs split I/D caches).
- **Risks:** Mislabeling type can alter cache-count interpretation in higher-level topology logic.
- **Study notes:** For L2, unified is common; verify sibling indices represent other cache types as expected.

