# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index3/physical_line_partition

Source group: `group-030861-9de1c8840848`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cache/index3/coherency_line_size`
- **Purpose:** Fixtures the sysfs cache line size for `cpu9` `index3` (L3) in libvirt capability-conversion tests.
- **Key value/symbol:** `64` (bytes).
- **Dependencies/integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` when test code validates cache geometry.
- **Risks:** Unit assumptions (bytes vs other units) can break derived-size checks if parser logic changes.
- **Study notes:** With current sibling values, geometry is internally consistent with a 30 MiB L3.

### FILE: `.../cache/index3/id`
- **Purpose:** Encodes cache instance identifier in the synthetic sysfs tree.
- **Key value/symbol:** `1`.
- **Dependencies/integration:** Typically paired with `shared_cpu_list/map` to represent which logical CPUs share this cache instance.
- **Risks:** Misreading `id` as globally unique across all levels/packages could cause incorrect topology grouping.
- **Study notes:** Treat as kernel-exported cache ID, not a libvirt-generated value.

### FILE: `.../cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Key value/symbol:** `3` (L3).
- **Dependencies/integration:** Must align with `index3` directory context and `type=Unified` for capability XML generation.
- **Risks:** If level parsing regresses, cache may be misclassified (e.g., L2 vs L3) and affect scheduling/capability reporting.
- **Study notes:** This is a primary discriminator in cache topology modeling.

### FILE: `.../cache/index3/number_of_sets`
- **Purpose:** Provides set count for cache geometry.
- **Key value/symbol:** `32768`.
- **Dependencies/integration:** Used with line size, associativity, and partition count to cross-check `size`.
- **Risks:** Numeric overflow/parse-width bugs in consumers can silently corrupt derived sizes on large caches.
- **Study notes:** `32768 * 15 * 64 * 1 = 31,457,280 bytes` (matches `30720K`).

### FILE: `.../cache/index3/physical_line_partition`
- **Purpose:** Exposes physical line partitioning factor from sysfs.
- **Key value/symbol:** `1`.
- **Dependencies/integration:** Multiplier in cache-size derivation logic.
- **Risks:** Some code paths may ignore this field (assuming always `1`), causing incorrect size on hardware where it differs.
- **Study notes:** Here it is neutral but still important for formula completeness.

### FILE: `.../cache/index3/shared_cpu_list`
- **Purpose:** Lists logical CPUs sharing this L3 cache.
- **Key value/symbol:** `1,3,5,...,47` (odd CPUs in range).
- **Dependencies/integration:** Should correspond to `shared_cpu_map`; used for cache-sharing topology in capabilities.
- **Risks:** Parser bugs around list/range syntax can misassign shared caches and NUMA/topology relationships.
- **Study notes:** Indicates a broad shared cache domain (24 logical CPUs).

### FILE: `.../cache/index3/shared_cpu_map`
- **Purpose:** Bitmask-form CPU-sharing representation for the same cache.
- **Key value/symbol:** `aaaa,aaaaaaaa`.
- **Dependencies/integration:** Alternative encoding to `shared_cpu_list`; topology code may consume either or compare both.
- **Risks:** Endianness/segment-order mistakes when decoding kernel cpumap strings can invert CPU membership.
- **Study notes:** Pattern is consistent with alternating bits, matching odd-CPU list semantics.

### FILE: `.../cache/index3/size`
- **Purpose:** Declares cache capacity as exported by sysfs.
- **Key value/symbol:** `30720K` (30 MiB).
- **Dependencies/integration:** Must be coherent with geometry fields; used in vircaps output assertions.
- **Risks:** Unit parsing (`K` semantics) and string-to-bytes conversion are common failure points.
- **Study notes:** Geometry check aligns exactly with this value.

### FILE: `.../cache/index3/type`
- **Purpose:** Defines cache type category.
- **Key value/symbol:** `Unified`.
- **Dependencies/integration:** Affects how libvirt labels/serializes cache capabilities (vs `Data`/`Instruction`).
- **Risks:** Case-sensitive parsing or enum drift can misclassify cache type in generated XML.
- **Study notes:** Typical for shared L3 on x86 servers.

### FILE: `.../cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent contents in fixture tree.
- **Key value/symbol:** empty file.
- **Dependencies/integration:** Usually not central to cache capability parsing; included for sysfs layout fidelity.
- **Risks:** If future code incorrectly requires non-empty `uevent`, tests may fail despite irrelevant data.
- **Study notes:** Empty value suggests parser should tolerate absent/unused uevent metadata.

### FILE: `.../cache/index3/ways_of_associativity`
- **Purpose:** Supplies associativity for cache geometry.
- **Key value/symbol:** `15`.
- **Dependencies/integration:** Multiplies with sets, line size, partition for derived capacity validation.
- **Risks:** Non-power-of-two associativity can expose simplistic assumptions in consumer code.
- **Study notes:** Together with sibling fields, it produces the declared 30 MiB size exactly.

