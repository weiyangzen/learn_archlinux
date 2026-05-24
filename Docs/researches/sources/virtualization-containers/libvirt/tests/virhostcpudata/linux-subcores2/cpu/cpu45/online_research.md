# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu45/online

Source group: `group-031542-4e98dffae267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu45/online`

- **Purpose**
  - Test-fixture leaf that emulates Linux sysfs CPU state for `cpu45` in the `subcores2` host-CPU scenario.
  - Content is `0`, representing this logical CPU as offline.

- **Important symbols / configuration**
  - File value: `0` (offline flag).
  - Path pattern matches kernel-style sysfs: `.../cpu/cpuN/online`.
  - Scenario tag: `linux-subcores2` is registered in `virhostcputest.c` as a PPC64 subcore case (“some of the cores are offline”).

- **Dependencies**
  - Read by libvirt host CPU logic through sysfs wrappers in tests:
  - `virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)` (test redirects sysfs reads to fixture tree).
  - `virHostCPUGetOnline()` reads `"%s/cpu/cpu%u/online"` via `virFileReadValueUint(...)`.
  - Online bitmap/subcore validation flows (e.g., `virHostCPUHasValidSubcoreConfiguration`) depend on these per-CPU online bits.

- **Integration role**
  - Contributes one bit to the synthetic online CPU map for `linux-subcores2`.
  - Helps validate behavior when some threads are intentionally offline in subcore-aware topology handling.

- **Risks**
  - Any mismatch between this file and sibling `cpu*/online` entries can silently change expected topology/bitmap outcomes.
  - If fixture semantics diverge from real sysfs expectations (`0/1`), tests may pass with unrealistic data.

- **Study notes**
  - Nearby fixture sampling shows a run of offline CPUs around this index (`cpu42..cpu47 = 0`, `cpu48 = 1`), suggesting deliberate patterning for subcore/offline validation.
  - Best interpreted together with full `linux-subcores2/cpu/` set, not in isolation.

