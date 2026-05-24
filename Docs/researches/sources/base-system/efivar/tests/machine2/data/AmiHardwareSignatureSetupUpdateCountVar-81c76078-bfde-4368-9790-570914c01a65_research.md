# Research: sources/base-system/efivar/tests/machine2/data/AmiHardwareSignatureSetupUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65

Source group: `group-002013-bb6d2c5d383f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/efivar/tests/machine2/data/AMITCGPPIVAR-a8a2093b-fefa-43c1-8e62-ce526847265e`
- Purpose: AMI vendor-specific firmware state fixture (opaque).
- Key symbols/config: attributes `0x00000007` (NV|BS|RT); payload is all zeros (`24` bytes after header).
- Dependencies/integration/risk/study: used to ensure efivar tooling preserves unknown vendor vars losslessly; semantic meaning is unavailable from this file alone.

## `sources/base-system/efivar/tests/machine2/data/AmdSetupSSP-3a997502-647a-4c82-998e-52ef9486a247`
- Purpose: AMD setup/config blob fixture for vendor firmware settings.
- Key symbols/config: attributes `0x00000007`; large opaque payload (`1555` bytes data) with many sentinel-style values (`0xff`, `0x0f`) and long zero tail.
- Dependencies/integration/risk/study: depends on vendor parser/BIOS setup schema not present here; high risk of incorrect reverse interpretation, so treat as binary-preservation test data.

## `sources/base-system/efivar/tests/machine2/data/AmiEmaIndications-eb41d646-f49f-4655-9165-21d1224e3932`
- Purpose: AMI indication flag variable.
- Key symbols/config: attributes `0x00000007`; 32-bit value `0x00000001`.
- Dependencies/integration/risk/study: likely toggles one firmware feature bit; exact semantics are vendor-defined and not inferable here.

## `sources/base-system/efivar/tests/machine2/data/AmiHardwareSignatureSetupUpdateCountVar-81c76078-bfde-4368-9790-570914c01a65`
- Purpose: AMI setup update counter-like variable.
- Key symbols/config: attributes `0x00000007`; 32-bit value `0x0000000e`.
- Dependencies/integration/risk/study: integrates with AMI setup flow; useful for mutation/regression tests around scalar NV vars.

## `sources/base-system/efivar/tests/machine2/data/Boot0001-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: concrete UEFI boot option entry (`Boot0001`).
- Key symbols/config: var attrs `0x7`; load-option attrs `0x1` (active), description `Fedora`, file path includes `\EFI\FEDORA\SHIM.EFI`.
- Dependencies/integration/risk/study: consumed with `BootOrder`; validates parsing of `EFI_LOAD_OPTION` + device path; can break if disk GUID/path changes.

## `sources/base-system/efivar/tests/machine2/data/Boot0002-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: UEFI shell boot option entry.
- Key symbols/config: var attrs `0x7`; load-option attrs `0x1`; description `UEFI: Built-in EFI Shell`.
- Dependencies/integration/risk/study: firmware-internal shell device path; useful to verify non-disk boot option parsing.

## `sources/base-system/efivar/tests/machine2/data/Boot0003-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: complex hard-drive boot option containing many nested device-path candidates.
- Key symbols/config: var attrs `0x7`; load-option attrs `0x8`; description `Hard Drive`; payload enumerates multiple disk model/serial strings.
- Dependencies/integration/risk/study: stress fixture for long/compound `EFI_LOAD_OPTION` parsing; high parser-regression risk due to size/complexity.

## `sources/base-system/efivar/tests/machine2/data/BootCurrent-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: current active boot entry index.
- Key symbols/config: attrs `0x6`; value `0x0001`.
- Dependencies/integration/risk/study: runtime global used with `Boot####`; scalar decoding test.

## `sources/base-system/efivar/tests/machine2/data/BootOptionSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: firmware capability bitmask for boot options.
- Key symbols/config: attrs `0x6`; 32-bit mask `0x00000313`.
- Dependencies/integration/risk/study: consumed by boot-manager logic/tools; bit-level semantics require UEFI spec table lookup.

