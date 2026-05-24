# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-tcg.x86_64+amdsev.xml

Source group: `group-029716-3a94a51120ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0.x86_64.xml`

- **Purpose**: Test fixture for libvirt domain capabilities on `qemu-system-x86_64` with `kvm` + `pc-i440fx-9.1`.
- **Important configuration**: `vcpu max=255`; BIOS+EFI allowed; secure firmware mode effectively off (`secureBoot=no`, loader `secure=no`); host-model is `EPYC-Rome` with many required mitigations and `xsaves` explicitly disabled.
- **Dependencies reflected**: KVM accel, x86 CPU model database, machine type `i440fx`, device backends (`vfio`, `virtiofs`, `passt`, `lkcf`), Hyper-V feature exposure.
- **Integration role**: Baseline x86/KVM capability snapshot used by libvirt tests to validate XML parsing/formatting and feature gating behavior.
- **Risks**: Very large `<cpu><mode name='custom'>` matrix is brittle; small upstream CPU-feature changes can cause high-churn diffs and test breakage.
- **Study notes**: Good reference for “non-SEV, i440fx-era” expectations and for blocker semantics (`usable=no` + explicit missing features).

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-hvf.aarch64+hvf.xml`

- **Purpose**: Fixture for `aarch64` on `hvf` accelerator (`virt-9.2`), representing macOS/Hypervisor.framework-style capability surface.
- **Important configuration**: `vcpu max=512`; EFI-only firmware; `host-passthrough` migratable only `off`; `host-model` unsupported; custom CPU models marked `usable='unknown'`.
- **Dependencies reflected**: HVF backend constraints, ARM machine model `virt-9.2`, reduced device matrix (no `redirdev`, no `virtiofs`, no `vfio` backend enum values).
- **Integration role**: Cross-architecture/cross-accelerator regression target ensuring libvirt handles partial/unknown capability spaces.
- **Risks**: Many `unknown` CPU usability states can hide real compatibility assumptions if tests overfit to yes/no-only logic.
- **Study notes**: Key contrast case versus KVM x86 files: weaker hostdev/TPM/channel options, no `genid`, no async teardown, no confidential-compute features.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-q35.x86_64+amdsev.xml`

- **Purpose**: KVM+x86 `q35` fixture with AMD SEV/SNP enabled.
- **Important configuration**: `vcpu max=4096`; firmware secure options include `yes/no`; host-model `EPYC-Genoa`; `<sev supported='yes'>` includes `cbitpos`, `reducedPhysBits`, guest limits, `cpu0Id`; `<launchSecurity>` supports `sev` and `sev-snp`.
- **Dependencies reflected**: QEMU/host support for SEV and SNP, KVM, q35 machine model, AMD CPU/security feature set, Hyper-V exposure.
- **Integration role**: Primary confidential-computing test artifact for libvirt domaincaps and launch-security capability plumbing.
- **Risks**: SEV numeric fields and `cpu0Id` are environment-sensitive; fixture drift is likely across host/QEMU updates.
- **Study notes**: Compare directly with non-SEV q35 fixture to isolate launch-security deltas from general device/cpu capability changes.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-q35.x86_64.xml`

- **Purpose**: KVM+x86 `q35` fixture without SEV support.
- **Important configuration**: Same broad q35 surface (`vcpu max=4096`, rich device enums), but host-model is `EPYC-Rome`; `<sev supported='no'>`; `<launchSecurity supported='no'>`; `xsaves` disabled in host-model.
- **Dependencies reflected**: KVM + q35 + x86 CPU model database and feature blockers; supports vfio/iommufd/virtiofs/passt/lkcf paths.
- **Integration role**: Acts as “standard q35 KVM” control sample against SEV-enabled variant.
- **Risks**: Massive custom CPU list duplicates patterns across fixtures; keeping model usability/blockers consistent across files is error-prone.
- **Study notes**: Use as baseline when validating that SEV-related test failures are not caused by unrelated q35 or device-capability regressions.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.2.0-tcg.x86_64+amdsev.xml`

- **Purpose**: x86 capability fixture for `domain='qemu'` (TCG emulation) with SEV/SNP fields present.
- **Important configuration**: `host-passthrough` unsupported; `maximum` supported; host-model `EPYC` with many required/disabled synthetic features; SEV + launchSecurity (`sev`, `sev-snp`) reported; `vcpu max=255`, `pc-i440fx-9.2`.
- **Dependencies reflected**: TCG backend behavior (no host passthrough), i440fx machine type, broad emulated CPU model catalog, confidential-compute capability reporting.
- **Integration role**: Edge-case fixture for accelerator-specific logic: verifies libvirt correctly handles “TCG + complex CPU matrix + SEV metadata” combinations.
- **Risks**: Capability combinations may look counterintuitive; tests must validate parsing/policy logic, not assume real-world deployability.
- **Study notes**: Best file for understanding how libvirt distinguishes accelerator constraints (`kvm` vs `qemu/tcg`) while still carrying shared domaincaps structures.

