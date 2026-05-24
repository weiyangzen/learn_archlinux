# Research: sources/base-system/efivar/tests/machine0/data/MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292

Source group: `group-002009-335a64fe8360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/tests/machine0/data/AMITCGPPIVAR-a8a2093b-fefa-43c1-8e62-ce526847265e`
- **Purpose:** AMI vendor test fixture for a mostly-empty firmware variable. **Symbols/config:** 4-byte attr prefix (`0x07...`) + zeroed payload. **Dependencies/integration:** Parsed by efivar test code as `name-GUID` raw var file. **Risks:** Meaning is opaque without AMI schema. **Study notes:** Decode with AMI-specific docs/tools if behavior matters.

### `sources/base-system/efivar/tests/machine0/data/AMITSESetup-c811fa38-42c8-4579-a9bb-60e94eddfb34`
- **Purpose:** AMI TSE setup state fixture. **Symbols/config:** attr-like header + mostly zero bytes, likely default/unset menu state. **Dependencies/integration:** Cross-relates with larger `Setup*`/`StdDefaults` blobs. **Risks:** Vendor-private encoding may break generic assumptions. **Study notes:** Compare against `UserDefaults` NVAR index entries referencing `AMITSESetup`.

### `sources/base-system/efivar/tests/machine0/data/AmdAcpiVar-79941ecd-ed36-49d0-8124-e4c31ac75cd4`
- **Purpose:** AMD ACPI-related variable sample. **Symbols/config:** nonzero binary payload (`0x18...`) suggests counters/flags. **Dependencies/integration:** Firmware/ACPI handoff variable consumed outside efivar itself. **Risks:** Endianness/field layout unknown. **Study notes:** Treat as opaque unless matching AGESA/AMD docs.

### `sources/base-system/efivar/tests/machine0/data/AmiEntryS3Addr-074e1e48-8132-47a1-8c2c-3f14ad9a66dc`
- **Purpose:** AMI resume/S3 entry address-like variable. **Symbols/config:** attr prefix + 64-bit-looking value bytes. **Dependencies/integration:** Likely tied to sleep-state resume flow. **Risks:** Platform-specific address interpretation. **Study notes:** Validate with S3 resume code paths, not generic UEFI utilities.

### `sources/base-system/efivar/tests/machine0/data/AuditMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Secure Boot audit mode flag fixture. **Symbols/config:** one-byte zero payload. **Dependencies/integration:** Security state matrix with `SetupMode`, `SecureBoot`, `DeployedMode`. **Risks:** Misread as bool without attr handling. **Study notes:** Check transitions in authenticated-variable logic tests.

### `sources/base-system/efivar/tests/machine0/data/Boot0001-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Concrete boot option entry. **Symbols/config:** UTF-16 label `Fedora`, device path includes `\EFI\FEDORA\SHIM.EFI`, GPT/HD path elements. **Dependencies/integration:** Used with `BootOrder`/`BootCurrent` parsing coverage. **Risks:** Device-path parsers can regress on binary node boundaries. **Study notes:** Good canonical sample for EFI_LOAD_OPTION decoding.

### `sources/base-system/efivar/tests/machine0/data/BootCurrent-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Active boot option index. **Symbols/config:** 16-bit value `0x0001`. **Dependencies/integration:** Must map to existing `Boot0001`. **Risks:** Invalid if referenced option missing. **Study notes:** Verify consistency checks in tests.

### `sources/base-system/efivar/tests/machine0/data/BootOptionSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Firmware capability flags for boot option types/features. **Symbols/config:** 32-bit mask (`0x00000313`-like). **Dependencies/integration:** Influences tooling behavior when creating boot options. **Risks:** Bit interpretation is spec-version dependent. **Study notes:** Map bits to UEFI spec constants when needed.

### `sources/base-system/efivar/tests/machine0/data/BootOrder-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Boot sequence list. **Symbols/config:** contains single entry `0001`. **Dependencies/integration:** Couples directly with `Boot0001` fixture. **Risks:** Multi-entry edge cases not covered here. **Study notes:** Extend tests with multiple-order entries if needed.

### `sources/base-system/efivar/tests/machine0/data/ConIn-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Console input variable with full device-path instance list. **Symbols/config:** repeated EFI device path nodes and end markers. **Dependencies/integration:** Partners with `ConInDev` and console routing logic. **Risks:** Multi-instance path parsing is easy to mishandle. **Study notes:** Compare byte-for-byte with `ConInDev` attr differences.