## `sources/base-system/efivar/tests/machine2/data/BootOrder-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: boot sequence list.
- Key symbols/config: attrs `0x7`; UINT16 list `[0001, 0002, 0003]`.
- Dependencies/integration/risk/study: primary integration point for `Boot0001/2/3`; ordering bugs directly alter boot behavior.

## `sources/base-system/efivar/tests/machine2/data/ConIn-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: console input device path list.
- Key symbols/config: attrs `0x7`; packed EFI device-path chain with multiple nodes and end markers.
- Dependencies/integration/risk/study: paired with `ConInDev`; parsing requires device-path decoding, not plain scalar parsing.

## `sources/base-system/efivar/tests/machine2/data/ConInDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default/derived console input device list.
- Key symbols/config: attrs `0x6`; payload matches `ConIn` bytes.
- Dependencies/integration/risk/study: validates attribute-only differences between persistent and default-style console vars.

## `sources/base-system/efivar/tests/machine2/data/ConOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: console output device path list.
- Key symbols/config: attrs `0x7`; compound device path sequence with console nodes and terminators.
- Dependencies/integration/risk/study: used alongside `ConOutDev`/`ErrOut`; parser must handle list concatenation correctly.

## `sources/base-system/efivar/tests/machine2/data/ConOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default/active console output device mapping.
- Key symbols/config: attrs `0x6`; payload mirrors `ConOut`.
- Dependencies/integration/risk/study: useful differential fixture (same data, different attributes).

## `sources/base-system/efivar/tests/machine2/data/DefaultBootOrder-45cf35f6-0d6e-4d04-856a-0370a5b16f53`
- Purpose: OEM/default boot order snapshot.
- Key symbols/config: attrs `0x7`; UINT16 list `[0002, 0001, 0003]`.
- Dependencies/integration/risk/study: recovery/reset baseline; differs intentionally from live `BootOrder`.

## `sources/base-system/efivar/tests/machine2/data/DefaultLegacyDevOrder-3c4ead08-45ae-4315-8d15-a60eaa8caf69`
- Purpose: default legacy device ordering table.
- Key symbols/config: attrs `0x7`; header-like fields + sequence `0x10,0x19..0x1f`.
- Dependencies/integration/risk/study: firmware-specific boot-class map; treat as structured list, not freeform bytes.

## `sources/base-system/efivar/tests/machine2/data/DefaultUefiDevOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: default UEFI device ordering/groups.
- Key symbols/config: attrs `0x7`; starts with class id `0x15`, then grouped counts/IDs (`0x06/0x01`, `0x20`, `0x06/0x02`).
- Dependencies/integration/risk/study: integrates with UEFI boot-device class ordering logic; opaque group format should be decoded with vendor/spec context.

## `sources/base-system/efivar/tests/machine2/data/DeploymentModeNv-97e8965f-c761-4f48-b6e4-9ffa9cb2a2d6`
- Purpose: deployment mode flag.
- Key symbols/config: attrs `0x7`; 8-bit value `0`.
- Dependencies/integration/risk/study: likely controls production/deployment state; scalar flag regression fixture.

## `sources/base-system/efivar/tests/machine2/data/ErrOut-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: error console output path list.
- Key symbols/config: attrs `0x7`; payload equals `ConOut` structure.
- Dependencies/integration/risk/study: ensures error stream console routing matches output device routing.

## `sources/base-system/efivar/tests/machine2/data/ErrOutDev-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default error console device list.
- Key symbols/config: attrs `0x6`; payload equals `ErrOut`.
- Dependencies/integration/risk/study: another attribute-differential console fixture.

## `sources/base-system/efivar/tests/machine2/data/FPDT_Volatile-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- Purpose: volatile Firmware Performance Data Table pointer/state.
- Key symbols/config: attrs `0x6`; 32-bit value `0xA8EBF018`.
- Dependencies/integration/risk/study: appears pointer/address-like; platform-memory dependent and non-portable.

