# Research: sources/base-system/efivar/tests/machine1/data/MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292

Source group: `group-002011-d0d245b82bb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work item `group-002011-d0d245b82bb4` research notes

`Context note:` These files are binary fixtures under `efivar/tests/machine1/data`. Most begin with a 4-byte EFI attribute mask (`0x07` NV+BS+RT, `0x06` BS+RT, `0x27` includes authenticated/time-based write). Integration is primarily with efivar parsing/tests, firmware behavior emulation, and tooling like `efibootmgr`/fwupd-style variable readers.

### `AMITCGPPIVAR-a8a2093b-fefa-43c1-8e62-ce526847265e`
Small AMI vendor blob, mostly zeroed. Likely setup/state placeholder. Risk: opaque vendor format and no schema in-tree.

### `AMITSESetup-c811fa38-42c8-4579-a9bb-60e94eddfb34`
AMI TSE setup variable payload with near-empty/default-looking bytes. Integration role: AMI setup state fixture. Risk: parser assumptions about length/default terminators.

### `AWVC-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Very small vendor flag-like variable. Likely ACPI/firmware policy toggle. Risk: unknown semantics; only safe to treat as opaque bytes.

### `AmiGopOutputDp-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Contains an EFI device path structure for GOP/console output. Important for device-path decoding tests. Risk: malformed node handling/end-node validation.

### `AmtResetbyFlag-9482539b-7c17-44ed-b68c-2c8f7f33b7b2`
Boolean-ish reset flag (`0x01`). Likely AMT/management reset coordination. Risk: stale one-shot flags in replayed fixtures.

### `AssetTag-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Short variable, effectively empty/placeholder asset tag. Integration with SMBIOS/asset workflows. Risk: empty vs unset interpretation.

### `AuditMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Standard Secure Boot state variable (`AuditMode`) currently `0`. Dependency: UEFI secure-boot state machine semantics. Risk: confusing with `SetupMode`/`DeployedMode`.

### `BRDS-42780dd5-9a7d-404c-80e4-7f7094360394`
Vendor-specific binary config block. Likely board/radio/ACPI data. Risk: unsupported GUID schema; must stay opaque.

### `BiosGuardCapsuleVariable-368b3153-563d-4610-8d94-47a9fa8c4c16`
Intel/Dell BIOS Guard capsule-related state blob. Integration with firmware update security path. Risk: interpreting security-critical blobs incorrectly.

### `BiosGuardRecoveryAddressVariable-368b3152-563d-4670-8d94-47a9fa8c4c16`
Contains a recovery address/pointer-like value. Role: BIOS Guard recovery metadata. Risk: architecture/endianness assumptions.

### `Boot0000-8be4df61-93ca-11d2-aa0d-00e098032b8c`
EFI load option for `Fedora`, device path to `\EFI\fedora\shimx64.efi`. Key symbols: `EFI_LOAD_OPTION`, UTF-16 description, file path node. Risk: UTF-16 and path-node parsing bugs.

### `Boot0001-8be4df61-93ca-11d2-aa0d-00e098032b8c`
EFI load option for `Linux Firmware Updater`, same shim path plus optional args/path for `fwupdx64.efi`. Integration with capsule update boot flow. Risk: optional data parsing.

### `BootCurrent-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Current boot entry index (`0000`). Dependency: Boot Manager variables. Risk: stale fixture if Boot#### set changes.

### `BootFFF6-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell recovery/service Boot#### entry (`BiosConnect`). Device-path based. Risk: nonstandard high-number boot entries handling.

### `BootFFF7-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell vendor boot entry (`Fix my Dell`). Same structural pattern as other `BootFFF*`. Risk: treating vendor entries as standard OS entries.

### `BootFFF8-5990c250-676b-4ff7-8a0d-529319d0b254`
Another Dell `Fix my Dell` entry duplicate-like payload. Risk: dedup logic assumptions.

### `BootFFFB-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell `Diagnostic Boot` option. Integration with OEM diagnostics chain.

