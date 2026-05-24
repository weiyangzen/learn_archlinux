# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/physical_line_partition

Source group: `group-030393-21cf7287750c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/coherency_line_size`
- **Purpose:** Fixture for sysfs cache line size at `cpu52/cache/index3` (L3 cache object).
- **Important symbols/config:** `64` bytes line size.
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Helps libvirt test code reconstruct cache geometry from captured host-like sysfs data.
- **Risks:** Unit mismatch bugs (bytes vs bits) or assumptions that line size is always 64 on all architectures.
- **Study notes:** With current fixtures, this value is consistent with common x86_64 cache-line expectations.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/id`
- **Purpose:** Captures kernel cache ID for this cache instance.
- **Important symbols/config:** `12`.
- **Dependencies:** Correlates with shared topology fields (`shared_cpu_list`, `shared_cpu_map`) rather than being meaningful alone.
- **Integration role:** Lets topology/parsing logic distinguish cache instances when generating capability XML.
- **Risks:** Treating `id` as globally stable across boots/platforms can make tests brittle outside fixed fixtures.
- **Study notes:** In fixtures, this is deterministic test data, not a portable hardware invariant.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbols/config:** `3` (L3).
- **Dependencies:** Must align with `index3` directory semantics and `type=Unified`.
- **Integration role:** Drives XML cache-level tagging in vircaps conversion tests.
- **Risks:** Parser logic that infers level from directory name instead of file content could diverge from kernel behavior.
- **Study notes:** Keep distinction clear between filesystem index (`index3`) and cache level (`3`).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/number_of_sets`
- **Purpose:** Provides cache set count for geometry calculations.
- **Important symbols/config:** `16384` sets.
- **Dependencies:** Combined with line size, partition, and associativity to derive total cache size.
- **Integration role:** Validates numeric parsing and derived-size consistency in test paths.
- **Risks:** Integer parsing/overflow edge cases if code uses narrow types or locale-sensitive parsing.
- **Study notes:** `16384 * 64 * 1 * 16 = 16,777,216 bytes` (matches `size=16384K`).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/physical_line_partition`
- **Purpose:** Stores physical line partition factor used in cache size formula.
- **Important symbols/config:** `1`.
- **Dependencies:** Multiplies with sets/line size/ways for capacity derivation.
- **Integration role:** Ensures conversion logic handles the full kernel-provided formula inputs.
- **Risks:** Implementations may ignore this field because it is often `1`, causing hidden bugs on uncommon hardware.
- **Study notes:** Here it is neutral, but still semantically important for completeness.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important symbols/config:** `20-23,52-55`.
- **Dependencies:** Should correspond to bitmask in `shared_cpu_map`.
- **Integration role:** Tests CPU-range parsing and cache-sharing topology mapping.
- **Risks:** Off-by-one and range parsing bugs; assumptions about contiguous CPU numbering.
- **Study notes:** Indicates this L3 is shared across 8 logical CPUs in two ranges.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbols/config:** `00f00000,00f00000`.
- **Dependencies:** Cross-checks with `shared_cpu_list`; interpretation depends on kernel cpumap formatting conventions.
- **Integration role:** Exercises bitmask parsing path (separate from list parsing) in capability discovery logic.
- **Risks:** Endianness/word-order misunderstandings when converting cpumask strings.
- **Study notes:** Good fixture for verifying list-vs-map consistency checks.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/size`
- **Purpose:** Kernel-reported cache capacity string.
- **Important symbols/config:** `16384K`.
- **Dependencies:** Should match derived geometry from sets/line/ways/partition.
- **Integration role:** Validates size parsing with suffix units and consistency with computed values.
- **Risks:** Unit parsing errors (`K` meaning KiB-like kernel notation) and string-to-number conversion mistakes.
- **Study notes:** Equals 16 MiB effective capacity for this L3 instance.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Interacts with `level` and downstream XML schema fields for cache type.
- **Integration role:** Confirms converter emits unified-cache semantics rather than instruction/data split.
- **Risks:** Case-sensitive parsing or unsupported enum mapping could break conversion.
- **Study notes:** Typical for L3 on many x86 systems.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata for this sysfs node.
- **Important symbols/config:** Empty content.
- **Dependencies:** None in this fixture set.
- **Integration role:** Ensures parser/test flow tolerates empty optional sysfs files.
- **Risks:** Code that assumes non-empty files may fail unexpectedly.
- **Study notes:** Empty file appears intentional for robustness testing.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index3/ways_of_associativity`
- **Purpose:** Reports associativity (number of ways) for cache geometry.
- **Important symbols/config:** `16`.
- **Dependencies:** Used with sets/line/partition and compared with `size`.
- **Integration role:** Validates associativity parsing and total-size derivation.
- **Risks:** Mishandling special values (on some systems associativity can be non-standard) if parser is overly strict.
- **Study notes:** Value is internally consistent with the 16 MiB size fixture.

