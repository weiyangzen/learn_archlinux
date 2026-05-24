# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/physical_line_partition

Source group: `group-030609-51f1f8059403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu19` `index3` (L3).
- **Important symbol/config:** `64` bytes.
- **Dependencies:** Linux cache sysfs schema (`.../cache/index*/coherency_line_size`), libvirt test parser.
- **Integration role:** Helps vircaps2xml reconstruct cache geometry/capabilities for this synthetic host.
- **Risks / study notes:** Assumes 64B lines; unusual platforms could differ, so fixture is architecture-specific.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/id`
- **Purpose:** Cache instance identifier in the fixture.
- **Important symbol/config:** `1`.
- **Dependencies:** Kernel-provided cache ID semantics.
- **Integration role:** Lets parser correlate which CPUs share the same cache object.
- **Risks / study notes:** ID meaning is local to topology; don’t treat as globally stable across systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (L3).
- **Dependencies:** Sysfs cache metadata contract.
- **Integration role:** Drives capability output as last-level cache for this CPU set.
- **Risks / study notes:** Wrong level would misclassify topology and resctrl-relevant cache scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/number_of_sets`
- **Purpose:** Encodes set count for cache geometry.
- **Important symbol/config:** `32768`.
- **Dependencies:** Combined with line size, associativity, and partition fields.
- **Integration role:** Used to derive/validate effective cache size.
- **Risks / study notes:** Must stay internally consistent with `size`; here it matches (`32768*64*15 = 30720K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/physical_line_partition`
- **Purpose:** Physical line partition factor.
- **Important symbol/config:** `1`.
- **Dependencies:** Cache size formula factors.
- **Integration role:** Indicates no extra physical partitioning multiplier in geometry.
- **Risks / study notes:** Non-1 values are rare; parser bugs can hide if fixture never varies this.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `1,3,5,...,47` (odd CPUs up to 47).
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Critical for topology grouping and shared LLC domain modeling.
- **Risks / study notes:** Sparse/odd-only topology is intentional test stress; mismatches with map can break parser expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important symbol/config:** `aaaa,aaaaaaaa` (hex cpumask encoding).
- **Dependencies:** Linux cpumask formatting and parser bitmask handling.
- **Integration role:** Machine-oriented counterpart to `shared_cpu_list`.
- **Risks / study notes:** Endianness/group parsing mistakes are common; should be cross-checked against list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/size`
- **Purpose:** Declared total cache capacity.
- **Important symbol/config:** `30720K` (30 MiB).
- **Dependencies:** Consistency with sets/line size/associativity/partition.
- **Integration role:** Feeds capability output and potential resctrl-related sizing logic in tests.
- **Risks / study notes:** Unit is `K` in sysfs style; conversion assumptions (KiB vs kB) can cause subtle mismatches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/type`
- **Purpose:** Cache data/instruction policy classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Kernel cache type enum exposed via sysfs.
- **Integration role:** Indicates combined I+D LLC, affecting emitted cache descriptors.
- **Risks / study notes:** If parser hardcodes expected values, alternate types (`Data`, `Instruction`) need coverage elsewhere.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent payload file.
- **Important symbol/config:** Empty content.
- **Dependencies:** Sysfs file presence expectations in test harness.
- **Integration role:** Confirms parser tolerates empty/non-essential files in fixture trees.
- **Risks / study notes:** Empty file can mask behaviors if production code later starts consuming uevent data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/cache/index3/ways_of_associativity`
- **Purpose:** Associativity component of cache geometry.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Used with sets/line size/partition to validate size.
- **Integration role:** Contributes to precise LLC model in vircaps2xml tests.
- **Risks / study notes:** Non-power-of-two associativity is valid but can expose parser assumptions; good robustness signal in fixture.

