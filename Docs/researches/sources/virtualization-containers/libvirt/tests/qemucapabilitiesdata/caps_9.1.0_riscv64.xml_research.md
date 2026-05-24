# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.xml

Source group: `group-029768-3763beca7a0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.xml`

- **Purpose:** Golden capability snapshot for libvirt QEMU capability parsing/tests on `x86_64` with QEMU `v9.0.0` (`version=9000000`), covering both `kvm` and `tcg` execution types.
- **Important symbols/configuration:** Massive `<flag>` set for device, migration, memory-backend, IOMMU, crypto, display, and block/network features; dual `<hostCPU>` blocks (`type='kvm'` and `type='tcg'`); long `<cpu>` compatibility matrix with `usable='yes|no'` plus `<blocker>` reasons; extensive `<machine>` matrix across `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `x-remote`; `arch=x86_64`, `package=v9.0.0`, `microcodeVersion=43100245`; `<hypervCapabilities supported='yes'>...`.
- **Dependencies:** Tied to libvirt’s QEMU capability probe/parser logic, CPU model compatibility evaluation, machine-type handling, and Hyper-V feature mapping code in the test suite.
- **Integration role:** Regression fixture that locks expected parsing output for x86_64 feature discovery, especially CPU blockers/usability decisions and machine alias/default behavior (`pc` and `q35` aliases).
- **Risks:** Host-influenced fields (e.g., model-id `AMD Ryzen 9 3900X`, microcode value, KVM-vs-TCG differences) can make updates noisy; huge static matrix is brittle to upstream QEMU renames/additions/removals; duplicated blockers increase maintenance complexity.
- **Study notes:** Focus first on `flag` presence semantics, then CPU `usable/blocker` logic, then machine defaults/aliases. Comparing `kvm` and `tcg` sections is key to understanding why some CPU models are blocked only under one accelerator.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.xml`

- **Purpose:** Golden capability snapshot for libvirt tests on `riscv64` with QEMU `v9.1.0` (`version=9001000`), primarily for `tcg`-based capability parsing.
- **Important symbols/configuration:** `arch=riscv64`, `package=v9.1.0`, `microcodeVersion=0`; broad generic `<flag>` coverage (virtio, storage, display, migration, crypto, vhost-user, stats); only `tcg` CPU entries (e.g., `rv64`, `rva22u64`, `rva22s64`, `max`, vendor-style cores like `sifive-*`, `thead-c906`); machine list centered on `virt`, `spike` (marked `default='yes'`), and board-specific machines (`microchip-icicle-kit`, `sifive_*`, `shakti_c`).
- **Dependencies:** Used by libvirt’s architecture-specific capability parsing paths for non-x86 CPU/model and machine handling.
- **Integration role:** Validates riscv64 capability ingestion, machine metadata parsing (`maxCpus`, `defaultCPU`, `defaultRAMid`, `acpi`), and feature-flag recognition without KVM-specific host CPU blocks.
- **Risks:** Capability flags include many generic features that may not imply equal maturity/behavior on riscv64; absence of `kvm`/hostCPU matrices means less coverage of accelerator-dependent logic; default machine being `spike` can surprise consumers expecting `virt`.
- **Study notes:** Treat this as a contrast fixture to x86_64: smaller CPU compatibility logic, no blocker-heavy model table, and stronger emphasis on board/machine identity over host CPU feature negotiation.

