# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu14/cache/index0/physical_line_partition

Source group: `group-030571-056dab841a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `coherency_line_size` (`.../cpu14/cache/index0/coherency_line_size`)
- **Purpose:** Captures L1 data-cache line size (`64` bytes) for CPU14 in this libvirt test sysfs snapshot.
- **Important value:** `64` is used by cache topology/capacity logic and alignment assumptions.
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Input fixture for `vircaps2xml` tests validating host cache reporting.
- **Risks / study notes:** If inconsistent with other cache fields, derived cache size checks fail or topology output becomes unrealistic.

## `id` (`.../cpu14/cache/index0/id`)
- **Purpose:** Kernel cache ID for this cache instance (`9`).
- **Important value:** `9` identifies this shared cache object across sibling CPUs.
- **Dependencies:** Meaningful with `shared_cpu_list`/`shared_cpu_map` (which CPUs share this cache).
- **Integration role:** Helps grouping logic avoid treating shared caches as per-core duplicates.
- **Risks / study notes:** ID semantics are kernel-provided and not globally stable across hosts; tests should treat it as fixture data, not a universal constant.

## `level` (`.../cpu14/cache/index0/level`)
- **Purpose:** Cache hierarchy level (`1`).
- **Important value:** Confirms this entry is an L1 cache.
- **Dependencies:** Coupled with `type=Data` to classify as L1D.
- **Integration role:** Affects XML/cache topology classification in capability output.
- **Risks / study notes:** Wrong level would misrepresent hierarchy and possibly break scheduler/NUMA/cache-aware expectations.

## `number_of_sets` (`.../cpu14/cache/index0/number_of_sets`)
- **Purpose:** Number of cache sets (`64`).
- **Important value:** Used in capacity derivation.
- **Dependencies:** Combined with line size, partition, and associativity.
- **Integration role:** Fixture supports validation of computed/declared cache size.
- **Risks / study notes:** Arithmetic consistency check: `64 sets * 64B * 1 * 12 = 49152B (48K)`.

## `physical_line_partition` (`.../cpu14/cache/index0/physical_line_partition`)
- **Purpose:** Physical line partitions per way (`1`).
- **Important value:** `1` means no extra partition multiplier beyond normal set/way geometry.
- **Dependencies:** Multiplies into capacity formula with sets/line size/ways.
- **Integration role:** Preserves correctness of cache-size reconstruction in tests.
- **Risks / study notes:** Non-`1` values are rare; parser/test assumptions can accidentally hardcode `1`.

## `shared_cpu_list` (`.../cpu14/cache/index0/shared_cpu_list`)
- **Purpose:** Human-readable CPU list sharing this cache (`14,38`).
- **Important value:** Shows this L1D is shared by two logical CPUs (likely SMT siblings).
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Used when exporting cache sharing topology in capabilities XML.
- **Risks / study notes:** Parsing must handle list/range formats generally, not just comma-separated pairs.

## `shared_cpu_map` (`.../cpu14/cache/index0/shared_cpu_map`)
- **Purpose:** Bitmask form of shared CPUs (`0040,00004000`).
- **Important value:** Machine-friendly representation matching `shared_cpu_list`.
- **Dependencies:** Must stay semantically aligned with `shared_cpu_list`.
- **Integration role:** Useful for low-level topology validation and regression tests.
- **Risks / study notes:** Bit ordering/chunk formatting can be error-prone; tests should verify equivalence to list form.

## `size` (`.../cpu14/cache/index0/size`)
- **Purpose:** Kernel-reported cache size string (`48K`).
- **Important value:** Canonical size exposed by sysfs for this cache object.
- **Dependencies:** Should match computed geometry from sets/ways/line size/partition.
- **Integration role:** Directly consumed in capability serialization/comparison tests.
- **Risks / study notes:** Unit parsing (`K`, `M`) must be robust; avoid locale-dependent parsing.

## `type` (`.../cpu14/cache/index0/type`)
- **Purpose:** Cache type classification (`Data`).
- **Important value:** Distinguishes this entry from `Instruction` or `Unified`.
- **Dependencies:** Together with `level=1` defines L1D semantics.
- **Integration role:** Impacts emitted cache descriptors and feature interpretation.
- **Risks / study notes:** String matching should be tolerant only to expected kernel tokens; avoid over-normalization that hides invalid inputs.

## `uevent` (`.../cpu14/cache/index0/uevent`)
- **Purpose:** Placeholder for kernel uevent metadata; here it is empty.
- **Important value:** Empty content is valid in this fixture.
- **Dependencies:** Typically none for cache-capability extraction.
- **Integration role:** Present to mirror sysfs tree completeness, even if unused.
- **Risks / study notes:** Parsers should gracefully handle empty files without treating them as missing/corrupt data.

## `ways_of_associativity` (`.../cpu14/cache/index0/ways_of_associativity`)
- **Purpose:** Cache associativity (`12` ways).
- **Important value:** Key geometry parameter for capacity and performance modeling.
- **Dependencies:** Combined with sets/line size/partition to confirm `48K`.
- **Integration role:** Ensures test data reflects realistic cache topology details.
- **Risks / study notes:** Some systems expose special values (e.g., fully associative markers); parser logic should not assume all values are simple small integers.

