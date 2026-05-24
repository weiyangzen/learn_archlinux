# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-virt.aarch64.xml

Source group: `group-029710-1b78afcc4097`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-tcg.x86_64.xml`
- **Purpose:** Test fixture for libvirt domain capabilities when using QEMU 11.0.0 in **TCG** mode on x86_64 (`domain=qemu`, not KVM).
- **Important symbols/config:** `host-passthrough` is unsupported, `host-model` is `EPYC` (AMD) with many required/disabled CPU flags, BIOS+EFI loaders are present, `varstore` is unsupported, huge `custom` CPU model/blocker matrix.
- **Dependencies:** Libvirt domaincaps XML schema/parser and QEMU capability probing format for x86/TCG.
- **Integration role:** Regression baseline to ensure libvirt correctly interprets non-KVM capability differences (CPU mode availability, firmware/security limits, device matrices).
- **Risks:** Extremely long CPU model/blocker list is brittle to QEMU updates; easy to break tests with minor capability churn.
- **Study notes:** Compare directly with KVM x86_64 fixture to isolate TCG-specific deltas (`host-passthrough`, SGX/TDX availability behavior, CPU blockers).

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-virt.aarch64.xml`
- **Purpose:** AArch64 KVM `virt-11.0` capability fixture for QEMU 11.0.0.
- **Important symbols/config:** `vcpu max=512`; EFI-only firmware with `secureBoot`/`enrolledKeys` yes/no; `host-passthrough` supported (`migratable=off`), no `host-model`, many `custom` ARM models with `usable=unknown`; GIC supported (version 2).
- **Dependencies:** Libvirt ARM domaincaps handling, QEMU aarch64 `virt` machine capability surface.
- **Integration role:** Validates ARM/KVM parsing paths (firmware, GIC, device availability, ARM CPU model list semantics).
- **Risks:** `usable=unknown` model statuses may be misinterpreted; ARM capability semantics differ from x86 and can cause cross-arch assumption bugs.
- **Study notes:** Device/profile is narrower than x86 (for example TPM model only `tpm-tis`, panic only `pvpanic`, no launchSecurity).

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0.aarch64.xml`
- **Purpose:** Second aarch64 KVM fixture for QEMU 11.0.0; content matches the `-virt.aarch64` variant.
- **Important symbols/config:** Same core values as above: `virt-11.0`, EFI-only, GIC v2, `host-model` unsupported, `custom` ARM models as `usable=unknown`.
- **Dependencies:** Same as `qemu_11.0.0-virt.aarch64.xml`.
- **Integration role:** Likely coverage for filename/selection path variants in test harness while preserving identical capabilities.
- **Risks:** Duplicate fixture content can drift unintentionally if only one file is updated.
- **Study notes:** Treat as paired fixtures; add/update checks should verify intentional parity.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0.s390x.xml`
- **Purpose:** s390x KVM capability fixture for QEMU 11.0.0 (`s390-ccw-virtio-11.0` machine).
- **Important symbols/config:** `host-model` is `gen17a-base` with extensive required s390 feature set; `custom` includes IBM gen* and legacy z* models with blockers (often `csske`); `s390-pv` and launch security `sectype=s390-pv` are supported.
- **Dependencies:** Libvirt s390 capability parsing and QEMU s390 machine/CPU model semantics.
- **Integration role:** Guards architecture-specific logic (CPU model translation/blockers, s390 PV support, s390 device/panic/channel differences).
- **Risks:** Very large legacy model table can become stale; architecture-specific flags are easy to regress if generalized code assumes x86-like behavior.
- **Study notes:** Key contrasts vs x86/aarch64: `tpm` unsupported, `vmcoreinfo`/`genid` unsupported, panic model is `s390`.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0.x86_64+sgx.xml`
- **Purpose:** x86_64 KVM fixture variant with explicit **SGX support enabled**.
- **Important symbols/config:** Same broad x86_64 KVM matrix as baseline, but `<sgx supported='yes'>` includes `sgx1=yes`, `sgx2=no`, `flc=no`, total EPC section size and per-node sections; `tdx` and launchSecurity `sectype=tdx` also present.
- **Dependencies:** Libvirt SGX capability parsing/validation plus standard x86 domaincaps parsing.
- **Integration role:** Regression target for SGX-aware codepaths (feature detection, EPC section parsing, NUMA section mapping).
- **Risks:** SGX numeric fields (`section_size`, per-node `sections`) are sensitive to parser/units mistakes; easy mismatch with non-SGX baseline.
- **Study notes:** Best diff target is `qemu_11.0.0.x86_64.xml` to isolate SGX-specific behavior.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0.x86_64.xml`
- **Purpose:** Primary x86_64 KVM capability fixture for QEMU 11.0.0.
- **Important symbols/config:** `host-passthrough`/`maximum` supported, `host-model=EPYC-Turin` with explicit required and disabled flags (`pcid`, `rdseed`, `la57` disabled), very large `custom` CPU model/blocker matrix, BIOS+EFI loaders, `tdx supported=yes`, `sgx supported=no`.
- **Dependencies:** Libvirt x86 domaincaps parser and QEMU x86 capability output conventions.
- **Integration role:** Baseline for x86 KVM feature negotiation and CPU model usability/blocker logic across many Intel/AMD generations.
- **Risks:** High maintenance overhead from huge blocker lists; subtle CPU-flag shifts in QEMU can trigger broad fixture churn.
- **Study notes:** Use this as the canonical non-SGX x86_64 reference; compare against `+sgx` and `-tcg` variants for focused behavior changes.

