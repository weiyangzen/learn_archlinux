# Research: sources/base-system/efivar/tests/machine3/data/AmiHardwareSignatureSetupUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65

Source group: `group-002015-9cb0d30faa65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AMD_PBS_SETUP-a339d746-f678-49b3-9fc7-54ce0f9df226`
Purpose: Vendor AMD PBS setup varstore blob (platform/OC/IO tuning state).
Key symbols/config: `attr=0x07` (NV+BS+RT); payload is dense binary with repeated bitfields and offsets, not self-describing.
Dependencies/integration: Coupled with `AmdSetup`/`AOD_SETUP`; consumed by firmware setup forms and mirrored in defaults snapshots.
Risks/study notes: High schema risk; safe analysis needs IFR/formset mapping for this GUID.

### `AMD_RAID-fe26a894-d199-47d4-8afa-070e3d54ba86`
Purpose: AMD RAID feature flag/state.
Key symbols/config: `attr=0x07`; payload appears zero/disabled.
Dependencies/integration: Used by RAID menu/driver enable flow.
Risks/study notes: Tiny opaque var; semantics require vendor IFR or driver source.

### `AMITCGPPIVAR-a8a2093b-fefa-43c1-8e62-ce526847265e`
Purpose: AMI TCG/TPM policy storage.
Key symbols/config: `attr=0x07`; all-zero body suggests default/unset.
Dependencies/integration: Interacts with TPM service flags and secure-boot policy vars.
Risks/study notes: Could be interpreted differently across AMI builds.

### `AMITSESetup-c811fa38-42c8-4579-a9bb-60e94eddfb34`
Purpose: AMI TSE (setup UI) persistent options.
Key symbols/config: `attr=0x07`; mostly zeros with trailing enable byte.
Dependencies/integration: UI behavior/state around setup browser.
Risks/study notes: Version-sensitive AMITSE layout.

### `AOD_SETUP-5ed15dc0-edef-4161-9151-6014c4cc630c`
Purpose: AMD overclocking/advanced options varstore.
Key symbols/config: `attr=0x07`; large structured payload with many scalar/toggle fields.
Dependencies/integration: Linked to OC UI (`VARSTORE_OCMR_SETTINGS_NAME`) and defaults container.
Risks/study notes: Writing without schema can brick boot/training.

### `AmdAcpiVar-79941ecd-ed36-49d0-8124-e4c31ac75cd4`
Purpose: AMD ACPI-related runtime/config flag.
Key symbols/config: `attr=0x06` (BS+RT, likely volatile), short payload (`0c` length marker + small fields).
Dependencies/integration: Firmware ACPI table/exposure behavior.
Risks/study notes: Probably regenerated at boot; low standalone meaning.

### `AmdSetup-3a997502-647a-4c82-998e-52ef9486a247`
Purpose: Main AMD setup varstore snapshot.
Key symbols/config: `attr=0x07`; very large binary with repeated masks/options.
Dependencies/integration: Core setup state for AMD firmware forms; co-evolves with `Setup` and `StdDefaults`.
Risks/study notes: Primary high-impact var; decode requires AMI IFR extraction.

### `AmiHardwareSignatureSetupUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65`
Purpose: Counter for setup/hardware signature updates.
Key symbols/config: `attr=0x07`; payload `01 00 00 00`.
Dependencies/integration: Used in AMI integrity/change tracking.
Risks/study notes: Counter desync may trigger setup reset behavior.

### `ApSyncFlagNv-ad3f6761-f0a3-46c8-a4cb-19b70ffdb305`
Purpose: AP sync/status marker.
Key symbols/config: `attr=0x07`; short nonzero value.
Dependencies/integration: Firmware internal synchronization.
Risks/study notes: Opaque implementation detail.

### `AsbkpInfo-cb825795-feb1-4c0b-894f-cc70f8064395`
Purpose: ASUS backup info metadata.
Key symbols/config: `attr=0x07`; includes small numeric fields (`08`, `01`).
Dependencies/integration: Related to setup backup/restore.
Risks/study notes: Mutating may break rollback logic.

### `AsusExtFancard-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Presence/config of ASUS external fan card.
Key symbols/config: `attr=0x07`; zero value (likely absent/disabled).
Dependencies/integration: Fan control UI/hardware detection.
Risks/study notes: Board-SKU dependent.

