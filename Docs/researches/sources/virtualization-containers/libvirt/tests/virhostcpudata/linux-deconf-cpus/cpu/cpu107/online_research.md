# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu107/online

Source group: `group-030991-d6c7dadd3563`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu107/online`

- **Purpose**
  - Sysfs-fixture leaf file representing CPU hotplug state for logical CPU `107` in libvirt host-CPU test dataset `linux-deconf-cpus`.
  - Content `0` means this CPU is **offline** in the mocked `/sys/devices/system/cpu` tree.

- **Important symbols / configuration**
  - Effective key is path semantics, not an in-file symbol:
    - `cpu/cpu107/online` -> per-CPU online flag.
  - Value domain is Linux-style boolean text (`0`/`1`); here fixed to `0`.

- **Dependencies**
  - Consumed indirectly by libvirt test harness via sysfs path prefixing in `virhostcputest.c` (`virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)`).
  - Participates in host CPU topology/map logic used by functions under test (not defined in this file), especially CPU presence/online bitmap handling.

- **Integration role**
  - Part of `linux-deconf-cpus` scenario (`PPC64` case in test matrix) used by `linuxTestHostCPU`.
  - Contributes to expected behavior when deriving host CPU availability and topology from mocked sysfs.
  - Works with sibling fixture files (`cpu/*/online`, topology files, and possibly global `cpu/online`) to model deconfigured/offline CPUs.

- **Risks / fragility**
  - Single-byte semantic: changing `0` to `1` silently alters expected CPU map/topology and can break fixture-based assertions.
  - Fixture realism risk: mismatch between per-CPU `online` files and aggregate cpu masks/topology files can create hard-to-debug test failures.
  - Parser strictness risk if formatting drifts (extra tokens, non-numeric text).

- **Study notes**
  - Validate this file against:
    - `sources/virtualization-containers/libvirt/tests/virhostcputest.c` (`linuxTestHostCPU`, `linuxTestHostCPUGetMap` paths and prefixing logic).
    - Other `linux-deconf-cpus/cpu/cpu*/online` entries to understand intended offline set.
  - Treat as **data contract** for mocked Linux sysfs, not as standalone executable logic.