### `sources/base-system/efivar/tests/machine0/data/ConInDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Console input device default/boot-services variant. **Symbols/config:** payload mirrors `ConIn`, different attr prefix. **Dependencies/integration:** Helps test attr semantics separate from payload decode. **Risks:** Tools may ignore attr and treat duplicates as identical. **Study notes:** Confirm expected attribute mask behavior in tests.

### `sources/base-system/efivar/tests/machine0/data/ConOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Console output routing. **Symbols/config:** concise EFI device-path list, includes terminal/display path nodes. **Dependencies/integration:** Used with `ConOutDev`/`ErrOut` for console triad. **Risks:** Binary path truncation bugs. **Study notes:** Validate parser against UEFI device-path node lengths.

### `sources/base-system/efivar/tests/machine0/data/ConOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Console output default-device variant. **Symbols/config:** same payload family as `ConOut`, attr differs. **Dependencies/integration:** Attr/policy separation coverage. **Risks:** Misclassification as duplicate test data. **Study notes:** Keep both to guard attr-sensitive code paths.

### `sources/base-system/efivar/tests/machine0/data/CpuSetupVolatileData-b08f97ff-e6e8-4193-a997-5e9e9b0adb32`
- **Purpose:** CPU setup runtime/volatile settings snapshot. **Symbols/config:** short structured blob (`...0500...`) likely feature toggles. **Dependencies/integration:** Referenced by large defaults containers. **Risks:** Version-specific struct packing. **Study notes:** Correlate with AMI setup schema if editing.

### `sources/base-system/efivar/tests/machine0/data/CpuSmm-90d93e09-4e91-4b3d-8c77-c82ff10e3c81`
- **Purpose:** CPU SMM config/status variable. **Symbols/config:** mostly zeros with small fixed length. **Dependencies/integration:** Vendor firmware internals; appears in defaults maps. **Risks:** False assumptions about disabled/enabled interpretation. **Study notes:** Treat as opaque control flag blob.

### `sources/base-system/efivar/tests/machine0/data/DeployedMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Secure Boot deployed mode flag. **Symbols/config:** payload `1` (enabled). **Dependencies/integration:** Security-state consistency with `AuditMode`, `SetupMode`, `VendorKeys`. **Risks:** State contradictions across fixtures can invalidate test expectations. **Study notes:** Verify complete state tuple, not single variable.

### `sources/base-system/efivar/tests/machine0/data/DeploymentModeNv-97e8965f-c761-4f48-b6e4-9ffa9cb2a2d6`
- **Purpose:** Vendor-specific deployment mode mirror. **Symbols/config:** one-byte-ish value `0x03`. **Dependencies/integration:** Likely AMI/board policy overlay on standard Secure Boot mode. **Risks:** Proprietary meaning unknown. **Study notes:** Keep distinct from UEFI global `DeployedMode`.

### `sources/base-system/efivar/tests/machine0/data/EfiTime-9d0da369-540b-46f8-85a0-2b5f2c301e15`
- **Purpose:** EFI time-related variable sample. **Symbols/config:** short binary containing year-like field (`0x07e6`). **Dependencies/integration:** Time services/authenticated variable validation contexts. **Risks:** Time format ambiguity without struct decode. **Study notes:** Parse with EFI_TIME struct for certainty.

### `sources/base-system/efivar/tests/machine0/data/Ep-73dad563-8f27-42af-918f-8651eb0a93ef`
- **Purpose:** Unknown vendor variable (`Ep`) fixture. **Symbols/config:** includes embedded GUID-like/random bytes + zeros. **Dependencies/integration:** Exercises generic read/write of unknown names. **Risks:** No semantic validation possible. **Study notes:** Document as opaque regression sample only.

### `sources/base-system/efivar/tests/machine0/data/ErrOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Error console routing variable. **Symbols/config:** payload mirrors `ConOut` path set. **Dependencies/integration:** Completes ConOut/ErrOut behavior parity tests. **Risks:** Divergence from ConOut in real firmware not represented. **Study notes:** Useful baseline for parser stability.

### `sources/base-system/efivar/tests/machine0/data/ErrOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Error console device variant. **Symbols/config:** `ErrOut`-like payload with different attr mask. **Dependencies/integration:** Attr-sensitive path in console var handling. **Risks:** Attr flattening hides this distinction. **Study notes:** Keep paired comparisons in tests.

