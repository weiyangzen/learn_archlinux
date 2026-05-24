# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-legacy-paths.x86_64-latest.args

Source group: `group-029807-365b2373f618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-iscsi.x86_64-latest.args`
Purpose/config: expected QEMU CLI for auto-selected EFI with iSCSI-backed network NVRAM; key symbols are `-blockdev iscsi`, auth secret object, pflash0/pflash1 mapping.  
Deps/role/risks/study: depends on OVMF, iSCSI auth secret wiring, qemu blockdev; validates XML→argv translation; risk is secret handling and portal/target mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-iscsi.x86_64-latest.xml`
Purpose/config: normalized domain output for auto EFI+iSCSI NVRAM (`firmware='efi'`, loader, network nvram source/auth).  
Deps/role/risks/study: depends on firmware descriptor selection; acts as canonical post-parse XML; risk is subtle feature defaults (`secure-boot=no`) and nvram format propagation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-iscsi.xml`
Purpose/config: input XML requesting EFI auto-selection with network iSCSI NVRAM only.  
Deps/role/risks/study: exercises default expansion path; integration point for parser+firmware resolver; risk is ambiguity without explicit loader/template.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-nbd.x86_64-latest.args`
Purpose/config: expected argv for auto EFI with NBD-backed network NVRAM (`-blockdev driver=nbd`, export `bar`).  
Deps/role/risks/study: depends on NBD block backend support; validates source protocol mapping; risk is host/export syntax mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-nbd.x86_64-latest.xml`
Purpose/config: normalized output for EFI auto + NBD network NVRAM and inferred firmware defaults.  
Deps/role/risks/study: tests auto-filled `loader`, `format='raw'`, boot device; risk is hidden default secure-boot behavior.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-network-nbd.xml`
Purpose/config: minimal input requesting network NVRAM via NBD under `firmware='efi'`.  
Deps/role/risks/study: parser coverage for network source syntax; risk is under-specified format/template requiring resolver inference.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-path.x86_64-latest.args`
Purpose/config: expected argv for explicit writable NVRAM path with secure EFI code image (`OVMF_CODE.secboot.fd`) on q35+smm.  
Deps/role/risks/study: depends on secure pflash global (`cfi.pflash01 secure=on`); validates path/template inference; risk is read/write loader conflicts.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-path.x86_64-latest.xml`
Purpose/config: normalized XML with explicit loader secure flags and nvram path/template expanded.  
Deps/role/risks/study: integrates firmware feature auto-selection with explicit nvram file; risk is mismatch between enrolled-keys/secure-boot semantics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-path.xml`
Purpose/config: input XML only sets EFI + `<nvram>/path/to/guest_VARS.fd</nvram>`.  
Deps/role/risks/study: tests automatic loader/template discovery from path-only request; risk is host firmware inventory dependency.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template-nonstandard.x86_64-latest.err`
Purpose/config: negative test error when nonstandard nvram template breaks auto-firmware compatibility.  
Deps/role/risks/study: guards resolver strictness; risk is user confusion around “compatible firmware” criteria.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template-nonstandard.x86_64-latest.xml`
Purpose/config: normalized candidate XML carrying nonstandard nvram template path under auto EFI.  
Deps/role/risks/study: used with `.err` expectation; risk is accidental acceptance if compatibility checks regress.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template-nonstandard.xml`
Purpose/config: input with manual loader + nonstandard template under auto-ish scenario.  
Deps/role/risks/study: verifies boundary between manual hints and auto selection; risk is inconsistent parser mode interpretation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template.x86_64-latest.args`
Purpose/config: expected argv for auto EFI with standard template, secure code, generated nvram file.  
Deps/role/risks/study: depends on OVMF template set and libvirt nvram path policy; risk is distro-specific firmware naming drift.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template.x86_64-latest.xml`
Purpose/config: canonical expanded XML for template-based auto EFI (`enrolled-keys=no`, `secure-boot=yes`).  
Deps/role/risks/study: validates subtle feature matrix; risk is feature default changes across QEMU/libvirt versions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-nvram-template.xml`
Purpose/config: minimal request with EFI and nvram template only.  
Deps/role/risks/study: exercises full autoselection pipeline; risk is hidden assumptions about template format.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-riscv64.riscv64-latest.abi-update.args`
Purpose/config: ABI-update expected argv for riscv64 EFI using qcow2 pflash code/vars on `virt`.  
Deps/role/risks/study: depends on riscv edk2 artifacts and qcow2 blockdev chain; risk is format/backing handling regressions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-riscv64.riscv64-latest.abi-update.xml`
Purpose/config: normalized riscv64 auto EFI output including qcow2 loader/nvram template formats.  
Deps/role/risks/study: integration for non-x86 firmware metadata; risk is architecture-specific defaults drifting.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-riscv64.xml`
Purpose/config: minimal riscv64 EFI auto request.  
Deps/role/risks/study: baseline for resolver expansion; risk is incomplete defaults if firmware DB changes.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw-pflash.x86_64-latest.args`
Purpose/config: expected args for read/write EFI loader (`OVMF.combined.fd`) without separate nvram device.  
Deps/role/risks/study: validates RW pflash mode with q35/smm; risk is illegal coexistence with nvram if rules regress.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw-pflash.x86_64-latest.xml`
Purpose/config: normalized XML showing `loader readonly='no' secure='yes' type='pflash'`.  
Deps/role/risks/study: tests secure+rw combined-image path; risk is model-specific security semantics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw-pflash.xml`
Purpose/config: input requesting EFI loader type pflash read/write.  
Deps/role/risks/study: parser pathway for RW loader; risk is ambiguous missing explicit path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw.x86_64-latest.args`
Purpose/config: expected RW auto EFI args (same combined firmware concept).  
Deps/role/risks/study: checks emitted blockdev read-only=false on pflash0; risk is unsafe mutable firmware base.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw.x86_64-latest.xml`
Purpose/config: expanded XML for auto EFI RW loader secure mode.  
Deps/role/risks/study: integration of RW semantics into auto feature model; risk is accidental nvram generation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-rw.xml`
Purpose/config: minimal RW auto EFI input (`loader readonly='no'`).  
Deps/role/risks/study: tests resolver behavior from sparse hints; risk is firmware compatibility mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-secboot.x86_64-latest.args`
Purpose/config: expected args for secure-boot auto EFI with separate nvram vars.  
Deps/role/risks/study: needs secure OVMF code+vars and SMM on q35; risk is security model regression.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-secboot.x86_64-latest.xml`
Purpose/config: canonical expanded secure-boot/enrolled-keys yes path.  
Deps/role/risks/study: tests feature resolution and template selection (`OVMF_VARS.secboot.fd`); risk is wrong vars file pairing.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-secboot.xml`
Purpose/config: input asks only `secure-boot=yes` under firmware features.  
Deps/role/risks/study: verifies firmware feature-driven autoselection; risk is inconsistent enrolled-keys defaulting.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-snp.x86_64-latest+amdsev.args`
Purpose/config: expected args for auto EFI with AMD SEV-SNP confidential guest and stateless firmware.  
Deps/role/risks/study: depends on `sev-snp-guest` object and SNP-capable OVMF; risk is policy bit encoding mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-snp.x86_64-latest+amdsev.xml`
Purpose/config: normalized XML with `launchSecurity type='sev-snp'` and `loader stateless='yes'`.  
Deps/role/risks/study: integration between firmware resolver and confidential-guest constraints; risk is forbidden nvram state leakage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-snp.xml`
Purpose/config: minimal input with `launchSecurity sev-snp` and EFI autoselection.  
Deps/role/risks/study: drives secure firmware path selection; risk is architecture/capability gating failures.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-stateful.x86_64-latest+amdsev.args`
Purpose/config: expected args for classic SEV with stateful EFI (`pflash1` nvram present).  
Deps/role/risks/study: depends on `sev-guest` object and writable vars store; risk is stateless/stateful mix-up.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-stateful.x86_64-latest+amdsev.xml`
Purpose/config: normalized output shows `loader stateless='no'` + nvram template and `launchSecurity type='sev'`.  
Deps/role/risks/study: validates SEV policy + firmware persistence compatibility; risk is wrong default statelessness.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev-stateful.xml`
Purpose/config: input explicitly requests stateful loader under SEV.  
Deps/role/risks/study: parser/validator boundary test; risk is permitting invalid combinations on unsupported firmware.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev.x86_64-latest+amdsev.args`
Purpose/config: expected args for SEV with normal EFI code+nvram.  
Deps/role/risks/study: checks `confidential-guest-support` machine hookup and `sev-guest` object generation; risk is incorrect policy conversion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev.x86_64-latest+amdsev.xml`
Purpose/config: expanded XML for SEV launch security with non-secureboot EFI defaults.  
Deps/role/risks/study: validates security feature coercion (`secure-boot=no`); risk is accidental secure-boot enablement in SEV path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-sev.xml`
Purpose/config: minimal SEV auto EFI request.  
Deps/role/risks/study: baseline for launchSecurity-driven firmware choice; risk is firmware path mismatched to SEV requirements.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-smm-off.x86_64-latest.args`
Purpose/config: expected args for EFI with explicit `smm=off`.  
Deps/role/risks/study: checks that non-secureboot EFI can run without SMM; risk is accepting insecure config unexpectedly.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-smm-off.x86_64-latest.xml`
Purpose/config: normalized XML preserving `<smm state='off'/>` and non-secureboot firmware features.  
Deps/role/risks/study: integration of machine feature with firmware policy; risk is auto-secureboot conflict.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-smm-off.xml`
Purpose/config: input toggles SMM off under EFI auto mode.  
Deps/role/risks/study: validates constraints around firmware features vs machine SMM; risk is hidden incompatibility with some OVMF builds.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-stateless.x86_64-latest.args`
Purpose/config: expected args for stateless EFI (single pflash code image, no vars).  
Deps/role/risks/study: often used with SEV-style images; validates no pflash1 emission; risk is accidental nvram inclusion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-stateless.x86_64-latest.xml`
Purpose/config: normalized XML with `loader stateless='yes'` and no `<nvram>`.  
Deps/role/risks/study: key for stateless policy enforcement; risk is boot persistence assumptions by users.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-stateless.xml`
Purpose/config: minimal input requesting stateless loader.  
Deps/role/risks/study: parser path for new stateless attribute; risk is fallback to stateful in legacy code.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-aarch64.aarch64-latest.args`
Purpose/config: expected args for aarch64 EFI varstore via `uefi-vars-sysbus` JSON device.  
Deps/role/risks/study: depends on qemu uefi-vars support and edk2 qemuvars firmware; risk is device availability/version gating.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-aarch64.aarch64-latest.xml`
Purpose/config: normalized XML with `<varstore template=... path=.../>` plus `loader type='rom'`.  
Deps/role/risks/study: validates new varstore model, distinct from nvram file; risk is migration/compat across QEMU versions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-aarch64.xml`
Purpose/config: minimal auto EFI input using empty `<varstore/>`.  
Deps/role/risks/study: checks varstore auto-fill logic; risk is missing template/path inference.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-q35.x86_64-latest.args`
Purpose/config: expected x86_64 q35 args for uefi-vars-x64 JSON varstore device.  
Deps/role/risks/study: depends on `OVMF.qemuvars.fd` and device support; risk is firmware/device mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-q35.x86_64-latest.xml`
Purpose/config: normalized output for q35 varstore mode with secure/enrolled keys yes.  
Deps/role/risks/study: integration role is testing modern varstore firmware path; risk is auto-enablement not portable.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi-varstore-q35.xml`
Purpose/config: sparse input for q35 EFI + varstore autoselection.  
Deps/role/risks/study: parser baseline for varstore-only declaration; risk is silent fallback to classic nvram.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi.x86_64-latest.abi-update.args`
Purpose/config: ABI-update expected args using qcow2 OVMF 4M images for code+vars.  
Deps/role/risks/study: validates format migration raw→qcow2 and explicit `backing:null`; risk is ABI drift across libvirt versions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi.x86_64-latest.abi-update.xml`
Purpose/config: normalized qcow2-based secure EFI output.  
Deps/role/risks/study: checks templateFormat/format propagation as `qcow2`; risk is mixed raw/qcow2 handling bugs.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi.x86_64-latest.args`
Purpose/config: baseline expected args for mainstream secure OVMF raw pair.  
Deps/role/risks/study: core regression anchor for auto EFI on x86_64 q35; risk is firmware path churn.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi.x86_64-latest.xml`
Purpose/config: canonical expanded auto EFI XML (`secure-boot=yes`, enrolled keys yes, smm on).  
Deps/role/risks/study: primary golden output; risk is feature default changes breaking many downstream tests.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-auto-efi.xml`
Purpose/config: minimal auto EFI input baseline.  
Deps/role/risks/study: entry-point regression for resolver; risk is over-coupling to host firmware catalog.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-not-stateless.x86_64-latest.args`
Purpose/config: expected BIOS (`-bios seabios`) args where loader `stateless='no'` is accepted/no-op for ROM mode.  
Deps/role/risks/study: validates manual firmware path (auto disabled); risk is semantically confusing stateless on ROM.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-not-stateless.x86_64-latest.xml`
Purpose/config: normalized manual BIOS output with loader type rom format raw.  
Deps/role/risks/study: integration baseline for BIOS parser/formatter; risk is unexpected ACPI defaults (`acpi=off` here).

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-not-stateless.xml`
Purpose/config: input explicitly sets BIOS loader and `stateless='no'`.  
Deps/role/risks/study: negative-ambiguity guard; risk is parser rejecting benign attribute.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-rw.x86_64-latest.err`
Purpose/config: rejection of read/write BIOS ROM loader.  
Deps/role/risks/study: validator ensures ROM immutability; risk is accidental unsafe RW acceptance.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-rw.xml`
Purpose/config: invalid input with `loader readonly='no'` for BIOS.  
Deps/role/risks/study: accompanies `.err`; study as rule: ROM loader cannot be writable.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-stateless.x86_64-latest.args`
Purpose/config: expected BIOS args for `stateless='yes'` (still plain `-bios`).  
Deps/role/risks/study: checks attribute persistence without behavior change; risk is future strictness differences.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-stateless.x86_64-latest.xml`
Purpose/config: normalized manual BIOS output with stateless yes preserved.  
Deps/role/risks/study: parser round-trip test; risk is losing semantic flags in XML rewrite.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios-stateless.xml`
Purpose/config: manual BIOS input with stateless yes.  
Deps/role/risks/study: compatibility coverage for legacy configs.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios.x86_64-latest.args`
Purpose/config: baseline manual BIOS expected args.  
Deps/role/risks/study: core non-EFI firmware path regression.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios.x86_64-latest.xml`
Purpose/config: normalized baseline BIOS output.  
Deps/role/risks/study: golden file for manual ROM workflow.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-bios.xml`
Purpose/config: minimal manual BIOS input.  
Deps/role/risks/study: parser baseline for explicit loader path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-aarch64-legacy-paths.aarch64-latest.args`
Purpose/config: expected args for manual aarch64 EFI using legacy `/usr/share/AAVMF/*` paths.  
Deps/role/risks/study: verifies path mapping/legacy compatibility; risk is distro path deprecation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-aarch64-legacy-paths.aarch64-latest.xml`
Purpose/config: normalized output retains legacy loader+template paths.  
Deps/role/risks/study: integration role is backward compatibility; risk is unintentional migration to edk2 paths.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-aarch64-legacy-paths.xml`
Purpose/config: input manual EFI on aarch64 with legacy AAVMF files.  
Deps/role/risks/study: checks explicit-loader mode keeps user-specified paths.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-aarch64.aarch64-latest.args`
Purpose/config: expected aarch64 EFI args with ACPI on and explicit pflash code/vars.  
Deps/role/risks/study: depends on ACPI-capable aarch64 UEFI build; risk is wrong machine feature gating.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-aarch64.aarch64-latest.xml`
Purpose/config: normalized ACPI+EFI output with template path expansion.  
Deps/role/risks/study: validates ACPI constraint satisfaction on aarch64 when EFI present; risk is template mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-aarch64.xml`
Purpose/config: input manual aarch64 EFI with nvram path and ACPI feature.  
Deps/role/risks/study: parser/validator rule coverage for ACPI prerequisites.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-q35.x86_64-latest.args`
Purpose/config: expected x86 manual EFI args on q35 with ACPI.  
Deps/role/risks/study: straightforward pflash code+vars mapping; risk low, used as baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-q35.x86_64-latest.xml`
Purpose/config: normalized output for manual EFI + ACPI on x86_64.  
Deps/role/risks/study: confirms secure-boot disabled defaults with non-secure code image.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-acpi-q35.xml`
Purpose/config: sparse manual EFI+ACPI input.  
Deps/role/risks/study: round-trip anchor for explicit loader/nvram workflows.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-features.x86_64-latest.abi-update.err`
Purpose/config: negative test: feature-based firmware autoselection forbidden in manual mode.  
Deps/role/risks/study: validator boundary guard between manual and auto firmware semantics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-features.x86_64-latest.args`
Purpose/config: generated args counterpart for manual EFI features scenario (used in non-error contexts).  
Deps/role/risks/study: checks parser emits standard non-secure OVMF mapping; risk is mode confusion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-features.x86_64-latest.xml`
Purpose/config: normalized output with firmware features materialized despite manual loader.  
Deps/role/risks/study: used to detect mismatch between parser and validator phases.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-features.xml`
Purpose/config: input mixes manual loader with `<firmware><feature/></firmware>`.  
Deps/role/risks/study: explicit edge-case input for invalid mode combinations.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-no-path.x86_64-latest.err`
Purpose/config: error when manual mode has loader type but missing path.  
Deps/role/risks/study: validates strict requirement of explicit loader binary in manual mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-no-path.xml`
Purpose/config: invalid input lacking loader path.  
Deps/role/risks/study: safety test to prevent silent implicit firmware selection.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-path-nonstandard.x86_64-latest.args`
Purpose/config: expected args when user supplies nonstandard OVMF code path; nvram file auto-created from given template.  
Deps/role/risks/study: supports custom firmware deployments; risk is template path trust/security.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-path-nonstandard.x86_64-latest.xml`
Purpose/config: normalized output preserving nonstandard loader/template with explicit formats.  
Deps/role/risks/study: verifies manual paths are not rewritten; risk is portability across hosts.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-path-nonstandard.xml`
Purpose/config: sparse manual custom-path input.  
Deps/role/risks/study: baseline for custom firmware use-cases.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-secure.x86_64-latest.args`
Purpose/config: expected args for manual secure EFI loader (`OVMF_CODE.secboot.fd`) with SMM secure global set.  
Deps/role/risks/study: checks secure flag propagation to machine globals; risk is secure mismatch if SMM disabled.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-secure.x86_64-latest.xml`
Purpose/config: normalized output with `secure='yes'`, enrolled-keys+secure-boot yes.  
Deps/role/risks/study: integration with firmware feature inference from explicit secure loader path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-loader-secure.xml`
Purpose/config: manual input specifying secure loader and nvram path.  
Deps/role/risks/study: tests inference of secboot template from explicit code image.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys-legacy-paths.x86_64-latest.args`
Purpose/config: expected args for secure boot code but no enrolled keys, using legacy `/usr/share/OVMF` paths.  
Deps/role/risks/study: backward compat plus feature override test; risk is key enrollment state confusion.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys-legacy-paths.x86_64-latest.xml`
Purpose/config: normalized output with `enrolled-keys=no`, `secure-boot=yes`, legacy paths.  
Deps/role/risks/study: validates feature mapping independent of path namespace.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys-legacy-paths.xml`
Purpose/config: manual legacy-path input for no-enrolled-keys secure boot.  
Deps/role/risks/study: covers older distro firmware layouts.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys.x86_64-latest.args`
Purpose/config: modern-path variant of previous case.  
Deps/role/risks/study: ensures same semantics on `/usr/share/edk2/ovmf`; risk is template variant mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys.x86_64-latest.xml`
Purpose/config: normalized modern-path no-enrolled-keys output.  
Deps/role/risks/study: regression for key enrollment feature handling.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-enrolled-keys.xml`
Purpose/config: sparse input combining secure loader and standard vars template.  
Deps/role/risks/study: parser coverage for explicit key-policy toggles.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot-legacy-paths.x86_64-latest.args`
Purpose/config: expected args for non-secure OVMF legacy-path case.  
Deps/role/risks/study: compatibility for `/usr/share/OVMF/OVMF_CODE.fd`; risk path deprecation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot-legacy-paths.x86_64-latest.xml`
Purpose/config: normalized output with secure-boot disabled and legacy vars template.  
Deps/role/risks/study: sanity baseline for legacy non-secure firmware.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot-legacy-paths.xml`
Purpose/config: corresponding minimal legacy input.  
Deps/role/risks/study: round-trip compatibility test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot.x86_64-latest.args`
Purpose/config: modern-path non-secure manual EFI args.  
Deps/role/risks/study: baseline for non-secure manual pflash on q35.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot.x86_64-latest.xml`
Purpose/config: normalized modern non-secure output (`secure-boot=no`).  
Deps/role/risks/study: verifies feature defaults with explicit non-secure code.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-no-secboot.xml`
Purpose/config: sparse input for manual non-secure EFI.  
Deps/role/risks/study: parser baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-noacpi-aarch64.aarch64-latest.args`
Purpose/config: expected args for manual aarch64 EFI with ACPI explicitly off.  
Deps/role/risks/study: valid on this architecture with EFI still present; risk is feature interactions with guest OS expectations.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-noacpi-aarch64.aarch64-latest.xml`
Purpose/config: normalized output preserving ACPI off + gic v2 + EFI loader/nvram.  
Deps/role/risks/study: checks architecture-specific ACPI rule differences vs x86.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-noacpi-aarch64.xml`
Purpose/config: sparse input for aarch64 EFI with no ACPI feature block.  
Deps/role/risks/study: ensures parser does not force ACPI on aarch64.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-noacpi-q35.x86_64-latest.err`
Purpose/config: negative x86/q35 rule: UEFI requires ACPI.  
Deps/role/risks/study: critical architecture-specific validator; prevents invalid boot topology.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-noacpi-q35.xml`
Purpose/config: invalid input with EFI loader+nvram on q35 but no ACPI.  
Deps/role/risks/study: pairs with `.err` to guard rule enforcement.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-file.x86_64-latest.args`
Purpose/config: expected args for manual EFI using explicit `<nvram type='file'><source file=.../>`.  
Deps/role/risks/study: validates file-typed nvram source mapping to pflash1 file blockdev.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-file.x86_64-latest.xml`
Purpose/config: normalized output preserves `type='file'` source subtree and formats.  
Deps/role/risks/study: checks XML schema branch for typed nvram.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-file.xml`
Purpose/config: sparse typed-nvram input.  
Deps/role/risks/study: schema round-trip coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-iscsi.x86_64-latest.args`
Purpose/config: expected args for manual EFI with iSCSI network nvram and auth secret.  
Deps/role/risks/study: combines firmware + network blockdev auth path; risk is credential secret lifecycle.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-iscsi.x86_64-latest.xml`
Purpose/config: normalized network nvram XML (`type='network'` + iSCSI source/auth).  
Deps/role/risks/study: ensures manual mode still supports network var store.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-iscsi.xml`
Purpose/config: sparse manual iSCSI nvram input.  
Deps/role/risks/study: parser coverage for network var sources.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-nbd.x86_64-latest.args`
Purpose/config: expected args for manual EFI with NBD network nvram backend.  
Deps/role/risks/study: validates nbd source conversion into blockdev JSON.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-nbd.x86_64-latest.xml`
Purpose/config: normalized NBD network nvram output.  
Deps/role/risks/study: ensures format/type defaults retained under network nvram.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-network-nbd.xml`
Purpose/config: sparse manual NBD nvram input.  
Deps/role/risks/study: network backend schema path coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-stateless.x86_64-latest.err`
Purpose/config: negative rule: stateless loader cannot have nvram/varstore.  
Deps/role/risks/study: key persistence safety constraint.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-stateless.xml`
Purpose/config: invalid input combines `stateless='yes'` with nvram file source.  
Deps/role/risks/study: paired validator regression case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-format.x86_64-latest.args`
Purpose/config: expected args for manual EFI qcow2 loader + qcow2 custom vars template/vars file.  
Deps/role/risks/study: tests non-raw formats and explicit format propagation; risk is backing-chain surprises.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-format.x86_64-latest.xml`
Purpose/config: normalized qcow2 format-rich output.  
Deps/role/risks/study: integration point for format-aware template selection logic.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-format.xml`
Purpose/config: sparse input for qcow2 custom template.  
Deps/role/risks/study: schema support for `templateFormat='qcow2'`.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-legacy-paths.x86_64-latest.args`
Purpose/config: expected args for legacy `/usr/share/OVMF` code with custom template path.  
Deps/role/risks/study: compatibility + custom template override case; risk is secure flag inference from legacy naming.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-legacy-paths.x86_64-latest.xml`
Purpose/config: normalized output (`secure='yes'`, template custom path).  
Deps/role/risks/study: validates dual influence of path and feature defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard-legacy-paths.xml`
Purpose/config: sparse legacy/custom template input.  
Deps/role/risks/study: backward compatibility test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard.x86_64-latest.args`
Purpose/config: expected args for modern-path custom template (raw) with generated nvram file.  
Deps/role/risks/study: explicit template override correctness check.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard.x86_64-latest.xml`
Purpose/config: normalized output preserving custom template path.  
Deps/role/risks/study: detects accidental normalization to standard template.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-nonstandard.xml`
Purpose/config: sparse custom-template input.  
Deps/role/risks/study: manual template override baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-stateless.x86_64-latest.err`
Purpose/config: error enforcing no var storage with stateless loader.  
Deps/role/risks/study: same invariant as nvram-stateless case, template form.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template-stateless.xml`
Purpose/config: invalid input with stateless loader plus template nvram.  
Deps/role/risks/study: catches template-path variant of forbidden combo.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template.x86_64-latest.args`
Purpose/config: expected args for standard manual EFI template flow (raw code/raw vars).  
Deps/role/risks/study: primary baseline for manual pflash0+pflash1 mapping.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template.x86_64-latest.xml`
Purpose/config: normalized standard manual EFI output.  
Deps/role/risks/study: gold output for many downstream comparisons.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-nvram-template.xml`
Purpose/config: sparse template input baseline.  
Deps/role/risks/study: parser round-trip coverage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-implicit.x86_64-latest.args`
Purpose/config: expected args when a single combined firmware file is inferred read/write (no explicit readonly attr).  
Deps/role/risks/study: checks implicit RW behavior from context/type; risk is surprising mutability.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-implicit.x86_64-latest.xml`
Purpose/config: normalized output with loader type pflash raw and no nvram.  
Deps/role/risks/study: validates inferred behavior preservation after formatting.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-implicit.xml`
Purpose/config: sparse input for implicit RW pflash case.  
Deps/role/risks/study: semantics edge-case for defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-legacy-paths.x86_64-latest.args`
Purpose/config: expected args for explicit RW EFI using legacy path.  
Deps/role/risks/study: backward compat for mutable code image workflow.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-legacy-paths.x86_64-latest.xml`
Purpose/config: normalized legacy RW output with `readonly='no'`.  
Deps/role/risks/study: validator baseline for allowed RW-without-nvram.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-legacy-paths.xml`
Purpose/config: sparse legacy RW input.  
Deps/role/risks/study: round-trip compatibility.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-modern-paths.x86_64-latest.args`
Purpose/config: expected args for RW EFI modern path (`/usr/share/edk2/ovmf/OVMF_CODE.fd`).  
Deps/role/risks/study: non-legacy equivalent regression case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-modern-paths.x86_64-latest.xml`
Purpose/config: normalized modern RW output.  
Deps/role/risks/study: ensures same behavior across path namespaces.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-modern-paths.xml`
Purpose/config: sparse modern RW input.  
Deps/role/risks/study: parser baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-nvram.x86_64-latest.err`
Purpose/config: negative rule: RW loader cannot be paired with separate nvram.  
Deps/role/risks/study: protects firmware model consistency and storage semantics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw-nvram.xml`
Purpose/config: invalid input intentionally combining RW loader and nvram path.  
Deps/role/risks/study: validator regression guard.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw.x86_64-latest.args`
Purpose/config: expected args for manual RW EFI combined image on i440fx.  
Deps/role/risks/study: baseline RW manual behavior outside q35-specific secure globals.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw.x86_64-latest.xml`
Purpose/config: normalized RW manual output for i440fx.  
Deps/role/risks/study: compatibility with non-q35 machine types.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-rw.xml`
Purpose/config: sparse RW manual input.  
Deps/role/risks/study: parser baseline for mutable pflash.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot-legacy-paths.x86_64-latest.args`
Purpose/config: expected secureboot args using legacy `/usr/share/OVMF` paths.  
Deps/role/risks/study: backward compatibility for secure firmware naming.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot-legacy-paths.x86_64-latest.xml`
Purpose/config: normalized legacy secureboot output with secboot vars template.  
Deps/role/risks/study: ensures secure feature inference consistent for legacy paths.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot-legacy-paths.xml`
Purpose/config: sparse legacy secureboot input.  
Deps/role/risks/study: parser compatibility case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot.x86_64-latest.args`
Purpose/config: modern secureboot manual args baseline.  
Deps/role/risks/study: checks q35+smm secure global plus secboot code/vars pair.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot.x86_64-latest.xml`
Purpose/config: normalized modern secureboot output (`enrolled-keys=yes`).  
Deps/role/risks/study: central secure manual regression case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-secboot.xml`
Purpose/config: sparse secureboot manual input.  
Deps/role/risks/study: tests template autofill under explicit secure loader.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-sev-snp.x86_64-latest+amdsev.args`
Purpose/config: expected args for manual EFI + SEV-SNP using stateless `OVMF.amdsev.fd`.  
Deps/role/risks/study: depends on SNP guest object and confidential machine flag; risk policy mismatch.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-sev-snp.x86_64-latest+amdsev.xml`
Purpose/config: normalized output for manual SEV-SNP EFI with `loader stateless='yes'`.  
Deps/role/risks/study: validates confidential-guest constraints in manual firmware mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-sev-snp.xml`
Purpose/config: sparse SEV-SNP manual input with explicit loader path.  
Deps/role/risks/study: manual+launchSecurity interoperability case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-stateless.x86_64-latest.args`
Purpose/config: expected args for manual stateless EFI (no nvram).  
Deps/role/risks/study: baseline stateless behavior in manual mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-stateless.x86_64-latest.xml`
Purpose/config: normalized manual stateless output.  
Deps/role/risks/study: parser/formatter retention test for `stateless='yes'`.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-stateless.xml`
Purpose/config: sparse manual stateless input.  
Deps/role/risks/study: rule anchor for no-nvram path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-tdx.x86_64-latest+inteltdx.args`
Purpose/config: expected args for Intel TDX guest with EFI ROM loader and rich `tdx-guest` object parameters.  
Deps/role/risks/study: depends on TDX-capable QEMU/KVM and qgs socket; risk is policy/measurement field mis-serialization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-tdx.x86_64-latest+inteltdx.xml`
Purpose/config: normalized manual EFI+TDX output with `launchSecurity type='tdx'` fields and secure firmware features.  
Deps/role/risks/study: high-value confidential computing integration test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-tdx.xml`
Purpose/config: sparse manual TDX input.  
Deps/role/risks/study: ensures XML schema captures TDX policy+measurements.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-aarch64.aarch64-8.2.0.err`
Purpose/config: version-gated error when QEMU lacks uefi-vars device support.  
Deps/role/risks/study: compatibility matrix guard by emulator capability.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-aarch64.aarch64-latest.args`
Purpose/config: expected manual aarch64 varstore args with `uefi-vars-sysbus`.  
Deps/role/risks/study: validates varstore device command generation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-aarch64.aarch64-latest.xml`
Purpose/config: normalized varstore-enabled aarch64 output.  
Deps/role/risks/study: checks template/path mapping to JSON varstore device.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-aarch64.xml`
Purpose/config: sparse manual varstore input (`path=/path/to/guest.json`).  
Deps/role/risks/study: schema and resolver coverage for manual varstore mode.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-q35.x86_64-8.2.0.err`
Purpose/config: x86 varstore capability gating error for older QEMU.  
Deps/role/risks/study: prevents unsupported `uefi-vars-x64` usage.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-q35.x86_64-latest.args`
Purpose/config: expected manual q35 varstore args with `-bios OVMF.qemuvars.fd` and `uefi-vars-x64` device.  
Deps/role/risks/study: validates x86 varstore pipeline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-q35.x86_64-latest.xml`
Purpose/config: normalized q35 varstore output with secure features yes.  
Deps/role/risks/study: confirms firmware DB chooses qemuvars template JSON.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi-varstore-q35.xml`
Purpose/config: sparse manual q35 varstore input.  
Deps/role/risks/study: schema baseline for varstore path with explicit loader.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi.x86_64-latest.args`
Purpose/config: baseline expected args for manual non-secure EFI on i440fx with pflash code+vars.  
Deps/role/risks/study: central manual EFI regression anchor.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi.x86_64-latest.xml`
Purpose/config: normalized baseline manual EFI output (secure-boot/enrolled-keys no).  
Deps/role/risks/study: used widely for parser canonicalization checks.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-efi.xml`
Purpose/config: sparse baseline manual EFI input.  
Deps/role/risks/study: entry case when auto firmware is disabled.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-acpi-aarch64.aarch64-latest.err`
Purpose/config: negative rule: on aarch64, ACPI requires UEFI.  
Deps/role/risks/study: architecture-specific validator guard.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-acpi-aarch64.xml`
Purpose/config: invalid non-EFI aarch64 + ACPI input.  
Deps/role/risks/study: accompanies above error.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-acpi-q35.x86_64-latest.args`
Purpose/config: expected valid no-EFI+ACPI args on x86 q35 (plain BIOS-less default boot).  
Deps/role/risks/study: cross-architecture contrast with aarch64 rule.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-acpi-q35.x86_64-latest.xml`
Purpose/config: normalized non-EFI ACPI-enabled x86 output.  
Deps/role/risks/study: baseline no-firmware explicit path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-acpi-q35.xml`
Purpose/config: sparse non-EFI ACPI input for q35.  
Deps/role/risks/study: parser/validator baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-aarch64.aarch64-latest.args`
Purpose/config: expected args for aarch64 virt without EFI and without ACPI.  
Deps/role/risks/study: valid minimal machine path (`gic-version=2` retained).

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-aarch64.aarch64-latest.xml`
Purpose/config: normalized minimal aarch64 no-EFI/no-ACPI output.  
Deps/role/risks/study: baseline architecture-default boot path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-aarch64.xml`
Purpose/config: sparse minimal aarch64 input.  
Deps/role/risks/study: core fallback scenario.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-q35.x86_64-latest.args`
Purpose/config: expected minimal x86 q35 args without EFI/ACPI.  
Deps/role/risks/study: baseline no-firmware/no-acpi generation path.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-q35.x86_64-latest.xml`
Purpose/config: normalized minimal x86 output.  
Deps/role/risks/study: parser defaulting checks for controllers/devices.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/firmware-manual-noefi-noacpi-q35.xml`
Purpose/config: sparse minimal q35 input.  
Deps/role/risks/study: fallback sanity case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/floppy-drive-fat.x86_64-latest.args`
Purpose/config: expected args mapping floppy `type='dir'` + `driver type='fat'` to QEMU `vvfat` blockdev + floppy device.  
Deps/role/risks/study: depends on vvfat support; risk is host-dir exposure semantics and readonly enforcement.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/floppy-drive-fat.x86_64-latest.xml`
Purpose/config: normalized output with explicit floppy disk, fdc controller, bootindexA global.  
Deps/role/risks/study: integration of legacy floppy bus with modern blockdev syntax.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/floppy-drive-fat.xml`
Purpose/config: sparse floppy FAT input.  
Deps/role/risks/study: baseline for vvfat translation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p-ccw.s390x-latest.args`
Purpose/config: expected s390x args for two 9p shares over `virtio-9p-ccw`, plus virtio disk and ccw addresses.  
Deps/role/risks/study: depends on s390 ccw device model and fsdev security models; risk is accessmode mapping errors.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p-ccw.s390x-latest.xml`
Purpose/config: normalized s390x XML with ccw addresses and 9p filesystem definitions.  
Deps/role/risks/study: validates arch-specific device addressing and added s390 panic device.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p-ccw.xml`
Purpose/config: sparse s390x 9p input (passthrough + mapped).  
Deps/role/risks/study: parser coverage for ccw 9p defaults.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p.x86_64-latest.args`
Purpose/config: expected x86 args for three virtio-9p shares (passthrough, mapped+immediate, mapped+readonly).  
Deps/role/risks/study: depends on `-fsdev local` options and `virtio-9p-pci`; risk is security_model/wrpolicy mis-translation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p.x86_64-latest.xml`
Purpose/config: normalized x86 XML with explicit PCI addresses and readonly share.  
Deps/role/risks/study: regression anchor for 9p option matrix.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/fs9p.xml`
Purpose/config: sparse x86 9p input baseline.  
Deps/role/risks/study: schema round-trip for filesystem devices.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid-auto.x86_64-latest.args`
Purpose/config: expected args adding `vmgenid` device with auto-generated GUID from `<genid/>`.  
Deps/role/risks/study: tests libvirt genid autogeneration and deterministic normalization.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid-auto.x86_64-latest.xml`
Purpose/config: normalized output includes concrete generated `<genid>...`.  
Deps/role/risks/study: integration of domain metadata into QEMU device config.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid-auto.xml`
Purpose/config: input with empty `<genid/>` requesting auto generation.  
Deps/role/risks/study: lifecycle test for persisted generated value.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid.x86_64-latest.args`
Purpose/config: expected args with explicit vmgenid GUID from input.  
Deps/role/risks/study: validates direct passthrough to `-device vmgenid`.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid.x86_64-latest.xml`
Purpose/config: normalized output preserving explicit genid value.  
Deps/role/risks/study: parser canonicalization of user-provided GUID.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/genid.xml`
Purpose/config: sparse explicit genid input.  
Deps/role/risks/study: baseline explicit-path test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-address.x86_64-latest.args`
Purpose/config: expected args for DBus display backend with explicit socket address, GL on, rendernode path.  
Deps/role/risks/study: depends on QEMU dbus display/GL support; risk is rendernode permission issues.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-address.x86_64-latest.xml`
Purpose/config: normalized XML `<graphics type='dbus' address='...'><gl .../>`.  
Deps/role/risks/study: validates XML<->argv mapping for dbus display options.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-address.xml`
Purpose/config: equivalent canonical XML case for dbus address+GL.  
Deps/role/risks/study: used for format/round-trip stability.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-audio.x86_64-latest.args`
Purpose/config: expected args connecting DBus graphics P2P mode with DBus audiodev (`mixing-engine=false`) and disk boot device.  
Deps/role/risks/study: multi-subsystem integration (graphics/audio/storage); risk is audio backend option drift.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-audio.x86_64-latest.xml`
Purpose/config: normalized XML with `<graphics type='dbus' p2p='yes'><audio id='1'/>` and `<audio type='dbus'>`.  
Deps/role/risks/study: checks linkage by audio id.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-audio.xml`
Purpose/config: canonical XML variant of DBus graphics+audio.  
Deps/role/risks/study: round-trip durability.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-chardev.x86_64-latest.args`
Purpose/config: expected args exposing ISA serial over DBus chardev channel plus dbus display p2p.  
Deps/role/risks/study: depends on qemu dbus chardev driver; risk is channel name collisions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-chardev.x86_64-latest.xml`
Purpose/config: normalized XML for `<serial type='dbus'>` and paired `<console type='dbus'>`.  
Deps/role/risks/study: validates serial/console dual mapping to one channel.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-chardev.xml`
Purpose/config: canonical XML equivalent for dbus serial console case.  
Deps/role/risks/study: schema and formatter stability.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-p2p.x86_64-latest.args`
Purpose/config: expected args for plain DBus display with `p2p=on`.  
Deps/role/risks/study: lightweight graphics backend feature test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-p2p.x86_64-latest.xml`
Purpose/config: normalized XML with `<graphics type='dbus' p2p='yes'/>`.  
Deps/role/risks/study: checks boolean mapping on dbus display.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-p2p.xml`
Purpose/config: canonical XML variant for same p2p case.  
Deps/role/risks/study: round-trip baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-usbredir.x86_64-latest.args`
Purpose/config: expected args for DBus display with two USB redirection DBus chardevs.  
Deps/role/risks/study: depends on `usb-redir` and dbus chardev; risk is duplicate channel semantics.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-usbredir.x86_64-latest.xml`
Purpose/config: normalized XML with two `<redirdev type='dbus'>` entries.  
Deps/role/risks/study: validates multiplicity and mapping to chardev devices.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus-usbredir.xml`
Purpose/config: sparse/canonical usbredir dbus XML.  
Deps/role/risks/study: schema coverage for dbus redirection.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus.x86_64-latest.args`
Purpose/config: baseline DBus graphics args with libvirt-managed dbus socket address.  
Deps/role/risks/study: core dbus graphics integration test.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus.x86_64-latest.xml`
Purpose/config: normalized XML shows `<graphics type='dbus'/>` (address abstracted).  
Deps/role/risks/study: verifies address may be runtime-managed, not persisted.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-dbus.xml`
Purpose/config: canonical dbus graphics XML baseline.  
Deps/role/risks/study: round-trip/reference case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless-rendernode.x86_64-latest.args`
Purpose/config: expected args for `-display egl-headless` with explicit rendernode and disk/video.  
Deps/role/risks/study: depends on host DRM node; risk is device access permissions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless-rendernode.x86_64-latest.xml`
Purpose/config: normalized XML `<graphics type='egl-headless'><gl rendernode='...'/></graphics>`.  
Deps/role/risks/study: checks rendernode propagation.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless-rendernode.xml`
Purpose/config: canonical XML for egl-headless rendernode case.  
Deps/role/risks/study: schema stability case.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless.x86_64-latest.args`
Purpose/config: expected args for egl-headless graphics (rendernode still present in argv by environment/test harness).  
Deps/role/risks/study: validates backend activation; risk is implicit host-node assumptions.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless.x86_64-latest.xml`
Purpose/config: normalized XML with plain `<graphics type='egl-headless'/>`.  
Deps/role/risks/study: tests abstraction where runtime details need not persist.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-egl-headless.xml`
Purpose/config: canonical egl-headless XML baseline.  
Deps/role/risks/study: serializer/parser round-trip check.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-listen-network.x86_64-latest.args`
Purpose/config: expected VNC args bound to network-resolved address (`192.168.122.1:3`) with audio none.  
Deps/role/risks/study: depends on network object resolution; risk is host-network-dependent address mapping.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-listen-network.x86_64-latest.xml`
Purpose/config: normalized XML keeps `<listen type='network' network='nat-network;'/>` and fixed port.  
Deps/role/risks/study: tests virtual-network indirection vs concrete CLI host binding.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-listen-network.xml`
Purpose/config: sparse VNC listen-network input.  
Deps/role/risks/study: parser baseline for network-based listen spec.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-rdp.x86_64-latest.args`
Purpose/config: expected argv unexpectedly centers on DBus display + dbus audio/usbredir despite XML including RDP; likely test for coexistence/selection behavior.  
Deps/role/risks/study: dependency on dbus backend; risk is confusing precedence between multiple `<graphics>` entries.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-rdp.x86_64-latest.xml`
Purpose/config: normalized XML includes both dbus and rdp graphics plus dbus audio/redir.  
Deps/role/risks/study: integration role is multi-graphics config behavior; risk is backend conflict ambiguity.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-rdp.xml`
Purpose/config: canonical XML for dual graphics (dbus+rdp).  
Deps/role/risks/study: study precedence rules and whether RDP is driver-handled externally.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl-egl-headless.x86_64-latest.err`
Purpose/config: negative rule: `egl-headless` allowed only with VNC or SPICE, not SDL.  
Deps/role/risks/study: guards unsupported graphics combination matrix.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl-egl-headless.xml`
Purpose/config: invalid input combining SDL and egl-headless graphics.  
Deps/role/risks/study: pair for above error; prevents invalid multi-graphics setups.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl-fullscreen.x86_64-latest.args`
Purpose/config: expected SDL args with environment `DISPLAY`, `XAUTHORITY`, and `-full-screen`.  
Deps/role/risks/study: depends on host X11 env; risk is env leakage in daemonized contexts.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl-fullscreen.x86_64-latest.xml`
Purpose/config: normalized XML for SDL fullscreen with display/xauth attributes.  
Deps/role/risks/study: maps XML attrs to process env + CLI flags.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl-fullscreen.xml`
Purpose/config: canonical fullscreen SDL input/output form.  
Deps/role/risks/study: round-trip baseline.

## `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/graphics-sdl.x86_64-latest.args`
Purpose/config: expected SDL non-fullscreen args (with X11 env and VGA video device) for standard SDL graphics path.  
Deps/role/risks/study: depends on local display server; integration baseline for SDL backend; risk is headless host incompatibility.

## Study Notes (cross-cutting)
- This group is mostly **qemuxmlconfdata golden tests**: each scenario usually has `input.xml` (request), `latest.xml` (canonical expanded XML), and `latest.args` (exact QEMU CLI expectation), with `.err` for negative validation.
- High-value themes: firmware autoselection vs manual mode boundaries, secure boot/SMM coupling, stateless vs nvram constraints, confidential-computing firmware constraints (SEV/SEV-SNP/TDX), new varstore devices, and graphics backend combinatorics.
- Fast review strategy: read `*.err` first (hard rules), then compare each `input.xml` against `latest.xml` for normalization logic, then inspect `*.args` for true runtime semantics and backend/device wiring.

