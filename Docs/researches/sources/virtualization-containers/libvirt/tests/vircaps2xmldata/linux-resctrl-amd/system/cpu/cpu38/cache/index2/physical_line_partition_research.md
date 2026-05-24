# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu38/cache/index2/physical_line_partition

Source group: `group-030280-ad2c44e6c9be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu38/cache/index2/coherency_line_size`
- **Purpose:** Sysfs cache attribute for cache line size (bytes) for CPU 38, cache index 2.
- **Key value/symbol:** `64` (64-byte lines).
- **Dependencies:** Kernel cacheinfo export under `/sys/devices/system/cpu/.../cache/index*/`.
- **Integration role:** Used by libvirt `vircaps2xml` test data to validate host cache topology serialization.
- **Risks:** Wrong line size would distort derived cache geometry and guest tuning assumptions.
- **Study notes:** Combine with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to cross-check reported cache capacity.

### FILE: `.../cpu38/cache/index2/id`
- **Purpose:** Cache identifier for this cache instance.
- **Key value/symbol:** `18`.
- **Dependencies:** Linux kernel cache ID assignment.
- **Integration role:** Helps distinguish cache objects when multiple CPUs/caches are enumerated.
- **Risks:** ID semantics are platform/kernel-dependent; should not be treated as globally stable meaning beyond fixture context.
- **Study notes:** Use mainly as identity token in snapshot-based tests, not as a computed property.

### FILE: `.../cpu38/cache/index2/level`
- **Purpose:** Cache hierarchy level.
- **Key value/symbol:** `2` (L2 cache).
- **Dependencies:** CPU topology detection and kernel cacheinfo.
- **Integration role:** Critical for libvirt capability XML mapping of cache levels.
- **Risks:** Mislabeling level breaks NUMA/cache-awareness logic and capability correctness.
- **Study notes:** Interpret together with `type=Unified` and `size=1024K` for L2 characterization.

### FILE: `.../cpu38/cache/index2/number_of_sets`
- **Purpose:** Number of cache sets.
- **Key value/symbol:** `2048`.
- **Dependencies:** Hardware-reported cache geometry.
- **Integration role:** Part of cache structure metadata in test fixture.
- **Risks:** Inconsistent geometry can signal corrupted fixture data.
- **Study notes:** Capacity check: `64 * 2048 * 1 * 8 = 1,048,576 bytes` aligns with `1024K`.

### FILE: `.../cpu38/cache/index2/physical_line_partition`
- **Purpose:** Physical line partitions per set (often 1 on common CPUs).
- **Key value/symbol:** `1`.
- **Dependencies:** Kernel cacheinfo field export.
- **Integration role:** Completes cache geometry used in capability derivation.
- **Risks:** Often overlooked; omitting it can produce wrong computed size on architectures where it differs.
- **Study notes:** Here it is neutral (`1`), so no multiplier effect beyond standard geometry.

### FILE: `.../cpu38/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPUs sharing this cache.
- **Key value/symbol:** `6,38`.
- **Dependencies:** CPU topology (likely SMT siblings sharing L2 on this platform snapshot).
- **Integration role:** Validates cache sharing relationships in capabilities output.
- **Risks:** Topology assumptions can drift across kernels/CPUs; fixture is host-specific.
- **Study notes:** Cross-check with `shared_cpu_map` for machine-readable consistency.

### FILE: `.../cpu38/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key value/symbol:** `00000040,00000040`.
- **Dependencies:** Kernel CPU mask formatting.
- **Integration role:** Alternate canonical representation of sharing domain for parsers/tests.
- **Risks:** Endianness/word-order interpretation errors when parsing mask strings.
- **Study notes:** Should represent same membership as `shared_cpu_list` (`6` and `38`).

### FILE: `.../cpu38/cache/index2/size`
- **Purpose:** Reported cache capacity.
- **Key value/symbol:** `1024K` (1 MiB).
- **Dependencies:** Kernel cacheinfo size export format (`K` suffix string).
- **Integration role:** Direct input to capability XML cache size fields.
- **Risks:** Unit parsing mistakes (`K` string vs bytes) can break normalization.
- **Study notes:** Matches computed geometry from line size/sets/ways/partition.

### FILE: `.../cpu38/cache/index2/type`
- **Purpose:** Cache functional type.
- **Key value/symbol:** `Unified`.
- **Dependencies:** Hardware cache classification + kernel export.
- **Integration role:** Affects how libvirt describes cache (instruction/data split vs unified).
- **Risks:** Misclassification changes scheduling/tuning interpretations in higher layers.
- **Study notes:** Consistent with typical modern L2 design.

### FILE: `.../cpu38/cache/index2/uevent`
- **Purpose:** Optional uevent metadata file in sysfs cache directory.
- **Key value/symbol:** empty.
- **Dependencies:** Sysfs object uevent population behavior.
- **Integration role:** Presence/emptiness is part of realistic filesystem fixture completeness.
- **Risks:** Parsers must tolerate empty files without failing.
- **Study notes:** Treat as non-semantic for cache geometry; mainly robustness coverage.

### FILE: `.../cpu38/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity (ways).
- **Key value/symbol:** `8`.
- **Dependencies:** Hardware cache geometry reporting.
- **Integration role:** Core attribute for cache model in capability generation/tests.
- **Risks:** Incorrect associativity affects computed size/behavior models.
- **Study notes:** With sets/line size/partition, confirms 1 MiB L2 unified cache fixture accuracy.

