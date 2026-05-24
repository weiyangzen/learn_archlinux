# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu30/online

Source group: `group-031862-5a8a2dde066a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu30/online`

**Purpose**
- Sysfs fixture file representing per-CPU online state for logical CPU 30 in libvirt host-CPU tests.
- Content is `1`, meaning CPU 30 is online in this mocked Linux topology snapshot.

**Important symbols / configuration**
- Value format matches Linux sysfs convention for `/sys/devices/system/cpu/cpuN/online` (`0`/`1` text).
- This fixture is part of the `linux-test3` tree used through path prefix remapping in tests (`virFileWrapperAddPrefix` in `tests/virhostcputest.c`).

**Dependencies**
- Read path in runtime code: `virHostCPUGetOnline(unsigned int cpu, bool *online)` in `src/util/virhostcpu.c` reads `"%s/cpu/cpu%u/online"`.
- Related aggregate bitmap inputs in same fixture set:
  - `cpu/online` (here `0-47`)
  - `cpu/present` (here `0-47`)
- Capability-building paths also consume online data (e.g., `src/conf/capabilities.c`).

**Integration role**
- Contributes one per-CPU datum inside a larger deterministic mock of `/sys/devices/system/cpu`.
- Helps validate that host CPU discovery/capability logic handles online-state queries consistently with topology (`topology/core_id`, `topology/physical_package_id`) for CPU 30.

**Risks**
- Single-character fixture is brittle to whitespace/newline parsing assumptions.
- Inconsistency risk if per-CPU `online` files disagree with aggregate `cpu/online` bitmap.
- If CPU0-style special cases are encoded elsewhere, nonzero CPU fixtures like this may miss those edge behaviors.

**Study notes**
- This file is data-only; semantics come from consumers in `virhostcpu.c` and capability assembly.
- For debugging test failures, check coherence across:
  - `cpu/cpu30/online`
  - `cpu/online`
  - `cpu/present`
  - `cpu/cpu30/topology/*`

