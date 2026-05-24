# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/physical_line_partition

Source group: `group-030826-fb9b84a8760f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` for CPU47 L3 cache.
- **Important symbol/config:** `64` (bytes), typical cache line size used by topology/capability parsing.
- **Dependencies:** Consumed by libvirt test logic that emulates `/sys/devices/system/cpu/.../cache/index3`.
- **Integration role:** Helps validate XML generation reflects cache geometry correctly.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with related fields could produce invalid derived cache metrics.
- **Study notes:** Cross-check with `size`, `number_of_sets`, and `ways_of_associativity` consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/id`
- **Purpose:** Cache instance identifier in the fixture.
- **Important symbol/config:** `1` (cache ID, not CPU ID).
- **Dependencies:** Linux sysfs cache topology conventions; libvirt parser mapping IDs to shared cache objects.
- **Integration role:** Distinguishes this cache domain from other same-level caches.
- **Risks:** Misinterpreting as per-core index can collapse/duplicate cache objects in capabilities.
- **Study notes:** Compare against sibling CPUs to confirm shared-domain grouping behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (L3).
- **Dependencies:** Parser logic branching by level (L1/L2/L3 handling).
- **Integration role:** Drives how capability XML classifies this cache.
- **Risks:** Wrong level breaks topology representation and downstream scheduling assumptions.
- **Study notes:** Ensure `index3` naming and `level=3` stay aligned in fixture updates.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/number_of_sets`
- **Purpose:** Encodes cache set count for this cache.
- **Important symbol/config:** `32768` sets.
- **Dependencies:** Combined with line size, associativity, and partitions for capacity interpretation.
- **Integration role:** Supports realistic hardware-like cache geometry in test input.
- **Risks:** Inconsistent geometry can expose parser assumptions or cause misleading test baselines.
- **Study notes:** Arithmetic check: `32768 * 64 * 15 ≈ 30 MiB`, matching `size=30720K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/physical_line_partition`
- **Purpose:** Sysfs attribute for physical line partitioning.
- **Important symbol/config:** `1` (no extra partition multiplier).
- **Dependencies:** Linux cacheinfo semantics; parser formulas for cache size derivation.
- **Integration role:** Keeps capacity math explicit and reproducible in fixture.
- **Risks:** Often ignored in tooling; if used, wrong value skews computed capacity.
- **Study notes:** Treat as multiplicative factor in geometry checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important symbol/config:** `1,3,5,...,47` (odd logical CPUs up to 47).
- **Dependencies:** Linux cpulist format parser in libvirt tests.
- **Integration role:** Validates cache-sharing topology and NUMA/thread grouping inference.
- **Risks:** Parser bugs around ranges/lists; odd-only set may reveal SMT/socket partition assumptions.
- **Study notes:** Compare against `shared_cpu_map` for one-to-one equivalence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `aaaa,aaaaaaaa` (hex mask pattern for alternating CPUs).
- **Dependencies:** cpumap parser handling comma-separated 32-bit chunks and bit ordering.
- **Integration role:** Redundant topology source used to verify parser correctness against `shared_cpu_list`.
- **Risks:** Endianness/bit-order interpretation mistakes are common.
- **Study notes:** Confirm mask decodes to the same odd-CPU set as the list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/size`
- **Purpose:** Reported cache capacity string.
- **Important symbol/config:** `30720K` (30 MiB).
- **Dependencies:** Size-string parsing (`K` suffix handling).
- **Integration role:** Direct input for capability XML cache size fields.
- **Risks:** Decimal-vs-binary interpretation can cause off-by-factor errors if parser is inconsistent.
- **Study notes:** Geometry fields support this size, indicating internally coherent fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important symbol/config:** `Unified` (instruction+data).
- **Dependencies:** Mapping of sysfs cache types to libvirt capability schema.
- **Integration role:** Affects how guests/management layers interpret cache behavior.
- **Risks:** Type misclassification can break expectations for workload tuning metadata.
- **Study notes:** L3 unified is typical; useful sanity anchor for this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** File-presence expectations in test harness filesystem emulation.
- **Integration role:** Ensures directory shape matches real sysfs even when attribute unused.
- **Risks:** Tests that unexpectedly require non-empty uevent data may fail; currently indicates parser likely ignores it.
- **Study notes:** Keep as empty unless a specific parser path starts consuming uevent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity attribute.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Cache geometry calculations and validation logic.
- **Integration role:** Together with sets and line size, defines realistic L3 structure for capability conversion tests.
- **Risks:** Non-power-of-two associativity may expose hidden assumptions in consumers.
- **Study notes:** Consistent with `size` and `number_of_sets`; good fixture for testing robust arithmetic/parsing.

