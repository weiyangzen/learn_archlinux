### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt` (chunk `2fa4567e8ee4-00002-of-00002`)

**Purpose**
- This chunk is a large EVP test-vector block for `KDF = SSHKDF`, validating deterministic output across many inputs and digest choices, then validating failure/FIPS-policy behavior.

**Important symbols / configuration seen**
- Core controls: `Ctrl.digest`, `Ctrl.hexkey`, `Ctrl.hexxcghash`, `Ctrl.hexsession_id`, `Ctrl.type`.
- SSH type labels exercised heavily: `type:A` through `type:F` (plus invalid `type:X` in negative tests).
- Expected success path uses explicit `Output = ...` hex.
- Expected failures use `Result = ...` (`KDF_DERIVE_ERROR`, `KDF_CTRL_ERROR`, `KDF_MISMATCH`) and sometimes `Reason = ...`.
- Provider/policy gating:
  - `Availablein = default|fips`
  - `FIPSversion = >=3.4.0` / `<3.4.0`
  - `Unapproved = 1`
  - policy bypass toggles: `Ctrl.digest-check = digest-check:0`, `Ctrl.key-check = key-check:0`.

**Dependencies**
- OpenSSL EVP test harness format (`evp_test` recipe parser).
- Provider implementations of `EVP_KDF-SSHKDF` in `default` and `fips`.
- Digest implementations referenced here: `SHA1`, `SHA384`, `SHA512`, `SHA512-256`, `SHAKE-256`.

**Integration role**
- Serves as regression coverage for:
  - correct SSHKDF derivation outputs (including varied output lengths),
  - control validation (missing/invalid params),
  - provider/FIPS compliance rules and version-specific behavior,
  - “approved vs unapproved” reporting paths when checks are disabled.

**Risks / fragility**
- Very high brittleness: a single hex typo in vectors causes hard failures.
- Policy tests are version-conditional (`FIPSversion`), so behavior drift across OpenSSL/FIPS changes can flip expected results.
- `KDF_MISMATCH` entries intentionally expect wrong output; easy to misread as accidental failure.
- Chunk starts mid-stream (partial file view), so earlier setup/context is not visible here.

**Study notes**
- The chunk transitions from bulk positive vectors (mostly `SHA384`/`SHA512`) into structured negative/policy sections:
  - “SSHKDF test error conditions”
  - “unsupported XOF is rejected”
  - “FIPS indicator tests”
  - short-key (<112-bit) rejection vs unapproved-reporting mode.
- Useful mental model: this is both correctness data and compliance-behavior specification for SSHKDF under EVP/provider rules.
