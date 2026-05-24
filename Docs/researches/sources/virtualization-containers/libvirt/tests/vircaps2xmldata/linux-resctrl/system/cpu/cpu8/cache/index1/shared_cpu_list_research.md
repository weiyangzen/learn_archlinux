# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/shared_cpu_list

Source group: `group-030957-c142f018ec59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/id`
- **Purpose:** Fixture value for cache identifier at `cpu8/cache/index1`.
- **Important symbol/config:** `id = 10` (cache ID used to correlate cache instances across CPUs).
- **Dependencies:** Read together with sibling cache attributes (`level`, `type`, `shared_*`, `size`) in the same fixture tree.
- **Integration role:** Feeds libvirt test input for capability-to-XML generation under `vircaps2xmldata` (linux-resctrl scenario).
- **Risks:** If ID does not match expected topology assumptions in expected XML, tests can fail or represent wrong cache grouping.
- **Study notes:** In Linux cache sysfs fixtures, `id` is topology metadata, not capacity/type.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this cache index.
- **Important symbol/config:** `level = 1` (L1 cache).
- **Dependencies:** Interpreted with `type` to distinguish L1I vs L1D semantics.
- **Integration role:** Helps test logic map cache nodes into capability XML with correct hierarchy.
- **Risks:** Wrong level distorts topology in generated XML and may hide parser regressions.
- **Study notes:** `index1` is not guaranteed globally to mean one fixed cache kind; file content is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `shared_cpu_list = 8` (only CPU 8 shares this cache in fixture).
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Used by tests validating cache-sharing topology serialization.
- **Risks:** Mismatch with map/list pair can create inconsistent fixture behavior and brittle expectations.
- **Study notes:** Single-CPU share here implies per-core/private cache in this mocked topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `shared_cpu_map = 100` (hex-style cpumap string in sysfs format, indicating CPU8 bit).
- **Dependencies:** Must correspond to `shared_cpu_list = 8`.
- **Integration role:** Exercises parser handling of cpumap representation, not just list form.
- **Risks:** Formatting differences (width, commas, lowercase/uppercase) can break strict parsers/tests.
- **Study notes:** In sysfs-like fixtures, map encoding details are important for compatibility tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/size`
- **Purpose:** Cache capacity fixture for this cache entry.
- **Important symbol/config:** `size = 32K`.
- **Dependencies:** Combined with `level/type` for meaningful cache characterization.
- **Integration role:** Supports test verification that capacity is parsed/rendered correctly in capabilities XML.
- **Risks:** Unit parsing (`K`) errors can produce silent magnitude mistakes.
- **Study notes:** Keep original unit suffix in fixtures; conversion should be done by parser logic, not fixture normalization.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index1/type`
- **Purpose:** Declares cache function class.
- **Important symbol/config:** `type = Instruction`.
- **Dependencies:** Interacts with `level=1` to represent L1 instruction cache (L1I).
- **Integration role:** Validates that libvirt capability generation distinguishes instruction vs data/unified caches.
- **Risks:** Mis-typed value changes cache semantics and can invalidate topology expectations.
- **Study notes:** This fixture specifically models an instruction cache; cross-check sibling index entries for full per-CPU cache picture.

