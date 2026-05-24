## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt` (chunk 1/3)

### Purpose
- Test-vector data file for OpenSSL EVP PKEY verify-path testing of **ML-DSA-65**.
- Declares it is generated from Wycheproof ML-DSA standard vectors (version 1), then adapted to OpenSSL’s `evp_test` data format.
- This chunk is a **partial view** (first ~256 KiB), containing the public key setup and many numbered verify cases.

### Important symbols / configuration seen
- `PublicKeyRaw = ML_DSA_65_1:ML-DSA-65:<hex...>`
  - Defines reusable raw public key fixture `ML_DSA_65_1`.
- Per-test common fields:
  - `FIPSversion = >=3.5.0` (gates these cases on FIPS/provider version support)
  - `Verify-Message-Public = ML-DSA-65:ML_DSA_65_1`
  - `Input = <hex message>`
  - `Output = <hex signature bytes>` (for verify tests, this is the signature to verify)
- Controls:
  - `Ctrl = message-encoding:1`
  - `Ctrl = deterministic:1`
  - Optional `Ctrl = hexcontext-string:<hex...>` for context-bound verification behavior.
- Expected outcomes:
  - No `Result` line appears to mean success expectation.
  - Explicit failures include `Result = VERIFY_ERROR` and `Result = PKEY_CTRL_ERROR`.

### Dependencies
- OpenSSL EVP test harness/parser (`evp_test` recipe framework) that interprets `Verify-Message-Public`, `Ctrl`, and `Result`.
- ML-DSA implementation + provider support (notably FIPS-gated at `>=3.5.0`).
- Wycheproof/C2SP upstream vectors as source material.

### Integration role
- Acts as negative/positive verification corpus for recipe-driven regression tests.
- Exercises:
  - Valid baseline verification.
  - Context handling (`hexcontext-string` empty/non-empty/long/too long).
  - Signature encoding/length/boundary checks.
  - Robust rejection of tampered internals (`c_tilde`, `z[i]`, hints, padding, repeated hints).
  - Error-path correctness (`VERIFY_ERROR` vs control-level `PKEY_CTRL_ERROR`).

### Risks / quality concerns
- Very large inline hex payloads are hard to audit manually and easy to damage during edits.
- Vector comments mention “buffer overflow” scenarios; correctness depends on strict parser/decoder bounds checking.
- Distinguishing semantic failures (`VERIFY_ERROR`) from control/config failures (`PKEY_CTRL_ERROR`) is critical; misclassification could mask bugs.
- FIPS version gate can silently skip coverage in mismatched environments.

### Study notes
- In this format, verify tests use `Output` for signature bytes.
- The numbered cases are structured as targeted adversarial mutations of an otherwise valid signature.
- “signature that takes N iteration(s)” cases are included as verify inputs; despite signer-side provenance, verify should accept exact provided signatures (unless `Result` says otherwise).
