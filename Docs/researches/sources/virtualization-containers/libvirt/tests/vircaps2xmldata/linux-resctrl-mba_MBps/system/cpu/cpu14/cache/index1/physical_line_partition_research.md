# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/cache/index1/physical_line_partition

Source group: `group-030572-6df99403a362`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.../cpu14/cache/index1/coherency_line_size`
- **Purpose:** Encodes cache line size for this cache index in the sysfs test fixture.
- **Important value:** `64` (bytes), a standard x86 line size.
- **Dependencies / integration role:** Parsed with other `index1/*` files by libvirt capability-detection tests (`vircaps2xml`) to model cache topology.
- **Risks:** Unit is implicit in sysfs conventions; misread as bits would corrupt derived cache math.
- **Study note:** Consistent with `size=32K` and `ways/sets` values when validating geometry.

### `.../cpu14/cache/index1/id`
- **Purpose:** Provides kernel cache ID for this cache object.
- **Important value:** `9`.
- **Dependencies / integration role:** Used as a stable identifier when correlating shared caches across CPUs.
- **Risks:** ID meaning is platform/kernel-specific; should not be treated as cache level/type.
- **Study note:** Validate only as identity, not ordinal semantics.

### `.../cpu14/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies / integration role:** Combined with `type=Instruction` to classify this as L1I.
- **Risks:** Wrong level would skew topology export in generated capabilities XML.
- **Study note:** Cross-check with other indices (`index0/index2/...`) when reconstructing full hierarchy.

### `.../cpu14/cache/index1/number_of_sets`
- **Purpose:** Cache geometry parameter: number of sets.
- **Important value:** `64`.
- **Dependencies / integration role:** Used with line size, associativity, and partitions to infer cache size.
- **Risks:** Treating as approximate instead of exact may hide fixture/data mismatches.
- **Study note:** `64 * 64 * 1 * 8 = 32768` bytes, matching `32K`.

### `.../cpu14/cache/index1/physical_line_partition`
- **Purpose:** Number of physical line partitions in each cache way.
- **Important value:** `1`.
- **Dependencies / integration role:** Part of Linux cache size formula fields in sysfs.
- **Risks:** Often ignored in tooling; safe here, but dropping it can break non-1 cases elsewhere.
- **Study note:** Keep formula support generic even when fixture value is trivial.

### `.../cpu14/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important value:** `14,38`.
- **Dependencies / integration role:** Confirms this L1I is shared between SMT siblings in the fixture topology.
- **Risks:** Parser must handle ranges/lists generally; this sample is simple comma-separated.
- **Study note:** Should be consistent with `shared_cpu_map`.

### `.../cpu14/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0040,00004000`.
- **Dependencies / integration role:** Machine-friendly equivalent of `shared_cpu_list`; useful for robust topology parsing.
- **Risks:** Endianness/grouping interpretation errors are common; mismatch with list indicates parser bug or bad fixture.
- **Study note:** This map corresponds to CPUs 14 and 38 in segmented bitmask notation.

### `.../cpu14/cache/index1/size`
- **Purpose:** Advertised cache capacity.
- **Important value:** `32K` (32 KiB by kernel convention).
- **Dependencies / integration role:** Directly consumed in capability reporting and sanity-checked against geometry fields.
- **Risks:** Suffix parsing (`K`, `M`) must be correct; decimal-vs-binary ambiguity in downstream code.
- **Study note:** Matches computed size from sets/line/partition/ways.

### `.../cpu14/cache/index1/type`
- **Purpose:** Cache functional type descriptor.
- **Important value:** `Instruction`.
- **Dependencies / integration role:** With `level=1`, identifies this as L1 instruction cache entry.
- **Risks:** String matching must tolerate exact kernel tokens (`Instruction`, `Data`, `Unified`).
- **Study note:** Important for workloads/pinning logic that distinguishes I-cache vs D-cache characteristics.

### `.../cpu14/cache/index1/uevent`
- **Purpose:** Optional uevent metadata file for this sysfs node.
- **Important value:** empty content.
- **Dependencies / integration role:** Usually ignored by capability parsers; present for filesystem fidelity in test fixtures.
- **Risks:** Code assuming non-empty content may fail; tests should accept empty.
- **Study note:** Treat as non-authoritative for cache topology extraction.

### `.../cpu14/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity (ways).
- **Important value:** `8` (8-way set associative).
- **Dependencies / integration role:** Geometry input for derived size and cache characterization.
- **Risks:** Some platforms expose unusual/fully-associative markers; parser should not hardcode small integers only.
- **Study note:** Together with other fields validates 32 KiB L1I layout in this fixture.

