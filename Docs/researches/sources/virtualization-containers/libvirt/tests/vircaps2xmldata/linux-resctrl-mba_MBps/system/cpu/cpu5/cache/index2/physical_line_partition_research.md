# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/physical_line_partition

Source group: `group-030832-bb6c82829ae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache metadata (`coherency_line_size`) for CPU5 cache `index2`.
- **Important symbol/config:** `64` (bytes), typical cache line size used by topology/capability parsers.
- **Dependencies:** Read together with `level`, `type`, `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps libvirt test code reconstruct cache geometry in `vircaps2xmldata` conversion flows.
- **Risks:** Unit assumptions (bytes) must stay consistent; parser bugs can appear if line-size parsing changes.
- **Study notes:** Good anchor field for verifying cache-size math sanity checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/id`
- **Purpose:** Exposes cache instance identifier for this cache object in fixture sysfs.
- **Important symbol/config:** `73` (cache ID).
- **Dependencies:** Correlates with shared-cache peer CPUs (`shared_cpu_list/map`).
- **Integration role:** Supports dedup/grouping logic so per-CPU views can map to shared cache objects.
- **Risks:** ID stability may differ across real hardware; tests should treat fixture as deterministic sample data.
- **Study notes:** Useful when tracing how libvirt collapses duplicate cache entries across sibling CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/level`
- **Purpose:** Indicates cache hierarchy level for `index2`.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Interpreted with `type` and size/associativity fields.
- **Integration role:** Affects capability XML hierarchy generation and cache labeling.
- **Risks:** Misread as string/index instead of numeric level can misclassify cache tier.
- **Study notes:** Confirms `index2` here is not “L3 by index”; level field is the authoritative tier.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/number_of_sets`
- **Purpose:** Supplies cache geometry (`number_of_sets`) for this cache.
- **Important symbol/config:** `2048` sets.
- **Dependencies:** Used with `coherency_line_size` and `ways_of_associativity` to cross-check total size.
- **Integration role:** Enables parsers/tests to validate consistency of reported cache attributes.
- **Risks:** Integer parsing/overflow bugs (low risk here, but relevant in generic parser code).
- **Study notes:** Geometry check: `2048 * 64 * 16 = 2,097,152` bytes, matching `2048K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/physical_line_partition`
- **Purpose:** Captures physical line partitioning factor from sysfs.
- **Important symbol/config:** `1` (no extra partition multiplier).
- **Dependencies:** Part of standard Linux cache geometry tuple.
- **Integration role:** Needed for complete fidelity with kernel sysfs cache schema in tests.
- **Risks:** Often overlooked field; omission can break strict schema/compat expectations.
- **Study notes:** With value `1`, size math remains straightforward.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Important symbol/config:** `5,29` (cache shared by CPUs 5 and 29).
- **Dependencies:** Should align with `shared_cpu_map` bitmask representation.
- **Integration role:** Drives shared-cache grouping and NUMA/topology capability reporting.
- **Risks:** Parser handling of list formats (ranges vs comma list) is a common edge area.
- **Study notes:** Indicates SMT/core sibling-style sharing pattern in fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPU set.
- **Important symbol/config:** `0000,20000020` (bitmask corresponding to CPUs 5 and 29).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list`.
- **Integration role:** Exercises parser support for kernel cpumap encoding, not just list form.
- **Risks:** Endianness/chunk-order interpretation errors can silently mis-map CPUs.
- **Study notes:** Valuable for validating cpumap parsing correctness against list-based ground truth.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/size`
- **Purpose:** Declares total cache capacity.
- **Important symbol/config:** `2048K` (2 MiB).
- **Dependencies:** Should match geometry fields (`sets * line_size * ways * partition`).
- **Integration role:** Propagates into generated capabilities XML cache-size attributes.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-1024 mismatches.
- **Study notes:** In this fixture, geometry and size are internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/type`
- **Purpose:** Identifies cache function type.
- **Important symbol/config:** `Unified` (combined instruction+data).
- **Dependencies:** Interacts with `level` to produce meaningful cache descriptors.
- **Integration role:** Influences capability XML semantics (unified vs data/instruction caches).
- **Risks:** Case/enum normalization issues can cause type misclassification.
- **Study notes:** Confirms this L2 is modeled as unified in fixture hardware profile.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs layout.
- **Important symbol/config:** Empty content.
- **Dependencies:** Mostly structural; ensures fixture mirrors real directory shape.
- **Integration role:** Helps tests tolerate/ignore optional or empty sysfs files.
- **Risks:** Parsers that assume non-empty values may fail unexpectedly.
- **Study notes:** Treat as intentionally empty, not missing-data corruption.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/cache/index2/ways_of_associativity`
- **Purpose:** Defines cache associativity.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Combined with line size and set count for geometry validation.
- **Integration role:** Contributes to accurate cache capability representation in test-generated XML.
- **Risks:** Numeric parsing and “fully associative” sentinel handling are common generic parser pitfalls (not triggered here).
- **Study notes:** Together with other fields, confirms a 2 MiB, 16-way L2 cache model.