### `AsusFanSetupFeatures-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Fan setup feature capability bits.
Key symbols/config: `attr=0x07`; pattern of `02` entries indicates supported modes.
Dependencies/integration: Drives menu visibility/availability for QFan tuning.
Risks/study notes: Capability vs user setting fields can be confused.

### `AsusHwmSetupOneof-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Hardware monitor setup “oneof” selections.
Key symbols/config: `attr=0x07`; payload all `01`, likely defaults for one-of questions.
Dependencies/integration: HWM form rendering/selected options.
Risks/study notes: Semantics tied to IFR question IDs.

### `AsusNodePsu-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: ASUS node PSU state flag.
Key symbols/config: `attr=0x07`; zero payload.
Dependencies/integration: Platform power topology detection.
Risks/study notes: Likely unused on this machine profile.

### `AsusQFanSetupData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Full per-header QFan tuning table.
Key symbols/config: `attr=0x07`; repeated fan profile blocks (`duty/temp`-like tuples).
Dependencies/integration: Used by fan controller logic and setup UI.
Risks/study notes: Wrong field writes can cause thermal/noise issues.

### `AsusRomLayout-2e0585e9-2b5e-4f1e-bbeb-e632c5ef44b8`
Purpose: ROM layout metadata.
Key symbols/config: `attr=0x07`; small struct with offsets/sizes.
Dependencies/integration: Firmware update/recovery logic.
Risks/study notes: Potentially critical for capsule handling.

### `AsusSetupDataBackup-1111b056-c5e9-40ca-aba3-ec172533d814`
Purpose: Backup marker/data for setup settings.
Key symbols/config: `attr=0x07`; short blob with `02` pattern.
Dependencies/integration: Setup restore path.
Risks/study notes: Corruption may trigger defaults restore.

### `AutoDetectData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Auto-detected hardware/config summary.
Key symbols/config: `attr=0x06`; contains multiple small numeric capability fields.
Dependencies/integration: Pre-populates setup defaults from detected hardware.
Risks/study notes: Volatile-ish; probably rebuilt each boot.

### `BiosEventLog-4034591c-48ea-4cdc-864f-e7cb61cfd0f2`
Purpose: Human-readable BIOS change log.
Key symbols/config: `attr=0x07`; UTF-16 entries with timestamps and setting transitions (e.g., fTPM enable).
Dependencies/integration: Audit/troubleshooting path.
Risks/study notes: Useful ground truth for config mutations.

### `Boot0001-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: UEFI boot option entry #0001.
Key symbols/config: `attr=0x07`; description `Fedora`, device path to `\EFI\FEDORA\SHIM.EFI`.
Dependencies/integration: Referenced by `BootOrder`, `BootCurrent`, fast-boot vars.
Risks/study notes: Direct boot-chain integrity anchor.

### `BootCurrent-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Currently used boot option ID.
Key symbols/config: `attr=0x06`; value `0001`.
Dependencies/integration: Runtime status paired with `Boot####`.
Risks/study notes: Volatile runtime indicator, not persistent choice policy.

### `BootFromUSB-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Vendor USB-boot toggle.
Key symbols/config: `attr=0x07`; zero (disabled/false).
Dependencies/integration: Influences setup boot heuristics.
Risks/study notes: Vendor semantics may differ from standard `BootOrder`.

### `BootOptionSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Firmware-supported boot-option features bitmask.
Key symbols/config: `attr=0x06`; value `0x00000313` style mask.
Dependencies/integration: Guides OS tools (efibootmgr/firmware UI) on optional fields.
Risks/study notes: Decode by UEFI spec bit definitions.

### `BootOrder-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Persistent boot order list.
Key symbols/config: `attr=0x07`; contains only `0001`.
Dependencies/integration: Primary boot manager policy with `Boot####`.
Risks/study notes: Single-entry order increases recovery dependence on that entry.

### `CMOSfailflag-c89dc9c7-5105-472c-a743-b1621e142b41`
Purpose: CMOS failure indicator.
Key symbols/config: `attr=0x07`; zero value (no fail).
Dependencies/integration: POST/setup warning path.
Risks/study notes: Can trigger default reinit workflows.

### `ConIn-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Active console input device paths.
Key symbols/config: `attr=0x07`; EFI device path list terminated by `7f ff`.
Dependencies/integration: Boot manager console routing.
Risks/study notes: Device-path decoding needed for exact hardware mapping.

