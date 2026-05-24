# Research: sources/gaming/wine/dlls/crypt32/tests/chain.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/crypt32/tests/chain.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/crypt32/tests/chain.c/chunk-c7a6fcfabbc9-00001-of-00002_research.md` |
| 2 | 262144-337960 | `Docs/researches/chunks/sources/gaming/wine/dlls/crypt32/tests/chain.c/chunk-c7a6fcfabbc9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c7a6fcfabbc9-00001-of-00002`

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

### Chunk 2: `chunk-c7a6fcfabbc9-00002-of-00002`

## `sources/gaming/wine/dlls/crypt32/tests/chain.c` (chunk `00002-of-00002`)

### Purpose
This chunk is the core of Wine’s `crypt32` certificate-chain conformance suite: it defines expected trust/policy outcomes for many certificate chains, executes `CertGetCertificateChain` / `CertVerifyCertificateChainPolicy` under varied parameters, and encodes Windows-version quirks via `broken()` and `todo_wine`.

### Important Symbols and Configuration
- `ChainCheck chainCheck[]`, `chainCheckNoStore[]`, `opensslChainCheck`, `chainCheckEmbeddedNull*`: expected `CERT_TRUST_STATUS` matrices for chain construction.
- `ChainPolicyCheck` + arrays (`basePolicyCheck`, `sslPolicyCheck`, `authenticodePolicyCheck`, `basicConstraintsPolicyCheck`, `msRootPolicyCheck*`): expected `CERT_CHAIN_POLICY_STATUS` per policy and chain.
- Compatibility/waiver flags: `TODO_INFO`, `TODO_ERROR`, `TODO_POLICY`, `TODO_CHAINS`, `TODO_ELEMENTS`, plus `broken(...)` branches.
- Time fixtures (`oct2007`, `oct2016`, `nov2016`, etc.) drive deterministic validity checks.
- Policy knobs exercised:
  - Chain policy flags like `CERT_CHAIN_POLICY_ALLOW_UNKNOWN_CA_FLAG`, `CERT_CHAIN_POLICY_IGNORE_NOT_TIME_VALID_FLAG`, `CERT_CHAIN_POLICY_IGNORE_WRONG_USAGE_FLAG`.
  - SSL checks via `SSL_EXTRA_CERT_CHAIN_POLICY_PARA` (`AUTHTYPE_*`, `pwszServerName`, `SECURITY_FLAG_*`).
  - Engine scope and trust roots (`HCCE_LOCAL_MACHINE`, custom `CERT_CHAIN_ENGINE_CONFIG.hExclusiveRoot`).

### Dependencies
- Windows CryptoAPI/Wine crypt32 surface: `CertGetCertificateChain`, `CertVerifyCertificateChainPolicy`, `CertCreateCertificateChainEngine`, store APIs, cert context APIs.
- Wine test framework macros/utilities: `ok`, `todo_wine`, `skip`, `broken`, `winetest_push_context`, `trace`.
- Helper routines/macros from earlier file content: `getChain`, `checkChainStatus`, `ARRAY_SIZE`, certificate byte blobs (`chain*`, real-site cert fixtures).

### Integration Role
- Acts as regression oracle for Wine’s chain engine and policy evaluator behavior against historical Windows behavior.
- Covers:
  - malformed/unsupported extensions,
  - name constraints and embedded NULL handling,
  - wildcard and SAN/CN hostname matching,
  - revocation/status-flag-to-policy-error mapping,
  - chain engine trust-cache/update behavior (interactive-only).
- `START_TEST(chain)` wires this with earlier tests into the module’s full execution flow.

### Risks and Fragility
- Real-world cert fixtures with fixed historical validity windows are date-sensitive and can be misread without fixture-time awareness.
- Intentional Windows-version divergence handling (`broken`, `todo_wine`) can mask regressions if overused.
- Some checks depend on machine/user root store state and interactive behavior (`test_chain_engine_cache_update`), increasing environment sensitivity.
- Large static expectation tables are high-maintenance; small status-bit changes can cause broad failures.

### Study Notes
- Read expected statuses as a matrix: chain-level status + per-element status + ignored bits.
- Separate “chain building” failures (`CertGetCertificateChain`) from “policy mapping” failures (`CertVerifyCertificateChainPolicy`).
- For SSL policy behavior, focus on `pwszServerName` permutations and wildcard semantics (`*.domain` one-label matching).
- Embedded-NULL and invalid-critical-extension cases are key security-relevant edge tests and highlight strict-vs-legacy parser differences.
