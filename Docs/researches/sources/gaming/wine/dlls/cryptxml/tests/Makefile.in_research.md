# Research: sources/gaming/wine/dlls/cryptxml/tests/Makefile.in

Source group: `group-018590-3137c723de26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/cryptxml/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `cryptxml` and its single test source file.

**Important symbols / configuration**
- `TESTDLL = cryptxml.dll`: attaches this test binary to the `cryptxml` DLL test target.
- `IMPORTS = cryptxml`: links test code against the `cryptxml` implementation under test.
- `SOURCES = cryptxml.c`: only one compilation unit in this test set.

**Dependencies**
- Build-system-level dependency on Wine test infrastructure and the `cryptxml` DLL exports.

**Integration role**
- Acts as the harness entry in Wine’s test build graph so `cryptxml.c` is compiled and run in the DLL test suite.

**Risks**
- Minimal; mostly declarative. If `IMPORTS`/`TESTDLL` mismatch actual DLL naming/exports, tests may fail to link/load.

**Study notes**
- Useful as a quick indicator that all behavioral coverage for this test target currently resides in one file (`cryptxml.c`).

---

## FILE: `sources/gaming/wine/dlls/cryptxml/tests/cryptxml.c`

**Purpose**
- Validates `cryptxml` API behavior for XML signature decode/inspection/verification flows, with strong emphasis on argument validation, handle semantics, and status reporting.

**Important symbols / configuration**
- `check_status` / `check_status_`: helper macro+function that calls `CryptXmlGetStatus()` and asserts `cbSize`, `dwErrorStatus`, `dwInfoStatus`; supports `todo_wine_if(...)` for expected Wine divergences.
- `test_verify_signature()`: core test routine covering:
  - `CryptXmlOpenToDecode` invalid arg paths and successful parse path.
  - `CryptXmlClose`, `CryptXmlGetStatus`, `CryptXmlGetDocContext`, `CryptXmlGetSignature` handle/NULL behavior.
  - Signature extraction via `ctx->rgpSignature[0]->hSignature`.
  - `CryptXmlVerifySignature` behavior on invalid handles vs valid signature handle.
  - Post-verify status expectations (`CRYPT_XML_STATUS_ERROR_DIGEST_INVALID`, `CRYPT_XML_STATUS_SIGNATURE_VALID`) marked partly `todo_wine`.
- Static `signature[]`: embedded XML-DSig sample (UTF-8) used as input blob.
- `START_TEST(cryptxml)`: Wine test entrypoint.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `cryptxml.h`.
- Wine test framework: `wine/test.h` (`ok`, `ok_`, `todo_wine`, `todo_wine_if`).
- Runtime dependency on `cryptxml` exported APIs and status/error constants.

**Integration role**
- Regression/compatibility test for Wine’s `cryptxml` implementation against expected Windows-like HRESULT and status behavior.
- Encodes expected handle ownership semantics (document handle vs signature handle) and lifecycle expectations (`CryptXmlClose` return values).

**Risks**
- Embedded sample correctness is fragile: tiny XML/blob length changes alter parse/verify outcomes.
- Some assertions are guarded by `todo_wine`, signaling known behavior gaps; these can hide regressions if not revisited.
- Uses sentinel pointer values (`0xdeadbeef`) to ensure no out-parameter clobbering on failure; good for safety, but architecture/tooling assumptions around pointer formatting can complicate diagnostics.
- Expected statuses after verification include a “valid signature + invalid digest” combination; this is subtle and may be misread without API semantics context.

**Study notes**
- Pay attention to blob length difference:
  - `strlen(...) - 1` path expects format failure (`WS_E_INVALID_FORMAT`, `todo_wine`).
  - `strlen(...)` path expects successful decode.
- Distinguish handle classes:
  - Document/decode handle works for doc context.
  - Signature-specific APIs require `sig->hSignature`, not the decode handle.
- Good candidate file for tracking Wine conformance progress: `todo_wine` markers identify current divergence points.

