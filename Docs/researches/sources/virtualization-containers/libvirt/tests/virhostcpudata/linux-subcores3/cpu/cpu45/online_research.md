# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu45/online

Source group: `group-031728-55183274875d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu45/online`

- **Purpose**
  - Sysfs fixture leaf for libvirt host-CPU tests, representing `/sys/devices/system/cpu/cpu45/online` in the mocked `linux-subcores3` dataset.
  - Value `0` means logical CPU 45 is offline in this scenario.

- **Important symbols / configuration**
  - Raw content: `0` (newline-terminated), matching Linux sysfs CPU hotplug convention (`0` offline, `1` online).
  - Belongs to test case labeled `subcores3` (marked in `virhostcputest.c` comments as an “invalid configuration” scenario for PPC64 subcores).

- **Dependencies**
  - Consumed through libvirt sysfs-reading helpers, especially:
    - `virHostCPUGetOnline()` reading `%s/cpu/cpu%u/online`
    - Higher-level bitmap readers (`%s/cpu/online`) used by map-related tests
  - Test harness remaps `/sys/devices/system` to fixture directory via `virFileWrapperAddPrefix(...)`.

- **Integration role**
  - One per-CPU data point in a large synthetic topology under `linux-subcores3`.
  - Works with sibling files (`cpu/*/topology/*`, `node/online`, `node/possible`, etc.) to model mixed online/offline CPUs and validate parser/counting behavior under nontrivial subcore layouts.

- **Risks**
  - Fixture fragility: changing this single bit can alter expected CPU topology outcomes and may break golden outputs.
  - Consistency risk: per-CPU `online` files can drift from aggregate `cpu/online` expectations if updated manually without synchronized regeneration/review.

- **Study notes**
  - Treat this as declarative test data, not runtime logic.
  - When analyzing failures in `subcores3`, verify alignment among:
    1. `cpuNN/online` values,
    2. topology sibling/core files,
    3. expected `.expected` output for `linux-ppc64-subcores3`.