## `sources/base-system/efivar/tests/machine2/data/FboLegacyDevOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: firmware boot-option legacy device order.
- Key symbols/config: attrs `0x7`; same structure as `DefaultLegacyDevOrder`.
- Dependencies/integration/risk/study: compares live vs default legacy ordering behavior.

## `sources/base-system/efivar/tests/machine2/data/FboLegacySceOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: legacy scenario/order mapping table.
- Key symbols/config: attrs `0x7`; includes size/class fields and sequence `1..6`.
- Dependencies/integration/risk/study: firmware-internal boot scenario config; decode requires OEM schema.

## `sources/base-system/efivar/tests/machine2/data/FboUefiSceOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: UEFI scenario order mapping.
- Key symbols/config: attrs `0x7`; class id `0x15` with two `0x08` group entries around `0x20`.
- Dependencies/integration/risk/study: pairs with `UefiDevOrder`; good for grouped binary-structure parsing tests.

## `sources/base-system/efivar/tests/machine2/data/FixedBoot-de8ab926-efda-4c23-bbc4-98fd29aa0069`
- Purpose: large fixed boot-policy table/blob.
- Key symbols/config: attrs `0x7`; begins `00 01 02 03 04 05 06` then mostly zero padding (total 652 bytes).
- Dependencies/integration/risk/study: high chance of field offsets being firmware-specific; safe handling means round-trip preservation.

## `sources/base-system/efivar/tests/machine2/data/FixedBootGroup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9`
- Purpose: fixed boot group metadata.
- Key symbols/config: attrs `0x7`; starts with `0x00000007` group count/flag-like value plus sparse indicator bytes.
- Dependencies/integration/risk/study: likely companion metadata for `FixedBoot`; semantics unavailable without OEM docs.

## `sources/base-system/efivar/tests/machine2/data/HiiDB-1b838190-4625-4ead-abc9-cd5e6af18fe0`
- Purpose: HII database pointer/state variable.
- Key symbols/config: attrs `0x6`; contains two 32-bit values (`0x00098E1C`, `0xA82BD000`).
- Dependencies/integration/risk/study: integration with firmware HII forms browser; values look address/handle-like.

## `sources/base-system/efivar/tests/machine2/data/KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: active Secure Boot KEK database.
- Key symbols/config: attrs `0x27` (NV|BS|RT|TIME_BASED_AUTH); one X.509 ESL entry (annotation: Microsoft KEK CA 2011).
- Dependencies/integration/risk/study: signs updates to `db/dbx/dbt/dbr`; authenticated-write correctness is critical.

## `sources/base-system/efivar/tests/machine2/data/KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: OEM default KEK database.
- Key symbols/config: attrs `0x6`; payload matches `KEK` cert content.
- Dependencies/integration/risk/study: recovery baseline for key restore; not runtime-authenticated in this stored form.

## `sources/base-system/efivar/tests/machine2/data/LegacyDevOrder-a56074db-65fe-45f7-bd21-2d2bdd8e9652`
- Purpose: live legacy device order with status-encoded entries.
- Key symbols/config: attrs `0x7`; entries `0x19ff..0x1fff` (high byte `ff` vs plain defaults).
- Dependencies/integration/risk/study: differs from `DefaultLegacyDevOrder`; suggests enabled/disabled or state bits embedded in UINT16s.

## `sources/base-system/efivar/tests/machine2/data/MaximumTableSize-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: SMBIOS-related capacity parameter.
- Key symbols/config: attrs `0x7`; 16-bit value `0x256f`.
- Dependencies/integration/risk/study: used with other SMBIOS vars; scalar numeric parsing regression point.

## `sources/base-system/efivar/tests/machine2/data/MemoryOverwriteRequestControl-e20939be-32d4-41be-a150-897f85d49829`
- Purpose: MOR control flag.
- Key symbols/config: attrs `0x7`; value `0`.
- Dependencies/integration/risk/study: security-sensitive flow (memory clear request); tests simple 1-byte NV control vars.