### `sources/base-system/efivar/tests/machine0/data/FPDT_Volatile-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- **Purpose:** Firmware Performance Data Table volatile pointer/counter. **Symbols/config:** small numeric payload (`0x...1E58`-like). **Dependencies/integration:** Tied to performance telemetry flows. **Risks:** Treated as static literal though runtime-changing in real firmware. **Study notes:** Model as ephemeral variable in behavioral tests.

### `sources/base-system/efivar/tests/machine0/data/FixedBoot-de8ab926-efda-4c23-bbc4-98fd29aa0069`
- **Purpose:** Large fixed-boot vendor blob (mostly zeroed). **Symbols/config:** huge zero-filled payload after attr header. **Dependencies/integration:** Referenced by `StdDefaults`/`UserDefaults` indices as storage block. **Risks:** Size-sensitive parsing/allocation bugs. **Study notes:** Preserve exact length during fixture updates.

### `sources/base-system/efivar/tests/machine0/data/HiiDB-1b838190-4625-4ead-abc9-cd5e6af18fe0`
- **Purpose:** HII database state pointer/counter variable. **Symbols/config:** short binary with nonzero values. **Dependencies/integration:** Links setup forms and localized UI resources. **Risks:** Misdecoded as scalar while actually structured. **Study notes:** Only parse with HII-aware structures.

### `sources/base-system/efivar/tests/machine0/data/IntUcode-eda41d22-7729-5b91-b3ee-ba619921cefa`
- **Purpose:** Intel microcode-related variable fixture. **Symbols/config:** contains `0x60D8`-like value and zeros. **Dependencies/integration:** CPU firmware update policy context. **Risks:** Architecture-specific interpretation. **Study notes:** Compare against platform microcode revision sources.

### `sources/base-system/efivar/tests/machine0/data/KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Active Secure Boot KEK database. **Symbols/config:** EFI_SIGNATURE_LIST-style authenticated payload containing Microsoft KEK cert chain data. **Dependencies/integration:** Trusted for updating `db`/`dbx`; coupled with PK ownership. **Risks:** Cert expiry/rotation makes fixtures stale relative to current ecosystems. **Study notes:** Validate ASN.1/signature-list structure, not certificate freshness.

### `sources/base-system/efivar/tests/machine0/data/KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Factory/default KEK data. **Symbols/config:** content mirrors/similar to `KEK` with different attr class. **Dependencies/integration:** Recovery/reset-to-default flows. **Risks:** Assuming runtime KEK equals default on all platforms. **Study notes:** Test both “active” and “default” paths explicitly.

### `sources/base-system/efivar/tests/machine0/data/MaximumTableSize-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- **Purpose:** SMBIOS table size limit variable. **Symbols/config:** small integer payload (`0x1550`-like). **Dependencies/integration:** Used near SMBIOS entry-point variables. **Risks:** Unit ambiguity (bytes vs KB). **Study notes:** Decode with vendor docs before enforcing bounds.

### `sources/base-system/efivar/tests/machine0/data/MeSetupStorage-5432122d-d034-49d2-a6de-65a829eb4c74`
- **Purpose:** Intel ME setup storage flags/config. **Symbols/config:** compact struct-like bytes with several `0x01` toggles. **Dependencies/integration:** Appears in defaults stores; platform management engine policy. **Risks:** Field drift across firmware versions. **Study notes:** Avoid hardcoded field offsets unless version-pinned.

### `sources/base-system/efivar/tests/machine0/data/MemoryOverwriteRequestControl-e20939be-32d4-41be-a150-897f85d49829`
- **Purpose:** MOR request control variable. **Symbols/config:** zero value (request not set). **Dependencies/integration:** OS/firmware security sanitization handshake. **Risks:** Mishandling can affect reboot memory wipe behavior. **Study notes:** Pair with lock variable for policy correctness.

### `sources/base-system/efivar/tests/machine0/data/MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292`
- **Purpose:** Lock state for MOR control. **Symbols/config:** zero payload suggests unlocked/default in this snapshot. **Dependencies/integration:** Security-critical guard around MOR writes. **Risks:** Incorrect lock-state emulation weakens tests. **Study notes:** Add locked-state fixture if coverage needed.

