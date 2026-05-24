# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/physical_line_partition

Source group: `group-030279-5f1a9b3eeae0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/coherency_line_size)
- **Purpose:** Snapshot of sysfs cache line size for `cpu38/cache/index1`.
- **Key value:** `64` (bytes).
- **Dependencies:** Must align with `size`, `number_of_sets`, and `ways_of_associativity` for cache geometry sanity.
- **Integration role:** Used by libvirt test data conversion to reproduce host cache characteristics in generated capabilities XML.
- **Risks/study notes:** Numeric parsing must treat as plain integer bytes, not KiB.

### [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/id)
- **Purpose:** Kernel-exposed cache identifier for this cache instance.
- **Key value:** `18`.
- **Dependencies:** Correlates with cache-sharing metadata (`shared_cpu_list`, `shared_cpu_map`) rather than with cache level directly.
- **Integration role:** Helps preserve identity/grouping semantics in fixture-driven capability extraction.
- **Risks/study notes:** ID is platform/kernel assigned; code should not assume contiguous or small numbering.

### [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/level)
- **Purpose:** Cache hierarchy level.
- **Key value:** `1` (L1).
- **Dependencies:** Interpreted together with `type=Instruction` to classify this as L1I.
- **Integration role:** Drives XML cache topology output and per-level capability logic.
- **Risks/study notes:** Must be parsed as integer; avoid conflating with index directory name alone.

### [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/number_of_sets)
- **Purpose:** Set count in this cache.
- **Key value:** `64`.
- **Dependencies:** Combines with line size and associativity to validate total cache size.
- **Integration role:** Used in cache geometry reconstruction for test expectations.
- **Risks/study notes:** Cross-check formula: `64 sets * 8 ways * 64 B = 32768 B` (matches `32K`).

### [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/physical_line_partition)
- **Purpose:** Sysfs partitioning factor per cache line.
- **Key value:** `1`.
- **Dependencies:** Part of full cache geometry tuple.
- **Integration role:** Ensures fixture mirrors full kernel cache metadata, even when trivial.
- **Risks/study notes:** Code should not divide by zero or assume value always `1` on other platforms.

### [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/shared_cpu_list)
- **Purpose:** Human-readable list of logical CPUs sharing this cache.
- **Key value:** `6,38`.
- **Dependencies:** Must match `shared_cpu_map` bitmask representation.
- **Integration role:** Critical for validating cache-sharing topology (likely SMT sibling pair for this L1I).
- **Risks/study notes:** Parser must handle comma/range formats generally, not only two-value lists.

### [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/shared_cpu_map)
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key value:** `00000040,00000040`.
- **Dependencies:** Encodes same information as `shared_cpu_list=6,38` across mask segments.
- **Integration role:** Used where bitmask parsing is preferred/required in topology logic.
- **Risks/study notes:** Easy source of bugs (endianness/chunk ordering); test should enforce consistency with list form.

### [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/size)
- **Purpose:** Cache capacity string from sysfs.
- **Key value:** `32K`.
- **Dependencies:** Should match computed geometry from sets/ways/line size.
- **Integration role:** User-visible cache size field in converted capabilities output.
- **Risks/study notes:** Unit-suffixed parsing (`K`) must be handled robustly.

### [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/type)
- **Purpose:** Cache functional type.
- **Key value:** `Instruction`.
- **Dependencies:** With `level=1`, defines this node as L1 instruction cache.
- **Integration role:** Affects cache classification and possibly scheduling/topology interpretation in generated XML.
- **Risks/study notes:** String matching should be case-safe and tolerant of platform variants (`Data`, `Unified`, etc.).

### [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/uevent)
- **Purpose:** Placeholder for uevent metadata in sysfs snapshot.
- **Key value:** Empty content.
- **Dependencies:** None for cache geometry; may exist for directory completeness.
- **Integration role:** Confirms test harness handles present-but-empty sysfs files.
- **Risks/study notes:** Reader code must not fail on empty file bodies.

### [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index1/ways_of_associativity)
- **Purpose:** Associativity (number of ways).
- **Key value:** `8`.
- **Dependencies:** Combined with sets and line size to derive capacity.
- **Integration role:** Core cache geometry input for capability conversion tests.
- **Risks/study notes:** Must parse as integer; cross-file consistency check with `size=32K` is a good regression guard.

