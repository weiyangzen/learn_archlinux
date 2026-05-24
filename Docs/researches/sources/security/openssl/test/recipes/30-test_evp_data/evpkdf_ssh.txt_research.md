# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt/chunk-2fa4567e8ee4-00001-of-00002_research.md` |
| 2 | 262144-458287 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt/chunk-2fa4567e8ee4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2fa4567e8ee4-00001-of-00002`

### `sources/security/openssl/test/recipes/30-test_evp_data/evpkdf_ssh.txt` (chunk `00001/00002`)

- **Purpose**: Test-vector dataset for OpenSSL EVP KDF tests of `SSHKDF`, sourced from “NIST CAVS 14.1” per header comment. It validates deterministic SSH key-derivation outputs across many parameter sets.
- **Format/Symbols**:
  - `KDF = SSHKDF`: selects the SSH KDF implementation in the EVP test harness.
  - `Ctrl.digest = digest:<ALG>`: hash function selector (`SHA1`, `SHA224`, `SHA256`, and start of `SHA384` in this chunk).
  - `Ctrl.hexkey`: shared secret `K` (hex-encoded, variable length).
  - `Ctrl.hexxcghash`: exchange hash `H` (hex).
  - `Ctrl.hexsession_id`: SSH session ID (hex; often equals `H`, sometimes different).
  - `Ctrl.type = type:A..F`: SSH key-expansion label class (`A`..`F`) used by the KDF.
  - `Output = ...`: expected derived bytes; output length varies by case.
- **Dependencies**:
  - OpenSSL EVP test parser/runner (`30-test_evp_data` recipe path).
  - Provider KDF implementation exposing `SSHKDF`.
  - Digest implementations for listed hashes.
- **Integration Role**:
  - Regression oracle for EVP/provider behavior.
  - Confirms control parsing (`Ctrl.*`) and label-dependent derivation (`A`..`F`).
  - Covers multiple digest families and diverse input/output sizes, helping detect cross-provider drift.
- **Risks / Gaps (from this chunk view)**:
  - Pure positive-vector file; no malformed/negative cases visible.
  - Large repetitive hex blocks are edit-fragile (high typo risk).
  - Comment says first test uses `md` alias, but visible entries use `Ctrl.digest`; possible stale comment or alias handled outside visible lines.
  - Chunk ends mid-record (`Ctrl.hexsession_id = hexsession_id:a397...`), so this partial view is not self-complete.
- **Study Notes**:
  - This file is data, not algorithm logic; behavior is defined in KDF code + EVP test framework.
  - `type:A..F` mapping aligns with SSH transport key-material expansion classes; verify exact mapping in implementation/tests consuming this file.
  - When auditing failures, first check hex field widths/encodings and expected output length consistency per case.

### Chunk 2: `chunk-2fa4567e8ee4-00002-of-00002`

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