### `sources/base-system/efivar/tests/machine0/data/MonotonicCounter-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- **Purpose:** Firmware monotonic counter sample. **Symbols/config:** little-endian integer value (`0x73`). **Dependencies/integration:** Used by auth/time-based operations and runtime services. **Risks:** Static fixture hides monotonic behavior expectations. **Study notes:** Treat as snapshot, not invariant.

### `sources/base-system/efivar/tests/machine0/data/NBGopPlatformData-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** GOP platform data placeholder. **Symbols/config:** near-empty payload (zeros). **Dependencies/integration:** Related to graphics option policy variables. **Risks:** No realistic nonzero case coverage. **Study notes:** Consider additional populated GOP data fixture.

### `sources/base-system/efivar/tests/machine0/data/NetworkStackVar-d1405d16-7afc-4695-bb12-41459d3695a2`
- **Purpose:** UEFI network stack enable/config flags. **Symbols/config:** short blob with `0x01` toggles. **Dependencies/integration:** Setup menu + PXE/network boot behavior. **Risks:** Vendor field mapping unknown. **Study notes:** Cross-check against setup UI labels in `UserDefaults` map.

### `sources/base-system/efivar/tests/machine0/data/NewOptionPolicy-69ecc1be-a981-446d-8eb6-af0e53d06ce8`
- **Purpose:** Policy flag for new boot/driver options handling. **Symbols/config:** zero payload. **Dependencies/integration:** Likely consulted by AMI boot manager flows. **Risks:** Semantics unclear; zero may mean disabled/default. **Study notes:** Trace references in firmware docs if functional behavior is required.

### `sources/base-system/efivar/tests/machine0/data/OA3MSDMvariable-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- **Purpose:** OA3/MSDM-related Windows licensing marker blob. **Symbols/config:** numeric fields and offsets, not plain text key. **Dependencies/integration:** OEM activation/ACPI MSDM linkage. **Risks:** Sensitive licensing context; avoid assumptions about payload format. **Study notes:** Treat as binary metadata fixture only.

### `sources/base-system/efivar/tests/machine0/data/OcTurboRatio-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** Overclock/turbo ratio setting. **Symbols/config:** small value (`0x28` likely ratio). **Dependencies/integration:** BIOS OC settings path. **Risks:** Unit/limit depends on CPU model. **Study notes:** Keep platform-specific; don’t generalize across machines.

### `sources/base-system/efivar/tests/machine0/data/OsIndications-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** OS-to-firmware request flags current value. **Symbols/config:** zeroed 64-bit mask. **Dependencies/integration:** Works with `OsIndicationsSupported`. **Risks:** Missing nonzero cases (capsule/recovery requests). **Study notes:** Add targeted fixtures for each significant indication bit.

### `sources/base-system/efivar/tests/machine0/data/OsIndicationsSupported-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Advertised supported OS indications. **Symbols/config:** low bits set (`0x3`). **Dependencies/integration:** Capability gate for writes to `OsIndications`. **Risks:** Spec-version differences in bit meaning. **Study notes:** Verify against UEFI revision expected by test suite.

### `sources/base-system/efivar/tests/machine0/data/PCI_COMMON-aca9f304-21e2-4852-9875-7ff4881d67a5`
- **Purpose:** Vendor PCI common setup block. **Symbols/config:** small struct with one nonzero field. **Dependencies/integration:** Included in AMI setup/default stores. **Risks:** Unlabeled fields obscure intent. **Study notes:** Map via setup question IDs if reverse-engineering needed.

### `sources/base-system/efivar/tests/machine0/data/PK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Platform Key variable (Secure Boot root ownership). **Symbols/config:** authenticated payload with cert request/cert-like PEM text. **Dependencies/integration:** Governs ability to update KEK and secure databases. **Risks:** Nonstandard-looking CSR text in PK can surprise strict parsers. **Study notes:** Validate as EFI auth descriptor + signature list, not just PEM content.

### `sources/base-system/efivar/tests/machine0/data/PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Default/factory Platform Key data. **Symbols/config:** mirrors `PK` sample content. **Dependencies/integration:** Used for reset-to-setup-default logic. **Risks:** Real systems may ship different PK chains. **Study notes:** Keep as deterministic parser fixture, not trust anchor recommendation.

