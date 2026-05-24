# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/physical_line_partition

Source group: `group-030168-d900e0ab0f8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/coherency_line_size`

- **Purpose:** Captures sysfs cache line size for CPU23 `index2` in this libvirt test fixture.
- **Important symbol/config:** Value `64` (bytes), a key cache geometry parameter.
- **Dependencies:** Linux sysfs cache topology layout (`/sys/devices/system/cpu/.../cache/index*/`).
- **Integration role:** Used by `vircaps2xmldata` test input to validate capability-to-XML translation fidelity.
- **Risks / study notes:** If parser assumes wrong unit or hardcodes `64`, portability tests may miss non-64B platforms.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/id`

- **Purpose:** Stores cache instance identifier for this cache index.
- **Important symbol/config:** `51` (kernel-provided cache ID).
- **Dependencies:** Kernel exposure of cache IDs in sysfs.
- **Integration role:** Helps preserve deterministic topology identity in expected XML/caps data.
- **Risks / study notes:** Cache IDs are host-specific; brittle tests can fail if fixtures are reused across unlike machines.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/level`

- **Purpose:** Declares cache hierarchy level for `index2`.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Standard sysfs `level` semantics.
- **Integration role:** Drives XML cache-level representation and related capability logic.
- **Risks / study notes:** Any off-by-one interpretation (L1/L2/L3 mapping) would corrupt generated topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/number_of_sets`

- **Purpose:** Provides set count of the cache.
- **Important symbol/config:** `2048` sets.
- **Dependencies:** Sysfs cache geometry export.
- **Integration role:** Combined with line size, associativity, and partitions to validate cache size consistency.
- **Risks / study notes:** Useful cross-check: `2048 * 64 * 8 * 1 = 1,048,576` bytes (`1024K`), so fixture is internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/physical_line_partition`

- **Purpose:** Captures physical line partition count.
- **Important symbol/config:** `1`.
- **Dependencies:** Sysfs cache metadata availability.
- **Integration role:** Part of cache size/shape model in capability translation.
- **Risks / study notes:** Often `1`; parser should still handle values >1 to avoid hidden assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/shared_cpu_list`

- **Purpose:** Lists logical CPUs sharing this cache.
- **Important symbol/config:** `23,55`.
- **Dependencies:** Kernel CPU topology and sibling mapping.
- **Integration role:** Encodes cache-sharing scope, important for NUMA/topology-aware virtualization capabilities.
- **Risks / study notes:** Must parse comma/range formats generally; this sample is simple two-CPU sharing (likely SMT siblings).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/shared_cpu_map`

- **Purpose:** Bitmask form of shared CPU set for the same cache.
- **Important symbol/config:** `00800000,00800000`.
- **Dependencies:** Sysfs CPU bitmap formatting conventions.
- **Integration role:** Alternate machine-readable encoding of `shared_cpu_list`; parser consistency between both forms matters.
- **Risks / study notes:** Endianness/word-order handling is a common bug source in bitmap parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/size`

- **Purpose:** Declares total cache size string.
- **Important symbol/config:** `1024K` (1 MiB).
- **Dependencies:** Kernel size string formatting in sysfs.
- **Integration role:** Directly feeds XML cache size fields in test expectations.
- **Risks / study notes:** Unit parsing (`K` vs KiB semantics) must align with libvirt expectations; validate against geometry fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/type`

- **Purpose:** Indicates cache type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Sysfs cache type vocabulary (`Data`, `Instruction`, `Unified`).
- **Integration role:** Influences generated XML type tags and downstream feature interpretation.
- **Risks / study notes:** Case-sensitive string matching can cause subtle fixture/parser mismatches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/uevent`

- **Purpose:** Placeholder for kernel uevent data for this cache object.
- **Important symbol/config:** Empty content.
- **Dependencies:** Optional sysfs file content (may be empty in captured fixture).
- **Integration role:** Confirms parser/test harness tolerates absent uevent payload.
- **Risks / study notes:** Empty-file handling should not be treated as missing-file failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/cache/index2/ways_of_associativity`

- **Purpose:** Records cache associativity.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Sysfs cache geometry export.
- **Integration role:** Combined with sets/line size/partition for cache capacity and topology validation in tests.
- **Risks / study notes:** Must handle non-power-of-two and fully-associative edge values on other hardware.

