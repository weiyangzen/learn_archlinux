# Research: sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-testbloat.service

Source group: `group-008994-f23996ef9256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `TEST-55-OOMD-testbloat.service`

- **Purpose**: Generates **high memory pressure** workload for OOMD integration testing.
- **Important symbols/config**:
  - `MemoryHigh=3M`: very low high-memory threshold, forcing heavy reclaim/throttling.
  - `Slice=TEST-55-OOMD-workload.slice`: places workload in dedicated test slice.
  - `ExecStart=stress-ng --timeout 3m --vm 10 --vm-bytes 200M --vm-keep --vm-method=lfsr32`: sustained synthetic VM pressure.
  - Comment explains pinning `--vm-method=lfsr32` to avoid AVX-512 clone dispatch/SIGILL on unsupported CPUs.
- **Dependencies**:
  - Requires `stress-ng` binary in test environment.
  - Relies on cgroup memory controller behavior (`MemoryHigh`) and the referenced slice unit.
- **Integration role**: Likely the “worst offender” process in `TEST-55-OOMD`, used to validate pressure handling/kill selection.
- **Risks**:
  - Test outcome depends on kernel/cgroup memory behavior and host performance.
  - Missing `stress-ng` or differing stress-ng behavior can invalidate test.
- **Study notes**: Compare against `testmunch` (higher `MemoryHigh`) to understand pressure-tier behavior under same stress profile.

## `TEST-55-OOMD-testchill.service`

- **Purpose**: Baseline/no-pressure service in the same slice for contrast.
- **Important symbols/config**:
  - `MemoryHigh=3M`
  - `Slice=TEST-55-OOMD-workload.slice`
  - `ExecStart=sleep infinity`: idle long-running process with minimal memory activity.
- **Dependencies**:
  - Standard `sleep` utility.
  - Shared slice unit for accounting context.
- **Integration role**: Control member of the workload slice, useful for distinguishing idle vs pressure-generating units during OOMD decisions.
- **Risks**:
  - Very low `MemoryHigh` is unlikely to matter here, but idle baseline assumptions could shift if service gains memory unexpectedly.
- **Study notes**: Useful reference when interpreting why some units are acted on and others are not.

## `TEST-55-OOMD-testmunch.service`

- **Purpose**: Generates **moderate memory pressure** workload.
- **Important symbols/config**:
  - `MemoryHigh=12M`: less strict than `testbloat`, enabling comparative pressure levels.
  - `Slice=TEST-55-OOMD-workload.slice`
  - Same `stress-ng` command and `lfsr32` portability pinning as `testbloat`.
- **Dependencies**:
  - `stress-ng`
  - cgroup memory controller + test slice.
- **Integration role**: Intermediate pressure actor; likely used to test ranking/prioritization between multiple stressed units.
- **Risks**:
  - Sensitive to host memory/reclaim characteristics; relative pressure may vary across environments.
- **Study notes**: Pairwise analysis with `testbloat` highlights impact of different `MemoryHigh` values with identical alloc/load pattern.

## `TEST-55-OOMD-workload.slice`

- **Purpose**: Shared slice boundary for OOMD test services and accounting.
- **Important symbols/config**:
  - `MemoryAccounting=true`
  - `IOAccounting=true`
  - `TasksAccounting=true`
- **Dependencies**:
  - systemd slice/cgroup hierarchy support with accounting enabled.
- **Integration role**: Common container for `testbloat`, `testmunch`, and `testchill`; centralizes resource accounting and isolates test workload scope.
- **Risks**:
  - If accounting features are unavailable/disabled in environment, observability and test assertions may degrade.
- **Study notes**: This unit is foundational for attributing pressure and resource metrics per test workload cohort.