### `sources/base-system/efivar/tests/machine0/data/PNP0501_0_NV-560bf58a-1e0d-4d7e-953f-2980a261e031`
- **Purpose:** Legacy serial (`PNP0501`) NV setting. **Symbols/config:** tiny payload with enabled-style value. **Dependencies/integration:** serial port setup toggles referenced in defaults map. **Risks:** Confusion with similarly named volatile variable forms. **Study notes:** Track `_NV` vs `_VV` naming conventions in AMI NVAR maps.

### `sources/base-system/efivar/tests/machine0/data/PlatformLang-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Current platform language. **Symbols/config:** ASCII `en-US\0`. **Dependencies/integration:** Coupled with `PlatformLangCodes`; affects HII string selection. **Risks:** Locale parsing edge cases not covered by single value. **Study notes:** Add non-English samples if i18n paths are tested.

### `sources/base-system/efivar/tests/machine0/data/PlatformLangCodes-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Supported language codes list. **Symbols/config:** only `en-US`. **Dependencies/integration:** constrains acceptable `PlatformLang` writes. **Risks:** Simplified single-code list under-tests parser for semicolon-separated lists. **Study notes:** Consider multi-code fixture coverage.

### `sources/base-system/efivar/tests/machine0/data/RstOptaneConfig-4da4f952-2516-4d06-8975-65036403a8c7`
- **Purpose:** Intel RST/Optane config flag variable. **Symbols/config:** zero payload. **Dependencies/integration:** storage firmware feature enablement path. **Risks:** Opaque defaults may hide required struct fields. **Study notes:** treat as placeholder fixture.

### `sources/base-system/efivar/tests/machine0/data/SMCOCXMP-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** Overclock/XMP configuration with DIMM metadata. **Symbols/config:** includes memory profile fields and string `CMK16GX4M2B3200C16`. **Dependencies/integration:** ties setup OC settings to detected RAM profile. **Risks:** Binary layout hardware-vendor specific. **Study notes:** good sample for mixed binary+ASCII payload parsing.

### `sources/base-system/efivar/tests/machine0/data/SMCOcBiosSetting-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** OC BIOS setting state flag block. **Symbols/config:** short payload with `0x010100`. **Dependencies/integration:** companion to `SMCOCXMP` and `Setup-ec87...`. **Risks:** unlabeled bitfields. **Study notes:** infer semantics only via comparative dumps.

### `sources/base-system/efivar/tests/machine0/data/SOFTWAREGUARDSTATUS-9cb2e73f-7325-40f4-a484-659bb344c3cd`
- **Purpose:** Intel SGX/software guard status marker. **Symbols/config:** minimal payload (`0xA0`-like). **Dependencies/integration:** security/CPU feature policy. **Risks:** status code meaning not self-describing. **Study notes:** map to SGX firmware status enum before policy decisions.

### `sources/base-system/efivar/tests/machine0/data/SecureBoot-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Secure Boot enable flag. **Symbols/config:** value `1` (enabled). **Dependencies/integration:** must align with PK/KEK/db presence and setup mode. **Risks:** isolated flag can be misleading without full key state. **Study notes:** always evaluate with `SetupMode` and `VendorKeys`.

### `sources/base-system/efivar/tests/machine0/data/SecureBootSetup-7b59104a-c00d-4158-87ff-f04d6396a915`
- **Purpose:** Vendor secure boot setup policy blob. **Symbols/config:** short struct with leading `1` + zeros. **Dependencies/integration:** likely setup UI controls for Secure Boot state. **Risks:** private format not guaranteed stable. **Study notes:** correlate with `Setup` store entries for secure variables.

### `sources/base-system/efivar/tests/machine0/data/SetUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65`
- **Purpose:** Firmware update count/timestamp-like counter. **Symbols/config:** integer payload (`0x29`). **Dependencies/integration:** update workflow bookkeeping. **Risks:** monotonic expectations may be violated in static fixture. **Study notes:** good for regression tests on integer parse only.

### `sources/base-system/efivar/tests/machine0/data/Setup-80e1202e-2697-4264-9cc9-80762c3e5863`
- **Purpose:** Small setup variable from another vendor GUID domain. **Symbols/config:** compact blob with a few toggles. **Dependencies/integration:** separate from giant AMI setup store; tests multi-`Setup` namespace handling. **Risks:** name collision can confuse tooling keyed only by variable name. **Study notes:** always key by `(name,GUID)`.