### `ConInDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Discovered/possible console input devices.
Key symbols/config: `attr=0x06`; similar path list to `ConIn`.
Dependencies/integration: Used by firmware to build `ConIn`.
Risks/study notes: Runtime-derived; may vary per boot hardware.

### `ConOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Active console output device path(s).
Key symbols/config: `attr=0x07`; compact device path list.
Dependencies/integration: Determines text/graphics output target during boot.
Risks/study notes: Misconfiguration can hide firmware UI output.

### `ConOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Candidate console output devices.
Key symbols/config: `attr=0x06`; mirrors `ConOut` topology.
Dependencies/integration: Discovery source for output routing.
Risks/study notes: Usually regenerated.

### `CurrentPolicy-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: Secure-policy state under Microsoft GUID namespace.
Key symbols/config: `attr=0x27` (includes authenticated bits); payload `0x02`.
Dependencies/integration: Interacts with secure boot/DBX policy evaluation.
Risks/study notes: Authenticated semantics require strict write rules.

### `DefaultBootOrder-45cf35f6-0d6e-4d04-856a-0370a5b16f53`
Purpose: Vendor/default boot order template.
Key symbols/config: `attr=0x07`; single `0001`.
Dependencies/integration: Used when restoring defaults.
Risks/study notes: Not always equal to current `BootOrder` on all systems.

### `DeploymentModeNv-97e8965f-c761-4f48-b6e4-9ffa9cb2a2d6`
Purpose: Deployment/provisioning mode toggle.
Key symbols/config: `attr=0x07`; zero.
Dependencies/integration: OEM provisioning and enterprise flows.
Risks/study notes: Unknown consequences if enabled without matching tooling.

### `DownCoreStatus-29749bad-401b-4f6d-b124-cece8c590c48`
Purpose: CPU downcore status.
Key symbols/config: `attr=0x07`; zero suggests full core config/default.
Dependencies/integration: CPU topology/SMT settings.
Risks/study notes: Coupled with AMD setup options.

### `EnWpData-cbab171f-f356-4009-baaa-6628353a0a29`
Purpose: Encrypted/write-protect related vendor payload.
Key symbols/config: `attr=0x06`; high-entropy data.
Dependencies/integration: Likely consumed by firmware security component.
Risks/study notes: Treat as opaque cryptographic blob.

### `ErrOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Error output console path.
Key symbols/config: `attr=0x07`; matches `ConOut` path structure.
Dependencies/integration: Error channel during firmware/runtime diagnostics.
Risks/study notes: Usually should align with output devices.

### `ErrOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Candidate error output devices.
Key symbols/config: `attr=0x06`; similar to `ErrOut`.
Dependencies/integration: Discovery pool for `ErrOut`.
Risks/study notes: Runtime-derived.

### `FPLayoutOrder-4db88a62-6721-47a0-9082-280b00323594`
Purpose: Front-panel/layout ordering list.
Key symbols/config: `attr=0x07`; sequence `5..9`.
Dependencies/integration: OEM UI ordering / hardware mapping.
Risks/study notes: Meaning of indices is board-specific.

### `FTMActiveFlag-4034591c-48ea-4cdc-864f-e7cb61cfd0f2`
Purpose: Factory test mode active flag.
Key symbols/config: `attr=0x07`; zero (inactive).
Dependencies/integration: Manufacturing/test code paths.
Risks/study notes: Should remain off in production profiles.

### `Fail_FLAG_POST-e9f78597-5151-4a3c-b17a-cad106f334f6`
Purpose: POST failure marker.
Key symbols/config: `attr=0x07`; zeroed status bytes.
Dependencies/integration: Boot failure recovery/reporting.
Risks/study notes: Useful for diagnosing boot-loop resets.

### `FastBootOption-b540a530-6978-4da7-91cb-7207d764d262`
Purpose: Fast boot cached option/device path.
Key symbols/config: `attr=0x07`; embeds EFI load option pointing to Fedora shim.
Dependencies/integration: Acceleration path parallel to `Boot0001`.
Risks/study notes: Stale cache can misdirect boot if entry changes.

### `FirstBootFlag-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: First-boot completion flag.
Key symbols/config: `attr=0x07`; nonzero.
Dependencies/integration: One-time initialization guards.
Risks/study notes: Reset may retrigger first-boot routines.

