# Research: sources/gaming/wine/dlls/msi/tests/selfreg.spec

Source group: `group-019108-bd7ddff13499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/tests/patch.c`
- **Purpose:** End-to-end MSI patch (`.msp`) behavior tests: patch creation, apply, registration visibility, system table effects, and open-mode semantics.
- **Important symbols/configuration:** `msifile/mspfile`; inline MSI `.idt` table payloads (`property_dat`, `file_dat`, etc.); binary patch stream payloads (`table_patch_data`, `table_transform1_data`, `table_transform2_data`); `create_patch()` using COM structured storage with `CLSID_MsiPatch`/`CLSID_MsiTransform`.
- **Dependencies:** Win32 MSI APIs (`MsiInstallProductA`, `MsiApplyPatchA`, `MsiOpenDatabaseW`, views/records), COM storage (`IStorage`, `IStream`, `StgCreateDocfile`), registry/file APIs, Wine test macros, shared test helpers from `utils.h`.
- **Integration role:** Acts as a high-value compatibility suite for Wine MSI patch engine internals (transform ingestion, patch metadata propagation, media/file table mutation, patch registration APIs).
- **Risks/fragility:** Hard-coded GUIDs and binary stream blobs are brittle; admin/elevation assumptions; filesystem/registry side effects; `todo_wine` marks known divergences; implicit ordering/state assumptions across install/apply/remove steps.
- **Study notes:** Focus on the three patch data blocks and `write_tables()` to understand patch file structure; compare pre/post-`MsiApplyPatchA` queries (`Property`, `_Tables`, `Media`, `File`) to learn runtime vs persisted database behavior.

## `sources/gaming/wine/dlls/msi/tests/record.c`
- **Purpose:** Exhaustive API-contract tests for MSI record fields (nullability, integer/string conversion, field 0 semantics, streams, size/error behavior).
- **Important symbols/configuration:** `test_msirecord()`, `test_MsiRecordGetString()`, `test_MsiRecordGetInteger()`, `test_fieldzero()`; temporary MSI creation (`msifile`) for table/query-backed record checks.
- **Dependencies:** MSI record/query APIs, Win32 file APIs for stream fixture creation, Wine `ok()` assertions.
- **Integration role:** Defines expected low-level record semantics used by many MSI operations (query fetches, property values, stream transport).
- **Risks/fragility:** Depends on exact error codes and edge-case behavior (buffer size, out-of-range fields), so implementation drift easily breaks tests; some behavior is intentionally counterintuitive (field 0 special handling, stream restrictions).
- **Study notes:** Treat this as a behavioral spec for `MsiRecord*`; especially useful for parser/conversion edge cases (`"42"`, `"42 "`, overflow, `MSI_NULL_INTEGER`).

## `sources/gaming/wine/dlls/msi/tests/selfreg.c`
- **Purpose:** Minimal test DLL implementing self-registration entrypoints for MSI self-reg actions.
- **Important symbols/configuration:** `DllRegisterServer()` creates `HKCR\selfreg_test`; `DllUnregisterServer()` deletes it; `#pragma makedep testdll` guarded by `#if 0` for build metadata.
- **Dependencies:** Registry APIs (`RegCreateKeyA`, `RegDeleteKeyA`), COM-style HRESULT returns.
- **Integration role:** Fixture binary consumed by MSI tests that validate self-registration/unregistration execution.
- **Risks/fragility:** Writes to `HKEY_CLASSES_ROOT` (privilege/virtualization-sensitive); no robust error propagation (always `S_OK`), so only presence/absence effects are validated.
- **Study notes:** Keep in mind this file is not a full COM server; it is intentionally tiny and side-effect oriented.

## `sources/gaming/wine/dlls/msi/tests/selfreg.spec`
- **Purpose:** Export definition for the self-registration test DLL.
- **Important symbols/configuration:** Private stdcall exports for `DllRegisterServer` and `DllUnregisterServer`.
- **Dependencies:** Wine build/export system (`.spec` format).
- **Integration role:** Ensures MSI loader can call the expected DLL entrypoints during self-reg tests.
- **Risks/fragility:** Signature/export mismatch would silently invalidate related tests.
- **Study notes:** This file is declarative glue; correctness is in exact names/calling convention.

