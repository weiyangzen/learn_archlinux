# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/online

Source group: `group-032038-22b7787a8b15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu13/online`

- **Purpose**
  - Sysfs fixture leaf for a single logical CPU (`cpu13`) in libvirt host-CPU tests.
  - Encodes CPU online state as Linux-style scalar content: `1` (online).

- **Important symbols / configuration**
  - Value format: plain integer text (`0` or `1` expected by parser); here it is `1`.
  - Path semantics matter: `.../cpu/cpu13/online` is consumed as per-CPU hotplug state, distinct from aggregate map at `.../cpu/online` (which is `0-63` in this dataset).

- **Dependencies**
  - Read path in runtime code: `virHostCPUGetOnline(unsigned int cpu, bool *online)` in `src/util/virhostcpu.c` via `virFileReadValueUint("%s/cpu/cpu%u/online", ...)`.
  - Test harness mounts this fixture tree under mocked `SYSFS_SYSTEM_PATH` in `tests/virhostcputest.c` (`linux-test8` case).

- **Integration role**
  - Participates in topology/counting logic that correlates per-CPU online state with sibling/topology data (`topology/thread_siblings_list`, etc.).
  - For `linux-test8`, this file helps model a fully online x86_64 host CPU set (all `cpu1..cpu63/online` are `1`; `cpu0` typically lacks `online` file on Linux and is treated as online by fallback logic).

- **Risks**
  - Fixture realism risk: changing `1` to `0` without coordinated updates to expected outputs can break CPU map/topology assertions.
  - Format fragility: non-numeric or malformed content would trigger parse failures rather than semantic offline behavior.
  - Subtle Linux behavior: missing `online` file is interpreted as online (`ret == -2` path), so presence/absence of this file can change semantics.

- **Study notes**
  - Treat this as a data-point fixture, not executable logic.
  - When analyzing failures, compare both per-CPU `cpuN/online` files and aggregate `cpu/online` bitmap expectations to detect inconsistency between granular and summary CPU state.

