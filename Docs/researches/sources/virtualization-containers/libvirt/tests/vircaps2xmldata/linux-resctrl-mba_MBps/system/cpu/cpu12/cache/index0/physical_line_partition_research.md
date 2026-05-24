# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index0/physical_line_partition

Source group: `group-030557-7ec2adc2ab54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu12/cache/index0/coherency_line_size`
- **Purpose:** Captures cache line size for this cache index.
- **Important symbols/config:** `64` (bytes).
- **Dependencies:** Parsed with other cache geometry files (`ways_of_associativity`, `number_of_sets`, `size`).
- **Integration role:** Helps libvirt test logic model cache granularity in generated capabilities XML.
- **Risks:** Unit assumptions (bytes vs string units) must stay consistent in parser.
- **Study notes:** `64B` is typical x86 cache-line value and should align with sibling CPUs in this fixture set.

### FILE: `.../cpu12/cache/index0/id`
- **Purpose:** Kernel-provided cache ID for this cache instance.
- **Important symbols/config:** `11`.
- **Dependencies:** Meaningful only relative to other cache entries in the same sysfs snapshot.
- **Integration role:** Lets enumeration logic distinguish/cache-group entries beyond index name.
- **Risks:** ID semantics are platform/kernel dependent; tests should avoid overfitting exact numeric meaning.
- **Study notes:** Treat as opaque identifier, not as a derived topology value.

### FILE: `.../cpu12/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** `1` (L1).
- **Dependencies:** Interpreted with `type` to identify L1D vs L1I.
- **Integration role:** Used when building CPU cache topology in capabilities output.
- **Risks:** Misread level/type pairing can misclassify cache entries.
- **Study notes:** Here `level=1` + `type=Data` implies L1 data cache.

### FILE: `.../cpu12/cache/index0/number_of_sets`
- **Purpose:** Number of cache sets for this cache.
- **Important symbols/config:** `64`.
- **Dependencies:** Combines with line size and associativity to validate total size.
- **Integration role:** Supports geometry consistency checks in fixture-driven parsing.
- **Risks:** Parser may treat as string and skip numeric validation.
- **Study notes:** `64 sets * 12 ways * 64B = 48KiB`, matches `size`.

### FILE: `.../cpu12/cache/index0/physical_line_partition`
- **Purpose:** Physical line partition count.
- **Important symbols/config:** `1`.
- **Dependencies:** Part of full sysfs cache schema; often constant on common x86.
- **Integration role:** Completes fidelity of mocked sysfs tree for parser compatibility.
- **Risks:** Easy to ignore in code paths, causing incomplete schema handling.
- **Study notes:** Value `1` indicates no extra partitioning complexity for line allocation.

### FILE: `.../cpu12/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbols/config:** `12,36`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Drives cache sharing/topology relationships in capability derivation.
- **Risks:** List parser must handle ranges/commas across different fixtures.
- **Study notes:** Suggests SMT sibling sharing (two logical CPUs on one core).

### FILE: `.../cpu12/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbols/config:** `0010,00001000`.
- **Dependencies:** Must be interpreted with kernel cpumap formatting rules and match `shared_cpu_list`.
- **Integration role:** Alternative machine-readable source for shared-cache membership.
- **Risks:** High parser fragility: endian/chunk ordering/comma-group handling mistakes are common.
- **Study notes:** Keep tests that cross-check list vs map coherence.

### FILE: `.../cpu12/cache/index0/size`
- **Purpose:** Total cache size for this index.
- **Important symbols/config:** `48K`.
- **Dependencies:** Correlates with sets/ways/line-size numeric geometry.
- **Integration role:** Exposed in generated capabilities as cache capacity metadata.
- **Risks:** Unit parsing (`K`, `M`) can cause conversion bugs.
- **Study notes:** Geometry check confirms internal consistency (`48KiB`).

### FILE: `.../cpu12/cache/index0/type`
- **Purpose:** Cache function/type classification.
- **Important symbols/config:** `Data`.
- **Dependencies:** Interpreted jointly with `level` and sibling `index*` entries.
- **Integration role:** Distinguishes data cache from instruction/unified caches in topology output.
- **Risks:** Case-sensitive parsing or enum mismatches can break detection.
- **Study notes:** For L1, typically paired with separate instruction cache entry at another index.

### FILE: `.../cpu12/cache/index0/uevent`
- **Purpose:** Sysfs uevent payload placeholder for this node.
- **Important symbols/config:** Empty content.
- **Dependencies:** None for cache geometry; mostly sysfs completeness.
- **Integration role:** Ensures fixture mirrors real directory structure even when field unused.
- **Risks:** Code that assumes non-empty file may fail on legitimate empty nodes.
- **Study notes:** Empty file here is expected and should be tolerated by readers.

### FILE: `.../cpu12/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity (number of ways).
- **Important symbols/config:** `12`.
- **Dependencies:** Used with sets and line size to derive/verify size.
- **Integration role:** Important for accurate cache characteristic reporting in tests.
- **Risks:** Numeric parse errors or treating this as optional can reduce topology fidelity.
- **Study notes:** Non-power-of-two way count (`12`) is valid and should not be rejected by strict assumptions.

