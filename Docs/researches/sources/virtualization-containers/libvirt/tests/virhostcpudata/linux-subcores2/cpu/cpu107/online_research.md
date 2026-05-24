# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu107/online

Source group: `group-031445-641a2a1e732a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu107/online`

- **Purpose**
  - Test fixture snapshot of Linux sysfs CPU hotplug state for logical CPU 107.
  - Encodes whether this CPU is online in the `linux-subcores2` host CPU topology dataset.

- **Important symbols / configuration**
  - File content is `0` (with trailing newline), meaning **CPU 107 is offline**.
  - This is a per-CPU scalar status, complementary to aggregate masks like `cpu/online`.

- **Dependencies**
  - Consumed by libvirt test code that parses `virhostcpudata` fixture trees using Linux-like sysfs conventions.
  - Semantically tied to sibling fixture files such as:
    - `cpu/online` (`0,8,16,24,32,48,96,136`)
    - `cpu/present` (`0-159`)
    - `cpu/kernel_max` (`2047`)

- **Integration role**
  - Helps validate that parser/normalization logic handles sparse online CPUs correctly (many present CPUs, few online).
  - Contributes to subcore/topology test behavior where offline CPUs must not be treated as schedulable.

- **Risks**
  - If this value drifts from aggregate masks (e.g., `cpu/online`), tests may become flaky or misleading.
  - Some parsers treat missing `online` for CPU0 specially; this fixture uses explicit files, so behavior differences across kernels should be considered.

- **Study notes**
  - In this dataset, CPU 107’s `0` is consistent with aggregate `cpu/online` (107 is not listed).
  - Useful probe point when debugging off-by-one/range parsing bugs in CPU bitmap handling.

