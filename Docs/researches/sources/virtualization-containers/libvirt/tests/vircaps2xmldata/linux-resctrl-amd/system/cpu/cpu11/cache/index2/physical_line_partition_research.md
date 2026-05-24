# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index2/physical_line_partition

Source group: `group-030077-88f48c53d780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Sysfs fixture value for cache line size of `cpu11/cache/index2`.
- **Important config/symbol:** `64` (bytes), typical coherence granularity used in cache math.
- **Dependencies:** Consumed with `size`, `number_of_sets`, and `ways_of_associativity` by topology/parsing logic.
- **Integration role:** Helps libvirt test conversion from Linux cache sysfs to capabilities XML.
- **Risks / study notes:** Unit mistakes (bytes vs KiB) can silently skew derived cache characteristics.

### `id`
- **Purpose:** Cache instance identifier in sysfs fixture.
- **Important config/symbol:** `27`.
- **Dependencies:** Tied to other `index2` files to represent one coherent cache object.
- **Integration role:** Verifies parser preserves/handles cache IDs for AMD-like topology snapshots.
- **Risks / study notes:** IDs are not guaranteed globally meaningful across machines; treat as fixture-local metadata.

### `level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbol:** `2` (L2 cache).
- **Dependencies:** Interpreted together with `type` and `size`.
- **Integration role:** Ensures XML output maps `index2` to correct cache level.
- **Risks / study notes:** Mislabeling level causes incorrect capability reporting and scheduling assumptions.

### `number_of_sets`
- **Purpose:** Provides cache geometry parameter.
- **Important config/symbol:** `2048` sets.
- **Dependencies:** Used with `coherency_line_size` and `ways_of_associativity` for capacity consistency checks.
- **Integration role:** Supports realistic sysfs-derived cache geometry in tests.
- **Risks / study notes:** Parser should handle numeric parsing strictly; malformed values would break derived computations.

### `physical_line_partition`
- **Purpose:** Reports physical partition count per cache line.
- **Important config/symbol:** `1`.
- **Dependencies:** Part of Linux cache descriptor set; often consumed as informational attribute.
- **Integration role:** Completes cache attribute fidelity in fixture-to-XML conversion testing.
- **Risks / study notes:** Easy to ignore in higher layers; confirm whether libvirt intentionally drops or preserves it.

### `shared_cpu_list`
- **Purpose:** Human-readable CPUs sharing this cache.
- **Important config/symbol:** `11,43`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Validates parser behavior for cache-sharing topology (likely SMT pair sharing L2).
- **Risks / study notes:** List/map mismatch is a common topology bug class; good candidate for consistency assertions.

### `shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `00000800,00000800`.
- **Dependencies:** Encodes same sharing set as `shared_cpu_list`.
- **Integration role:** Exercises parser support for kernel cpumap formatting across comma-separated words.
- **Risks / study notes:** Endianness/word-order interpretation bugs can misidentify shared CPUs.

### `size`
- **Purpose:** Cache capacity string for this cache index.
- **Important config/symbol:** `1024K` (1 MiB textual form).
- **Dependencies:** Interacts with geometry fields (`sets`, `ways`, `line_size`) and `level`.
- **Integration role:** Ensures unit-bearing size strings are parsed and emitted correctly.
- **Risks / study notes:** `K` in sysfs is not always parsed uniformly by consumers; unit normalization is critical.

### `type`
- **Purpose:** Cache type classification.
- **Important config/symbol:** `Unified` (combined instruction/data cache).
- **Dependencies:** Interpreted with `level` for architecture topology output.
- **Integration role:** Affects generated capability semantics for guest/host feature reporting.
- **Risks / study notes:** Wrong type mapping can mislead workload tuning and cache-allocation assumptions.

### `uevent`
- **Purpose:** Placeholder sysfs uevent content for this cache entry.
- **Important config/symbol:** empty file.
- **Dependencies:** Optional in many parsers; presence may still be expected in fixture trees.
- **Integration role:** Confirms parser tolerates empty ancillary sysfs files.
- **Risks / study notes:** Code must treat empty as valid, not as missing/corrupt input.

### `ways_of_associativity`
- **Purpose:** Cache associativity descriptor.
- **Important config/symbol:** `8` ways.
- **Dependencies:** Paired with `number_of_sets` and `coherency_line_size`.
- **Integration role:** Helps represent realistic L2 characteristics in AMD resctrl fixture tests.
- **Risks / study notes:** Associativity parsing should handle both numeric and architecture-specific special values in broader datasets.

