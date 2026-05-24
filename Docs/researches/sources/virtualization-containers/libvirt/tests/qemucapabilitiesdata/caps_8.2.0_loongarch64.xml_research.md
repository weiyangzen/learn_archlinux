# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.xml

Source group: `group-029765-6cd7cc8ba59a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `caps_8.1.0_x86_64.xml`
- **Purpose**: Golden test fixture for libvirt’s QEMU capability probing on `x86_64` with QEMU `v8.1.0`; used to validate parser behavior and feature gating logic.
- **Important symbols/config**:
  - Large `<flag>` surface covering accel/display/device/migration/storage/security features (`kvm`, `tcg`, `virtio-*`, `intel-iommu.*`, `amd-iommu.*`, `confidential-guest-support`, `query-*`).
  - Dual capability views: `<hostCPU type='kvm' model='base' migratability='yes'>` and `<hostCPU type='tcg' model='base' migratability='yes'>`.
  - Extensive `<cpu>` model matrix with `usable='yes|no'` and `<blocker>` reasons (critical for compatibility fallback tests).
  - Broad machine matrix (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `x-remote`) with max CPU limits and ACPI/NUMA metadata.
  - `<hypervCapabilities>` block (spinlocks/stimer/tlbflush/vendor_id etc.) for Hyper-V enlightenment mapping.
- **Dependencies**: Tied to libvirt QEMU caps XML schema and test assertions expecting exact flags/model blockers/machine attributes.
- **Integration role**: Acts as a regression anchor when libvirt updates capability parsing, CPU model selection, migratability checks, and machine-type compatibility logic.
- **Risks**:
  - Very brittle to upstream QEMU feature churn (new/renamed flags, reordered/changed blocker sets).
  - Mixed AMD host data with many Intel-model blockers can hide architecture-specific assumptions in tests.
  - Duplicate blockers in some models indicate parser/output quirks that tests may inadvertently encode.
- **Study notes**:
  - Treat as a “compatibility truth table,” not a runtime config.
  - Focus on `usable=no + blocker` patterns to understand libvirt’s CPU admission rules.
  - Compare KVM vs TCG hostCPU deltas to see acceleration-dependent behavior.

## `caps_8.2.0_aarch64.xml`
- **Purpose**: Capability snapshot fixture for `aarch64` on QEMU `v8.2.0`, validating ARM64 parsing paths.
- **Important symbols/config**:
  - Flags include ARM-relevant items (`machine.virt.iommu`, `machine.virt.ras`, `pl011`, GIC support) plus generic virtio/storage/migration flags.
  - KVM host CPU block: `<hostCPU type='kvm' model='host' migratability='no'>` with most SVE widths disabled and `pmu`/`kvm-steal-time` enabled.
  - TCG host CPU block: `<hostCPU type='tcg' model='max' migratability='no'>` with SVE widths enabled and pointer-auth (`pauth`) enabled.
  - Very large ARM board catalog in `<machine>` for both `kvm` and `tcg`, with `virt-*` versioned machines plus many SoC/BMC boards.
  - Explicit `<gic>` entries: v3 (`kernel=yes`, `emulated=yes`) and v2 (`kernel=no`, `emulated=yes`).
- **Dependencies**: Consumed by ARM-capability tests that validate machine discovery, CPU model inventory, and accelerator-specific feature exposure.
- **Integration role**: Ensures libvirt correctly differentiates ARM KVM/TCG semantics, especially SVE/CPU model handling and GIC capability reporting.
- **Risks**:
  - Massive machine list is high-maintenance; stale snapshots can cause noisy diffs after QEMU bumps.
  - `migratability='no'` for both hostCPU modes may impact tests expecting migration-safe host passthrough.
  - Presence of broadly named flags (e.g., confidential guest support) requires careful arch-specific interpretation.
- **Study notes**:
  - Key contrast is KVM-host realism vs TCG-max synthetic feature set.
  - Track `virt-*` evolution and GIC kernel/emulated combinations for ARM boot/migration logic.

## `caps_8.2.0_armv7l.xml`
- **Purpose**: 32-bit ARM (`armv7l`) capability fixture for QEMU `8.2.0` (Fedora package build), used for non-KVM/TCG-centric parsing tests.
- **Important symbols/config**:
  - No `kvm` flag; capabilities are effectively TCG-oriented.
  - Rich generic device/virtio/migration flag set despite 32-bit ARM context.
  - CPU inventory is only `<cpu type='tcg'>` (ARM cores and microcontroller-class models).
  - Large ARM machine catalog similar to aarch64 but constrained to TCG entries.
  - GIC entries both emulated only: v3 kernel `no`, v2 kernel `no`.
  - Metadata differs from other fixtures: `package='qemu-8.2.0-7.fc39'`, `microcodeVersion=0`.
- **Dependencies**: Test logic for ARMv7 parser branches, machine/CPU enumeration, and flag handling without hardware acceleration assumptions.
- **Integration role**: Guards libvirt behavior on legacy/embedded ARM targets and pure emulation setups.
- **Risks**:
  - Generic flag carryover can overstate practical armv7 capability and mask arch constraints.
  - `microcodeVersion=0` and distro package naming can trip tests that assume upstream-style metadata.
  - Missing KVM path coverage in this fixture by design.
- **Study notes**:
  - Use alongside aarch64 fixture to isolate 32-bit vs 64-bit ARM capability handling.
  - Pay attention to emulation-only GIC reporting and absent hostCPU KVM blocks.

## `caps_8.2.0_loongarch64.xml`
- **Purpose**: LoongArch64 capability fixture for QEMU `v8.2.0`, validating newer-arch support in libvirt capability parsing.
- **Important symbols/config**:
  - Includes both `kvm` and `tcg` flags, with compact CPU set (`la132`, `la464`, `max`) for each accel type.
  - Minimal machine set: `virt` (default, NUMA+ACPI enabled, `maxCpus=256`) and `x-remote`.
  - TCG hostCPU exposes LoongArch SIMD extensions via properties `lsx` and `lasx`.
  - Feature flags still include broad generic virtio/storage/network/migration capabilities.
- **Dependencies**: LoongArch-specific tests in libvirt expecting this reduced CPU/machine surface and specific feature bits.
- **Integration role**: Provides baseline coverage for an emerging architecture with simpler model topology than x86/ARM fixtures.
- **Risks**:
  - Smaller matrix means less implicit coverage; regressions can slip if tests overfit to minimal cases.
  - Fast-moving upstream support for LoongArch may quickly invalidate fixture assumptions.
- **Study notes**:
  - Good file for understanding libvirt’s architecture-agnostic parsing core because the dataset is comparatively small.
  - Track `la464` defaulting and `lsx/lasx` exposure as likely compatibility pivots.

