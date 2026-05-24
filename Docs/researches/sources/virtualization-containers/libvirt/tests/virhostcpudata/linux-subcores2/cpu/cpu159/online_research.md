# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu159/online

Source group: `group-031505-df36683bbf79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu159/online`

- **Purpose**
  - Fixture leaf for a mocked Linux sysfs CPU state: `cpu159` is marked offline via content `0\n`.

- **Important symbols/configuration**
  - Only value: `0` (ASCII + newline), matching `/sys/devices/system/cpu/cpu*/online` semantics in tests.
  - Path placement under `linux-subcores2` ties it to the `subcores2` PPC64 scenario (commented in `virhostcputest.c` as “some of the cores are offline”).

- **Dependencies**
  - Consumed indirectly through libvirt test sysfs prefixing (`virFileWrapperAddPrefix`) that remaps `/sys/devices/system` to this fixture tree.
  - Read by host-CPU discovery/map logic tested in `virhostcputest.c` (`virHostCPUGetInfoPopulateLinux`, `virHostCPUGetMap`, bitmap read/compare paths).

- **Integration role**
  - One bit in the synthetic CPU online map for `linux-subcores2`; helps validate handling of sparse online CPUs within `present: 0-159`.
  - Supports regression coverage for offline-core/subcore behavior on PPC64 fixture data.

- **Risks**
  - Flipping `0`→`1` changes expected CPU map/topology outcomes and can invalidate the “some cores offline” intent of `subcores2`.
  - Format drift (e.g., non-numeric text) could break parsers that expect sysfs-style integer content.

- **Study notes**
  - In this fixture set, most CPUs are offline (many `online=0`, few `online=1`), so this file is part of a deliberate imbalance test.
  - To understand impact end-to-end, correlate with `linux-ppc64-subcores2.expected` and the `linuxTestHostCPUGetMap` test path in `virhostcputest.c`.