### `BootFFFC-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell `Temporary Boot Menu` entry. Risk: temporary/service entries persisting unexpectedly.

### `BootFFFD-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell `Graphic Setup` entry.

### `BootFFFE-5990c250-676b-4ff7-8a0d-529319d0b254`
Dell `Text Setup` entry.

### `BootList-65cbd9d9-ab77-4a61-b288-2763405d588a`
Small boot-list selector/count style variable. Vendor-specific boot manager metadata.

### `BootOptionSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
UEFI Boot Manager capability bitmask (`0x00000313`-like). Dependency: spec-defined option support flags. Risk: bitmask drift across firmware versions.

### `BootOrder-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Boot order array appears `[0000, 0001]`. Integration with `Boot####` variables. Risk: orphan indices.

### `ConIn-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Console input variable with multi-instance device paths. Key: device path instance separators/end nodes.

### `ConInDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Device-only variant of `ConIn` (without NV attr). Used for active console path enumeration.

### `ConOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Console output device path (likely GOP). Integration with display output selection.

### `ConOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Device-only counterpart to `ConOut`.

### `CpuSetupVolatileData-b08f97ff-e6e8-4193-a997-5e9e9b0adb32`
CPU setup volatile state blob. Vendor firmware-owned structure. Risk: no forward-compat schema.

### `CpuSmm-90d93e09-4e91-4b3d-8c77-c82ff10e3c81`
Small SMM/CPU flag set. Likely runtime security/setup status.

### `CurrentPolicy-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Policy variable with authenticated attr (`0x27`). Likely Windows Secure/Code Integrity policy marker. Risk: auth-variable parsing path.

### `DDIAG_BHISTORY-1358e20b-0e48-4f06-8ddd-8809b8a74d6c`
Diagnostic boot history records (multiple timestamp/counter-like entries). Integration with OEM diagnostics UI.

### `DefaultBootOrder-45cf35f6-0d6e-4d04-856a-0370a5b16f53`
Default boot order list appears to include `0000,0001,0002`. Used for reset-to-default logic.

### `DellBrightnessValue-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Dell setup brightness value (`0x05`). Risk: interpreting numeric scale without schema.

### `DellMonotonicCounter-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Monotonic counter bytes for Dell firmware logic. Dependency: counter increment semantics.

### `DellSecureBootMode-7b59104a-c00d-4158-87ff-f04d6396a915`
Secure boot mode flag under Dell GUID. Risk: conflict with global `SecureBoot` interpretation.

### `DellVar01-e224eaa0-4358-6ac8-3cce-daa44e54f638`
Opaque vendor variable placeholder.

### `DeployedMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Standard secure-boot deployment state (`1` here). Depends on SetupMode/AuditMode transitions.

### `DeploymentModeNv-97e8965f-c761-4f48-b6e4-9ffa9cb2a2d6`
Vendor deployment mode byte (`3`). OEM-specific secure policy state.

### `EWRD-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Opaque medium-sized vendor config. Likely platform ACPI/power/radio calibration data.

### `EfiTime-9d0da369-540b-46f8-85a0-2b5f2c301e15`
Short time-related value (`year-like bytes visible`). Likely firmware timestamp marker.

### `Ep-73dad563-8f27-42af-918f-8651eb0a93ef`
Binary blob containing GUID-like content and counters. Purpose unclear; treat as opaque test payload.

### `ErrOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Error console output device path. Same decode concerns as `ConOut`.

### `ErrOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Device-only variant of `ErrOut`.

### `FPDT_Volatile-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Firmware Performance Data Table volatile pointer/value. Integration with boot performance telemetry.

### `FWUPDATE_DEBUG_LOG-0abba7dc-e516-4167-bbf5-4d9d1c739416`
UTF-16 debug log from fwupd EFI app; shows capsule discovery, file open, size read, GUID match, capability query success. High-value symbol strings include `find_updates`, `add_capsule`, `QueryCapsuleCapabilities`. Risk: parsing UTF-16 log boundaries/newlines.

