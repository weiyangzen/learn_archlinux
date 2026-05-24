# Research: sources/gaming/wine/dlls/bcrypt/tests/Makefile.in

Source group: `group-018498-5361ed8e8295`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/bcrypt/tests/Makefile.in`

**Purpose**
- Declares the Wine test DLL target for bcrypt API tests.

**Important symbols/config**
- `TESTDLL = bcrypt.dll`
- `IMPORTS = bcrypt user32 advapi32`
- `SOURCES = bcrypt.c`

**Dependencies**
- Links against bcrypt plus Windows registry/UI-supporting libs used by tests (`advapi32`, `user32`).

**Integration role**
- Wires this test into Wine’s test build system so `bcrypt.c` runs as part of DLL conformance testing.

**Risks**
- Minimal file; risk is mainly missing import/source updates when tests expand.

**Study notes**
- This is purely build orchestration; all behavioral coverage lives in `bcrypt.c`.

---

## FILE: `sources/gaming/wine/dlls/bcrypt/tests/bcrypt.c`

**Purpose**
- Comprehensive conformance test suite for Windows CNG `bcrypt` behaviors in Wine, including crypto correctness, error-code fidelity, property semantics, key blob import/export, and version-specific API surface.

**Important symbols/configuration**
- Dynamic feature probes:
- `pBCryptHash`, `pBCryptKeyDerivation` loaded via `GetProcAddress` (gates newer APIs/pseudo-handles).
- Version-tolerance macros:
- `ok`, `todo_wine`, `broken`, `win_skip` from `wine/test.h`.
- Concurrency setting:
- `RACE_TEST_COUNT 200`, `encrypt_race_start_barrier` for AES-GCM race/thread-safety test.
- Large static vector sets:
- Hash/HMAC vectors (SHA/MD*), RFC6070 PBKDF2 vectors, AES mode vectors, RSA/DSA/ECDSA/ECDH/DH blobs, signatures, shared secrets.

**Dependencies**
- Headers/APIs: `bcrypt.h`, `ncrypt.h`, `wincrypt.h`, Win32 registry and threading APIs.
- Uses registry (`advapi32`) for FIPS mode expectation checks.
- Heavy dependence on NTSTATUS exactness and Windows-compatible provider behavior.

**Integration role**
- Acts as a regression/spec oracle for Wine’s `bcrypt.dll` implementation.
- Validates both functional outputs and contract details:
- status codes for invalid handles/params
- output-size query behavior
- IV/chaining-mode mutation semantics
- padding-mode behavior
- key lifecycle (create/duplicate/destroy/finalize)
- blob compatibility across import/export types
- pseudo-handle immutability and access rules
- crypto operation support boundaries by algorithm/provider/version

**Major coverage areas**
- RNG/FIPS: `BCryptGenRandom`, `BCryptGetFipsAlgorithmMode`.
- Hash/HMAC: open/create/hash/finish/reusable hashes, algorithm properties.
- PBKDF2/CAPI derivation: `BCryptDeriveKeyPBKDF2`, `BCryptDeriveKeyCapi`, `BCryptKeyDerivation`.
- Symmetric crypto: AES/3DES/RC4 properties, key generation, CBC/ECB/CFB/GCM encrypt/decrypt, auth tags, padding.
- Asymmetric crypto: RSA verify/sign/encrypt/decrypt (PKCS1/OAEP/no padding), RSA_SIGN provider.
- ECC/DSA/DH: ECDSA import/export/verify/sign, ECDH key agreement + KDFs, DH blob and secret agreement flows.
- Enumeration APIs: `BCryptEnumAlgorithms`, `BCryptEnumContextFunctions`.

**Risks**
- Brittle-by-design against platform variance: exact NTSTATUS checks and vector expectations can break with provider or OS behavior drift.
- Legacy/version branching complexity (`todo_wine`, `broken`) can hide real regressions if not periodically re-baselined.
- Very large monolithic test file raises maintenance cost and review difficulty.
- Some cryptographic behavior is provider-specific; cross-provider assumptions may not generalize.

**Study notes**
- Repeated test pattern: query required size with NULL output, then execute and verify exact size/data.
- Good reference for CNG blob formats (`BCRYPT_*_BLOB`) and expected struct sizing/math.
- Shows which APIs are immutable on pseudo-handles vs mutable on opened algorithm handles.
- Demonstrates practical negative testing for handles, parameter nullability, and post-destroy behavior.

