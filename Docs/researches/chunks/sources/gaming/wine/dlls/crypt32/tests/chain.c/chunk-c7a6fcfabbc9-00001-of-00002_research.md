## `sources/gaming/wine/dlls/crypt32/tests/chain.c` (chunk 1/2)

### Purpose
This chunk is a large Wine test harness for `crypt32` certificate-chain building/validation behavior.  
It builds synthetic and real-world chains, calls `CertGetCertificateChain`, and verifies trust/error/info flags at chain and element level.

### Important symbols and configuration
- `CERT_CHAIN_ENGINE_CONFIG_NO_EXCLUSIVE_ROOT`  
  Local struct variant used to probe engine creation behavior (including restricted roots).
- `testCreateCertChainEngine()`  
  Validates `CertCreateCertificateChainEngine` argument handling, flags tolerance, and restricted-root behavior.
- `getChain(...)`  
  Core helper: creates in-memory store, loads cert blobs, picks end cert, calls `CertGetCertificateChain` with:
  - optional store inclusion (`includeStore`)
  - explicit time (`checkTime`)
  - chain flags (`flags`)
- Status-check helpers:
  - `checkElementStatus(...)`
  - `checkSimpleChainStatus(...)`
  - `checkChainStatus(...)`
  These compare expected `CERT_TRUST_STATUS` vs actual, with `todo_wine_if(...)` support and optional ignored bits.
- Test metadata/data types:
  - `CONST_DATA_BLOB`, `CONST_BLOB_ARRAY`
  - `SimpleChainStatusCheck`, `ChainStatusCheck`, `ChainCheck`
- TODO bitmask flags:
  - `TODO_CHAIN`, `TODO_ERROR`, `TODO_INFO`, `TODO_ELEMENTS`, `TODO_CHAINS`, `TODO_POLICY`

### Certificate/test data in this chunk
- Many hardcoded DER cert blobs:
  - synthetic chains (`chain0_*`, `chain1_*`, …)
  - real certs (GeoTrust, Google, WineHQ, Battle.net, GlobalSign/OpenSSL, USERTrust/InCommon/Stanford, Microsoft roots/PCA, etc.)
- Extensive scenario coverage in visible arrays:
  - bad signature
  - time invalid / invalid nesting
  - invalid basic constraints / path length
  - name constraints (permitted/not permitted, wildcard/case/null-byte patterns)
  - cyclic chains
  - unsupported critical extension
  - usage/key-usage invalidity
- Time fixtures (`may2007`, `oct2007`, `oct2009`, `oct2010`, `jun2013`, `oct2016`, `nov2016`, `may2020`) drive deterministic historical validation.

### Dependencies
- Windows Crypto API headers and APIs:
  - `wincrypt.h` (`Cert*`, trust structs/status flags)
  - `winbase.h`, `winerror.h`, `windef.h`
- Wine test framework:
  - `wine/test.h` for `ok`, `todo_wine_if`, `broken`.

### Integration role
This file is part of Wine’s `crypt32` conformance tests: it encodes expected Windows chain-validation semantics so Wine’s implementation can be regression-tested against them.

### Risks / fragility
- Hardcoded cert blobs and exact status masks are brittle across platform/version policy differences (some already handled via `broken(...)` and TODO flags).
- Time-sensitive behavior depends on explicit `SYSTEMTIME` fixtures; mistakes here can silently skew expectations.
- Large static dataset is hard to audit/maintain and easy to misindex.
- Chunk ends mid-definition (`elementStatus27Broken`), so final test matrix and execution loop are not fully visible here.

### Study notes
- Focus first on helper flow: `getChain` -> `checkChainStatus`.
- Then map one `chainN` dataset to its `elementStatusN` expected flags to understand trust-flag intent.
- Pay attention to where tests intentionally allow divergence (`todo_wine_if`, `broken`) vs strict checks.
