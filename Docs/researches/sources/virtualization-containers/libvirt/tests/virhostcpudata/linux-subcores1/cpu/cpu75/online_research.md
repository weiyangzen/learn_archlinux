# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu75/online

Source group: `group-031396-45fb6d167225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu75/online`

- **Purpose**
  - Sysfs fixture value for per-CPU online state in the `linux-subcores1` host-CPU test dataset.
  - Content is `0`, meaning logical CPU `75` is modeled as offline in this scenario.

- **Important symbols / configuration**
  - File name `online` mirrors Linux sysfs: `/sys/devices/system/cpu/cpu75/online`.
  - Value domain in this fixture is text `0`/`1`; here it is explicitly `0`.
  - Works alongside dataset-level bitmap file `linux-subcores1/cpu/online` (which lists online CPUs globally) and should be consistent with it.

- **Dependencies**
  - Consumed indirectly by libvirt test infrastructure that remaps `SYSFS_SYSTEM_PATH` to `tests/virhostcpudata/linux-subcores1` via `virFileWrapperAddPrefix(...)`.
  - Related test path: `tests/virhostcputest.c`, especially `linuxTestHostCPU(...)` and `linuxTestHostCPUGetMap(...)`.

- **Integration role**
  - Contributes one CPU’s state to the synthetic topology used by the `subcores1` PPC64 fixture set.
  - Helps validate host CPU parsing/normalization behavior when many sibling CPUs are offline.

- **Risks**
  - Any mismatch between per-CPU `cpu*/online` files and aggregate `cpu/online` can cause brittle or misleading test outcomes.
  - Changing `0` to `1` alters topology semantics and can silently invalidate expected outputs (`linux-ppc64-subcores1.expected` / signature assumptions).

- **Study notes**
  - Neighboring entries (`cpu74`, `cpu75`, `cpu76`) are also `0`, indicating clustered offline CPUs rather than isolated gaps.
  - This file is data-only (no code path by itself); meaning comes from how libvirt’s sysfs-reading helpers interpret the fixture tree.

