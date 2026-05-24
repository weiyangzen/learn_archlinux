# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-virt.loongarch64.xml

Source group: `group-029714-faa47a9b12e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-virt.aarch64.xml`
- **Purpose**: Golden test fixture for libvirt domain capabilities on QEMU 8.2, `aarch64`, `kvm`, machine `virt-8.2`.
- **Important symbols/config**:
  - `vcpu max='512'`, `iothreads='yes'`.
  - OS firmware path supports `efi`; secure boot/enrolled keys both `yes|no`.
  - CPU modes: `host-passthrough` (migratable `off`), `maximum` (`on|off`), `host-model` unsupported, broad `custom` ARM model list.
  - Device matrix includes virtio/scsi/usb/sata/nvme disks, `tpm-tis`, `virtiofs`, `passt`, `pvpanic`.
  - Features: `gic` v3 supported; `genid`, `sev`, `tdx`, `sgx`, `launchSecurity` all `no`.
- **Dependencies**: Depends on libvirt domaincaps XML parser and QEMU capability mapping for ARM virt machine.
- **Integration role**: Validates ARM64 capability enumeration and feature flags in tests.
- **Risks**:
  - Large custom CPU list is easy to drift with QEMU updates.
  - Security-related flags (`secureBoot`, `launchSecurity`) can regress silently if fixture not refreshed.
- **Study notes**: Compare against other ARM fixtures for differences in graphics/channel/tpm and migration flags.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-virt.loongarch64.xml`
- **Purpose**: Fixture for LoongArch64 KVM `virt` machine capability surface in QEMU 8.2.
- **Important symbols/config**:
  - `vcpu max='256'`.
  - EFI-only firmware; secure boot and enrolled keys both only `no`.
  - CPU custom models minimal (`la132`, `la464`, `max`), `host-model` unsupported.
  - `tpm` unsupported; `crypto` backend includes `builtin` and `lkcf`.
  - `gic` unsupported.
- **Dependencies**: LoongArch capability probing and XML serialization in libvirt tests.
- **Integration role**: Ensures non-x86 architecture handling includes LoongArch-specific omissions (no TPM/GIC).
- **Risks**:
  - Sparse CPU model set can change quickly across QEMU versions.
  - Backend-specific enums (`lkcf`) are easy to miss in compatibility checks.
- **Study notes**: Contrast with ARM64 fixture to see where libvirt must branch by arch.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0.aarch64.xml`
- **Purpose**: ARM64 KVM `virt-8.2` domaincaps fixture (appears equivalent to the `-virt.aarch64` variant in provided content).
- **Important symbols/config**:
  - Same major matrix: `vcpu 512`, EFI firmware, secure boot `yes|no`, GIC v3 support.
  - Same CPU modes and large ARM custom model catalog.
  - Same device/feature coverage (`tpm-tis`, `virtiofs`, `passt`, no launch security).
- **Dependencies**: Same parser + architecture-specific test expectations.
- **Integration role**: Likely validates naming/lookup variants for ARM64 fixture files in tests.
- **Risks**:
  - Duplicate-like fixtures can diverge accidentally and cause brittle tests.
- **Study notes**: Check test callers to confirm why both filenames are needed.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0.armv7l.xml`
- **Purpose**: 32-bit ARM (`armv7l`) KVM capability fixture.
- **Important symbols/config**:
  - No explicit `vcpu max` entry.
  - Firmware enums empty; loader supported but secure mode fixed `no`.
  - CPU: `host-passthrough` + `maximum` supported; `host-model` and `custom` unsupported.
  - Devices include `spice`, `spicevmc`, `spiceport`; TPM supported (`tpm-tis`).
  - `gic` unsupported.
- **Dependencies**: ARMv7 capability code paths, especially handling of empty enums and missing vCPU max.
- **Integration role**: Exercises lower-capability ARM branch behavior and optional enum handling.
- **Risks**:
  - Empty enum nodes can break strict parsers/assumptions.
  - Missing `vcpu` max can expose defaulting bugs.
- **Study notes**: Validate consumer behavior when capability fields are structurally present but value-empty.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0.s390x.xml`
- **Purpose**: s390x KVM domaincaps fixture with extensive CPU model taxonomy.
- **Important symbols/config**:
  - `machine='s390-ccw-virtio-8.2'`, `vcpu max='248'`.
  - `host-model` supported with concrete required feature set.
  - Very large `custom` model list with many `blockers` sections.
  - Device quirks: limited video models (`virtio`, `none`), `redirdev` unsupported, panic model `s390`.
  - Features: `s390-pv supported='yes'`, `launchSecurity` supports sectype `s390-pv`; `vmcoreinfo` is `no`.
