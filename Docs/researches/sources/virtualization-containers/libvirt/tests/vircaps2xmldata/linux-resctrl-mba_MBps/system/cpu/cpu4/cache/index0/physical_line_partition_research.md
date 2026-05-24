# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu4/cache/index0/physical_line_partition

Source group: `group-030767-d42ce7e18729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../cpu4/cache/index0/coherency_line_size`
- **Purpose:** Captures cache line size from Linux sysfs for CPU4 L1 data cache (`index0`).
- **Key config/symbol:** `64` (bytes per line).
- **Dependencies:** Read by capability-detection logic that parses `/system/cpu/*/cache/*`.
- **Integration role:** Helps reconstruct cache geometry in `vircaps2xml` test expectations.
- **Risks / study notes:** Must stay consistent with `size`, `number_of_sets`, and `ways_of_associativity` for realistic fixtures.

## FILE: `.../cpu4/cache/index0/id`
- **Purpose:** Cache identifier within sysfs cache topology.
- **Key config/symbol:** `4`.
- **Dependencies:** Consumers may use this as a stable label when enumerating caches.
- **Integration role:** Distinguishes this cache instance from other `index*` entries.
- **Risks / study notes:** Semantics are kernel/platform-dependent; avoid over-interpreting beyond “cache instance ID”.

## FILE: `.../cpu4/cache/index0/level`
- **Purpose:** Indicates cache hierarchy level.
- **Key config/symbol:** `1` (L1).
- **Dependencies:** Combined with `type` to classify as L1D.
- **Integration role:** Important for topology export and scheduler/resource modeling.
- **Risks / study notes:** Wrong level would misclassify cache hierarchy in generated capabilities XML.

## FILE: `.../cpu4/cache/index0/number_of_sets`
- **Purpose:** Part of cache geometry.
- **Key config/symbol:** `64` sets.
- **Dependencies:** Used with line size, partitions, associativity to derive capacity.
- **Integration role:** Supports consistency checks and cache-size derivation in parsers/tests.
- **Risks / study notes:** Numeric mismatch with `size` can expose parser bugs or unrealistic fixtures.

## FILE: `.../cpu4/cache/index0/physical_line_partition`
- **Purpose:** Reports physical partitions per cache line.
- **Key config/symbol:** `1`.
- **Dependencies:** Included in size/geometry formula.
- **Integration role:** Needed for complete cache parameter export.
- **Risks / study notes:** Usually `1` on common x86; non-1 values are edge cases worth separate test coverage.

## FILE: `.../cpu4/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Key config/symbol:** `4,28`.
- **Dependencies:** Correlates with `shared_cpu_map`.
- **Integration role:** Encodes cache-sharing topology (likely SMT siblings sharing L1D).
- **Risks / study notes:** Parser must handle list formats (`N`, `N-M`, comma mixes) across fixtures.

## FILE: `.../cpu4/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config/symbol:** `0000,10000010` (upper/lower 32-bit chunks; bits for CPUs 4 and 28 set).
- **Dependencies:** Alternative representation of `shared_cpu_list`.
- **Integration role:** Validates cpumap parsing and conversion logic in capability code.
- **Risks / study notes:** Endianness/chunk-order interpretation is a common bug source in cpumask handling.

## FILE: `.../cpu4/cache/index0/size`
- **Purpose:** Reported cache capacity.
- **Key config/symbol:** `48K`.
- **Dependencies:** Should match geometry: `64 (line) * 64 (sets) * 12 (ways) * 1 (partition) = 49152 B = 48K`.
- **Integration role:** Directly consumed for capability output and test assertions.
- **Risks / study notes:** Unit parsing (`K` vs bytes) must be robust; string-format assumptions can break portability.

## FILE: `.../cpu4/cache/index0/type`
- **Purpose:** Cache functional type.
- **Key config/symbol:** `Data`.
- **Dependencies:** Interpreted with `level` to classify L1D versus instruction/unified caches.
- **Integration role:** Affects reported CPU/cache characteristics in libvirt capability XML.
- **Risks / study notes:** Case/value variants (`Data`, `Instruction`, `Unified`) should be normalized carefully.

## FILE: `.../cpu4/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs.
- **Key config/symbol:** empty content.
- **Dependencies:** Usually optional for this use case.
- **Integration role:** Presence of empty file tests parser tolerance of blank sysfs attributes.
- **Risks / study notes:** Code should not assume non-empty text for all attribute files.

## FILE: `.../cpu4/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Key config/symbol:** `12` ways.
- **Dependencies:** Used with sets/line/partition to validate size.
- **Integration role:** Contributes to realistic CPU cache modeling in fixture-driven tests.
- **Risks / study notes:** Non-power-of-two associativity (12) is valid; parsers must not enforce power-of-two assumptions.