### `FastBootOption-b540a530-6978-4da7-91cb-7207d764d262`
Complex Windows fast-boot load option; path to `\EFI\Microsoft\Boot\bootmgfw.efi` and BCD object text. Integration with Windows boot manager.

### `GNVS_PTR-0a602c5b-05a0-40c4-9181-edcd891d0003`
Pointer-like value to GNVS region (ACPI global NVS). Risk: address width assumptions.

### `GPC-42780dd5-9a7d-404c-80e4-7f7094360394`
Opaque vendor config block (variant A).

### `GPC-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Opaque vendor config block (variant B).

### `GPC-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Opaque vendor config block (variant C). Study note: same name across GUIDs suggests per-domain configs.

### `GsetLegacyIplDefaultValue-3a21751e-bd32-4825-8754-82a47f01b09b`
Legacy IPL default boot policy structure. Contains booleans and arrays; likely boot fallback defaults.

### `GsetUefiIplDefaultValue-7f3301c7-2405-4765-aa2e-d9ed28aea950`
UEFI IPL default policy structure, parallel to legacy variant.

### `HiiDB-1b838190-4625-4ead-abc9-cd5e6af18fe0`
HII database pointer/handle-like bytes. Integration with setup forms/string packages.

### `InternalHddFlag-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Boolean internal HDD presence/priority flag (`1`).

### `IsRTCBad-65cbd9d9-ab77-4a61-b288-2763405d588a`
RTC health flag (`0` means good). Risk: inverted interpretation.

### `KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Authenticated KEK variable (`0x27`) with EFI Signature Lists and X.509 certs (Dell + Microsoft chain material). Critical secure-boot trust anchor data.

### `KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Default KEK database, same-style ESL/X.509 content without NV attr. Used for reset/default restoration logic.

### `Kernel_ATPSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Kernel SI status flag (`1`). One of multiple policy/status leaves.

### `Kernel_DriverSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Driver SI status flag (`1`).

### `Kernel_EntRevokeSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Enterprise revoke SI status (`1`).

### `Kernel_RvkSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Revoke SI status (`1`).

### `Kernel_SiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Overall SI status (`1`).

### `Kernel_SkuSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
SKU SI status (`1`).

### `Kernel_WinSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Windows SI status (`1`). Integration role: set of related policy flags for OS/firmware trust pipeline.

### `KvmActive-f7f70708-b3c0-4be0-b00c-ae91da4adc03`
KVM-over-IP active flag (`0`).

### `LastKnownGoodConfig-c54906f9-eb09-4457-a007-4154652fcfa5`
Very large AMI “last known good” config container; embeds setup-like records, names (`AMITSESetup`, `Setup`, `Timeout`, `UsbSupport`) and many arrays/tables. High integration importance for restoring bootable settings. Major risk: undocumented packed format and offset sensitivity.

### `MaximumTableSize-4b3082a3-80c6-4d7e-9cd0-583917265df1`
SMBIOS/firmware table size value (`0x1d61`-like). Dependency: SMBIOS handoff consumers.

### `MeSetupStorage-5432122d-d034-49d2-a6de-65a829eb4c74`
Intel ME setup storage bits/flags. Opaque but structured small payload.

### `MemoryOverwriteRequestControl-e20939be-32d4-41be-a150-897f85d49829`
MOR control variable (`0` here). Security relevance: memory clear-on-reset request.

### `MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292`
Lock state for MOR control (`0`). Risk: lock semantics differ by firmware.

### `MonotonicCounter-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Small monotonic counter (`0x9d`-like current value). Integration with firmware event ordering.

### `NBGopPlatformData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Tiny GOP platform data flag block.

### `NetworkStackVar-d1405d16-7afc-4695-bb12-41459d3695a2`
Network stack setup flags (`PXE/IPv4/IPv6`-style booleans likely). Integration with UEFI network boot path.

