# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/online

Source group: `group-031632-280e4810b5fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu112/online`

- **Purpose**
  - Fixture for mocked Linux sysfs CPU state in libvirt host-CPU tests (`virhostcpudata`).
  - Encodes CPU `112` as **online** (`1`), mirroring `/sys/devices/system/cpu/cpu112/online` semantics.

- **Important symbols / configuration**
  - File content is a single token: `1`.
  - Belongs to dataset `linux-subcores3` (used by `virhostcputest.c` test matrix entry `"subcores3"` for `VIR_ARCH_PPC64`, marked there as an invalid subcore configuration scenario).
  - Nearby topology for `cpu112` indicates it is treated as a primary thread in that synthetic setup (`thread_siblings_list` is `112`).

- **Dependencies**
  - Consumed indirectly by libvirt test code that reads sysfs-style files under mocked `SYSFS_SYSTEM_PATH`.
  - Related readers:
    - `virHostCPUGetOnline()` reads `%s/cpu/cpu%u/online`.
    - `virHostCPUGetMap()` path is validated in tests against `%s/cpu/online`.
  - Parsing relies on numeric text format accepted by libvirt file-reading helpers.

- **Integration role**
  - One per-CPU input among many in `linux-subcores3/cpu/cpu*/online`; contributes to how host CPU enumeration/thread accounting behaves under subcore logic.
  - Supports regression coverage for POWER subcore edge handling in `virhostcpu.c` (online/offline interpretation + thread counting behavior).

- **Risks**
  - Fragile fixture coupling: changing this `1` can silently alter expected processor/offline counts and cause topology-related test drift.
  - Dataset inconsistency risk: per-CPU `online` files must stay coherent with aggregate `cpu/online` bitmap and sibling/topology files.
  - Minimal self-description: without surrounding fixture context, this file alone is ambiguous.

- **Study notes**
  - Treat as data, not logic; meaning comes from the harness and sibling files.
  - For debugging failures, inspect together:
    - `linux-subcores3/cpu/online` (global bitmap),
    - `cpu112/topology/*`,
    - `virhostcputest.c` (`"subcores3"` case),
    - subcore handling in `src/util/virhostcpu.c` (online/offline + secondary-thread rules).