### `HddSmartInfo-a6f44860-b2e8-4fda-bd45-78368994b6ae`
Purpose: HDD SMART-related status.
Key symbols/config: `attr=0x07`; `01 00` style value.
Dependencies/integration: Setup SMART enable/display.
Risks/study notes: Minimal signal without disk inventory context.

### `HiiDB-1b838190-4625-4ead-abc9-cd5e6af18fe0`
Purpose: HII database handle/cache marker.
Key symbols/config: `attr=0x06`; short pointer-like payload.
Dependencies/integration: Firmware form package registry.
Risks/study notes: Usually firmware-internal, volatile.

### `KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Secure Boot Key Exchange Key database.
Key symbols/config: `attr=0x27` authenticated var; includes ASUS + Microsoft + Canonical cert chains.
Dependencies/integration: Authorizes updates to `db`/`dbx` and secure boot ecosystem.
Risks/study notes: High-security critical; any mutation needs signed update flow.

### `KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Factory/default KEK set.
Key symbols/config: `attr=0x06`; payload mirrors enrolled KEKs.
Dependencies/integration: Restore-defaults source for KEK.
Risks/study notes: Compare against `KEK` for drift/audit.

### `Kernel_ATPSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: Kernel security intelligence status (ATP channel).
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Microsoft policy/status group.
Risks/study notes: Exact semantics undocumented in this dataset.

### `Kernel_DriverSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: Driver SI status flag.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Same policy family as other `Kernel_*SiStatus`.
Risks/study notes: Treat as policy telemetry bit.

### `Kernel_RvkSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: Revocation SI status.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Likely DBX/revocation enforcement status.
Risks/study notes: Non-public schema.

### `Kernel_SiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: General kernel SI status.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Consolidated secure policy state.
Risks/study notes: Interpret jointly with sibling SI vars.

### `Kernel_SkuSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: SKU-specific SI status.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: SKU policy enforcement channel.
Risks/study notes: Vendor/OS-specific semantics.

### `Kernel_WinSiStatus-77fa9abd-0359-4d32-bd60-28f4e78f784b`
Purpose: Windows SI status flag.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Windows secure policy flow.
Risks/study notes: Not meaningful outside expected OS stack.

### `LastBoot-b540a530-6978-4da7-91cb-7207d764d262`
Purpose: Last boot option/cache record.
Key symbols/config: `attr=0x07`; starts with `0001` and zero-padded struct.
Dependencies/integration: Fast-boot heuristics alongside `FastBootOption`.
Risks/study notes: Diagnostic value for previous boot target.

### `MaximumTableSize-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Purpose: SMBIOS max table size metadata.
Key symbols/config: `attr=0x07`; value `0x1669` (little-endian).
Dependencies/integration: SMBIOS producer/consumer sizing.
Risks/study notes: Mismatch may affect table publication.

### `MemoryOverwriteRequestControl-e20939be-32d4-41be-a150-897f85d49829`
Purpose: MOR control bit (clear memory on next boot).
Key symbols/config: `attr=0x07`; zero (disabled).
Dependencies/integration: Security compliance controls.
Risks/study notes: Security-sensitive, often audited.

### `MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292`
Purpose: Lock for MOR control mutability.
Key symbols/config: `attr=0x07`; zero.
Dependencies/integration: Protects MOR from runtime tampering.
Risks/study notes: Lock state handling is firmware-specific.

### `MonotonicCounter-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
Purpose: Persistent monotonic counter.
Key symbols/config: `attr=0x07`; value `14`.
Dependencies/integration: Used by authenticated variable/capsule workflows.
Risks/study notes: Counter rollback would break auth assumptions.

### `MyFav-4034591c-48ea-4cdc-864f-e7cb61cfd0f2`
Purpose: BIOS “favorites” menu IDs.
Key symbols/config: `attr=0x07`; list of numeric identifiers.
Dependencies/integration: Setup UI personalization.
Risks/study notes: IDs map to hidden question catalog not included here.

### `NVRAM_Verify-15a9dd61-e4f8-4a99-80db-353b13d76490`
Purpose: NVRAM verification/status byte.
Key symbols/config: `attr=0x07`; short nonzero marker.
Dependencies/integration: Firmware integrity checks for var storage.
Risks/study notes: Unknown failure codes.

