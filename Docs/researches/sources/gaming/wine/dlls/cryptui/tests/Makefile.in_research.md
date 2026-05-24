# Research: sources/gaming/wine/dlls/cryptui/tests/Makefile.in

Source group: `group-018588-9dd7f3ff1271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/cryptui/tests/Makefile.in`

- **Purpose**: Declares the Wine test module build inputs for `cryptui` tests.
- **Important symbols/configuration**:
  - `TESTDLL = cryptui.dll`: test binary targets the `cryptui` DLL test harness.
  - `IMPORTS = cryptui crypt32 user32`: links test against UI import API plus certificate and windowing dependencies.
  - `SOURCES = cryptui.c`: single test source file.
- **Dependencies**: Wine test build system + imported DLLs (`cryptui`, `crypt32`, `user32`).
- **Integration role**: Wires this test into Wine’s DLL test suite so `cryptui.c` runs as part of automated compatibility validation.
- **Risks**:
  - Import list is minimal and explicit; missing imports would fail link/load quickly.
  - Single-source layout concentrates all behavior checks in one file (large maintenance surface).
- **Study notes**:
  - Start here to confirm linkage/runtime surface before reading test logic.
  - Useful as a quick map of which Windows subsystems the tests exercise.

## FILE: `sources/gaming/wine/dlls/cryptui/tests/cryptui.c`

- **Purpose**: Unit/integration-style tests for `CryptUIWizImport`, especially no-UI behavior, argument validation, allowed-type filtering, and destination store selection.
- **Important symbols/configuration**:
  - Static ASN.1 blobs: `v1CertWithValidPubKey`, `iTunesCert1/2/3`, `signedCRL` provide deterministic certificate/CRL fixtures.
  - CBT hook:
    - `hook`, `cbt_hook_proc()` block `HCBT_CREATEWND` to prevent dialog/wizard windows during tests.
  - Dynamic API binding:
    - `pCryptUIWizImport` loaded from `cryptui` via `LoadLibraryA` + `GetProcAddress`.
  - Helper:
    - `find_and_delete_cert_in_store()` finds cert by issuer+serial (`CERT_ID_ISSUER_SERIAL_NUMBER`) and deletes cleanup artifact.
  - Core test driver:
    - `test_crypt_ui_wiz_import()` exercises many flag/subject combinations, checks `E_INVALIDARG` paths, verifies import side effects in memory and system stores.
  - Entry point:
    - `START_TEST(cryptui)` conditionally runs tests only if `cryptui` loads.
- **Dependencies**:
  - Win32/Crypto APIs: `CertCreate*Context`, `CertOpenStore`, `CertAddEncoded*ToStore`, `CertEnum*InStore`, `CertFindCertificateInStore`, `CertDeleteCertificateFromStore`.
  - UI/window APIs: `SetWindowsHookExA`, `CallNextHookEx`, `UnhookWindowsHookEx`.
  - Wine test macros: `ok`, `skip`, `broken`, `START_TEST`.
- **Integration role**:
  - Validates Wine `cryptui` compatibility against Windows behavior for import wizard API semantics without interactive UI.
  - Acts as regression coverage for certificate routing rules:
    - self-signed/basic-constraint-related certs into `CA`,
    - end-entity-like certs into `AddressBook`,
    - memory-store import and ALLOW flag filtering.
- **Risks**:
  - **Platform/version variance**: guarded by `broken()` comments (Win9x/NT4/Win2000 differences), so behavior is not fully uniform.
  - **Stateful side effects**: touches current-user system stores (`CA`, `AddressBook`); cleanup is best-effort and could fail if matching/deletion changes.
  - **UI suppression fragility**: relies on CBT hook in current thread; unexpected UI behavior outside hook scope could still interfere.
  - **Large inline binary fixtures**: hard to audit/update; errors in blobs are difficult to diagnose.
- **Study notes**:
  - Read test flow in blocks: invalid-arg checks -> single cert/CRL imports -> store-as-source with ALLOW flags -> enumeration count assertions.
  - Track `info.dwSubjectChoice` transitions carefully; many assertions depend on current subject mode.
  - The `if (0)` blocks document interactive behavior but are intentionally disabled in automation.

