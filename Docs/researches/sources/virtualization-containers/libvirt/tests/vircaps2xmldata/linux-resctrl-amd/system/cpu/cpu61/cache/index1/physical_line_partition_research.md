# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/physical_line_partition

Source group: `group-030461-7fd64deeb725`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/coherency_line_size)
- **Purpose:** Sysfs fixture value for cache line size of `cpu61/cache/index1`.
- **Important value:** `64` (bytes).
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Feeds libvirt `vircaps2xml` test expectations for L1 instruction cache properties.
- **Risks / study notes:** Unit handling must stay bytes (not bits/KiB); mismatched parsing would break geometry validation.

### [id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/id)
- **Purpose:** Cache instance identifier in the sysfs cache topology.
- **Important value:** `41`.
- **Dependencies:** Used alongside `shared_cpu_list/map` to correlate which logical CPUs reference the same cache object.
- **Integration role:** Helps preserve stable cache identity during capability-to-XML conversion.
- **Risks / study notes:** IDs are platform-specific and not globally meaningful; tests should treat as fixture data, not portable semantics.

### [level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/level)
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies:** Must align with `type=Instruction` and `size=32K` for expected L1I profile.
- **Integration role:** Drives XML cache level field generation.
- **Risks / study notes:** Off-by-one or string/int parsing errors can misclassify cache hierarchy in output.

### [number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/number_of_sets)
- **Purpose:** Cache set count metadata.
- **Important value:** `64`.
- **Dependencies:** Combined with line size and associativity for capacity checks.
- **Integration role:** Supports derived cache geometry in capability modeling.
- **Risks / study notes:** Parsing as decimal integer is required; malformed handling would desync with `size`.

### [physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/physical_line_partition)
- **Purpose:** Number of physical cache line partitions.
- **Important value:** `1`.
- **Dependencies:** Part of the standard Linux cache size equation inputs.
- **Integration role:** Confirms non-partitioned line layout for this cache fixture.
- **Risks / study notes:** Often constant in practice; still should not be hardcoded away in parser logic.

### [shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/shared_cpu_list)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `29,61`.
- **Dependencies:** Should match bitmask semantics in `shared_cpu_map`.
- **Integration role:** Encodes cache-sharing topology used in generated host capabilities.
- **Risks / study notes:** List parsing must support ranges/commas generally; this fixture is a simple two-CPU case.

### [shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/shared_cpu_map)
- **Purpose:** Hex CPU mask representation of cache sharing.
- **Important value:** `20000000,20000000`.
- **Dependencies:** Cross-validates `shared_cpu_list`; parser must handle comma-separated mask segments.
- **Integration role:** Low-level topology source for capability extraction tests.
- **Risks / study notes:** Endianness/chunk-order interpretation mistakes are a common failure point in CPU mask handling.

### [size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/size)
- **Purpose:** Reported cache capacity.
- **Important value:** `32K`.
- **Dependencies:** Should be consistent with `64 sets * 8 ways * 64B * 1 = 32768B`.
- **Integration role:** Direct XML cache size field input and sanity target for derived geometry.
- **Risks / study notes:** `K` suffix parsing (KiB-style sysfs convention) must be handled consistently.

### [type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/type)
- **Purpose:** Cache function classification.
- **Important value:** `Instruction`.
- **Dependencies:** Interpreted with `level=1`; distinguishes L1I from L1D (`index0` likely data in full tree).
- **Integration role:** Determines cache type attribute in generated capabilities XML.
- **Risks / study notes:** Enum/string normalization must preserve expected capitalization/semantic mapping.

### [uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/uevent)
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs fixture.
- **Important value:** empty content.
- **Dependencies:** None for cache geometry; only relevant if parser touches all files generically.
- **Integration role:** Ensures test data includes empty-file edge case in sysfs traversal.
- **Risks / study notes:** Readers must tolerate empty files without treating them as missing/corrupt input.

### [ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/cache/index1/ways_of_associativity)
- **Purpose:** Associativity metadata for this cache.
- **Important value:** `8` (8-way set associative).
- **Dependencies:** Works with `number_of_sets`, `coherency_line_size`, and `physical_line_partition` to match `size=32K`.
- **Integration role:** Populates associativity-related cache descriptor fields in test output.
- **Risks / study notes:** Must parse as integer; geometry mismatch against `size` is a strong signal of fixture/parser drift.