### `OfflineUniqueIDRandomSeed-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
Purpose: Random seed for offline unique ID generation.
Key symbols/config: `attr=0x07`; high-entropy 32-byte-like blob.
Dependencies/integration: Paired with CRC variable.
Risks/study notes: Sensitive entropy material; avoid logging in plaintext pipelines.

### `OfflineUniqueIDRandomSeedCRC-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
Purpose: CRC/checksum for seed integrity.
Key symbols/config: `attr=0x07`; 4-byte CRC value.
Dependencies/integration: Validates `OfflineUniqueIDRandomSeed`.
Risks/study notes: Must update together with seed.

### `OsIndications-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: OS->firmware indication bitmask.
Key symbols/config: `attr=0x07`; zero mask currently.
Dependencies/integration: Communicates requests like capsule/recovery behavior.
Risks/study notes: Runtime set/clear by OS boot stack.

### `OsIndicationsSupported-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Supported bits for `OsIndications`.
Key symbols/config: `attr=0x06`; value `0x00000003`.
Dependencies/integration: Capability contract for OS.
Risks/study notes: Spec-defined; safe to decode by UEFI docs.

### `PCI_COMMON-aca9f304-21e2-4852-9875-7ff4881d67a5`
Purpose: Vendor PCI-common config area.
Key symbols/config: `attr=0x07`; mostly zeros.
Dependencies/integration: Shared settings for PCI subsystems.
Risks/study notes: Opaque board-specific struct.

### `PK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Secure Boot Platform Key.
Key symbols/config: `attr=0x27`; contains ASUS PK X.509 cert.
Dependencies/integration: Root of trust controlling KEK enrollment.
Risks/study notes: Highest trust anchor; replacing enters setup/custom key flows.

### `PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Factory default PK.
Key symbols/config: `attr=0x06`; matches current PK content.
Dependencies/integration: Restore source for platform key.
Risks/study notes: Compare against `PK` to detect owner-key changes.

### `PcieSataModVar-5e9a565f-cdc0-413b-ad13-1fe8713ffdcd`
Purpose: PCIe/SATA mode selection field.
Key symbols/config: `attr=0x07`; repeated `02` bytes.
Dependencies/integration: Storage controller mode behavior.
Risks/study notes: Changes can affect boot disk visibility.

### `PlatformLang-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Active firmware UI language.
Key symbols/config: `attr=0x07`; `en-US`.
Dependencies/integration: Must be member of `PlatformLangCodes`.
Risks/study notes: Straightforward spec variable.

### `PlatformLangCodes-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Supported firmware languages list.
Key symbols/config: `attr=0x06`; semicolon-delimited RFC4646 tags.
Dependencies/integration: Validation set for `PlatformLang`.
Risks/study notes: Useful for portability tests.

### `PreVgaInfo-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Pre-VGA initialization info.
Key symbols/config: `attr=0x07`; short numeric payload.
Dependencies/integration: Graphics init path before full GOP/handoff.
Risks/study notes: Firmware-internal status encoding.

### `Record_CMOS_RTC_TIME-b2db8399-b883-46fe-8003-e54a4e60548b`
Purpose: RTC/CMOS time record.
Key symbols/config: `attr=0x07`; includes duplicated timestamp-like bytes plus filler.
Dependencies/integration: Timekeeping/diagnostic persistence.
Risks/study notes: Encoding likely BCD/packed; needs board docs.

### `ResourceDistribution-0ce40a5f-153a-4462-a429-4098e0e13cac`
Purpose: Resource distribution policy flags.
Key symbols/config: `attr=0x07`; starts with `01` and repeated `01`s.
Dependencies/integration: PCI/root-bridge allocation behavior.
Risks/study notes: Small policy vector; interpretation external.

### `ResourceSizeForEachRb-542b8f2f-bd52-4233-8c3d-66530de8a369`
Purpose: Large table of resource sizes per root bridge.
Key symbols/config: `attr=0x07`; many 64-bit address/size-like fields and counters.
Dependencies/integration: Root-bridge enumeration and MMIO/IO window planning.
Risks/study notes: Critical for PCI allocation replay tests; decode as packed struct.

### `RsdpAddr-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: ACPI RSDP pointer publication.
Key symbols/config: `attr=0x06`; 64-bit physical address.
Dependencies/integration: ACPI consumer handoff path.
Risks/study notes: Boot-specific physical address likely not stable across boots.

