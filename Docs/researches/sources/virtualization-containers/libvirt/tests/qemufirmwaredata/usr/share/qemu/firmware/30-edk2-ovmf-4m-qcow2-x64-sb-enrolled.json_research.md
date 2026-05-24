# Research: sources/virtualization-containers/libvirt/tests/qemufirmwaredata/usr/share/qemu/firmware/30-edk2-ovmf-4m-qcow2-x64-sb-enrolled.json

Source group: `group-029782-b0e5b8c3c421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `30-edk2-ovmf-4m-qcow2-x64-sb-enrolled.json`
- **Purpose:** x86_64 OVMF UEFI profile for `pc-q35-*` with Secure Boot + SMM and pre-enrolled Microsoft keys.
- **Key config/symbols:** `mapping.device=flash`, `mode=split`, qcow2 `OVMF_CODE_4M.secboot.qcow2` + `OVMF_VARS_4M.secboot.qcow2`; features include `secure-boot`, `requires-smm`, `enrolled-keys`, `verbose-dynamic`, `acpi-s3`.
- **Dependencies:** `/usr/share/edk2/ovmf/*4M*.qcow2`, QEMU q35 machine types.
- **Integration role:** Positive fixture for libvirt firmware auto-selection when guest requests SB + enrolled keys on q35.
- **Risks/study notes:** Depends on qcow2 firmware assets; compare with `31-*` (raw equivalent) and `40/41-*` (SB but empty varstore).

## `31-edk2-ovmf-2m-raw-x64-sb-enrolled.json`
- **Purpose:** Same policy as file 30, but raw/2M OVMF artifacts.
- **Key config/symbols:** split flash mapping to `OVMF_CODE.secboot.fd` + `OVMF_VARS.secboot.fd`; features mirror file 30.
- **Dependencies:** `/usr/share/edk2/ovmf/*.secboot.fd`, q35.
- **Integration role:** Format/size variant ensuring selector handles raw descriptors in addition to qcow2.
- **Risks/study notes:** Mixed deployments may have only one of raw/qcow2; useful for fallback-path tests.

## `40-edk2-ovmf-4m-qcow2-x64-sb.json`
- **Purpose:** Secure-Boot-capable x86_64 OVMF with empty varstore (no pre-enrolled keys).
- **Key config/symbols:** split qcow2 `OVMF_CODE_4M.secboot.qcow2` + `OVMF_VARS_4M.qcow2`; features omit `enrolled-keys`.
- **Dependencies:** edk2 ovmf 4M qcow2 files; q35 machines.
- **Integration role:** Distinguishes “SB-capable” from “SB pre-provisioned keys”.
- **Risks/study notes:** Users may expect working SB out-of-box; key enrollment must be handled elsewhere.

## `41-edk2-ovmf-2m-raw-x64-sb.json`
- **Purpose:** Raw/2M counterpart of file 40 (SB-capable, empty vars).
- **Key config/symbols:** split flash, raw `OVMF_CODE.secboot.fd` + `OVMF_VARS.fd`; features include `secure-boot` and `requires-smm`, no `enrolled-keys`.
- **Dependencies:** raw ovmf artifacts, q35.
- **Integration role:** Tests same capability semantics across raw format.
- **Risks/study notes:** Easy to misread as “SB enabled” despite blank varstore.

## `50-edk2-aarch64-qcow2.json`
- **Purpose:** Baseline ARM64 UEFI firmware descriptor.
- **Key config/symbols:** split qcow2 `QEMU_EFI-silent-pflash.qcow2` + vars template; target `architecture=aarch64`, machines `virt-*`; empty features.
- **Dependencies:** `/usr/share/edk2/aarch64/*qcow2`, QEMU `virt` family.
- **Integration role:** Generic aarch64 UEFI candidate with no special feature flags.
- **Risks/study notes:** Featureless descriptor can lose priority to more specific descriptors if policy asks for SB/logging/etc.

## `50-edk2-loongarch64.json`
- **Purpose:** LoongArch64 UEFI firmware profile.
- **Key config/symbols:** split raw `QEMU_EFI.fd` + `QEMU_VARS.fd`; machines include `virt` and `virt-*`; no features.
- **Dependencies:** `/usr/share/edk2/loongarch64/*`, LoongArch virt machine names.
- **Integration role:** Architecture coverage fixture for non-x86/non-ARM firmware lookup.
- **Risks/study notes:** Dual machine patterns may overlap; confirm matcher precedence/order.

## `50-edk2-ovmf-4m-qcow2-x64-nosb.json`
- **Purpose:** x86_64 OVMF without Secure Boot/SMM requirement, empty vars.
- **Key config/symbols:** split qcow2 `OVMF_CODE_4M.qcow2` + `OVMF_VARS_4M.qcow2`; features include `amd-sev`, `amd-sev-es`, `acpi-s3`, `verbose-dynamic`.
- **Dependencies:** non-secboot 4M ovmf qcow2 assets; both `pc-i440fx-*` and `pc-q35-*`.
- **Integration role:** Default non-SB UEFI candidate; also advertises SEV capabilities.
- **Risks/study notes:** SEV feature claims rely on firmware build support; potential mismatch if host package lacks SEV-enabled binary.

## `50-edk2-ovmf-x64-microvm.json`
- **Purpose:** OVMF image specifically for `microvm`.
- **Key config/symbols:** `mapping.device=memory` with monolithic `MICROVM.fd`; no features.
- **Dependencies:** `/usr/share/edk2/ovmf/MICROVM.fd`, QEMU `microvm` machine.
- **Integration role:** Specialized descriptor for minimalist microvm platform path.
- **Risks/study notes:** Memory mapping differs from flash split/combined flows; tests should ensure code handles this path separately.

## `50-edk2-riscv-qcow2.json`
- **Purpose:** Baseline RISC-V UEFI firmware descriptor.
- **Key config/symbols:** split qcow2 `RISCV_VIRT_CODE.qcow2` + `RISCV_VIRT_VARS.qcow2`; target `riscv64` on `virt`/`virt-*`.
- **Dependencies:** `/usr/share/edk2/riscv/*`, QEMU riscv virt machine.
- **Integration role:** Architecture-specific fixture for riscv64 UEFI selection.
- **Risks/study notes:** No explicit features; behavior depends mostly on architecture/machine matching.

## `51-edk2-aarch64-raw.json`
- **Purpose:** Raw-format ARM64 baseline equivalent of file 50.
- **Key config/symbols:** split raw `QEMU_EFI-silent-pflash.raw` + vars template raw; `aarch64` + `virt-*`; empty features.
- **Dependencies:** raw aarch64 firmware files.
- **Integration role:** Validates selection across format variants (raw vs qcow2).
- **Risks/study notes:** Packaging often ships one format only; fallback logic is important.

## `51-edk2-ovmf-2m-raw-x64-nosb.json`
- **Purpose:** Raw/2M non-SB x86_64 OVMF profile with SEV feature flags.
- **Key config/symbols:** split raw `OVMF_CODE.fd` + `OVMF_VARS.fd`; features `amd-sev`, `amd-sev-es`, `acpi-s3`, `verbose-dynamic`.
- **Dependencies:** non-secboot raw ovmf images; i440fx and q35 machines.
- **Integration role:** Raw-format peer of file 50 nosb qcow2.
- **Risks/study notes:** Similar feature semantics across 2M/raw and 4M/qcow2 must stay aligned for predictable selection.

## `52-edk2-aarch64-verbose-qcow2.json`
- **Purpose:** ARM64 UEFI with verbose static logging.
- **Key config/symbols:** split qcow2 `QEMU_EFI-pflash.qcow2` + vars template; feature `verbose-static`.
- **Dependencies:** verbose aarch64 qcow2 firmware build.
- **Integration role:** Enables tests around log-verbosity preference/selection.
- **Risks/study notes:** “Verbose” variants may be undesirable for production boot speed/noise; ensure only selected when requested.

## `53-edk2-aarch64-verbose-raw.json`
- **Purpose:** Raw-format counterpart to file 52.
- **Key config/symbols:** split raw `QEMU_EFI-pflash.raw` + vars template raw; feature `verbose-static`.
- **Dependencies:** verbose raw aarch64 firmware files.
- **Integration role:** Confirms verbosity capability independent of disk format.
- **Risks/study notes:** Keep parity with qcow2 verbose descriptor to avoid format-biased behavior.

## `60-edk2-ovmf-x64-amdsev.json`
- **Purpose:** x86_64 OVMF profile dedicated to AMD confidential-computing stack.
- **Key config/symbols:** `mapping.mode=stateless`, raw executable `OVMF.amdsev.fd` (no nvram template); features `amd-sev`, `amd-sev-es`, `amd-sev-snp`, `verbose-dynamic`.
- **Dependencies:** SEV-capable OVMF binary; q35 machine types.
- **Integration role:** Specialized descriptor for guests requiring SEV/SEV-ES/SNP.
- **Risks/study notes:** Stateless mapping is behaviorally different from split/combined; ensure callers handle absent varstore template correctly.

## `60-edk2-ovmf-x64-inteltdx.json`
- **Purpose:** x86_64 OVMF profile for Intel TDX guests.
- **Key config/symbols:** `mapping.device=memory`, `OVMF.inteltdx.secboot.fd`; features `intel-tdx`, `secure-boot`, `enrolled-keys`, `verbose-dynamic`.
- **Dependencies:** Intel TDX-enabled OVMF image; q35.
- **Integration role:** Confidential-computing selector path for TDX.
- **Risks/study notes:** Memory device mapping plus SB/enrolled-keys mix is unique; compatibility checks with machine/accelerator config are critical.

## `90-edk2-aarch64-qemuvars-sb-enrolled.json`
- **Purpose:** ARM64 qemu `uefi-vars` model with SB enabled and enrolled keys.
- **Key config/symbols:** `device=memory`, firmware `QEMU_EFI.qemuvars.fd`, `uefi-vars.template=vars.secboot.json`; features `secure-boot`, `enrolled-keys`, `host-uefi-vars`.
- **Dependencies:** qemuvars-capable edk2 image and JSON vars template.
- **Integration role:** Tests host-managed UEFI vars workflow instead of pflash varstore files.
- **Risks/study notes:** `host-uefi-vars` path requires qemu/libvirt support alignment; template file availability is mandatory.

## `90-edk2-ovmf-qemuvars-x64-sb-enrolled.json`
- **Purpose:** x86_64 qemu `uefi-vars` OVMF with SB + enrolled keys.
- **Key config/symbols:** memory firmware `OVMF.qemuvars.fd` + `vars.secboot.json` template; features include `acpi-s3`, `host-uefi-vars`, `secure-boot`, `enrolled-keys`, `verbose-dynamic`.
- **Dependencies:** qemuvars ovmf assets on q35.
- **Integration role:** x86 analogue of file 90 aarch64 for host-side var management.
- **Risks/study notes:** Mixed ecosystems (pflash vs qemuvars) can cause descriptor conflicts; feature-based selection must be explicit.

## `90-libvirt-combined.json`
- **Purpose:** Combined-image x86 OVMF descriptor (single raw fd contains code+vars baseline state).
- **Key config/symbols:** `mapping.mode=combined`, executable `OVMF.combined.fd`; features include `secure-boot`, `requires-smm`, `enrolled-keys`, plus `amd-sev`.
- **Dependencies:** combined-format OVMF image; q35.
- **Integration role:** Libvirt-specific test fixture for combined mapping mode handling.
- **Risks/study notes:** Combined mode differs lifecycle-wise from split/stateless; var persistence expectations must be validated.

## `91-edk2-aarch64-qemuvars-sb.json`
- **Purpose:** ARM64 qemuvars descriptor with SB capability but blank keys/template.
- **Key config/symbols:** memory `QEMU_EFI.qemuvars.fd` + `vars.blank.json`; features `secure-boot`, `host-uefi-vars` (no `enrolled-keys`).
- **Dependencies:** qemuvars firmware + blank vars template.
- **Integration role:** Pair to file 90 for testing enrolled vs non-enrolled key states.
- **Risks/study notes:** “SB disabled” in description versus `secure-boot` feature indicates capable firmware with disabled/default key state; easy to misinterpret.

## `91-edk2-ovmf-qemuvars-x64-sb.json`
- **Purpose:** x86_64 qemuvars OVMF with SB capability and blank variable template.
- **Key config/symbols:** memory `OVMF.qemuvars.fd` + `vars.blank.json`; features `secure-boot`, `host-uefi-vars`, `acpi-s3`, `verbose-dynamic`.
- **Dependencies:** x64 qemuvars OVMF artifacts, q35.
- **Integration role:** Non-enrolled counterpart to `90-edk2-ovmf-qemuvars-x64-sb-enrolled`.
- **Risks/study notes:** Same interpretation caveat as file 91 aarch64 (capability vs active key enrollment state).

## `91-libvirt-bios.json`
- **Purpose:** Legacy SeaBIOS descriptor for i386/x86_64 PC machine types.
- **Key config/symbols:** `interface-types=["bios"]`, memory-mapped `/usr/share/seabios/bios-256k.bin`; features `acpi-s3`, `acpi-s4`.
- **Dependencies:** SeaBIOS binary; pc-i440fx and pc-q35 machine families.
- **Integration role:** Non-UEFI fallback/alternative path in firmware selection tests.
- **Risks/study notes:** Coexistence with UEFI descriptors requires correct interface-type filtering to avoid wrong boot firmware.

## `92-libvirt-masked.json`
- **Purpose:** Intentionally bad descriptor used to validate masking/override behavior in tests.
- **Key config/symbols:** bogus executable/nvram paths under `/bad/...`; claims many features (`secure-boot`, `amd-sev`, `requires-smm`, etc.).
- **Dependencies:** None real; values are deliberately invalid.
- **Integration role:** Negative fixture ensuring descriptor masking prevents unsafe/invalid firmware exposure.
- **Risks/study notes:** If masking fails, selector could surface unusable paths; this is a guardrail test artifact.

## `93-libvirt-invalid.json`
- **Purpose:** Minimal malformed descriptor fixture.
- **Key config/symbols:** Only `{ "firmware": { "invalid": true } }`, missing expected schema fields.
- **Dependencies:** None.
- **Integration role:** Parser/validator negative test for rejecting invalid schema documents.
- **Risks/study notes:** Ensures robust error handling; prevents silent acceptance of malformed firmware metadata.

