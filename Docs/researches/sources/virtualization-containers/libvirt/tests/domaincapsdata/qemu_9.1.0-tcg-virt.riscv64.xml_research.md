# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0-tcg-virt.riscv64.xml

Source group: `group-029715-b6e14fc18652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.0.0.x86_64.xml`
- **Purpose:** Golden test fixture for libvirt domain capabilities on `x86_64` with QEMU 9.0, `kvm`, `pc-i440fx-9.0`.
- **Important symbols/config:** `vcpu max='255'`; firmware includes `bios`/`efi` but `secureBoot=no`, `enrolledKeys=no`; host-model CPU is `EPYC-Rome` with many required mitigation/features and `xsaves` disabled; large `custom` CPU model matrix with explicit `<blockers>` per model; rich device enums (disk buses include `ide`, `sata`, `nvme`; graphics includes `spice`, `dbus`; hostdev supports `vfio` and `iommufd yes/no`); Hyper-V feature/default set present.
- **Dependencies:** QEMU capability probing schema consumed by libvirt tests; x86/KVM feature surface (CPU flags, Hyper-V, firmware loader semantics).
- **Integration role:** Baseline fixture for parser/formatter/regression tests; validates i440fx + KVM behavior and model usability/blocker logic.
- **Risks:** Very large model/blocker table is brittle to QEMU updates; fake firmware paths are intentional test data but can confuse newcomers; subtle CPU-flag changes can cause high-churn test updates.
- **Study notes:** Use this as a pre-9.1 x86 KVM reference when comparing security/firmware and CPU-model drift.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0-q35.x86_64.xml`
- **Purpose:** QEMU 9.1 `x86_64` KVM fixture for `pc-q35-9.1`.
- **Important symbols/config:** `vcpu max='4096'` (major jump vs 9.0 i440fx sample); firmware now advertises `secureBoot yes/no` and `enrolledKeys yes/no`; loader `secure yes/no`; host-model still `EPYC-Rome` but includes additional required flags like `overflow-recov`, `succor`, `flushbyasid`, `rfds-no`; broad `custom` model+blocker matrix extended with newer models/versions (e.g., `SierraForest`, extra `SapphireRapids`/`Icelake` revisions).
- **Dependencies:** Q35 machine type capabilities and QEMU 9.1 CPU model catalogue; KVM-backed x86 features.
- **Integration role:** Regression anchor for newer x86/KVM+q35 capabilities, especially secure firmware signaling and expanded CPU taxonomy.
- **Risks:** Cross-machine comparisons can be misread as pure version differences (q35 vs i440fx effects); many versioned CPU models increase maintenance burden.
- **Study notes:** High-value diff target against 9.0 i440fx for capability growth (firmware security bits, vCPU ceiling, CPU model revisions).

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0-tcg-virt.riscv64.xml`
- **Purpose:** QEMU 9.1 `riscv64` **TCG** fixture (`domain=qemu`, machine `virt`).
- **Important symbols/config:** `vcpu max='512'`; firmware only `efi`; no secure boot/enrolled keys; CPU modes: `host-passthrough=no`, `host-model=no`, `maximum=yes`, `custom=yes` with `usable='unknown'` models (`rv64*`, `rva22*`, `sifive-*`, `thead-c906`, etc.); hostdev `iommufd=no`; panic model only `pvpanic`; `genid=no`, `ps2=no`.
- **Dependencies:** Software emulation (TCG) capability set and RISC-V model exposure in QEMU.
- **Integration role:** Ensures libvirt handles non-KVM RISC-V capability shape and “unknown usability” CPU models.
- **Risks:** `usable='unknown'` semantics are easy to mishandle in higher layers; TCG-vs-KVM assumptions can break feature gating.
- **Study notes:** Good reference for architecture where host-derived CPU modes are unavailable and emulation paths dominate.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0-tcg.x86_64.xml`
- **Purpose:** QEMU 9.1 `x86_64` **TCG** fixture (`domain=qemu`, `pc-i440fx-9.1`).
- **Important symbols/config:** `host-passthrough=no`; `maximum=yes`; `host-model=yes` but with emulation-oriented required/disabled flags; huge `custom` model blocker table differs noticeably from KVM fixtures (many blockers around `tsc-deadline`, `xsavec`, mitigation flags, AMD legacy features); firmware secure boot remains `no`; `vcpu max='255'`.
- **Dependencies:** x86 TCG feature emulation and QEMU’s synthetic CPU model compatibility logic.
- **Integration role:** Critical for tests that must distinguish TCG CPU exposure from KVM exposure on same arch/version family.
- **Risks:** Easy to overfit logic to KVM fixtures and regress TCG parsing/selection; blocker lists are long and drift-prone.
- **Study notes:** Compare directly with `qemu_9.1.0-q35.x86_64.xml` to understand accelerator-driven capability divergence.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0-virt.riscv64.xml`
- **Purpose:** QEMU 9.1 `riscv64` **KVM** fixture on `virt`.
- **Important symbols/config:** `domain=kvm`; no explicit `<vcpu>` node shown; CPU modes: `host-passthrough=yes` (only `migratable=off`), `maximum=yes`, `host-model=no`, `custom=no`; firmware only `efi` with secure boot unavailable; hostdev `iommufd=no`; panic `pvpanic`; `genid=no`, `ps2=no`.
- **Dependencies:** RISC-V KVM capabilities and machine `virt` support in QEMU/libvirt probing.
- **Integration role:** Paired with RISC-V TCG fixture to test accelerator-dependent CPU mode availability on same arch/machine.
- **Risks:** Missing `<vcpu>` compared to other fixtures may surprise parsers/tests if they assume presence; limited CPU mode support requires careful UI/API fallback handling.
- **Study notes:** Key contrast: KVM enables host-passthrough while disabling custom models, opposite of TCG fixture behavior.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_9.1.0.s390x.xml`
- **Purpose:** QEMU 9.1 `s390x` KVM fixture for `s390-ccw-virtio-9.1`.
- **Important symbols/config:** `vcpu max='248'`; firmware enums mostly empty (architecture-specific); host-model `gen16a-base` with extensive required s390 feature set; `custom` mode lists many IBM generation models (`z*`, `gen15*`, `gen16*`), mostly usable; device matrix is s390-shaped (`video` only `virtio|none`, `panic model='s390'`, no TPM, channels only `pty|unix`); features include `s390-pv supported='yes'` and `launchSecurity sectype='s390-pv'`, while `vmcoreinfo/genid` are `no`.
- **Dependencies:** s390x QEMU/KVM capability schema, IBM CPU generations, protected virtualization support.
- **Integration role:** Canonical non-x86 fixture validating s390-specific launch security, CPU model handling, and reduced device surface.
- **Risks:** Architecture-specific empty enums and uncommon feature names can break generic assumptions; security feature semantics (`s390-pv`) require dedicated handling.
- **Study notes:** Use as reference for how libvirt capability XML diverges heavily across architectures, especially launch security and device support.

