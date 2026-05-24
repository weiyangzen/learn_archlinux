# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/online

Source group: `group-032112-3753d2e0520e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu47/online`

- **Purpose**
  - Test-fixture copy of Linux sysfs `.../cpu/cpu47/online` for `linux-test8` host CPU data.
  - Encodes whether logical CPU 47 is online.

- **Observed content**
  - Single value: `1` (CPU 47 marked online).

- **Important symbols / configuration**
  - Path shape is significant: `cpu/cpu<id>/online`.
  - Value domain expected by libvirt reader is integer-like (`0`/`1`); this fixture uses `1`.

- **Dependencies**
  - Consumed by libvirt host CPU code via `virHostCPUGetOnline()` in `src/util/virhostcpu.c`, which reads `"%s/cpu/cpu%u/online"` using `virFileReadValueUint`.
  - Indirectly tied to test sysfs root remapping used by `tests/virhostcputest.c` (`linux-test8` dataset).
  - Must stay coherent with sibling fixture files:
    - `cpu/online` (here: `0-63`)
    - `cpu/present` (here: `0-63`)
    - `cpu47/topology/*` (placement/topology metadata)

- **Integration role**
  - Provides per-CPU hotplug state in the mocked sysfs tree.
  - Supports validation paths where code checks specific CPU online status, complementing global bitmap-based online map checks.

- **Risks**
  - **Fixture inconsistency risk**: if this file is `0` while `cpu/online` still includes `47`, tests can model contradictory state.
  - **Parsing sensitivity**: malformed/non-numeric content would fail integer parsing in `virFileReadValueUint`.
  - **Coverage gap risk**: this file alone does not validate behavior; correctness depends on coordinated values across the whole `linux-test8` tree.

- **Study notes**
  - In Linux sysfs semantics, `cpu0` may omit `online`; non-boot CPUs typically expose it. This fixture explicitly includes CPU 47’s file, enabling deterministic per-CPU online-state tests.
  - For research follow-up, inspect callers that use per-CPU online checks versus bitmap checks to understand when this specific file matters versus `cpu/online`.