### `OfflineUniqueIDEKPub-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
Large binary public-key material (IDEK pubkey). Security-sensitive payload; likely paired with checksum var.

### `OfflineUniqueIDEKPubCRC-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
CRC/check value for `OfflineUniqueIDEKPub`.

### `OsExtenedType-dd7f0389-ab93-4dbe-998b-c9c5ca8f97d8`
OS type extension byte (`0x06`). Vendor OS classification marker.

### `OsIndications-8be4df61-93ca-11d2-aa0d-00e098032b8c`
UEFI `OsIndications` bitfield, currently zeroed in this snapshot.

### `OsIndicationsSupported-8be4df61-93ca-11d2-aa0d-00e098032b8c`
UEFI supported indications bitmask (`0x3`-like). Dependency: runtime services contracts.

### `OsType-a66919d2-6c45-403e-b00a-9bce58e97315`
Small OS-type code (`0x80`-ish).

### `PCI_COMMON-aca9f304-21e2-4852-9875-7ff4881d67a5`
PCI common setup state with a few flags/counters. Firmware setup integration.

### `PK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Platform Key authenticated variable with Dell Platform Key certificate chain. Root of Secure Boot trust management.

### `PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Default PK data (restore baseline). Same ESL/X.509 parsing dependencies.

### `PlatformLang-8be4df61-93ca-11d2-aa0d-00e098032b8c`
ASCII language code `en-US`.

### `PlatformLangCodes-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Supported language list `en-US;x-UEFI`.

### `PreMonotoicCount-65cbd9d9-ab77-4a61-b288-2763405d588a`
Pre-monotonic counter value (zeroed). Typo in name appears intentional/vendor-defined.

### `RstOptaneConfig-4da4f952-2516-4d06-8975-65036403a8c7`
Intel RST/Optane config flag (`0`).

### `SADS-42780dd5-9a7d-404c-80e4-7f7094360394`
Small vendor state (`...02`). Likely platform policy/calibration.

### `SADS-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Same-name variant under another GUID.

### `SADS-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Third SADS variant; indicates multi-domain config separation.

### `SIDSUPPORT-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
Single-byte support flag (`1`).

### `SMBIOS_ENTRY_ADDR-0a602c5b-05a0-40c4-9181-edcd891d0036`
Pointer/address to SMBIOS entry structure.

### `SOFTWAREGUARDSTATUS-9cb2e73f-7325-40f4-a484-659bb344c3cd`
Intel SGX/software guard status flag (0).

### `SPLC-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Vendor blob with pointer-like trailing words (`...0x7530`). Possibly ACPI/thermal table linkage.

### `SPLC-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Parallel SPLC entry for another GUID domain.

### `SataPortNumber-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
SATA port count/index value (`0x03`-ish). Storage topology marker.

### `SecureBoot-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Standard `SecureBoot` state (`1` enabled). Dependency: PK/KEK/db/dbx consistency.

### `ServiceTag-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Short Dell service-tag status/value (`1` in this fixture).

### `SetUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65`
Update count integer (`0x20`). Likely firmware update retry/state counter.

### `Setup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Large Dell/AMI setup configuration blob with many packed options and tables. Core integration point for BIOS menu state replay. Risk: binary layout changes across BIOS versions.

### `SetupCpuFeatures-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Compact CPU feature toggles (many boolean bytes). Useful for setup-option decoding tests.

### `SetupMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Secure Boot `SetupMode` (`0` indicates deployed/user mode, not setup).

### `SignatureSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
List of supported signature type GUIDs (e.g., hash/cert algorithms). Dependency: ESL signature-type decoding.

### `SimpleBootFlag-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Simple boot mode flag (`2`).

### `SimpleBootFlagBackUp-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Backup copy of simple boot flag (`2`), used for recovery/rollback.

### `SmbiosEntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
SMBIOS entry point pointer table variable.

### `SmbiosScratchBuffer-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Scratch buffer pointer/value for SMBIOS updates.

