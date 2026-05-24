# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index3/physical_line_partition

Source group: `group-030651-325dd1ba2680`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `coherency_line_size` (`.../cpu24/cache/index3/coherency_line_size`)
- **Purpose:** Fixture value for Linux sysfs cache metadata used by libvirt `vircaps2xml` test data.
- **Important symbol/config:** `64` (bytes) cache coherency line size for this cache index.
- **Dependencies:** Consumed with other `index3/*` files (`level`, `type`, `size`, etc.) to build a complete cache description.
- **Integration role:** Helps libvirt verify cache geometry parsing and XML emission fidelity.
- **Risks:** Unit ambiguity if parser assumes non-byte units; mismatch with host assumptions could break strict comparisons.
- **Study note:** Cross-check parser expects integer bytes and preserves exact value in expected XML.

## `id` (`.../cpu24/cache/index3/id`)
- **Purpose:** Cache instance identifier for this sysfs cache entry.
- **Important symbol/config:** `0` (likely cache ID grouping for shared LLC domain).
- **Dependencies:** Interpreted alongside sharing topology (`shared_cpu_list`, `shared_cpu_map`).
- **Integration role:** Supports stable cache-node identity in topology reconstruction.
- **Risks:** ID semantics can differ by kernel/arch; treating as globally unique may be unsafe.
- **Study note:** Verify whether libvirt treats cache `id` as optional metadata vs strict key.

## `level` (`.../cpu24/cache/index3/level`)
- **Purpose:** Declares cache hierarchy level in fixture.
- **Important symbol/config:** `3` => L3 cache.
- **Dependencies:** Must be coherent with `type=Unified` and large `size`.
- **Integration role:** Drives XML cache level classification.
- **Risks:** Off-by-one/invalid level handling; platform differences (L4 or no L3) may require robust parsing.
- **Study note:** Confirm test expectation for L3 node count and sharing scope.

## `number_of_sets` (`.../cpu24/cache/index3/number_of_sets`)
- **Purpose:** Cache geometry parameter for associativity math.
- **Important symbol/config:** `32768` sets.
- **Dependencies:** Combined with `coherency_line_size`, `physical_line_partition`, `ways_of_associativity` for derived capacity checks.
- **Integration role:** Enables validation that parsed geometry can represent reported cache size.
- **Risks:** Derived size may not exactly match `size` string due to vendor/kernel reporting quirks.
- **Study note:** Quick check: `32768 * 64 * 1 * 15` ≈ 30 MiB, aligns with `30720K`.

## `physical_line_partition` (`.../cpu24/cache/index3/physical_line_partition`)
- **Purpose:** Sysfs cache geometry field included for completeness.
- **Important symbol/config:** `1` physical partitions.
- **Dependencies:** Multiplies into size-derivation with sets/ways/line-size.
- **Integration role:** Ensures parser handles full cache geometry tuple, not just size string.
- **Risks:** Some codepaths may ignore this field; future non-1 values could expose hidden assumptions.
- **Study note:** Keep tests that include non-1 fixtures elsewhere if available.

## `shared_cpu_list` (`.../cpu24/cache/index3/shared_cpu_list`)
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Important symbol/config:** Even CPUs `0..46` (24 logical CPUs) share this L3.
- **Dependencies:** Should match bitmask encoding in `shared_cpu_map`.
- **Integration role:** Used to validate LLC sharing domain extraction in capability generation.
- **Risks:** Parser must handle list/range/comma formats; topology can vary across SMT/NUMA layouts.
- **Study note:** Validate consistency against `shared_cpu_map` to catch fixture drift.

## `shared_cpu_map` (`.../cpu24/cache/index3/shared_cpu_map`)
- **Purpose:** Bitmask representation of CPUs sharing this cache.
- **Important symbol/config:** `5555,55555555` (hex-group style mask with alternating bits).
- **Dependencies:** Redundant with `shared_cpu_list`; both should encode same CPU set.
- **Integration role:** Exercises parser support for kernel cpumap formatting.
- **Risks:** Endianness/group-order parsing mistakes are common; comma-separated hex chunks are error-prone.
- **Study note:** Ensure tests cover canonicalization between map and list formats.

## `size` (`.../cpu24/cache/index3/size`)
- **Purpose:** Reported cache capacity string from sysfs.
- **Important symbol/config:** `30720K` (30 MiB).
- **Dependencies:** Should be broadly consistent with derived geometry from sets/ways/line size.
- **Integration role:** Directly influences emitted cache size in capabilities XML.
- **Risks:** String unit parsing (`K` vs KiB assumptions) can cause subtle mismatches.
- **Study note:** Verify whether libvirt normalizes to bytes/KiB in output and comparisons.

## `type` (`.../cpu24/cache/index3/type`)
- **Purpose:** Cache functional type classification.
- **Important symbol/config:** `Unified` (instruction+data).
- **Dependencies:** Interacts with `level=3` to model typical shared LLC.
- **Integration role:** Drives XML attribute/element for cache type.
- **Risks:** Case sensitivity or unexpected values (`Data`, `Instruction`, `Unified`) could break strict parsing.
- **Study note:** Confirm parser normalization behavior for capitalization/whitespace.

## `uevent` (`.../cpu24/cache/index3/uevent`)
- **Purpose:** Placeholder sysfs file present in snapshot; empty in this fixture.
- **Important symbol/config:** empty content.
- **Dependencies:** Usually non-essential for cache topology parsing.
- **Integration role:** Ensures file-tree realism without forcing parser dependence on `uevent`.
- **Risks:** Code that assumes non-empty `uevent` may fail on valid empty fixtures.
- **Study note:** Keep parser tolerant: missing/empty should not affect cache capability output.

## `ways_of_associativity` (`.../cpu24/cache/index3/ways_of_associativity`)
- **Purpose:** Associativity metric for cache geometry.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Used with sets/line/partition to infer total capacity.
- **Integration role:** Validates that libvirt can ingest non-power-of-two-looking associativity values.
- **Risks:** Some tooling expects powers of two; `15` can expose hardcoded assumptions.
- **Study note:** This value is key for the 30 MiB derived size; preserve as-is in fixture fidelity.