## `sources/gaming/wine/dlls/msi/tests/source.c`
- **Purpose:** Large conformance suite for MSI source-list APIs across contexts (`USERUNMANAGED`, `USERMANAGED`, `MACHINE`) and source kinds (Net/URL/Media).
- **Important symbols/configuration:** `squash_guid()` (registry key encoding), `create_test_guid()`, `get_user_sid()`; major tests: `test_MsiSourceListGetInfo`, `AddSourceEx`, `EnumSources`, `SetInfo`, `AddMediaDisk`, `EnumMediaDisks`, legacy `AddSource`; `is_wow64` toggles `KEY_WOW64_64KEY`.
- **Dependencies:** MSI source-list APIs, registry APIs with explicit key paths under Installer hives, security/token APIs (`GetTokenInformation`, SID conversion), `secext` username API.
- **Integration role:** Validates Wine MSI’s registry-backed source resolution and mutation rules, including argument validation, enumeration state behavior, and cross-context registry mapping.
- **Risks/fragility:** Highly stateful and registry-heavy; admin rights and WoW64 view differences can change outcomes; many tests rely on precise sequence behavior and cleanup correctness.
- **Study notes:** The most educational parts are registry path mapping by context and the strict parameter matrix (NULL/empty/invalid combinations). Use as reference for expected return-code contracts.

## `sources/gaming/wine/dlls/msi/tests/suminfo.c`
- **Purpose:** Tests MSI Summary Information property APIs, including write permissions by open mode and binary structured-storage interoperability.
- **Important symbols/configuration:** PID constants compatibility block; `test_suminfo()` (API behavior/error matrix + persist semantics); `test_create_database_binary()` and `test_summary_binary()` (manual OLE storage creation of MSI streams and summary property set).
- **Dependencies:** MSI summary APIs, COM storage/property-set interfaces (`IStorage`, `IPropertySetStorage`, `IPropertyStorage`), Win32 file APIs.
- **Integration role:** Guards correctness of metadata read/write pipeline used by installers/patching (title/author/template/revision/version fields).
- **Risks/fragility:** Sensitive to mode semantics (`READONLY`, `TRANSACT`, `DIRECT`) and commit timing; includes `todo_wine` differences; low-level binary expectations can break with subtle parser changes.
- **Study notes:** Compare outcomes of `MsiSummaryInfoPersist` under different open modes; binary-construction path is key for understanding MSI’s OLE compound-file contract.

## `sources/gaming/wine/dlls/msi/tests/typelib.idl`
- **Purpose:** Minimal typelib fixture definition used by registration-related MSI tests.
- **Important symbols/configuration:** `library register_test`, fixed `uuid(...)`, `version(7.1)`; `#pragma makedep` directives for ident/typelib/header generation.
- **Dependencies:** IDL/MIDL toolchain and Wine build rules.
- **Integration role:** Provides deterministic typelib artifact for install/registration test scenarios.
- **Risks/fragility:** UUID/version changes break expected registry/type-library identity in dependent tests.
- **Study notes:** This is a fixture contract file, not runtime logic.

## `sources/gaming/wine/dlls/msi/tests/utils.h`
- **Purpose:** Shared test utility declarations/macros for MSI test modules.
- **Important symbols/configuration:** Global directory buffers (`PROG_FILES_DIR`, `CURR_DIR`, etc.); `msi_table` and `ADD_TABLE`; helpers for DB creation, file/cab creation, Program Files operations, privilege checks, query helpers, elevation restart.
- **Dependencies:** Win32/MSI types and external implementations (not in this header, notably from `install.c` and utility C files).
- **Integration role:** Common infrastructure layer used by multiple tests (including `patch.c` and `source.c`) to reduce fixture boilerplate and standardize environment setup.
- **Risks/fragility:** Global mutable paths and cross-test side effects; coupling to external helper implementations means behavior changes propagate broadly.
- **Study notes:** Read companion utility implementation files next; this header is the map of reusable test primitives.

