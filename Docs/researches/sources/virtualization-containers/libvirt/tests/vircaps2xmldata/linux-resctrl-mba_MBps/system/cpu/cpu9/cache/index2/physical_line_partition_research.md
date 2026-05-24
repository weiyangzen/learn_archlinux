# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index2/physical_line_partition

Source group: `group-030860-bc273a262cd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu9/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache metadata used by `vircaps2xmldata` tests.
- **Important symbol/config:** `64` (bytes per cache line).
- **Dependencies:** Consumed with other `index2/*` files to reconstruct cache geometry.
- **Integration role:** Helps libvirt capability parsing emit correct cache line size in generated XML.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with other geometry fields can break derived calculations.
- **Study notes:** Cross-check with `size`, `ways_of_associativity`, `number_of_sets`, `physical_line_partition` for consistency.

### FILE: `.../cpu9/cache/index2/id`
- **Purpose:** Provides cache identifier in fixture.
- **Important symbol/config:** `68`.
- **Dependencies:** Interpreted alongside `level` and `type` for cache object identity.
- **Integration role:** Supports stable cache-node mapping during capabilities extraction.
- **Risks:** ID semantics are platform-dependent; tests should avoid overfitting to exact numeric meaning beyond identity.
- **Study notes:** Treat as opaque identifier unless parser code explicitly derives logic from it.

### FILE: `.../cpu9/cache/index2/level`
- **Purpose:** Declares cache hierarchy level in fixture.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Used with `type`/`size` to describe one cache tier.
- **Integration role:** Ensures generated capabilities reflect correct cache level ordering.
- **Risks:** Misread as zero-based index would misclassify L2 as L3-like position.
- **Study notes:** Verify parser expects Linux sysfs level numbering (human-readable levels).

### FILE: `.../cpu9/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter for fixture.
- **Important symbol/config:** `2048`.
- **Dependencies:** Combined with line size, associativity, partitioning for capacity checks.
- **Integration role:** Enables realistic topology math in test data.
- **Risks:** If parser validates capacity, inconsistency here can cause test failures.
- **Study notes:** With other fields: `2048 sets * 16 ways * 64B * 1 = 2,097,152B` (~`2048K`), internally consistent.

### FILE: `.../cpu9/cache/index2/physical_line_partition`
- **Purpose:** Cache partitioning factor in fixture.
- **Important symbol/config:** `1`.
- **Dependencies:** Part of size-derivation tuple with sets/ways/line size.
- **Integration role:** Indicates no extra physical sub-partition multiplier.
- **Risks:** Ignoring this field generally safe here, but parser logic should still support non-1 values.
- **Study notes:** Keep in validation formula even when value is trivial.

### FILE: `.../cpu9/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `9,33`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Describes cache sharing across SMT siblings / paired logical CPUs in capabilities output.
- **Risks:** List parsing edge cases (ranges, commas) can cause incorrect topology grouping.
- **Study notes:** Good target for verifying cpulist parser behavior against cpumap parser.

### FILE: `.../cpu9/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `0002,00000200`.
- **Dependencies:** Redundant/parallel representation of `shared_cpu_list`.
- **Integration role:** Lets tests cover parsers that prefer kernel cpumap encoding.
- **Risks:** Endianness/word-order interpretation bugs are common in cpumap handling.
- **Study notes:** Confirm parser normalizes map/list to same CPU set `{9,33}`.

### FILE: `.../cpu9/cache/index2/size`
- **Purpose:** Cache capacity string for fixture.
- **Important symbol/config:** `2048K`.
- **Dependencies:** Should be consistent with geometric fields.
- **Integration role:** Surfaces as cache size in capability XML.
- **Risks:** Parser must handle `K` suffix correctly (KiB-style sysfs semantics vs decimal KB assumptions).
- **Study notes:** Capacity matches computed 2 MiB from other parameters.

### FILE: `.../cpu9/cache/index2/type`
- **Purpose:** Cache functional type in fixture.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Used with `level` to classify cache node.
- **Integration role:** Affects XML attributes describing instruction/data/unified cache behavior.
- **Risks:** Case-sensitive parsing or enum mismatch can drop/incorrectly classify cache entries.
- **Study notes:** Ensure parser supports Linux sysfs canonical strings (`Data`, `Instruction`, `Unified`).

### FILE: `.../cpu9/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture.
- **Important symbol/config:** empty file.
- **Dependencies:** Typically optional for cache parsing.
- **Integration role:** Confirms parser/test flow tolerates absent uevent payload.
- **Risks:** Code that assumes non-empty file may fail or log noisy errors.
- **Study notes:** Useful negative/edge case; keep explicit emptiness.

### FILE: `.../cpu9/cache/index2/ways_of_associativity`
- **Purpose:** Associativity metadata for cache geometry.
- **Important symbol/config:** `16`.
- **Dependencies:** Combined with sets/line size/partition for capacity.
- **Integration role:** Supports accurate cache characterization in generated capabilities.
- **Risks:** Some platforms use special values (e.g., fully associative markers); parser should handle non-standard cases.
- **Study notes:** Here it is a regular numeric associativity and matches the 2 MiB geometry.

