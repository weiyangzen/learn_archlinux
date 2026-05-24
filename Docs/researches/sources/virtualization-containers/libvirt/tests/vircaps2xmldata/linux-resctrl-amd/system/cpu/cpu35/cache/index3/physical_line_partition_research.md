# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/physical_line_partition

Source group: `group-030260-a2b91cc7565b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/coherency_line_size`
- Purpose: Defines cache line size (`64` bytes) for this cache index.
- Important symbols/config: Line size is a core geometry input for cache calculations.
- Dependencies/integration: Combines with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate total cache size used by libvirt capability parsing tests.
- Risks: Parsers may assume 64 universally; other platforms can differ.
- Study note: Check consistency formula against `size` (`16 MiB` expected here).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/id`
- Purpose: Cache instance identifier (`0`) for this shared cache domain.
- Important symbols/config: Numeric cache ID used to distinguish cache objects.
- Dependencies/integration: Interpreted alongside `shared_cpu_list/map` to map CPUs to the same LLC in test topology.
- Risks: Assuming ID uniqueness scope (package vs system) can cause topology mistakes.
- Study note: Track whether libvirt treats this as stable across CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/level`
- Purpose: Declares cache hierarchy level (`3` = L3/LLC).
- Important symbols/config: Cache level strongly affects scheduling/capability modeling.
- Dependencies/integration: Must align with `type=Unified` and large `size` typical of LLC.
- Risks: Hardcoded assumptions that index3 always means L3 may break on atypical layouts.
- Study note: Confirm parser uses `level` field, not directory index, as source of truth.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/number_of_sets`
- Purpose: Number of cache sets (`16384`).
- Important symbols/config: Geometry term for total capacity and indexing behavior.
- Dependencies/integration: Used with line size and associativity to derive cache size.
- Risks: Integer parsing/overflow bugs in smaller-width types.
- Study note: `16384 * 64 * 16 * 1 = 16,777,216 bytes` (matches `16384K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/physical_line_partition`
- Purpose: Physical line partition factor (`1`).
- Important symbols/config: Multiplier in Linux cache size geometry.
- Dependencies/integration: Participates in computed capacity checks.
- Risks: Often ignored because commonly `1`; could break on hardware where it differs.
- Study note: Keep in validation path even when value looks trivial.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/shared_cpu_list`
- Purpose: Human-readable CPU list sharing this cache (`0-3,32-35`).
- Important symbols/config: Encodes SMT/core-sharing topology for LLC.
- Dependencies/integration: Should correspond to `shared_cpu_map`; informs libvirt host topology modeling.
- Risks: Range/comma parsing edge cases; CPU renumbering assumptions.
- Study note: Indicates this LLC is shared across 8 logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/shared_cpu_map`
- Purpose: Bitmask form of shared CPUs (`0000000f,0000000f`).
- Important symbols/config: Kernel-style cpumap representation (comma-separated mask chunks).
- Dependencies/integration: Must be semantically equivalent to `shared_cpu_list`.
- Risks: Endianness/chunk-order interpretation errors are common in cpumask parsing.
- Study note: Cross-check map/list coherence in tests to catch parser regressions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/size`
- Purpose: Cache capacity string (`16384K`).
- Important symbols/config: Human-readable size with `K` suffix from sysfs.
- Dependencies/integration: Should match derived geometry from sets/ways/line/partition; used in expected XML output logic.
- Risks: Unit-suffix parsing (`K` vs bytes) and string-vs-numeric comparison issues.
- Study note: Value equals 16 MiB, consistent with other geometry files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/type`
- Purpose: Cache type (`Unified`).
- Important symbols/config: Indicates instruction+data combined cache behavior.
- Dependencies/integration: Works with `level=3` to classify LLC type in capabilities XML.
- Risks: Case-sensitive string matching or unsupported type variants (`Data`, `Instruction`) can break portability.
- Study note: Ensure parser normalizes known sysfs type strings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/uevent`
- Purpose: Placeholder for kernel uevent metadata; empty in this fixture.
- Important symbols/config: Empty file content is intentional test data.
- Dependencies/integration: Verifies parser robustness when optional sysfs metadata is absent.
- Risks: Code that assumes non-empty content may fail unexpectedly.
- Study note: Good negative-path fixture for “missing optional metadata” handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index3/ways_of_associativity`
- Purpose: Associativity (`16` ways).
- Important symbols/config: Core cache geometry parameter.
- Dependencies/integration: Multiplies with sets and line size to produce total capacity used in capability assertions.
- Risks: Some systems report special values (e.g., fully associative markers); parser must handle nonstandard cases.
- Study note: Together with sets and line size, confirms a typical 16 MiB L3 geometry.

