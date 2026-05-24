# Research: sources/security/gnutls/tests/pkcs11-provider/pkcs11-provider-cipher.c

Source group: `group-026731-1d9d1e7e815c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/tests/pkcs11-provider/pkcs11-provider-cipher.c`
- **Purpose**: Functional smoke test for symmetric crypto via GnuTLS PKCS#11 provider path: CBC encrypt/decrypt and GCM AEAD round-trips.
- **Important symbols/config**:
  - `test_cipher()` uses `gnutls_cipher_*` APIs for `AES-{128,192,256}-CBC`.
  - `test_aead()` uses `gnutls_aead_cipher_*` APIs for `AES-{128,192,256}-GCM`.
  - Key/IV sizes are queried dynamically (`gnutls_cipher_get_key_size`, `..._get_iv_size`, `..._get_tag_size`).
- **Dependencies**: `gnutls/gnutls.h`, `gnutls/crypto.h`, global init/deinit (`gnutls_global_init/deinit`).
- **Integration role**: Called by the shell harness to validate provider-backed cipher and AEAD primitives in FIPS/provider configuration.
- **Risks/limitations**:
  - Uses `assert` for size/allocation assumptions; behavior differs with `NDEBUG`.
  - Early error returns skip `gnutls_cipher_deinit`/`gnutls_aead_cipher_deinit` in failure paths.
  - Test validates round-trip correctness only; no negative/edge-case coverage (bad tag, wrong IV/AAD, etc.).
- **Study notes**: Good reference for minimal in-place CBC flow and detached AEAD API contract (`ctext_len == plaintext + tag`).

### FILE: `sources/security/gnutls/tests/pkcs11-provider/pkcs11-provider-hmac.c`
- **Purpose**: Verifies MAC and hash operations against fixed known-answer vectors through GnuTLS crypto API.
- **Important symbols/config**:
  - `test_mac()` checks both streaming (`gnutls_hmac_init/hmac/output`) and one-shot (`gnutls_hmac_fast`).
  - `test_hash()` checks streaming (`gnutls_hash_init/hash/output`) and one-shot (`gnutls_hash_fast`).
  - `test_macs()` covers SHA1/224/256/384/512 and AES-CMAC-128/256.
  - `test_hashes()` covers SHA1/2 family and SHA3-224/256/384/512.
  - HKDF/PBKDF2 test code exists but is commented out.
- **Dependencies**: GnuTLS crypto layer, dynamic digest sizing (`gnutls_hmac_get_len`, `gnutls_hash_get_len`), `gnutls_malloc/free`.
- **Integration role**: Confirms provider does not alter digest/MAC outputs and supports incremental update semantics.
- **Risks/limitations**:
  - `assert(digest != NULL)` rather than graceful OOM handling.
  - KDF coverage intentionally disabled, so provider KDF behavior is untested here.
- **Study notes**: Useful known-answer test pattern for validating both streaming and fast-path APIs with same vectors.

### FILE: `sources/security/gnutls/tests/pkcs11-provider/pkcs11-provider-pk.c`
- **Purpose**: Tests public-key encryption/decryption and key generation via abstract GnuTLS key APIs.
- **Important symbols/config**:
  - `generate_rsa_keys()` generates RSA-2048 private key and derives public key (`gnutls_pubkey_import_privkey`).
  - `test_encrypt_decrypt()` validates `gnutls_pubkey_encrypt_data` + `gnutls_privkey_decrypt_data` and fixed-buffer `...decrypt_data2`.
  - `test_rsa_oaep()` sets OAEP SPKI params (`SHA-512`, label `"label"`) via `gnutls_x509_spki_set_rsa_oaep_params`.
  - `test_ec_keygen()` exercises EC private key generation on `GNUTLS_ECC_CURVE_SECP256R1`.
- **Dependencies**: `gnutls/abstract.h`, `gnutls/x509.h`, global init/deinit.
- **Integration role**: Verifies provider-backed asymmetric operations and parameterized RSA OAEP handling.
- **Risks/limitations**:
  - Several failure paths return early without freeing already-allocated GnuTLS objects.
  - Coverage is narrow: one EC curve, no sign/verify in this file, no OAEP negative tests.
- **Study notes**: Demonstrates SPKI-based OAEP parameter propagation to both pubkey and privkey objects before use.

### FILE: `sources/security/gnutls/tests/pkcs11-provider/pkcs11-provider-sig.c`
- **Purpose**: Signature interoperability test across key types using bundled test keys/certs (`common-key-tests.h`).
- **Important symbols/config**:
  - Iterates `tests[]` and filters to `RSA`, `RSA_PSS`, `ECDSA`.
  - Uses precomputed SHA-1/SHA-256 digests plus intentionally invalid variants.
  - Signs with `gnutls_privkey_sign_hash` and `gnutls_privkey_sign_data`; verifies via `gnutls_pubkey_verify_hash2`.
  - Checks expected failure code: `GNUTLS_E_PK_SIG_VERIFY_FAILED`.
  - RSA-specific raw/TLS1 path tested with `GNUTLS_PRIVKEY_SIGN_FLAG_TLS1_RSA`, `GNUTLS_PUBKEY_VERIFY_FLAG_TLS1_RSA`, and legacy `gnutls_privkey_sign_raw_data`.
- **Dependencies**: X.509 import APIs, abstract pub/privkey APIs, external `common-key-tests.h` vectors.
- **Integration role**: Core provider signature test matrix validating positive and negative verification behavior across algorithm families.
- **Risks/limitations**:
  - Many immediate `return EXIT_FAILURE` paths bypass cleanup.
  - Always sets `GNUTLS_VERIFY_ALLOW_SIGN_WITH_SHA1`; acceptable for compatibility test, but weak-policy allowance is broad.
- **Study notes**: Strong example of combining algorithm-specific flags with generic verify API and explicit negative checks.

### FILE: `sources/security/gnutls/tests/pkcs11-provider/test-pkcs11-provider.sh`
- **Purpose**: End-to-end harness that provisions a Kryoptic PKCS#11 token, runs provider crypto test binaries, and checks token object stability.
- **Important symbols/config**:
  - Hard preconditions: `GNUTLS_FORCE_FIPS_MODE=1`, module at `/lib64/pkcs11/libkryoptic_pkcs11.so`; otherwise exits `77` (skip).
  - Creates temporary token DB/config (`KRYOPTIC_CONF`, sqlite backend).
  - Initializes token and user PIN via `p11tool`.
  - Writes GnuTLS priority/provider config (`GNUTLS_SYSTEM_PRIORITY_FILE`) including `allow-rsa-pkcs1-encrypt = true`.
  - Runs binaries: `pkcs11-provider-pk`, `...-sig`, `...-cipher`, `...-hmac`.
  - Captures `p11tool --list-all` before/after and diffs to detect persistent object side effects.
- **Dependencies**: `p11tool`, `scripts/common.sh` (`create_testdir`), Kryoptic provider module, built test executables.
- **Integration role**: Orchestrator tying provider configuration, FIPS mode, token lifecycle, and all C test programs into one regression gate.
- **Risks/limitations**:
  - Environment-specific assumptions (`/lib64` path, Kryoptic availability).
  - No `trap` cleanup on early failure, so temp dir may remain.
- **Study notes**: The before/after token object diff is the key regression signal for provider state leakage across crypto operations.

