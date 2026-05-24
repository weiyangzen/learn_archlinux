# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.xml

Source group: `group-029761-b2cb7af47be1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.xml`

### Purpose
Golden capability snapshot for libvirt’s QEMU capability test suite, representing QEMU `v7.2.0` on `x86_64` with both `hvf` and `tcg` accelerator views. It is test data, not runtime configuration.

### Important symbols / configuration
- Root: `<qemuCaps>`.
- Binary/version identity:
  - `<emulator>/usr/bin/qemu-system-x86_64</emulator>`
  - `<version>7002000</version>`, `<package>v7.2.0</package>`, `<arch>x86_64</arch>`.
- Determinism fields: `<qemuctime>0</qemuctime>`, `<selfctime>0</selfctime>`, `<selfvers>0</selfvers>` (stable fixture behavior).
- Global feature flags (`<flag name='...'>`): very broad device and subsystem support set (storage, net, graphics, TPM, IOMMU, migration, memory backends, confidential guest hooks, dirty-rate APIs, etc.), plus `hvf` and `tcg`.
- CPU capability matrices:
  - `<hostCPU type='hvf' ...>` and `<hostCPU type='tcg' ...>` with large per-feature properties.
  - Many `<cpu type='...'>` model entries with `usable='yes|no'`; unsupported models include explicit `<blocker>` feature names.
- Machine types for both accelerators:
  - Large catalog of `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, with defaults and aliases (`pc`, `q35`), CPU hotplug limits, and max CPU counts.

### Dependencies
- Depends on QEMU capability probing output schema expected by libvirt tests.
- Encodes accelerator-specific behavior (`hvf` vs `tcg`) and host-CPU-feature exposure.

### Integration role
Acts as a regression oracle for parser/normalization logic in libvirt QEMU capability tests. Changes in parsing, feature naming, machine catalogs, or CPU compatibility logic should be caught by diffs against this fixture.

### Risks
- High staleness risk when QEMU feature sets evolve.
- Platform-specific expectations (HVF + AMD host traits) can be brittle across environments.
- Very large, repetitive blocker lists increase maintenance noise and review difficulty.
- Misreading `usable='no'` as a bug: often intentional due to missing blocker features.

### Study notes
- Read it in layers: global flags -> hostCPU properties -> per-model usability/blockers -> machine list.
- `blocker` entries are key to understanding why a CPU model is unavailable.
- Compare `hvf` vs `tcg` sections to see accelerator-induced feature deltas and test expectations.

