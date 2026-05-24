# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu40/topology/physical_package_id

Source group: `group-031885-9aaea00003da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu40/topology/core_id`

- **Purpose**: Sysfs fixture value for logical CPU `40`’s core index in `linux-test3`; content is `4`.
- **Important symbols/configuration**:
  - Read by `virHostCPUGetCore()` in `src/util/virhostcpu.c` from `.../topology/core_id`.
  - Test harness remaps `/sys/devices/system` to this fixture tree via `virFileWrapperAddPrefix()` in `tests/virhostcputest.c`.
- **Dependencies**:
  - Paired with `physical_package_id` (socket) and `online` for full topology parsing.
  - Participates in node/socket/core/thread derivation in host CPU parsing logic.
- **Integration role**:
  - Contributes to computed host topology used in expected-output comparisons for `virhostcputest`.
  - In this dataset pattern, `cpu40` maps to socket `0`, core `4` (consistent with repeated SMT-like numbering across CPUs 0–47).
- **Risks**:
  - If missing, libvirt falls back core to `0`, which can silently flatten topology.
  - Non-numeric/invalid content can fail parsing and break topology-based tests.
- **Study notes**:
  - Compare against neighboring CPUs (`cpu16`/`cpu40`) to understand sibling/core repetition behavior in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu40/topology/physical_package_id`

- **Purpose**: Sysfs fixture value for logical CPU `40`’s socket/package id; content is `0`.
- **Important symbols/configuration**:
  - Read by `virHostCPUGetSocket()` in `src/util/virhostcpu.c` from `.../topology/physical_package_id`.
  - Same sysfs-prefix redirection path in `tests/virhostcputest.c`.
- **Dependencies**:
  - Interpreted together with `core_id` and CPU online/present maps during topology assembly.
  - Socket IDs are normalized/mapped while parsing nodes.
- **Integration role**:
  - Places `cpu40` into socket `0`, affecting socket count and CPU grouping in generated node info/capabilities.
  - Helps validate multi-socket layout encoded by `linux-test3` (package IDs cycling across 0/3/2/1 by CPU index).
- **Risks**:
  - Missing file defaults to socket `0`; negative values are also coerced to `0`, which may mask fixture mistakes.
  - Incorrect package id can skew socket/core/thread ratios and expected test outputs.
- **Study notes**:
  - Useful anchor for understanding how libvirt tolerates incomplete kernel topology files while still producing deterministic test results.

