# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-tcg.x86_64+inteltdx.xml

Source group: `group-029706-73f0ac0ef294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-q35.x86_64.xml`

- **Purpose:** Golden test fixture for libvirt domain capabilities on `qemu-system-x86_64` with `domain=kvm` and `machine=pc-q35-10.1`.
- **Important symbols/configuration:** `vcpu max='4096'`, `iothreads=yes`, firmware supports `bios/efi`, secure boot toggles `yes/no`, `varstore=yes`, host CPU modes include `host-passthrough`, `maximum`, `host-model` (`EPYC-Rome`, `AMD`) plus very large `custom` model matrix with `usable` and `blockers`.
- **CPU detail signal:** Host model requires many AMD/KVM features and explicitly disables `xsaves`; custom model list encodes compatibility gaps across Intel/AMD/Hygon/Zhaoxin generations.
- **Device capability profile:** Richer desktop/remoting stack (`sdl`, `spice`, `egl-headless`, `spicevmc`, `qemu-vdagent`), `redirdev` enabled, broader crypto backend options (`builtin`, `lkcf`).
- **Feature flags:** `tdx supported='yes'`, `launchSecurity sectype=tdx`, `sev/sgx=no`, Hyper-V feature defaults included.
- **Dependencies:** Consumed by libvirt test code that parses/normalizes domaincaps XML and compares exact capability surfaces; tied to QEMU version/machine type assumptions.
- **Integration role:** Baseline for KVM+Q35 capability regression tests, especially CPU model usability/blocker logic and device/firmware feature exposure.
- **Risks:** Extremely large CPU table is brittle/noisy in diffs; fake firmware paths are placeholders (not runtime-valid); easy to misread `launchSecurity tdx` vs other confidential-compute flags.

## FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-tcg.x86_64+inteltdx.xml`

- **Purpose:** Golden fixture for TCG (`domain=qemu`, no KVM accel) on `pc-i440fx-10.1`, with Intel TDX-related build/options reflected.
- **Important symbols/configuration:** `vcpu max='255'`, `host-passthrough supported='no'`, `maximum=yes`, `host-model=EPYC` with many required/disabled features, `varstore=no`, secure firmware options only `no`.
- **CPU matrix behavior:** Broad custom model table mostly blocked by missing advanced features under TCG; blocker sets prominently include `tsc-deadline`, `xsavec/xsaves`, `spec-ctrl`, AVX-512 families.
- **Device capability profile:** More constrained UI/channel stack than full TCG file: graphics only `vnc/rdp/dbus`, no `spice/sdl/egl-headless`; `redirdev=no`; channel only `pty/unix`; crypto backend only `builtin`.
- **Feature flags:** `tdx supported='no'` but `launchSecurity` still lists `sectype=tdx`; `sgx supported='yes'` with FLC/SGX1/SGX2 and NUMA section sizes; Hyper-V includes `evmcs`.
- **Dependencies:** Same libvirt domaincaps parsing/regression harness; depends on compile/runtime capability exposure from this specific QEMU/TCG configuration.
- **Integration role:** Validates libvirt behavior for non-KVM capability surfaces and SGX-present environments, including how launch security enums are advertised.
- **Risks:** Potential confusion from `launchSecurity tdx` while `features/tdx=no`; SGX section sizing is environment-sensitive metadata that can drift; reduced device set can break tests expecting spice/redirdev paths.

## FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0-tcg.x86_64.xml`

- **Purpose:** Baseline TCG fixture for `domain=qemu` on `pc-i440fx-10.1` without the SGX-rich `+inteltdx` profile.
- **Important symbols/configuration:** Same core TCG limits as above (`vcpu max=255`, no host-passthrough, `host-model=EPYC`, `varstore=no`, secure firmware values `no`).
- **CPU matrix behavior:** Effectively same large blocker-driven custom CPU model compatibility map as the `+inteltdx` variant.
- **Device capability profile:** Broader than `+inteltdx`: includes `sdl/spice/egl-headless`, `qxl`, `redirdev=yes`, `spicevmc/spiceport/qemu-vdagent`, crypto backend includes `lkcf`.
- **Feature flags:** `tdx=no`, `sgx=no`, `launchSecurity` still advertises `sectype=tdx`; Hyper-V list excludes `evmcs` (present in `+inteltdx` file).
- **Dependencies:** Used by the same libvirt test machinery for domaincaps XML comparison and capability mapping logic.
- **Integration role:** Reference for default TCG capability exposure; useful contrast case against both KVM Q35 and TCG `+inteltdx`.
- **Risks:** Duplicate/near-duplicate CPU blocks across fixtures increase maintenance burden; subtle feature deltas (SGX, hyperv `evmcs`, spice stack) are easy to miss in reviews.
- **Study notes:** When triaging failures, compare this file against `+inteltdx` first for SGX/UI/channel deltas, then against KVM Q35 for accel-specific differences (`vcpu`, host-passthrough, TDX support).