### `sources/base-system/efivar/tests/machine0/data/Setup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** Primary large AMI setup NVRAM payload. **Symbols/config:** very large packed config store (many arrays/flags/tables). **Dependencies/integration:** central source for platform policy, referenced by `StdDefaults`/`UserDefaults`. **Risks:** high risk of offset drift, truncation, and parser OOM/length bugs. **Study notes:** treat as opaque binary unless using vendor IFR/NVAR tooling.

### `sources/base-system/efivar/tests/machine0/data/SetupMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Secure Boot setup mode flag. **Symbols/config:** zero (user mode, not setup mode). **Dependencies/integration:** combines with `SecureBoot=1`, `VendorKeys`, `PK` for trust state. **Risks:** misinterpreting inverse semantics (`0` often means provisioned). **Study notes:** verify logic against UEFI spec definitions.

### `sources/base-system/efivar/tests/machine0/data/SignatureSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Lists supported signature algorithm GUIDs. **Symbols/config:** concatenated GUID set in binary form. **Dependencies/integration:** constrains acceptable auth formats for PK/KEK/db updates. **Risks:** parser must handle GUID-list boundaries correctly. **Study notes:** decode into GUID list and map to known EFI_CERT_* constants.

### `sources/base-system/efivar/tests/machine0/data/SmbiosEntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- **Purpose:** SMBIOS 2.x entry-point pointer/metadata variable. **Symbols/config:** small pointer-like value and zeros. **Dependencies/integration:** used with scratch buffer and max-table-size vars. **Risks:** interpreting physical addresses in non-firmware test environment. **Study notes:** keep as binary sample, not dereference target.

### `sources/base-system/efivar/tests/machine0/data/SmbiosScratchBuffer-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- **Purpose:** SMBIOS scratch buffer pointer/value. **Symbols/config:** small integer/pointer (`0x...EE18`-like). **Dependencies/integration:** transient construction workspace for SMBIOS tables. **Risks:** runtime-only semantics in static fixture. **Study notes:** useful for parser field-width validation.

### `sources/base-system/efivar/tests/machine0/data/SmbiosV3EntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- **Purpose:** SMBIOS 3.x entry-point pointer/metadata. **Symbols/config:** distinct small payload from 2.x variable. **Dependencies/integration:** platform may expose both 2.x and 3.x tables. **Risks:** fallback logic bugs between versions. **Study notes:** ensure code chooses correct table version path.

### `sources/base-system/efivar/tests/machine0/data/StdDefaults-4599d26f-1a11-49b8-b91f-858745cff824`
- **Purpose:** Standard defaults container with NVAR records, including embedded `Setup` payload. **Symbols/config:** starts with `NVAR`, includes many named entries and GUID associations. **Dependencies/integration:** seed source for resetting setup and related vendor vars. **Risks:** nested variable packing is complex; easy to corrupt on edits. **Study notes:** parse as NVAR database, not a single struct.

### `sources/base-system/efivar/tests/machine0/data/TPMPERBIOSFLAGS-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
- **Purpose:** TPM per-BIOS flags variable. **Symbols/config:** small payload with enabled-like flag. **Dependencies/integration:** TPM provisioning/service settings. **Risks:** ambiguous bits across TPM firmware versions. **Study notes:** pair with `TpmServFlags` for broader TPM state.

### `sources/base-system/efivar/tests/machine0/data/Timeout-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Boot manager timeout setting. **Symbols/config:** 16-bit value `1`. **Dependencies/integration:** impacts boot menu wait behavior; appears in defaults stores. **Risks:** unit assumption (seconds vs deciseconds) must follow UEFI semantics. **Study notes:** straightforward scalar parser fixture.

### `sources/base-system/efivar/tests/machine0/data/TpmServFlags-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
- **Purpose:** TPM service flags/capabilities snapshot. **Symbols/config:** integer-like payload (`0x...2D18`). **Dependencies/integration:** TPM service provisioning logic. **Risks:** unknown bit allocation. **Study notes:** decode against platform TPM service definitions before interpretation.

### `sources/base-system/efivar/tests/machine0/data/UsbSupport-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- **Purpose:** USB support policy struct. **Symbols/config:** multiple toggles and counters (`...01 14...`). **Dependencies/integration:** setup-driven USB mass-storage/controller behavior; referenced in default stores. **Risks:** struct fields are versioned and vendor-specific. **Study notes:** map against setup menu options in NVAR metadata.

