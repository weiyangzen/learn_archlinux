# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index0/level

Source group: `group-029960-b4b7111919e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index0/level`

- **Purpose**: Fixture data point for libvirt `vircaps2xml` test input, representing the cache `level` attribute from a Linux sysfs CPU cache entry.
- **Observed value**: `1` (likely L1 cache for `cpu19` `index0`).
- **Important symbols/configuration**:
  - File path encodes structure: `system/cpu/cpu19/cache/index0/level`.
  - Content is a single integer line, matching sysfs-style scalar files.
- **Dependencies**:
  - Consumed indirectly by test logic that reads the synthetic sysfs tree under `tests/vircaps2xmldata/...`.
  - Semantics depend on Linux cache topology conventions (`level` numeric hierarchy).
- **Integration role**:
  - Helps drive expected capability/XML generation for cache topology in HMAT-related test scenarios.
  - Must stay consistent with sibling files in the same cache node (`type`, `size`, `shared_cpu_list`, etc., if present).
- **Risks**:
  - Changing this value can silently alter expected generated XML and break fixture alignment.
  - Without sibling context, cannot confirm whether `index0` is instruction/data/unified cache; only level is certain.
- **Study notes**:
  - Treat as authoritative test fixture input, not computed data.
  - If debugging test diffs, compare this value with output cache level fields and with other `cpu*/cache/index*/level` entries for consistency.