## `sources/base-system/efivar/tests/machine2/data/MemoryOverwriteRequestControlLock-bb983ccf-151d-40e1-a07b-4a17be168292`
- Purpose: MOR lock flag.
- Key symbols/config: attrs `0x7`; value `0`.
- Dependencies/integration/risk/study: lock state impacts whether MOR can be changed; should be tested with paired MOR control var.

## `sources/base-system/efivar/tests/machine2/data/MonotonicCounter-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- Purpose: firmware monotonic counter snapshot.
- Key symbols/config: attrs `0x7`; 32-bit value `29`.
- Dependencies/integration/risk/study: may participate in anti-replay/auth flows; monotonic expectations matter in replay tests.

## `sources/base-system/efivar/tests/machine2/data/OA3MSDMvariable-01368881-c4ad-4b1d-b631-d57a8ec8db6b`
- Purpose: OA3/MSDM-related pointer/value triplet.
- Key symbols/config: attrs `0x6`; three 64-bit little-endian values (`0xA7F45728`, `0xA7F61E18`, `0xFF50B000`).
- Dependencies/integration/risk/study: address-like payload, platform-instance specific; avoid hard semantic claims without ACPI/OA3 context.

## `sources/base-system/efivar/tests/machine2/data/OldBootOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: preserved previous boot order.
- Key symbols/config: attrs `0x7`; `[0001,0002,0003]`.
- Dependencies/integration/risk/study: rollback/change-tracking companion to `BootOrder`.

## `sources/base-system/efivar/tests/machine2/data/OldLegacyDevOrder-a56074db-65fe-45f7-bd21-2d2bdd8e9652`
- Purpose: preserved previous legacy device order.
- Key symbols/config: attrs `0x7`; same `0x19ff..0x1fff` style entries as live legacy order.
- Dependencies/integration/risk/study: supports firmware revert logic and regression diffs.

## `sources/base-system/efivar/tests/machine2/data/OriFboLegacyDevOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: original factory legacy order reference.
- Key symbols/config: attrs `0x7`; plain entries `0x10,0x19..0x1f` (without `ff` status bytes).
- Dependencies/integration/risk/study: baseline for restoring modified legacy order tables.

## `sources/base-system/efivar/tests/machine2/data/OriUefiDevOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: original UEFI device order reference.
- Key symbols/config: attrs `0x7`; same grouped structure as `UefiDevOrder`.
- Dependencies/integration/risk/study: factory baseline counterpart for UEFI order recovery.

## `sources/base-system/efivar/tests/machine2/data/OsIndications-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: OS-requested firmware action bitfield.
- Key symbols/config: attrs `0x7`; 64-bit value `0`.
- Dependencies/integration/risk/study: consumed by firmware at boot transition; here indicates no pending OS indication.

## `sources/base-system/efivar/tests/machine2/data/OsIndicationsSupported-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: capability bitfield for supported OS indications.
- Key symbols/config: attrs `0x6`; 64-bit value `0x0000000000000003`.
- Dependencies/integration/risk/study: informs OS which indication bits are valid; exact bit semantics require spec lookup.

## `sources/base-system/efivar/tests/machine2/data/PK-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: active Secure Boot platform key database.
- Key symbols/config: attrs `0x27`; one X.509 ESL entry (annotation: owner `supermicro`, cert `SUPERMICRO PK CA 2018`).
- Dependencies/integration/risk/study: root of trust for Secure Boot variable updates; corruption can brick update path.

## `sources/base-system/efivar/tests/machine2/data/PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default platform key store.
- Key symbols/config: attrs `0x6`; payload mirrors `PK`.
- Dependencies/integration/risk/study: used for restoring OEM default secure-boot root key.

## `sources/base-system/efivar/tests/machine2/data/PlatformLang-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: active platform language.
- Key symbols/config: attrs `0x7`; ASCII string `en-US\0`.
- Dependencies/integration/risk/study: interacts with HII/UI localization; straightforward string-var fixture.

