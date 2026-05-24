# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/physical_line_partition

Source group: `group-030700-77f457c9bda0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for CPU30 L3 cache line size in a libvirt capability-conversion test dataset.
- **Important config/symbols:** `64` (bytes), standard cache-line granularity.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, `physical_line_partition`, and `size`.
- **Integration role:** Helps `vircaps2xml`-related parsing/building of cache topology/capability XML.
- **Risks/study notes:** Unit mismatch risk (bytes vs KiB fields elsewhere). Consistency check with other cache geometry fields is important.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/id`
- **Purpose:** Cache instance identifier for CPU30 index3 entry.
- **Important config/symbols:** `0`.
- **Dependencies:** Usually paired with `level`, `type`, and shared CPU mask/list to identify LLC domain.
- **Integration role:** Distinguishes cache objects in topology enumeration.
- **Risks/study notes:** ID semantics can vary by kernel/platform; tests should avoid over-assuming global uniqueness beyond fixture intent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Important config/symbols:** `3` (L3 / last-level cache).
- **Dependencies:** Interacts with `type`, `size`, and shared-domain fields.
- **Integration role:** Critical for mapping to LLC-aware features (including resctrl-related modeling).
- **Risks/study notes:** Wrong level would misclassify cache and break topology-dependent logic/tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/number_of_sets`
- **Purpose:** Cache geometry field for set count.
- **Important config/symbols:** `32768`.
- **Dependencies:** Combined with line size, associativity, partition count to derive total cache capacity.
- **Integration role:** Supports geometry validation in capability extraction.
- **Risks/study notes:** Must remain numerically consistent with `size`; here it is consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/physical_line_partition`
- **Purpose:** Cache geometry partition multiplier.
- **Important config/symbols:** `1`.
- **Dependencies:** Used in capacity formula with sets/ways/line size.
- **Integration role:** Part of complete cache descriptor.
- **Risks/study notes:** Non-1 values are uncommon and can expose parser edge cases; fixture currently models a simple case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important config/symbols:** `0,2,4,...,46` (even CPUs only in this fixture; 24 CPUs).
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Defines cache-sharing domain for topology and scheduling/capability reporting.
- **Risks/study notes:** Parser must handle long comma lists; cross-checking with bitmask representation prevents drift.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbols:** `5555,55555555` (hex mask pattern for alternating/even CPUs).
- **Dependencies:** Must represent same set as `shared_cpu_list`.
- **Integration role:** Exercises code paths that parse cpumask-style sysfs values.
- **Risks/study notes:** Endianness/chunk-order interpretation bugs are common in cpumask parsing; fixture is good for alternating-bit validation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/size`
- **Purpose:** Reported cache capacity.
- **Important config/symbols:** `30720K` (30 MiB).
- **Dependencies:** Should equal `coherency_line_size * number_of_sets * ways_of_associativity * physical_line_partition`.
- **Integration role:** Key output field in generated capabilities XML.
- **Risks/study notes:** Suffix parsing (`K`) is a frequent bug source; this fixture uses KiB-style sysfs notation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/type`
- **Purpose:** Cache content type classification.
- **Important config/symbols:** `Unified`.
- **Dependencies:** Interpreted alongside `level` to characterize LLC behavior.
- **Integration role:** Affects how cache is described in capabilities/topology output.
- **Risks/study notes:** String matching should be robust/case-safe as kernel-exposed values are textual.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important config/symbols:** Empty content.
- **Dependencies:** None in this fixture.
- **Integration role:** Confirms tooling tolerates empty optional files.
- **Risks/study notes:** Consumers must not treat empty `uevent` as parse failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity field.
- **Important config/symbols:** `15` ways.
- **Dependencies:** Used with sets/line-size/partition to validate `size`.
- **Integration role:** Completes cache geometry in capability modeling.
- **Risks/study notes:** Non-power-of-two associativity can expose assumptions; here `15` is a useful realism/edge value.

