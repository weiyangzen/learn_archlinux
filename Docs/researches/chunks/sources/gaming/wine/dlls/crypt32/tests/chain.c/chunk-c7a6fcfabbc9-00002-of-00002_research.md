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
