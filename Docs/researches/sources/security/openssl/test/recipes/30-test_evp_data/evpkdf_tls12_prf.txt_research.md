# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_tls12_prf.txt

Source group: `group-027164-83e68d01fba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ss.txt`

- **Purpose:** Data-driven EVP tests for `SSKDF` (Single Step KDF), covering normal derivation, variable output lengths, MAC-based variants (`HMAC`, `KMAC-128`), RFC/ACVP-style vectors, and FIPS approval/error behavior.
- **Important symbols/config:**
  - `KDF = SSKDF`
  - Controls: `Ctrl.digest`, `Ctrl.mac`, `Ctrl.hexsecret`, `Ctrl.hexsalt`/`Ctrl.salt`, `Ctrl.hexinfo` (including repeated `Ctrl.hexinfo` concat test), `Ctrl.key-check`.
  - Policy gates: `Availablein = default|fips`, `FIPSversion = ...`, `Unapproved = 1`.
  - Expected outcomes: `Output`, `Result = KDF_CTRL_ERROR`, `Reason = ...`.
- **Dependencies:** OpenSSL EVP test parser/runner (`evp_test` recipe format), SSKDF provider implementation, digest/MAC implementations (SHA1/SHA2/SHA512, HMAC, KMAC), and FIPS indicator logic.
- **Integration role:** Regression and compliance coverage for SSKDF behavior across provider modes; validates both cryptographic output and policy enforcement (disallowed XOF, minimum key length in FIPS, approved vs unapproved paths).
- **Risks/fragility:**
  - Comment notes lack of official vectors for some SSKDF cases; many vectors are synthetic/regression-oriented.
  - Very long hex fixtures are hard to audit and easy to typo.
  - FIPS-policy assertions are version-gated (`>=3.4.0`, `>=3.2.0`) and can break when policy rules evolve.
- **Study notes:**
  - The file intentionally tests prefix behavior by growing `Output` length byte-by-byte for fixed inputs.
  - Includes “reject” and “report unapproved” dual behavior via `Ctrl.key-check = key-check:0`.
  - Cross-check with provider-side SSKDF and FIPS indicator callbacks when failures appear.

---

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_tls11_prf.txt`

- **Purpose:** EVP KDF tests for TLS 1.0/1.1 PRF (`TLS1-PRF` with `MD5-SHA1`), mainly NIST-vector correctness plus one negative case.
- **Important symbols/config:**
  - `KDF = TLS1-PRF`
  - `Ctrl.digest = digest:MD5-SHA1`
  - Inputs split as TLS seed components: `Ctrl.label`, `Ctrl.client_random`, `Ctrl.server_random`, `Ctrl.Secret`.
  - Negative test: missing secret -> `Result = KDF_DERIVE_ERROR`.
- **Dependencies:** TLS1-PRF EVP KDF implementation, legacy combined digest (`MD5-SHA1`), evp_test control parsing for seed components.
- **Integration role:** Protects legacy TLS PRF derivation semantics and parameter requirements in the generic EVP-KDF interface.
- **Risks/fragility:**
  - Legacy algorithm coverage only; security posture is historical compatibility, not modern recommendation.
  - Limited negative-path coverage (mostly “missing secret”).
- **Study notes:**
  - Seed construction is explicit (label + randoms), reflecting TLS key schedule semantics.
  - Good minimal baseline for regression when touching TLS PRF parameter handling.

---

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_tls12_prf.txt`

- **Purpose:** EVP tests for TLS 1.2 PRF (`TLS1-PRF` with stronger digests), including vector correctness, alias handling (`TLS1-PRF` vs `tls1-prf`), failure modes, and extensive FIPS indicator/policy behavior.
- **Important symbols/config:**
  - `KDF = TLS1-PRF` (and lowercase alias).
  - `Ctrl.digest` (e.g., `SHA256`, disallowed `SHAKE-256`, policy-sensitive `SHA512-256`).
  - `Ctrl.Secret`, `Ctrl.label`, `Ctrl.client_random`, `Ctrl.server_random`.
  - FIPS controls: `Availablein = fips`, `FIPSversion`, `Unapproved = 1`, `CtrlInit = ems_check:0`, `Ctrl.digest-check = digest-check:0`, `Ctrl.key-check = key-check:0`.
  - Expected status channels: derive error vs control error vs unapproved output.
- **Dependencies:** TLS1-PRF provider implementation, digest allowlist logic in FIPS mode, EMS/FIPS indicator checks, evp_test framework.
- **Integration role:** Ensures TLS1.2 PRF remains correct while enforcing newer FIPS constraints (digest restrictions, minimum key length, label/EMS policy behavior).
- **Risks/fragility:**
  - Heavy reliance on FIPS version gates (`<=3.1.0`, `>=3.4.0`) means behavior is intentionally split across releases.
  - Policy tests can fail after compliance rule updates even if core PRF math is unchanged.
- **Study notes:**
  - Distinguishes hard rejection from “allowed but unapproved” execution via `*-check:0` toggles.
  - Includes explicit regression for XOF rejection and short-key handling in FIPS mode.

