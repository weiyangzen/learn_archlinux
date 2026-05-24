# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.0.0-tcg.x86_64.xml

Source group: `group-029712-680adca16be7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [qemu_8.0.0-q35.x86_64.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.0.0-q35.x86_64.xml)
- **Purpose:** Test fixture snapshot of libvirt `domainCapabilities` for QEMU 8.0.0 on `x86_64` with `kvm` + `pc-q35-8.0`.
- **Important configuration:** `vcpu max='288'`, `iothreads` enabled, BIOS+EFI supported, Secure Boot/enrolled keys both `yes|no`, `loader secure` supports `yes|no`.
- **CPU symbols:** `host-passthrough` and `maximum` are supported and migratable toggles exist; `host-model` is `EPYC-Rome` (AMD) with many required virtualization/mitigation flags; very large `custom` model matrix with `usable` + `blockers`.
- **Device/features surface:** q35-style disk buses (`fdc/scsi/virtio/usb/sata/nvme`, no `ide`), virtio variants, passt/vfio exposure, Hyper-V feature defaults present, `async-teardown` is `no`, `launchSecurity`/`sev`/`tdx`/`sgx` are `no`.
- **Dependencies:** Depends on libvirt domaincaps XML schema and QEMU capability naming; uses fake firmware paths intentionally for deterministic tests.
- **Integration role:** Baseline for parser/format/compat tests that assert q35+KVM capability exposure and CPU-model blocker logic.
- **Risks:** Extremely long CPU blocker tables are high-churn and easy to desync with upstream QEMU/libvirt feature naming.

### [qemu_8.0.0-tcg.x86_64.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.0.0-tcg.x86_64.xml)
- **Purpose:** Fixture for QEMU 8.0.0 in software emulation mode (`domain=qemu`, i.e., TCG) on `pc-i440fx-8.0`.
- **Important configuration:** `vcpu max='255'`; firmware secure options are restricted (`secureBoot=no`, `enrolledKeys=no`, loader `secure=no` only).
- **CPU symbols:** `host-passthrough` is unsupported; `maximum` supported; `host-model` has many required and disabled flags; most advanced custom models are unusable with explicit blocker lists (expected for TCG capability limits).
- **Device/features surface:** i440fx-style disk bus includes `ide`; otherwise broad device enums similar to KVM fixtures; Hyper-V defaults exist; `async-teardown` is `no`.
- **Dependencies:** Same libvirt/QEMU capability schema dependencies, but semantically tied to TCG feature availability rather than KVM acceleration.
- **Integration role:** Negative/contrast fixture ensuring tests distinguish `domain=qemu` behavior from `domain=kvm` (CPU mode support, feature availability, firmware security limits).
- **Risks:** Confusingly similar structure to KVM files can mask semantic differences unless tests assert exact fields (`domain`, CPU mode support, firmware security values).

### [qemu_8.0.0.x86_64.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.0.0.x86_64.xml)
- **Purpose:** KVM+i440fx baseline fixture for QEMU 8.0.0 on `x86_64`.
- **Important configuration:** `domain=kvm`, `machine=pc-i440fx-8.0`, `vcpu max='255'`; firmware Secure Boot/enrolled keys are `no` only.
- **CPU symbols:** `host-passthrough` and `maximum` supported; `host-model` is `EPYC-Rome` with required mitigation/virt flags including `xsaves`; large custom-model blocker table mirrors q35-era capability set.
- **Device/features surface:** Includes `ide` bus (unlike q35), broad graphics/video/hostdev/tpm/crypto enums (`lkcf` included), Hyper-V defaults with `tlbflush_direct/extended=off`, `async-teardown=no`.
- **Dependencies:** Uses fixed XML capability schema and fake firmware entries for deterministic test inputs.
- **Integration role:** Primary i440fx KVM reference for regression tests and comparison against q35 and TCG fixtures.
- **Risks:** Near-duplication with q35 fixture increases maintenance burden; subtle platform differences (`ide`, vCPU max, firmware security) are easy to regress.

### [qemu_8.1.0-q35.x86_64.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.1.0-q35.x86_64.xml)
- **Purpose:** Updated q35 KVM fixture for QEMU 8.1.0 capability evolution checks.
- **Important configuration:** `machine=pc-q35-8.1`, `vcpu max='1024'` (major increase), secure firmware options remain `yes|no`.
- **CPU symbols:** `host-model` still `EPYC-Rome` but changes include new required flags (`lfence-always-serializing`, `null-sel-clr-base`) and explicit `xsaves` disable; custom list adds newer generations (for example `EPYC-Genoa`, `GraniteRapids`, newer `SapphireRapids` variants) with blocker metadata.
- **Device/features surface:** q35 disk buses (no `ide`), crypto backend list drops `lkcf` (only `builtin` shown), `async-teardown` flips to `yes`, Hyper-V defaults change (`tlbflush_direct=on`, `tlbflush_extended=on`).
- **Dependencies:** Encodes QEMU 8.1/libvirt naming and defaults; still uses schema-stable fake firmware paths.
- **Integration role:** Version-to-version regression anchor to verify libvirt correctly tracks capability deltas from 8.0 to 8.1.
- **Risks:** High risk of fragile tests if assertions are overly strict on large blocker lists; meaningful semantic changes (`vcpu`, teardown, Hyper-V defaults, crypto backend set) should be asserted explicitly in focused tests.

**Study notes across this group**
- **Key contrasts to track:** `kvm` vs `qemu` domain behavior, q35 vs i440fx bus differences (`ide`), and 8.0 vs 8.1 semantic deltas (`vcpu`, `async-teardown`, Hyper-V tlbflush defaults, CPU feature policy shifts).
- **Practical reading strategy:** Treat long `custom` CPU model sections as data tables; focus first on `host-model`, mode support flags, and a few sentinel models/blockers that represent version/platform changes.

