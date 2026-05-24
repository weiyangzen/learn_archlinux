## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt` (partial)

- **Purpose**
  - ACVP-based deterministic keygen test vectors for OpenSSL EVP PKEY ML-KEM.
  - Validates that given `hexseed`, OpenSSL outputs exact `hexpub` and `hexpriv` bytes.

- **Observed structure/symbols**
  - `Title = ML-KEM keyGen ACVP Tests`
  - Per test case fields:
    - `FIPSversion` (gate: mostly `>=3.5.0`, some `>=3.6.0`)
    - `KeyGen` (`ML-KEM-512` and later `ML-KEM-768` in this chunk)
    - `KeyName` (`tcIdN` style)
    - `Ctrl = hexseed:...`
    - `CtrlOut = hexpub:...`
    - `CtrlOut = hexpriv:...`
    - Optional `Security-Category = ...` (seen for `tcId1-security-category` and `tcId26-security-category`)
  - Header states vectors are generated from NIST ACVP server projection (`internalProjection.json`, version 42).

- **Dependencies / execution context**
  - Consumed by OpenSSL EVP data-driven test recipe runner under `test/recipes/30-test_evp_data`.
  - Depends on ML-KEM keygen implementation in providers (especially FIPS provider behavior for version-gated cases).

- **Integration role**
  - Serves as a canonical regression corpus for byte-accurate KATs.
  - Version guards let one file test behavior across FIPS feature levels (`3.5` baseline + `3.6` security-category controls).

- **Risks / maintenance concerns**
  - Extremely large literal vectors are fragile: formatting/parsing mistakes can silently invalidate many cases.
  - `FIPSversion` gating can hide regressions if CI/provider version does not include expected paths.
  - Security-category duplication cases can diverge from base cases if only one side is updated.
  - This chunk ends mid-record (`tcId42` private value), so full-file conclusions require remaining chunks.

- **Study notes**
  - Treat this file as a declarative KAT dataset, not algorithm logic.
  - When debugging failures, map by `KeyName` and compare `hexseed` → `hexpub/hexpriv` deterministically.
  - Pay attention to `*-security-category` variants: they verify control-path handling, not just cryptographic output.
