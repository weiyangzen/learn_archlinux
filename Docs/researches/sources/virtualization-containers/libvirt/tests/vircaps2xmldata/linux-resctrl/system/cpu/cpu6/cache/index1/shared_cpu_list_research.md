# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/shared_cpu_list

Source group: `group-030945-ad23169e02e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/id`
- **Purpose:** Fixture value for sysfs cache identifier of `cpu6` `index1`; here cache **ID = 8**.
- **Important symbols/config:** Numeric cache ID is used to correlate caches across CPUs and cache indices.
- **Dependencies:** Read alongside sibling files (`level`, `type`, `size`, `shared_cpu_list/map`) by libvirt test parsing logic.
- **Integration role:** Helps `vircaps2xml` tests validate cache-topology grouping behavior.
- **Risks:** If ID is inconsistent with sharing data, tests may encode impossible topology.
- **Study notes:** Compare with other CPUs’ `index1/id` values to verify shared-vs-private cache modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this entry; **level 1**.
- **Important symbols/config:** `1` indicates L1 cache.
- **Dependencies:** Interpreted with `type=Instruction` to represent an L1I cache.
- **Integration role:** Ensures test input exercises L1-specific topology emission in capability XML.
- **Risks:** Mismatch with index naming or sibling cache files can cause parser/test expectation drift.
- **Study notes:** Cross-check `index0`/`index2` patterns to understand full per-core cache layout in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing set for this cache; value **`6`** (only CPU6).
- **Important symbols/config:** Single-CPU list implies this cache is private to CPU6 in fixture data.
- **Dependencies:** Must agree with `shared_cpu_map` bitmap and cache `id` semantics.
- **Integration role:** Validates parser handling of private cache masks/lists.
- **Risks:** Divergence from map (`040`) or from sibling CPUs could create contradictory topology.
- **Study notes:** Check whether other CPUs have distinct IDs for same-level instruction caches (typical private L1I behavior).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/shared_cpu_map`
- **Purpose:** Hex bitmap form of sharing set; **`040`** corresponds to CPU6 bit in this fixture.
- **Important symbols/config:** Kernel-style cpumap encoding, complementary to `shared_cpu_list`.
- **Dependencies:** Parser must decode cpumap formatting consistent with expected CPU numbering.
- **Integration role:** Exercises libvirt’s ability to consume bitmap-based CPU sharing topology.
- **Risks:** Bit-order/width interpretation errors are a common parser pitfall; malformed maps can silently mis-map CPUs.
- **Study notes:** Validate bitmap/list equivalence across all cache entries in this test tree.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/size`
- **Purpose:** Cache capacity fixture for this entry; **`32K`**.
- **Important symbols/config:** Size string uses sysfs unit suffix format (`K`).
- **Dependencies:** Parsed with `level/type` to form detailed cache descriptors in generated capabilities XML.
- **Integration role:** Confirms size parsing and serialization path in test conversion flow.
- **Risks:** Unit parsing assumptions (e.g., strict uppercase `K`) can break if parser is brittle.
- **Study notes:** Compare with data/LLC sizes in neighboring indices to ensure realistic hierarchy proportions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index1/type`
- **Purpose:** Declares cache kind; **`Instruction`**.
- **Important symbols/config:** Distinguishes instruction cache from data or unified cache.
- **Dependencies:** Combined with `level=1` to model L1 instruction cache; relied on by capability conversion logic.
- **Integration role:** Ensures tests cover type-specific cache classification in output XML.
- **Risks:** String-value sensitivity (exact token matching) may cause misclassification if parser expects alternate labels.
- **Study notes:** Verify accepted vocabulary (`Instruction`, `Data`, `Unified`) in parser/tests to catch normalization edge cases.

