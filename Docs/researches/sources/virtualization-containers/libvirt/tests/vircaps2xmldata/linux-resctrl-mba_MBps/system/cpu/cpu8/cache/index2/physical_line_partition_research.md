# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/cache/index2/physical_line_partition

Source group: `group-030853-e4ed1cbfdf53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`
- **Purpose:** Defines cache line size for `cpu8/cache/index2` as `64` bytes.
- **Important symbol/config:** `64` is a key hardware granularity used in cache calculations.
- **Dependencies:** Interpreted with `number_of_sets` and `ways_of_associativity` to validate cache geometry.
- **Integration role:** Feeds libvirt test parsing of sysfs cache descriptors during `vircaps2xml` capability generation.
- **Risks:** Unit assumptions (bytes) must stay consistent; wrong parsing would skew derived cache size checks.
- **Study notes:** With provided geometry, line size is internally consistent with `size=2048K`.

### `id`
- **Purpose:** Cache identifier value `2` for this index directory.
- **Important symbol/config:** `id=2`.
- **Dependencies:** Related to `level=2` and directory name `index2`; consumers may compare these fields.
- **Integration role:** Lets test code verify cache object identity and ordering.
- **Risks:** Parsers that conflate `id` and `index` can mis-map cache entries.
- **Study notes:** Here `id` matches the index suffix, indicating a straightforward fixture.

### `level`
- **Purpose:** Declares cache hierarchy level as `2` (L2).
- **Important symbol/config:** `level=2`.
- **Dependencies:** Semantically paired with `type=Unified` and sharing fields.
- **Integration role:** Used in capabilities XML generation to classify this as L2 cache.
- **Risks:** Misread level would misrepresent topology and allocation capabilities.
- **Study notes:** L2 + unified + shared sibling CPUs is typical for SMT-core style layout.

### `number_of_sets`
- **Purpose:** Cache set count, `2048`.
- **Important symbol/config:** `number_of_sets=2048`.
- **Dependencies:** Works with `coherency_line_size` and `ways_of_associativity` for total capacity derivation.
- **Integration role:** Enables correctness checks of parsed cache geometry.
- **Risks:** Integer parsing/overflow bugs in tools that compute total size.
- **Study notes:** `2048 * 64 * 16 = 2,097,152` bytes, matching `2048K`.

### `physical_line_partition`
- **Purpose:** Reports partition factor per line as `1`.
- **Important symbol/config:** `physical_line_partition=1`.
- **Dependencies:** Complements cache geometry fields.
- **Integration role:** Preserved in sysfs-derived model for completeness.
- **Risks:** Some consumers ignore this field; divergence across kernels may expose parser assumptions.
- **Study notes:** Value `1` indicates no additional partitioning multiplier in size math.

### `shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope: `8,32`.
- **Important symbol/config:** CPUs 8 and 32 share this cache.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Critical for topology/capability modeling of cache sharing domains.
- **Risks:** Off-by-one or list parsing bugs can break NUMA/cache affinity logic.
- **Study notes:** Suggests two logical CPUs (likely SMT siblings) share this L2.

### `shared_cpu_map`
- **Purpose:** Bitmask form of sharing scope: `0001,00000100`.
- **Important symbol/config:** Encoded cpumask corresponding to `shared_cpu_list`.
- **Dependencies:** Must be consistent with `shared_cpu_list=8,32`.
- **Integration role:** Tests parser handling of kernel cpumask formatting (comma-separated chunks).
- **Risks:** Endianness/chunk-order mistakes are a common parser failure mode.
- **Study notes:** Fixture intentionally provides both list and mask, useful for cross-validation in tests.

### `size`
- **Purpose:** Declared cache capacity `2048K`.
- **Important symbol/config:** String with `K` suffix, not raw bytes.
- **Dependencies:** Should equal derived geometry from sets/line size/associativity.
- **Integration role:** Parsed into capabilities output and compared in tests.
- **Risks:** Unit-suffix parsing bugs (`K` vs KiB assumptions) can cause subtle mismatches.
- **Study notes:** Matches computed 2 MiB from other fields.

### `type`
- **Purpose:** Cache type classification: `Unified`.
- **Important symbol/config:** `Unified` distinguishes from `Data` or `Instruction`.
- **Dependencies:** Interpreted with `level` and sharing data.
- **Integration role:** Shapes how libvirt represents CPU cache capabilities in XML.
- **Risks:** Case-sensitive parsing or enum mapping issues.
- **Study notes:** Unified L2 is a standard modern CPU pattern.

### `uevent`
- **Purpose:** Placeholder for kernel uevent metadata; empty in this fixture.
- **Important symbol/config:** Empty content.
- **Dependencies:** None functionally, but parser must tolerate missing/blank metadata.
- **Integration role:** Ensures tests cover sparse sysfs files.
- **Risks:** Code expecting non-empty file may fail or emit noisy warnings.
- **Study notes:** Valuable negative/edge-case input for robust file readers.

### `ways_of_associativity`
- **Purpose:** Associativity value `16`.
- **Important symbol/config:** `ways_of_associativity=16`.
- **Dependencies:** Used with sets and line size for capacity consistency.
- **Integration role:** Captures cache structure detail for capability modeling.
- **Risks:** Incorrect numeric parsing can desync reported size vs computed size.
- **Study notes:** 16-way with 2048 sets and 64-byte lines precisely yields 2 MiB.

