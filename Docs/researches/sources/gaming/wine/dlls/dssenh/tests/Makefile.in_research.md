# Research: sources/gaming/wine/dlls/dssenh/tests/Makefile.in

Source group: `group-018795-af23ffb94186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dssenh/tests/Makefile.in`
- **Purpose**: Declares the Wine test module build inputs for DSS Enhanced CryptoAPI tests.
- **Important symbols/configuration**:
  - `TESTDLL = dssenh.dll`: test target is bound to the `dssenh` test DLL suite.
  - `IMPORTS = advapi32`: links against Windows CryptoAPI surface provided by `advapi32`.
  - `SOURCES = dssenh.c`: single compilation unit containing all test logic.
- **Dependencies**: Wine test build system + `advapi32` import library.
- **Integration role**: Build glue that plugs this test suite into Wine’s `dlls/*/tests` infrastructure.
- **Risks**: Minimal; if imports/sources drift from actual test code, tests fail at build/link stage.
- **Study notes**: Use this file first to confirm test ownership and external API dependency scope.

## `sources/gaming/wine/dlls/dssenh/tests/dssenh.c`
- **Purpose**: End-to-end conformance/regression tests for DSS/DH-related CryptoAPI behavior (provider acquisition, key generation constraints, hashing, encryption, signatures, key exchange, object duplication).
- **Important symbols/configuration**:
  - Test entrypoints: `test_acquire_context`, `test_keylength`, `test_hash`, `test_data_encryption`, `test_cipher_modes`, `test_signature`, `test_key_exchange`, `test_duplicate_hash`, `test_userkey`, `test_duplicate_key`.
  - Data-driven tables:
    - `keylength_test` arrays (`baseDSS_keylength`, `dssDH_keylength`, `dssENH_keylength`) encode expected success/errors by ALG_ID and bit-length flags.
    - `hash_data`, `encrypt_data`, `ciphermode_data`, `dssSign_data`, key-exchange vectors (prime/generator pairs).
  - Provider/constants heavily exercised:
    - Providers: `MS_DEF_DSS_PROV_A`, `MS_DEF_DSS_DH_PROV_A`, `MS_ENH_DSS_DH_PROV_A`, `MS_DEF_DH_SCHANNEL_PROV_A`.
    - Types: `PROV_DSS`, `PROV_DSS_DH`, `PROV_DH_SCHANNEL`.
    - APIs: `CryptAcquireContextA`, `CryptGenKey`, `CryptCreateHash`, `CryptHashData`, `CryptGetHashParam`, `CryptDeriveKey`, `CryptEncrypt/Decrypt`, `CryptSignHashA`, `CryptVerifySignatureA`, `CryptImportKey/ExportKey`, `CryptDuplicateHash/Key`, `CryptGetUserKey`.
  - Compatibility controls:
    - `todo_wine_if(...)` and `broken(...)` acknowledge known Windows-version divergences.
    - Frequent `SetLastError(0xdeadbeef)` guards verify exact error reporting.
- **Dependencies**:
  - Headers: `wine/test.h`, `wincrypt.h`, `winbase.h`, `winerror.h`, `ntstatus.h`.
  - Runtime CryptoAPI implementation via `advapi32`/provider backend.
- **Integration role**:
  - Acts as behavioral contract for Wine’s `dssenh` implementation against Windows semantics.
  - Covers both success paths and strict failure/error-code expectations, including provider-specific differences.
- **Risks**:
  - High brittleness from hardcoded ciphertext/signature/key blob vectors; backend or platform changes can break expected bytes even if behavior is acceptable.
  - Partial coverage when providers are unavailable (`skip(...)` paths).
  - Some tests encode historical OS quirks; maintaining expected outcomes across modern/legacy variants is complex.
  - Fixed-size buffers (for exported keys, encrypted data) rely on known test sizes.
- **Study notes**:
  - Read in this order: context acquisition -> key length policy -> hash/encrypt/signature workflows -> DH key exchange -> duplication/user-key edge cases.
  - Key length flags use upper 16 bits (`bits << 16`), mirroring CryptoAPI conventions.
  - Base DSS tests intentionally assert unsupported DH/key-exchange operations fail, while DSS_DH/enhanced/schannel paths assert full exchange flow.

