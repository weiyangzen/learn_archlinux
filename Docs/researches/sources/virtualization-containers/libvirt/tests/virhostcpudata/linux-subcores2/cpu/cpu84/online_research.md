# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu84/online

Source group: `group-031590-5fba8db01f28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu84/online`

- **Purpose**
  - Sysfs fixture value for logical CPU 84’s online state in the `linux-subcores2` host-CPU test dataset.
  - Content is `0`, meaning this CPU is explicitly marked offline in this scenario.

- **Important symbols / configuration**
  - File location mirrors Linux sysfs shape: `cpu/cpuN/online`.
  - Value format is the kernel-style scalar flag (`0`/`1`) with a trailing newline.
  - In this dataset, only 8 CPUs are online globally (`cpu/online` = `0,8,16,24,32,48,96,136`), so `cpu84/online = 0` is consistent with fixture intent.

- **Dependencies**
  - Consumed indirectly through libvirt test harness path remapping (`virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)`) in `virhostcputest.c`.
  - Depends on parser logic that reads mocked sysfs CPU topology/state files for `subcores2` (PPC64 subcores case).

- **Integration role**
  - One of many per-CPU state files (for `cpu0..cpu159`) used to emulate partial/offline core topology.
  - Supports validation that host CPU discovery handles sparse online CPUs and subcore-related layouts correctly.

- **Risks**
  - If changed to `1`, fixture semantics drift from the intended “some cores offline” scenario and could invalidate expected results for `subcores2`.
  - Formatting deviations (extra tokens, missing newline, non-`0/1` value) may break strict parsers or create misleading test failures.

- **Study notes**
  - This file is low-level test data, not executable logic; correctness is in **consistency across the whole fixture set**.
  - When debugging failures, compare per-CPU `online` files with aggregate `cpu/online` and expected outputs for `linux-subcores2`.

