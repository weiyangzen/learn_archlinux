# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0.x86_64+amdsev.xml

Source group: `group-029717-8166c23a6c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-tcg.x86_64.xml`
- **Purpose**: Test fixture for QEMU 9.2 `x86_64` **TCG** (software emulation) domain capabilities (`domain=qemu`, not `kvm`).
- **Important symbols/config**
  - `host-passthrough` is `supported='no'`; `host-model` exists but reflects emulated baseline constraints.
  - Very large `cpu/mode[@name='custom']` matrix with many `usable='no'` models and explicit `blockers` features.
  - `sev/tdx/sgx` all unsupported; `launchSecurity` unsupported.
  - Rich device enums (disk buses, graphics backends, TPM models, console types, `hostdev` + `iommufd`).
- **Dependencies / integration role**
  - Depends on libvirt domaincaps XML schema and QEMU capability probing format.
  - Used by tests to validate parsing and policy decisions when acceleration is absent (TCG path).
- **Risks**
  - High churn risk: massive CPU model/blocker list is version-sensitive and easy to drift.
  - Fake firmware paths are intentional test data; production assumptions must not reuse them.
- **Study notes**
  - Treat this as the “lowest capability / emulation-heavy” x86 baseline fixture.
  - Compare against `qemu_9.2.0.x86_64.xml` to isolate KVM-vs-TCG behavior.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0.s390x.xml`
- **Purpose**: Test fixture for QEMU 9.2 `s390x` with `domain=kvm`, machine `s390-ccw-virtio-9.2`.
- **Important symbols/config**
  - `host-passthrough` supported (migratable `off` only).
  - `host-model` is `gen16a-base` with many required IBM Z features (`msa*`, `zpci`, `nnpa`, etc.).
  - `s390-pv supported='yes'` and `launchSecurity` supports `sectype=s390-pv`.
  - Platform-specific device profile: no TPM, no PS/2, panic model `s390`, simpler channel/console sets.
- **Dependencies / integration role**
  - Exercises architecture-specific capability handling for s390x in domaincaps parsing and feature gating.
  - Validates launch-security mapping for IBM Secure Execution style flows.
- **Risks**
  - Dense feature names are architecture-specific and easy to mis-handle in generic x86-oriented logic.
  - `firmware` enums are empty here; code assuming x86 firmware choices can regress.
- **Study notes**
  - This file is the key non-x86 contrast case for capability normalization across architectures.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0.x86_64+amdsev.xml`
- **Purpose**: Test fixture for QEMU 9.2 `x86_64` KVM with **AMD SEV enabled** capability surface.
- **Important symbols/config**
  - `features/sev supported='yes'` with `cbitpos`, `reducedPhysBits`, `maxGuests`, `maxESGuests`, `cpu0Id`.
  - `launchSecurity supported='yes'` with `sectype` values `sev` and `sev-snp`.
  - `host-model` is newer AMD (`EPYC-Genoa`), with security/mitigation feature requirements.
  - `host-passthrough` and `maximum` both support migratable `on/off`.
- **Dependencies / integration role**
  - Validates libvirt handling of confidential-computing capability exposure and launch security options.
  - Companion to non-SEV x86 fixture for testing conditional feature presentation.
- **Risks**
  - Confidential-computing fields are security-critical; parser mistakes can misreport host support.
  - CPU `blockers` differ significantly from non-SEV fixture, so simplistic model-availability assumptions may fail.
- **Study notes**
  - Primary reference for SEV/SNP-related domaincaps parsing and UI/API gating tests.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0.x86_64.xml`
- **Purpose**: Baseline QEMU 9.2 `x86_64` KVM domain capabilities fixture (non-SEV case).
- **Important symbols/config**
  - `host-passthrough` supported, migratable `on/off`.
  - `host-model` set to `EPYC-Rome`; includes required AMD/KVM mitigation features and explicitly disabled `xsaves`.
  - Extensive custom CPU model compatibility table with `usable` and `blockers` entries (Intel/AMD/Hygon/legacy).
  - `sev='no'`, `launchSecurity='no'`; hyperv features enabled with defaults (spinlocks, stimer/tlbflush direct, vendor_id).
- **Dependencies / integration role**
  - Core fixture for x86 KVM capability parsing in libvirt tests.
  - Acts as comparison anchor versus `+amdsev` and `-tcg` variants.
- **Risks**
  - Very long blocker lists can hide subtle regressions when QEMU/libvirt CPU feature names evolve.
  - Architecture-agnostic code may incorrectly assume launch security availability from x86 alone.
- **Study notes**
  - Use this as the “standard KVM x86_64” control case; diff against `+amdsev` for confidential-computing deltas and against `-tcg` for acceleration deltas.