### `SIDSUPPORT-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
Purpose: SID/security support enable flag.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: TPM/security service family with `TPMPERBIOSFLAGS`.
Risks/study notes: Vendor security feature toggle.

### `SecureBoot-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Runtime Secure Boot state.
Key symbols/config: `attr=0x06`; value `1` (enabled).
Dependencies/integration: Reflects effective enforcement with PK/KEK/db/dbx.
Risks/study notes: Status var only; not direct config authority.

### `SecureBootSetup-7b59104a-c00d-4158-87ff-f04d6396a915`
Purpose: Setup-time secure boot configuration.
Key symbols/config: `attr=0x07`; starts enabled flags (`01 01 ...`).
Dependencies/integration: Vendor policy wrapper around standard secure vars.
Risks/study notes: Divergence from `SecureBoot` possible until reboot/apply.

### `Setup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Primary ASUS/AMI setup varstore.
Key symbols/config: `attr=0x07`; medium-large binary of packed question values.
Dependencies/integration: Central config consumed by firmware setup engine.
Risks/study notes: Most impactful editable blob; decode with IFR before any mutation.

### `SetupLedData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: Setup LED behavior config.
Key symbols/config: `attr=0x07`; two enable-like bytes.
Dependencies/integration: Chassis/board LED control policy.
Risks/study notes: Board feature-dependent.

### `SetupMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Secure Boot setup mode indicator.
Key symbols/config: `attr=0x06`; value `0` (user mode, PK present).
Dependencies/integration: Interprets PK enrollment state.
Risks/study notes: Spec-defined and security relevant.

### `SignatureSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Supported signature types GUID array.
Key symbols/config: `attr=0x06`; multiple GUIDs (likely X509/RSA/SHA families).
Dependencies/integration: Governs acceptable formats in PK/KEK/db/dbx entries.
Risks/study notes: Decode GUID list to validate tooling compatibility.

### `SmbiosEntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Purpose: SMBIOS 2.x entry-point address.
Key symbols/config: `attr=0x07`; pointer-sized payload.
Dependencies/integration: OS/agent discovery of SMBIOS structures.
Risks/study notes: Address is boot-instance specific.

### `SmbiosScratchBuffer-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Purpose: Scratch buffer address for SMBIOS operations.
Key symbols/config: `attr=0x07`; pointer value.
Dependencies/integration: Firmware internal table build/update workflow.
Risks/study notes: Non-portable runtime address.

### `SmbiosV3EntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Purpose: SMBIOS 3.x entry-point address.
Key symbols/config: `attr=0x07`; another pointer payload.
Dependencies/integration: 64-bit SMBIOS path for modern OSes.
Risks/study notes: Validate alongside `SmbiosEntryPointTable`.

### `StdDefaults-4599d26f-1a11-49b8-b91f-858745cff824`
Purpose: Packed defaults container (`NVAR` records) for many setup variables.
Key symbols/config: `attr=0x07`; includes named records (`Setup`, `PlatformLang`, `Timeout`, `AsusQFanSetupData`, `UsbSupport`, etc.).
Dependencies/integration: Used when loading optimized/default settings.
Risks/study notes: Excellent reverse-engineering anchor for var names + baseline values.

### `TPMPERBIOSFLAGS-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
Purpose: TPM-per-BIOS flags structure.
Key symbols/config: `attr=0x07`; enabled bits + extra field (`0x78`).
Dependencies/integration: TPM service behavior and BIOS ownership settings.
Risks/study notes: Security-critical but vendor-encoded.

### `Test_AC_LOSS_FLAG-15965464-28a2-41df-8629-fe26cd257605`
Purpose: AC power-loss test/status flag.
Key symbols/config: `attr=0x07`; very small value.
Dependencies/integration: Power recovery behavior tests.
Risks/study notes: Likely QA/manufacturing hook.

### `Timeout-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Boot manager timeout in seconds.
Key symbols/config: `attr=0x07`; value `1`.
Dependencies/integration: Used with boot menu display and auto-boot timing.
Risks/study notes: Standard variable; easy validation target.

