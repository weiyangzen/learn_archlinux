# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/cache/index1/physical_line_partition

Source group: `group-030342-464089972cbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu46/cache/index1/coherency_line_size`
- **Purpose:** Records cache line size for this cache leaf (`64` bytes).
- **Important config/symbols:** `64` implies standard x86 L1 I-cache line granularity.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Input fixture data for libvirt `vircaps2xml` capability parsing/tests on AMD + resctrl topology.
- **Risks:** Unit confusion (bytes vs KiB) if parser assumptions are wrong.
- **Study notes:** `64 * 64 * 8 * 1 = 32768` bytes, matching `size=32K`.

### FILE: `.../cpu46/cache/index1/id`
- **Purpose:** Kernel cache ID for this cache object (`10`).
- **Important config/symbols:** Numeric identifier used to correlate shared cache instances across CPUs.
- **Dependencies:** Meaningful only with `shared_cpu_list/map` and other CPUs’ `id` values.
- **Integration role:** Helps test dedup/grouping of cache entries when generating capabilities XML.
- **Risks:** Treating `id` as globally stable across hosts/runs can be incorrect.
- **Study notes:** Compare with sibling CPU cache IDs to confirm shared-cache grouping behavior.

### FILE: `.../cpu46/cache/index1/level`
- **Purpose:** Cache hierarchy level (`1`).
- **Important config/symbols:** Indicates L1 cache.
- **Dependencies:** Must align with `type=Instruction` and expected L1 sizing.
- **Integration role:** Drives XML cache level emission and topology semantics.
- **Risks:** Mislabeling level changes scheduling/capability interpretation.
- **Study notes:** L1I 32K/8-way is consistent with many AMD core designs.

### FILE: `.../cpu46/cache/index1/number_of_sets`
- **Purpose:** Number of cache sets (`64`).
- **Important config/symbols:** One dimension of cache geometry.
- **Dependencies:** Combined with line size, ways, partition to compute total cache size.
- **Integration role:** Validates parser math and completeness of cache leaf ingestion.
- **Risks:** Integer parsing bugs or overflow in generic geometry code.
- **Study notes:** Geometry check matches `32K`.

### FILE: `.../cpu46/cache/index1/physical_line_partition`
- **Purpose:** Physical line partition count (`1`).
- **Important config/symbols:** No sub-partitioning of cache lines.
- **Dependencies:** Multiplies into total size calculation.
- **Integration role:** Completes Linux sysfs cache schema expected by test harness.
- **Risks:** Often ignored by consumers; omission can break strict schema comparisons.
- **Study notes:** Value `1` is common; still useful for exact fixture fidelity.

### FILE: `.../cpu46/cache/index1/shared_cpu_list`
- **Purpose:** CPUs sharing this cache instance (`14,46`).
- **Important config/symbols:** Human-readable CPU list.
- **Dependencies:** Should match `shared_cpu_map` bitmask and shared `id` across listed CPUs.
- **Integration role:** Critical for modeling per-core vs shared cache topology in generated capabilities.
- **Risks:** Parser bugs in list/range syntax handling; wrong sharing impacts NUMA/topology decisions.
- **Study notes:** Suggests SMT sibling sharing of this L1I.

### FILE: `.../cpu46/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of sharing set (`00004000,00004000`).
- **Important config/symbols:** Two 32-bit chunks with bit 14 set in each chunk.
- **Dependencies:** Must correspond to `shared_cpu_list=14,46`.
- **Integration role:** Alternate authoritative representation; useful for parser robustness tests.
- **Risks:** Endianness/chunk-order mistakes can map wrong CPUs.
- **Study notes:** Interprets as CPU 14 (low chunk) and CPU 46 (high chunk +14).

### FILE: `.../cpu46/cache/index1/size`
- **Purpose:** Cache capacity string (`32K`).
- **Important config/symbols:** Human-formatted size with suffix.
- **Dependencies:** Should equal computed geometry from line size/sets/ways/partition.
- **Integration role:** Exposed in capabilities output; often used in downstream comparisons.
- **Risks:** Suffix parsing (`K` vs KiB assumptions) can introduce mismatch.
- **Study notes:** Consistent with computed 32768 bytes.

### FILE: `.../cpu46/cache/index1/type`
- **Purpose:** Cache type classification (`Instruction`).
- **Important config/symbols:** Distinguishes I-cache from Data/Unified leaves.
- **Dependencies:** Interacts with `level=1` and sharing fields for topology semantics.
- **Integration role:** Ensures `vircaps2xml` emits correct cache type tags/attributes.
- **Risks:** String enum mismatch/case sensitivity in parser.
- **Study notes:** This is likely the L1I leaf (`index1`) for CPU46.

### FILE: `.../cpu46/cache/index1/uevent`
- **Purpose:** Sysfs uevent payload for the cache entry (empty here).
- **Important config/symbols:** Empty content is itself a fixture condition.
- **Dependencies:** None direct; parser should tolerate blank file.
- **Integration role:** Negative/edge-case coverage so tests don’t assume non-empty metadata.
- **Risks:** Consumers that require non-empty uevent may fail unexpectedly.
- **Study notes:** Keep as-is; useful for resilience testing.

### FILE: `.../cpu46/cache/index1/ways_of_associativity`
- **Purpose:** Associativity (`8` ways).
- **Important config/symbols:** Another key cache-geometry parameter.
- **Dependencies:** With sets/line size/partition, defines total size and replacement structure.
- **Integration role:** Parsed into capability cache descriptors and validation checks.
- **Risks:** Treating `0`/special values incorrectly in generic code (not present here, but common pitfall).
- **Study notes:** `8-way` aligns with `32K` L1I geometry in this fixture.

