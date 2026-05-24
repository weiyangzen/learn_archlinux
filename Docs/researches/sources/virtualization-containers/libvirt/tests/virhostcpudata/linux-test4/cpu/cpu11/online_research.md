# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu11/online

Source group: `group-031925-d919fdf74b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu11/online`

- **Purpose**: Fixture input for libvirt host-CPU tests that emulate Linux sysfs. The file content `1` represents `cpu11` being online.
- **Important symbols/configuration**:  
  - Value is a single numeric state used by Linux sysfs semantics for per-CPU online status (`0`/`1`).  
  - Path shape matches kernel-style lookup used in code: `.../cpu/cpu%u/online`.
- **Dependencies**: Consumed through the test sysfs wrapper (`virFileWrapperAddPrefix`) in `tests/virhostcputest.c`, then read by production logic in `src/util/virhostcpu.c` via `virHostCPUGetOnline()`.
- **Integration role**: Supports `linux-test4` dataset used by `virhostcputest` runs. While map tests read `cpu/online` globally, this per-CPU file is relevant to code paths that query individual CPU status (for example NUMA/capabilities flows calling `virHostCPUGetOnline()`).
- **Behavioral implication**: For CPU id 11, tests using this fixture should treat that CPU as available/active when iterating per-CPU topology/status.
- **Risks**:  
  - If this file is missing or malformed, per-CPU status reads can fail in strict paths (except kernels/platforms where missing file is interpreted as always-online).  
  - Inconsistency between `cpu/online` (global bitmap) and `cpu11/online` can create confusing test expectations across different call sites.
- **Study notes**:  
  - `linux-test4/cpu/online` and `present` are both `0-15`, so this `cpu11/online = 1` is consistent with dataset-wide online state.  
  - Useful anchor points: `virHostCPUGetOnline()` (`src/util/virhostcpu.c`) and `linuxTestHostCPUGetMap()` harness (`tests/virhostcputest.c`).