## `sources/base-system/efivar/tests/machine2/data/PlatformLangCodes-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: supported platform language code set (in this fixture, single code).
- Key symbols/config: attrs `0x6`; `en-US\0`.
- Dependencies/integration/risk/study: used by UI/OS when selecting `PlatformLang`; could be multi-code in other firmware.

## `sources/base-system/efivar/tests/machine2/data/SecureBoot-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: secure boot enable state.
- Key symbols/config: attrs `0x6`; 8-bit value `0` (disabled in fixture).
- Dependencies/integration/risk/study: interpreted with `SetupMode` and key variables; critical for policy gating.

## `sources/base-system/efivar/tests/machine2/data/SetupMode-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: setup/user mode state for secure variable policy.
- Key symbols/config: attrs `0x6`; 8-bit value `0` (user mode).
- Dependencies/integration/risk/study: determines whether authenticated signatures are required for key DB updates.

## `sources/base-system/efivar/tests/machine2/data/SignatureSupport-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: list of supported secure signature algorithms/types.
- Key symbols/config: attrs `0x6`; array of GUIDs including known SHA-256 and X.509 certificate GUIDs.
- Dependencies/integration/risk/study: informs which ESL types firmware can process; bad GUID parsing can break secure-boot tooling.

## `sources/base-system/efivar/tests/machine2/data/SmbiosEntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: SMBIOS entry point reference.
- Key symbols/config: attrs `0x7`; 64-bit value `0x00000000A8EBE000`.
- Dependencies/integration/risk/study: pointer-like and platform-specific; consumed by SMBIOS producers/consumers.

## `sources/base-system/efivar/tests/machine2/data/SmbiosEntryPointTableF000-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: alternate/legacy SMBIOS entry point reference.
- Key symbols/config: attrs `0x7`; 64-bit value `0x00000000000F05D0`.
- Dependencies/integration/risk/study: likely low-memory compatibility pointer; platform address assumptions are risky.

## `sources/base-system/efivar/tests/machine2/data/SmbiosScratchBuffer-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: SMBIOS scratch workspace pointer.
- Key symbols/config: attrs `0x7`; 64-bit value `0x00000000A837B018`.
- Dependencies/integration/risk/study: volatile memory-location dependent; integrity matters for SMBIOS table construction paths.

## `sources/base-system/efivar/tests/machine2/data/SmbiosV3EntryPointTable-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: SMBIOS v3 entry point reference.
- Key symbols/config: attrs `0x7`; 64-bit value `0x00000000A8EBD000`.
- Dependencies/integration/risk/study: companion to classic SMBIOS pointers; format/version mapping should be verified in parser tests.

## `sources/base-system/efivar/tests/machine2/data/SmcBootOrder-1105d69f-5ec8-47e9-bb46-153e794e356c`
- Purpose: vendor-specific mirror of boot order.
- Key symbols/config: attrs `0x7`; `[0001,0002,0003]`.
- Dependencies/integration/risk/study: separate GUID namespace indicates OEM management layer integration.

## `sources/base-system/efivar/tests/machine2/data/TPMPERBIOSFLAGS-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
- Purpose: TPM-per-BIOS flags/config block.
- Key symbols/config: attrs `0x7`; payload includes `0x0101`, reserved bytes, and `0x0078`.
- Dependencies/integration/risk/study: vendor TPM policy hook; field semantics are opaque without BIOS vendor docs.

## `sources/base-system/efivar/tests/machine2/data/Timeout-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: boot manager timeout.
- Key symbols/config: attrs `0x7`; UINT16 value `1`.
- Dependencies/integration/risk/study: directly affects boot menu wait behavior.

## `sources/base-system/efivar/tests/machine2/data/TotalNumberOfRootBridges-fb5703f5-f8a7-f401-18b4-3f108deb2612`
- Purpose: root-bridge count scalar.
- Key symbols/config: attrs `0x7`; 8-bit value `4`.
- Dependencies/integration/risk/study: firmware topology metadata for PCI/ACPI initialization paths.