### `TotalNumberOfRootBridges-fb5703f5-f8a7-f401-18b4-3f108deb2612`
Purpose: Count of root bridges.
Key symbols/config: `attr=0x07`; value `4`.
Dependencies/integration: Interprets `ResourceSizeForEachRb` table cardinality.
Risks/study notes: Must stay consistent with resource arrays.

### `TpmServFlags-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
Purpose: TPM service capability/status flags.
Key symbols/config: `attr=0x06`; nonzero bitmask value.
Dependencies/integration: TPM UI/services and security boot policy.
Risks/study notes: Needs TPM vendor map for exact bits.

### `UIT_DATA-fe47349a-7f0d-4641-822b-34baa28ecdd0`
Purpose: Vendor UIT data payload (likely utility/update metadata).
Key symbols/config: `attr=0x07`; small structured fields with IDs.
Dependencies/integration: Consumed with `UIT_HEADER`.
Risks/study notes: Proprietary format.

### `UIT_HEADER-fe47349a-7f0d-4641-822b-34baa28ecdd0`
Purpose: Header/metadata for UIT payload.
Key symbols/config: `attr=0x07`; version/size/pointer-like fields.
Dependencies/integration: Parser preamble for `UIT_DATA`.
Risks/study notes: Validate header-data consistency when reverse engineering.

### `UnlockIDCopy-eaec226f-c9a3-477a-a826-ddc716cdc0e3`
Purpose: Copy of unlock ID/random token.
Key symbols/config: `attr=0x07`; high-entropy fixed-length blob.
Dependencies/integration: Device identity/security workflow with seed vars.
Risks/study notes: Sensitive identifier material.

### `UsbSupport-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
Purpose: USB support policy/config block.
Key symbols/config: `attr=0x07`; starts enabled, followed by capability flags and reserved bytes.
Dependencies/integration: Affects legacy/boot USB behavior.
Risks/study notes: Interaction with boot devices and pre-OS input.

### `VARSTORE_OCMR_SETTINGS_NAME-c05fba7d-7a92-49e0-bcee-233b14dca803`
Purpose: Large OC memory settings varstore.
Key symbols/config: `attr=0x07`; many numeric fields and repeated UTF-16 `"Auto"` strings.
Dependencies/integration: Tightly linked to `AOD_SETUP` and setup OC menus.
Risks/study notes: Complex memory training parameters; unsafe blind edits.

### `VendorKeys-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Flag indicating vendor key provisioning state.
Key symbols/config: `attr=0x06`; zero value.
Dependencies/integration: Secure boot key management UX/policy.
Risks/study notes: Semantics vary by firmware implementation.

### `WpBufAddr-cba83c4a-a5fc-48a8-b3a6-d33636166544`
Purpose: Write-protect buffer address.
Key symbols/config: `attr=0x06`; small pointer-like value.
Dependencies/integration: Firmware write-protect or flashing workflow.
Risks/study notes: Runtime address, unstable between boots.

### `WriteOnceStatus-4b3082a3-80c6-4d7e-9cd0-583917265df1`
Purpose: Write-once field status map.
Key symbols/config: `attr=0x07`; long run of `0x7f` bytes (likely “unused/unlocked” sentinel).
Dependencies/integration: Guards one-time programmable var slots.
Risks/study notes: Sentinel interpretation should be confirmed against firmware code.

### `db-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
Purpose: Authorized signature database (Secure Boot allowlist).
Key symbols/config: `attr=0x27`; includes ASUS keys plus Microsoft/Canonical trust certs and hashes.
Dependencies/integration: Enforced during image validation when `SecureBoot=1`.
Risks/study notes: Security-critical and large; parse as EFI_SIGNATURE_LIST chain.

### `dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Factory default authorized signature database.
Key symbols/config: `attr=0x06`; appears to mirror `db` content set.
Dependencies/integration: Restore-default source for allowlist.
Risks/study notes: Compare against live `db` for custom enrollment detection.

### `dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
Purpose: Forbidden signature database (revocation list).
Key symbols/config: `attr=0x27`; very large list of revoked digests/certs.
Dependencies/integration: Denylist checked during secure boot verification.
Risks/study notes: Size and churn are high; key artifact for revocation-update research.

### `dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
Purpose: Factory/default revocation database.
Key symbols/config: `attr=0x06`; matches large revoked signatures list.
Dependencies/integration: Restore-default source for `dbx`.
Risks/study notes: Baseline for comparing firmware revocation update state.