- **Dependencies**: s390 CPU model/blocker resolution and launch-security feature mapping.
- **Integration role**: Critical regression fixture for complex s390 model usability logic.
- **Risks**:
  - High maintenance burden due to large model/blocker matrix.
  - Security capability mismatches (`s390-pv`) could cause policy bugs.
- **Study notes**: Focus on relationship between `s390-pv` and `launchSecurity` sectype.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0.x86_64.xml`
- **Purpose**: x86_64 KVM i440fx (`pc-i440fx-8.2`) baseline fixture for QEMU 8.2.
- **Important symbols/config**:
  - `vcpu max='255'`, BIOS+EFI firmware, secure boot only `no`.
  - `host-model` supported (`EPYC-Rome`, vendor AMD) with required/disabled CPU flags.
  - Huge `custom` CPU model/blocker map across Intel/AMD/Hygon + canonical aliases.
  - Rich devices: IDE/FDC/SATA/NVMe, multiple video models (`qxl`, `vmvga`, etc.), TPM (`tpm-tis`,`tpm-crb`), Hyper-V panic options.
  - Features: `genid yes`, `ps2 yes`, `hyperv` feature list + defaults; launch security unsupported.
- **Dependencies**: x86 CPU compatibility logic, Hyper-V feature defaults, device-capability filtering.
- **Integration role**: Core fixture for x86 capability parsing and migration-compatibility behavior.
- **Risks**:
  - Massive CPU blocker list is prone to stale expectations.
  - Security/features interpretation can differ by machine type/version.
- **Study notes**: Treat as reference baseline when comparing 9.0 fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.0.0-q35.x86_64.xml`
- **Purpose**: x86_64 KVM Q35 (`pc-q35-9.0`) fixture for QEMU 9.0.
- **Important symbols/config**:
  - `vcpu max='4096'` (major increase from older i440fx fixture).
  - Firmware secure options expanded: `secureBoot yes|no`, `enrolledKeys yes|no`, loader `secure yes|no`.
  - CPU `host-model` still EPYC-Rome profile; large custom model/blocker matrix retained.
  - Hostdev `iommufd` explicitly `yes|no` (newer capability exposure).
  - Hyper-V features/defaults present; `launchSecurity` still `no`.
- **Dependencies**: Q35 machine-specific capability generation and iommufd exposure.
- **Integration role**: Captures 9.0-era x86/KVM changes vs 8.2 baseline.
- **Risks**:
  - High vCPU max and iommufd support can break assumptions in older test logic.
  - Firmware security enum expansion can regress downstream schema expectations.
- **Study notes**: Key diff targets: vCPU max, secure firmware enums, hostdev iommufd values.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.0.0-tcg.x86_64.xml`
- **Purpose**: x86_64 **TCG** (non-KVM) fixture, domain type `qemu`, machine `pc-i440fx-9.0`.
- **Important symbols/config**:
  - `host-passthrough` unsupported (expected for TCG).
  - `maximum` supported; `host-model` present but with very different required/disabled feature profile.
  - Custom CPU model usability heavily restricted with many blockers (notably timing/security/ISA features).
  - Device and Hyper-V sections largely similar to KVM fixture; hostdev `iommufd yes|no` exposed.
  - Firmware secure boot still only `no`.
- **Dependencies**: Domain-type-specific (`qemu` vs `kvm`) capability resolution paths.
- **Integration role**: Ensures tests distinguish accelerator-dependent capability behavior.
- **Risks**:
  - Easy to conflate KVM and TCG expectations (especially CPU modes/features).
  - Broad blocker lists can become inconsistent with QEMU TCG evolution.
- **Study notes**: Primary comparison axis is KVM vs TCG, not just version change.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.0.0.sparc.xml`
- **Purpose**: SPARC fixture for QEMU 9.0 (`machine=SS-5`), minimal-capability architecture profile.
- **Important symbols/config**:
  - `host-passthrough` supported with migratable `off`; `maximum`, `host-model`, `custom` unsupported.
  - Disk buses limited (`fdc`, `scsi`, `virtio`); video only `none`.
  - `tpm`, `redirdev`, `panic` unsupported; `vmcoreinfo` and `genid` unsupported.
  - `filesystem` only `path` (no virtiofs).
- **Dependencies**: Legacy-arch handling in domaincaps parser and feature gating.
- **Integration role**: Regression guard for low-feature architectures and unsupported capability combinations.
- **Risks**:
  - Sparse/empty enums (`pciBackend`, `rng model`) can trigger parser edge cases.
  - `domain='kvm'` on SPARC fixture may be surprising and should be interpreted strictly as fixture data.
- **Study notes**: Useful negative-case fixture for “unsupported” branches across many feature families.