## `sources/base-system/efivar/tests/machine2/data/TpmServFlags-7d3dceee-cbce-4ea7-8709-6e552f1edbde`
- Purpose: TPM service flags/pointer-like state.
- Key symbols/config: attrs `0x6`; 64-bit value `0x00000000A7F61E98`.
- Dependencies/integration/risk/study: appears address/state token rather than pure bitmask; platform-specific.

## `sources/base-system/efivar/tests/machine2/data/UefiDevOrder-0c923ca9-df73-4ac8-b6d2-98ddc30d99fc`
- Purpose: live UEFI boot device class order.
- Key symbols/config: attrs `0x7`; grouped structure identical to `DefaultUefiDevOrder`.
- Dependencies/integration/risk/study: used by firmware boot selection heuristics; grouped format must be preserved exactly.

## `sources/base-system/efivar/tests/machine2/data/VendorKeys-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: Secure Boot vendor-keys state flag.
- Key symbols/config: attrs `0x6`; value `1`.
- Dependencies/integration/risk/study: commonly indicates OEM keys present/active; should be interpreted with PK/KEK state.

## `sources/base-system/efivar/tests/machine2/data/WriteOnceStatus-4b3082a3-80c6-4d7e-9cd0-583917265df1`
- Purpose: write-once state bitmap/sentinel block.
- Key symbols/config: attrs `0x7`; 64 bytes of `0x7f`.
- Dependencies/integration/risk/study: sentinel-heavy status tables are prone to off-by-one parsing bugs.

## `sources/base-system/efivar/tests/machine2/data/db-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- Purpose: active authorized Secure Boot signature database (`db`).
- Key symbols/config: attrs `0x27`; multiple X.509 ESL lists (annotation shows Microsoft UEFI CA chain plus OEM cert material).
- Dependencies/integration/risk/study: core allowlist for signed EFI images; multi-list parsing and cert-chain handling are major integration points.

## `sources/base-system/efivar/tests/machine2/data/dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: OEM default authorized signature database.
- Key symbols/config: attrs `0x6`; payload mirrors `db` contents.
- Dependencies/integration/risk/study: restore baseline for secure-boot allowlist.

## `sources/base-system/efivar/tests/machine2/data/dbr-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- Purpose: active authorized recovery signature database (`dbr`).
- Key symbols/config: attrs `0x27`; one X.509 ESL entry (annotation matches Supermicro CA cert set).
- Dependencies/integration/risk/study: used for recovery path trust decisions; authenticated update path same class as other secure DB vars.

## `sources/base-system/efivar/tests/machine2/data/dbrDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default recovery signature database.
- Key symbols/config: attrs `0x6`; payload matches `dbr`.
- Dependencies/integration/risk/study: factory recovery trust baseline.

## `sources/base-system/efivar/tests/machine2/data/dbt-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- Purpose: active timestamp signature database (`dbt`).
- Key symbols/config: attrs `0x27`; X.509 ESL entry (annotation shows Microsoft Root CA 2010 cert material).
- Dependencies/integration/risk/study: used in authenticated/timestamp trust flow; subtle verification logic makes this a high-value parser fixture.

## `sources/base-system/efivar/tests/machine2/data/dbtDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default timestamp signature database.
- Key symbols/config: attrs `0x6`; payload mirrors `dbt`.
- Dependencies/integration/risk/study: used for key-store reset/recovery, not active authenticated wrapper in this fixture.

## `sources/base-system/efivar/tests/machine2/data/dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f`
- Purpose: active forbidden signature database (`dbx` blacklist).
- Key symbols/config: attrs `0x27`; SHA-256 ESL list (`signature_size=48` entries), many revoked hashes.
- Dependencies/integration/risk/study: critical denylist for known-bad EFI binaries/certs; truncation/order/entry-boundary bugs are security-relevant.

## `sources/base-system/efivar/tests/machine2/data/dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c`
- Purpose: default forbidden signature database.
- Key symbols/config: attrs `0x6`; payload matches `dbx`.
- Dependencies/integration/risk/study: OEM fallback blacklist set; essential for restore-to-secure defaults testing.