### `sources/base-system/efivar/tests/machine0/data/UserDefaults-c4cc0de8-0687-4422-99c1-65351a5d5f95`
- **Purpose:** User defaults/snapshot database with large NVAR index mapping many variables. **Symbols/config:** starts with encoded `Setup`, then many variable-name/GUID records (including `PlatformLang`, `Timeout`, security vars, setup groups). **Dependencies/integration:** likely persistent user profile/reset source. **Risks:** extremely high complexity; accidental edits can desync indexes and payloads. **Study notes:** analyze in NVAR parser workflow; do not hand-edit bytes.

### `sources/base-system/efivar/tests/machine0/data/VendorKeys-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Indicates whether vendor default keys are provisioned. **Symbols/config:** zero payload. **Dependencies/integration:** security-state tuple with `SetupMode`/`SecureBoot`/`DeployedMode`. **Risks:** semantics vary by firmware implementation. **Study notes:** validate expected value against other secure-boot variables.

### `sources/base-system/efivar/tests/machine0/data/WriteOnceStatus-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- **Purpose:** Write-once status bitmap-like variable. **Symbols/config:** long run of `0x7F` bytes. **Dependencies/integration:** firmware guard/status tracking. **Risks:** length/value-sensitive; compression or text conversions can damage fixture. **Study notes:** keep binary-safe handling in repo tooling.

### `sources/base-system/efivar/tests/machine0/data/db-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- **Purpose:** Active allowed-signature database (`db`) sample. **Symbols/config:** large authenticated signature-list payload with Intel and Microsoft certificate chains. **Dependencies/integration:** used by Secure Boot image verification; maintained under KEK authority. **Risks:** bulky ASN.1 content stresses parsers; certs can be historically old. **Study notes:** verify EFI_SIGNATURE_LIST envelopes and cert extraction paths.

### `sources/base-system/efivar/tests/machine0/data/dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Factory/default allowed-signature DB. **Symbols/config:** content closely matches `db` dataset with default attr class. **Dependencies/integration:** reset-default Secure Boot trust store. **Risks:** assuming equality with active db across platforms. **Study notes:** ensure tests distinguish default vs current namespaces.

### `sources/base-system/efivar/tests/machine0/data/dbr-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- **Purpose:** Recovery/auxiliary signature database (`dbr`) fixture. **Symbols/config:** authenticated payload carrying certificate request/cert text (similar to PK sample). **Dependencies/integration:** platform-specific secure boot extension variable. **Risks:** not universally implemented; parser should tolerate presence/absence. **Study notes:** handle as generic auth variable with signature-list payload.

### `sources/base-system/efivar/tests/machine0/data/dbrDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Default `dbr` value. **Symbols/config:** mirrors `dbr` content under default GUID namespace. **Dependencies/integration:** default recovery trust baseline. **Risks:** unclear standardization of `dbr` semantics. **Study notes:** treat as vendor/platform-specific extension.

### `sources/base-system/efivar/tests/machine0/data/dbt-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- **Purpose:** Timestamp/certificate trust database (`dbt`) sample. **Symbols/config:** authenticated blob containing long Microsoft root certificate data. **Dependencies/integration:** part of Secure Boot authenticated variable family. **Risks:** uncommon variable; code may not explicitly support it. **Study notes:** ensure generic signature-db parsers handle `dbt` by name-agnostic logic.

### `sources/base-system/efivar/tests/machine0/data/dbtDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Default `dbt` trust database. **Symbols/config:** appears identical/similar to active `dbt` content. **Dependencies/integration:** default-path counterpart for secure variable reset logic. **Risks:** large cert blobs increase fixture maintenance burden. **Study notes:** validate binary integrity with hash checks.

### `sources/base-system/efivar/tests/machine0/data/dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- **Purpose:** Active forbidden-signature database (`dbx`) blacklist. **Symbols/config:** many EFI signature entries (hashes/signatures) packed sequentially; very large list. **Dependencies/integration:** critical to Secure Boot revocation enforcement. **Risks:** parser performance, truncation, and signature-list boundary bugs are high-risk here. **Study notes:** use as stress fixture for iteration, dedup, and revocation matching.

### `sources/base-system/efivar/tests/machine0/data/dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- **Purpose:** Default forbidden-signature DB. **Symbols/config:** truncated/smaller blacklist sample relative to full `dbx`. **Dependencies/integration:** baseline revocation set after reset-to-default. **Risks:** mismatch between default and active can confuse expected revocation outcomes. **Study notes:** compare entry counts and list headers when testing update/merge logic.