### `SmbiosV3EntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
SMBIOS v3 entry point table pointer.

### `SolActive-f7f70708-b3c0-4be0-b00c-ae91da4adc03`
Serial-over-LAN active flag (`0`).

### `StdDefaults-4599d26f-1a11-49b8-b91f-858745cff824`
Massive defaults container; starts with `NVAR` and embeds multiple named vars (`Setup`, `PlatformLang`, `Timeout`, `UsbSupport`, etc.). Integration: factory/default reset state source. Risk: nested-record parsing and partial corruption tolerance.

### `TPMPERBIOSFLAGS-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
TPM per-BIOS flags, includes extra word (`0x0070`). Security/attestation behavior marker.

### `TPM_NVSelection-8e1a7a52-df0d-460d-a825-d08acf2bb44d`
TPM NV selection flag (`0`).

### `TbtPresentStatusOnPost-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Thunderbolt present-at-POST indicator (`1`).

### `TbtSetupVolatileData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Thunderbolt volatile setup data (small flag payload).

### `Timeout-8be4df61-93ca-11d2-aa0d-00e098032b8c`
UEFI Boot Manager timeout (`0` seconds).

### `TpmServFlags-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
TPM service flags with pointer/value bytes. Vendor-specific service state.

### `UnlockIDCopy-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
Binary token/copy of unlock identifier; security-sensitive opaque blob.

### `UsbSupport-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
USB support setup structure (enabled plus sub-option bytes). Integration with pre-boot USB stack policy.

### `UserBootOrder-65cbd9d9-ab77-4a61-b288-2763405d588a`
User-specific boot order storage, fixed-size/mostly empty in this fixture.

### `UserBootOrderCount-65cbd9d9-ab77-4a61-b288-2763405d588a`
Count for user boot order entries (`1` plus padding).

### `UserDefaults-c54906f9-eb09-4457-a007-4154652fcfa5`
Large user-defaults blob similar to `LastKnownGoodConfig`; includes setup payload snapshots and named records. Integration: user reset profile restoration.

### `VendorKeys-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Secure boot `VendorKeys` state (`0`), indicates platform/user key ownership mode.

### `WAND-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Vendor binary with repeated `0x32` values; likely wireless/antenna domain config. Opaque format.

### `WGDS-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Vendor table-like values (`0x80` repeated etc.), likely platform policy data.

### `WRDD-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Short vendor marker (`"PA"` bytes). Often appears in radio/power domains; treat opaque.

### `WRDD-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Same logical variable under alternate GUID domain.

### `WRDS-92daaf2f-c02b-455b-b2ec-f5a3594f4aea`
Vendor config block (longer variant).

### `WRDS-c07a1f7c-fa13-4fcb-92ca-3b32bc092e13`
Shorter variant of WRDS in different GUID space.

### `db-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
Authenticated Secure Boot allowlist (`db`) with Dell/Microsoft cert chains and signatures. Critical for boot image acceptance.

### `dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Default allowlist database for restore operations; same ESL/X.509 parse dependencies.

### `dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
Authenticated denylist (`dbx`) with large sequence of revoked signature hashes/certs. Critical security control; high parsing and update-safety importance.

### `dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Default dbx revoke database payload.

### `ePSAVersion-66b36b33-8094-424d-ba45-e876d62c45c1`
ASCII version string `4400.06` for Dell ePSA diagnostics.

### `fwupd-ce945437-7358-49f1-95d8-6b694a10a755-0-0abba7dc-e516-4167-bbf5-4d9d1c739416`
fwupd capsule descriptor variable: includes update GUID, flags, and device path `\EFI\fedora\fw\fwupd-ce945437-...cap`. Integration with EFI capsule staging and reboot processing.

### `fwupd-ux-capsule-0abba7dc-e516-4167-bbf5-4d9d1c739416`
Second fwupd capsule descriptor (`fwupd-...cap` path with different GUID). Same integration/risk profile as above; validates multi-capsule handling.

