# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu42/cache/index2/physical_line_partition

Source group: `group-030315-ed53981fb11d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu42/cache/index2/coherency_line_size`)
- **Purpose:** Sysfs cache descriptor value for cache line size (bytes) of CPU42 `index2`.
- **Important value:** `64` bytes; standard x86 cache line size.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry.
- **Integration role:** Input fixture for libvirt `vircaps2xml` capability parsing/tests.
- **Risks:** If mismatched with other geometry files, computed cache size checks can fail.
- **Study note:** `64` aligns with expected AMD L2/L3 line size conventions.

### `id` (`.../cpu42/cache/index2/id`)
- **Purpose:** Logical cache instance identifier exposed by kernel sysfs.
- **Important value:** `26`.
- **Dependencies:** Interpreted alongside `level`, `type`, and sharing fields to distinguish cache objects.
- **Integration role:** Helps test stable mapping of cache objects in capability XML generation.
- **Risks:** ID semantics can vary by kernel/topology; tests should avoid over-assuming global ordering.
- **Study note:** Treat as opaque identifier, not as direct CPU index.

### `level` (`.../cpu42/cache/index2/level`)
- **Purpose:** Cache hierarchy level for `index2`.
- **Important value:** `2` (L2 cache).
- **Dependencies:** Must be consistent with `size`, `type`, associativity, and sharing pattern.
- **Integration role:** Drives XML cache-level classification in vircaps output.
- **Risks:** Wrong level causes incorrect topology reporting and downstream scheduling assumptions.
- **Study note:** L2 + shared CPU pair suggests per-core (SMT-shared) cache behavior.

### `number_of_sets` (`.../cpu42/cache/index2/number_of_sets`)
- **Purpose:** Number of cache sets in this cache.
- **Important value:** `2048`.
- **Dependencies:** Used with line size, partitions, and ways to derive total cache size.
- **Integration role:** Geometry fidelity check in fixture-based parser tests.
- **Risks:** Any inconsistency with `size` can expose parser or fixture defects.
- **Study note:** With other params, yields 1 MiB total.

### `physical_line_partition` (`.../cpu42/cache/index2/physical_line_partition`)
- **Purpose:** Physical partition count per cache line.
- **Important value:** `1`.
- **Dependencies:** Multiplier in cache capacity formula.
- **Integration role:** Preserves full Linux sysfs cache geometry in test corpus.
- **Risks:** Often constant; parsers may accidentally ignore it and break on non-1 systems.
- **Study note:** Here it does not alter effective capacity.

### `shared_cpu_list` (`.../cpu42/cache/index2/shared_cpu_list`)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `10,42`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Tests CPU-cache sharing topology extraction in libvirt.
- **Risks:** If list/map diverge, topology parsing ambiguity may occur.
- **Study note:** Indicates cache shared by two sibling logical CPUs (likely SMT siblings).

### `shared_cpu_map` (`.../cpu42/cache/index2/shared_cpu_map`)
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `00000400,00000400`.
- **Dependencies:** Must correspond to `shared_cpu_list`.
- **Integration role:** Alternative machine-parsable topology input for test coverage.
- **Risks:** Endianness/segment interpretation bugs are common in cpumask handling.
- **Study note:** Matches CPUs 10 and 42 via two 32-bit mask segments.

### `size` (`.../cpu42/cache/index2/size`)
- **Purpose:** Kernel-reported cache capacity string.
- **Important value:** `1024K`.
- **Dependencies:** Cross-check with computed size from sets/ways/line/partition.
- **Integration role:** Expected serialized capacity in capability XML tests.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can cause off-by-factor issues.
- **Study note:** `2048 * 64 * 1 * 8 = 1,048,576` bytes = `1024K` (consistent).

### `type` (`.../cpu42/cache/index2/type`)
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted with `level` to characterize cache behavior.
- **Integration role:** Drives XML attributes for cache semantics.
- **Risks:** Misclassification (Instruction/Data/Unified) affects guest capability modeling.
- **Study note:** Unified L2 is typical on modern AMD CPUs.

### `uevent` (`.../cpu42/cache/index2/uevent`)
- **Purpose:** Placeholder for device uevent metadata in sysfs fixture.
- **Important value:** Empty content.
- **Dependencies:** None for cache geometry parsing.
- **Integration role:** Ensures test tree mirrors real sysfs layout, including optional/empty nodes.
- **Risks:** Parsers that require non-empty files may fail unexpectedly.
- **Study note:** Empty file is valid in fixture context; should be handled gracefully.

### `ways_of_associativity` (`.../cpu42/cache/index2/ways_of_associativity`)
- **Purpose:** Cache associativity (number of ways).
- **Important value:** `8`.
- **Dependencies:** Capacity derivation with sets, line size, and partition count.
- **Integration role:** Validates associativity parsing and cache detail emission.
- **Risks:** Associativity parsing bugs can distort computed topology/capacity.
- **Study note:** 8-way L2 with 2048 sets and 64B lines matches the reported 1 MiB size.

