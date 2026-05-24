# Research: sources/gaming/wine/dlls/ncrypt/tests/Makefile.in

Source group: `group-019214-c4886628dfee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ncrypt/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `ncrypt.dll`.
- **Important configuration:**
- `TESTDLL = ncrypt.dll` binds tests to the `ncrypt` DLL test target.
- `IMPORTS = ncrypt` links/imports the `ncrypt` API under test.
- `SOURCES = ncrypt.c` defines a single test source file.
- **Dependencies:** Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`) and availability of `ncrypt`.
- **Integration role:** Entry point for building this test unit in Wine’s DLL test suite; minimal wiring, all behavior is in `ncrypt.c`.
- **Risks:** Very low in this file itself; if source list/import name drifts from implementation, test coverage silently disappears from build.
- **Study notes:** Treat this as harness metadata, not logic; changes here usually reflect test split/rename, not crypto behavior.

## `sources/gaming/wine/dlls/ncrypt/tests/ncrypt.c`
- **Purpose:** Comprehensive conformance tests for `NCrypt*` behavior in Wine, focused on RSA key import/properties/lifecycle, signature verification, algorithm support, encryption, and export.
- **Important symbols/configuration:**
- Static RSA blobs: `rsa_key_blob`, `rsa_private_key_blob`, `rsa_full_private_key_blob`, plus malformed variants for negative testing.
- Signature fixtures: `signature_pubkey_blob`, `signature_pkcs1_sha256`, `invalid_signature`, `sha256_hash`.
- `struct expected_property` + `check_property()` + `_check_properties()` implement table-driven property verification across many `NCRYPT_*` and some `BCRYPT_*` property names.
- Uses `todo_wine` and `broken(...)` extensively to encode expected Wine gaps and Windows-version differences (notably Win7/<=Win8 behavior).
- Test entrypoints:
- `test_key_import_rsa()`
- `test_free_object()`
- `test_get_property()`
- `test_set_property()`
- `test_create_persisted_key()`
- `test_finalize_key()`
- `test_verify_signature()`
- `test_NCryptIsAlgSupported()`
- `test_NCryptEncrypt()`
- `test_NCryptExportKey()`
- `START_TEST(ncrypt)` orchestrates execution.
- **Dependencies:**
- Windows crypto headers/APIs: `ncrypt.h`, `bcrypt.h`, `windef.h`, `winbase.h`.
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `win_skip`, context helpers).
- Runtime dependency on provider opened via `NCryptOpenStorageProvider`.
- **Integration role:**
- Acts as behavior contract for Wine `ncrypt` implementation.
- Encodes compatibility expectations for API return codes, parameter validation, output sizes, and property semantics.
- Guards regressions in handle management, finalize semantics, padding flags, export policy effects, and algorithm support matrix.
- **Risks and fragility points:**
- Hard-coded blob sizes and expected output lengths (`128`, `283`, `603`) may fail if provider/back-end behavior changes.
- Version-dependent assertions (`broken(...)`) can mask real regressions if platform assumptions drift.
- Some tests intentionally accept surprising behavior (for example invalid bit length import succeeds), which may preserve non-ideal semantics.
- Randomized PKCS1 encryption check relies on output inequality; statistically safe but implicitly assumes proper randomness source.
- **Study notes:**
- This file is primarily an interoperability map of expected status codes (`ERROR_SUCCESS`, `NTE_*`, RPC null-pointer HRESULTs).
- The property table is the densest knowledge source; review it first to understand supported vs unsupported key metadata.
- `todo_wine` markers indicate current implementation gaps and likely future work targets in Wine’s `ncrypt` layer.

