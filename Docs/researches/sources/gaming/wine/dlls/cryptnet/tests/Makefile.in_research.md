# Research: sources/gaming/wine/dlls/cryptnet/tests/Makefile.in

Source group: `group-018582-ba45c963370e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/cryptnet/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `cryptnet.dll` and builds a single test source file.

**Important symbols/configuration**
- `TESTDLL = cryptnet.dll`: binds this test binary to the `cryptnet` DLL test target.
- `IMPORTS = cryptnet crypt32`: links against both `cryptnet` APIs under test and `crypt32` helper APIs.
- `SOURCES = cryptnet.c`: only one compilation unit in this test set.

**Dependencies**
- Wine test harness/build system conventions for `Makefile.in`.
- Runtime dependency on `cryptnet` and `crypt32` exports.

**Integration role**
- Entry point for integrating `cryptnet.c` into Wine’s regression test suite; ensures tests run in the DLL test pipeline.

**Risks**
- Minimal file-level risk; incorrect `IMPORTS` or `TESTDLL` would silently break linkage/coverage for these tests.

**Study notes**
- Treat this as build metadata only; behavioral coverage is entirely in `cryptnet.c`.

---

## FILE: `sources/gaming/wine/dlls/cryptnet/tests/cryptnet.c`

**Purpose**
- Regression/compatibility tests for `cryptnet.dll` behavior, focused on:
  - URL extraction from certificate extensions (`CryptGetObjectUrl`)
  - Object retrieval by URL (`CryptRetrieveObjectByUrlA`)
  - Revocation verification (`CertDllVerifyRevocation` via `cryptnet.dll` export)

**Important symbols/configuration**
- Test fixtures (DER blobs): `bigCert`, `certWithIssuingDistPoint`, `certWithCRLDistPoint`, `certWithAIAWithCAIssuers`, `rootWithKeySignAndCRLSign`, `revokedCert`, `unRevokedCert`, `rootSignedCRLWithBadAKI`, `rootSignedCRL`.
- Helper functions:
  - `compareUrlArray(...)`: validates URL array count/content.
  - `make_tmp_file(...)`: writes fixture cert bytes to temp file for `file://` retrieval tests.
- Main test units:
  - `test_getObjectUrl()`
  - `test_retrieveObjectByUrl()`
  - `test_verifyRevocation()`
- Dynamic proc binding:
  - `pCertVerifyRevocation` loaded from `GetProcAddress(..., "CertDllVerifyRevocation")`.
- Time fixtures:
  - `oct2007`, `may2007` to test CRL validity-window semantics.

**Dependencies**
- Win32 Crypto APIs/types from `wincrypt.h`, `winbase.h`, etc.
- Wine test framework macros: `ok`, `skip`, `win_skip`, `todo_wine`, `broken`.
- Heap/file/store/cert lifecycle APIs (`HeapAlloc/Free`, `CreateFileA`, `Cert*` store/context functions).

**Integration role**
- Encodes expected Windows-compatible behavior (including version divergences) for Wine’s `cryptnet` implementation.
- Exercises extension/property fallback paths and error-code fidelity.
- Validates revocation status mapping (`CRYPT_E_REVOKED`, `CRYPT_E_REVOCATION_OFFLINE`, `CRYPT_E_NO_REVOCATION_CHECK`) under controlled certificate/CRL fixtures.

**Risks**
- Behavior is intentionally OS-version-sensitive; tests include compatibility branches (`broken`, `win_skip`) that can mask regressions if overused.
- Some commented “Crash” cases indicate known unsafe API call patterns; future edits could accidentally reintroduce them.
- File URL behavior differs across Windows generations; reliance on local file retrieval may be brittle in cross-environment runs.
- Hardcoded binary fixtures are opaque; fixture corruption is hard to diagnose without ASN.1 decoding.

**Study notes**
- Read tests as a matrix of `(OID, flags, source location)` rather than linear flow.
- Distinguish “not found” vs “invalid argument” assertions; many checks verify exact error contracts.
- Revocation section demonstrates three states clearly:
  - No usable revocation data
  - Explicitly revoked
  - Revocation offline (including non-revoked cert in this setup)
- `todo_wine` markers identify known Wine/Windows mismatch areas and likely implementation gaps.

