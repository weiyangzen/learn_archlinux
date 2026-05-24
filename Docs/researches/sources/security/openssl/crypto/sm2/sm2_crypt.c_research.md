# Research: sources/security/openssl/crypto/sm2/sm2_crypt.c

Source group: `group-026924-d25e9c025f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sm2/build.info`
- **Purpose**: Build manifest wiring SM2 implementation files into `libcrypto`.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `SOURCE[../../libcrypto]= sm2_sign.c sm2_crypt.c sm2_err.c sm2_key.c`
- **Dependencies**: OpenSSL build-info format; no runtime logic.
- **Integration role**: Declares the SM2 module compilation unit set for the crypto library.
- **Risks**:
  - Missing/extra source entries would silently alter feature coverage at link time.
  - Ordering is mostly irrelevant for C compilation but governs inclusion in the target.
- **Study notes**: Use this file to confirm which SM2 source files are “authoritative” for signing, encryption, key checks, and error strings.

### `sources/security/openssl/crypto/sm2/sm2_crypt.c`
- **Purpose**: SM2 public-key encryption/decryption implementation plus ASN.1 ciphertext container encode/decode.
- **Important symbols/config**:
  - ASN.1 type `SM2_Ciphertext` with fields `C1x`, `C1y`, `C3`, `C2`.
  - Size helpers: `ossl_sm2_plaintext_size`, `ossl_sm2_ciphertext_size`.
  - Core APIs: `ossl_sm2_encrypt`, `ossl_sm2_decrypt`.
  - Helpers: `ec_field_size`, `is_all_zeros`.
- **Dependencies**:
  - EC primitives (`EC_POINT_mul`, affine coordinate extraction).
  - KDF: `ossl_ecdh_kdf_X9_63` (used as SM2 KDF with no salt).
  - Digest framework (`EVP_MD*`, `EVP_MD_fetch`), ASN.1 encode/decode (`i2d_*/d2i_*`).
  - Internal key context/property query (`ossl_ec_key_get_libctx`, `propq`).
- **Integration role**:
  - Consumes `EC_KEY` and digest selection from higher layers/providers.
  - Produces/consumes DER-encoded SM2 ciphertext structure for interoperability.
  - Uses SM2-specific error raising (`ERR_LIB_SM2`, `SM2_R_*`).
- **Risks**:
  - Sensitive correctness hinges on KDF-zero check loop and digest consistency between sides.
  - Buffer sizing correctness depends on caller using `*_size` helpers and checking return codes.
  - Uses deprecated low-level EC APIs internally (intentional per comment), so future internal refactors may be needed.
  - On decrypt failure, plaintext buffer gets zeroized, but callers must still handle partial-state assumptions carefully.
- **Study notes**:
  - Encryption computes `C1=[k]G`, derives mask from `[k]P`, sets `C2 = M xor KDF`, `C3 = H(x2 || M || y2)`.
  - Decryption reconstructs shared point from `C1` and private key, unmasks `C2`, recomputes `C3`, and constant-time compares via `CRYPTO_memcmp`.

### `sources/security/openssl/crypto/sm2/sm2_err.c`
- **Purpose**: Registers SM2 reason-code-to-string mappings in OpenSSL’s error subsystem.
- **Important symbols/config**:
  - `SM2_str_reasons[]` table for `SM2_R_*` codes.
  - Loader function `ossl_err_load_SM2_strings()`.
  - Compile guards: `OPENSSL_NO_SM2`, `OPENSSL_NO_ERR`.
- **Dependencies**:
  - `<openssl/err.h>` and generated reason constants in `crypto/sm2err.h`.
- **Integration role**:
  - Enables readable diagnostics for SM2 failures across sign/encrypt/key code paths.
- **Risks**:
  - Generated file; manual edits can be overwritten.
  - If reason tables drift from defined codes, diagnostics degrade (functionality usually still works).
- **Study notes**:
  - Loader is idempotent (checks one reason entry before loading).

### `sources/security/openssl/crypto/sm2/sm2_key.c`
- **Purpose**: SM2 private key validity check utility.
- **Important symbols/config**:
  - `ossl_sm2_key_private_check(const EC_KEY *eckey)`.
  - Validates required inputs (`group`, `priv_key`, `order`) and private key range.
- **Dependencies**:
  - Deprecated/internal EC_KEY and EC_GROUP APIs.
  - BIGNUM operations (`BN_dup`, `BN_sub_word`, `BN_cmp`).
- **Integration role**:
  - Called by SM2 key-management/validation flows; key generation itself is delegated to EC core (`ec_generate_key` per comment).
- **Risks**:
  - Range check uses `[1, n-1)` in code/comment logic (`priv < n-1`), which is stricter than common EC private-key domain `[1, n-1]`; this should be understood as intentional project behavior here.
  - NULL-path handling is explicit; callers must propagate failure.
- **Study notes**:
  - Good small entry point to understand SM2-specific key constraints vs generic EC keygen path.

### `sources/security/openssl/crypto/sm2/sm2_sign.c`
- **Purpose**: SM2 signing/verification implementation, including `Z` digest binding (ID + curve params + public key) and DER-based internal sign/verify adapters.
- **Important symbols/config**:
  - Default ID `default_sm2_id = "1234567812345678"` (per RFC8998/GMT note in comment).
  - `ossl_sm2_compute_z_digest` for `Z = H(ENTL || ID || a || b || xG || yG || xA || yA)`.
  - Message hash helper `sm2_compute_msg_hash` (computes `e = H(Z || M)`).
  - Core math: `sm2_sig_gen`, `sm2_sig_verify`.
  - Public wrappers: `ossl_sm2_do_sign`, `ossl_sm2_do_verify`.
  - Internal DER helpers: `ossl_sm2_internal_sign`, `ossl_sm2_internal_verify`.
- **Dependencies**:
  - EC math, BIGNUM modular arithmetic, `ossl_ec_group_do_inverse_ord`.
  - EVP digest APIs with provider fetch (`EVP_MD_fetch`) for libctx/propq-aware operation.
  - ECDSA_SIG ASN.1 encode/decode for signature transport format.
- **Integration role**:
  - Bridges SM2-specific algorithm steps into OpenSSL key/digest infrastructure.
  - Supplies both high-level SM2 operations and “internal” digest-precomputed entry points.
- **Risks**:
  - Signature security depends on strong ephemeral `k`; uses `BN_priv_rand_range_ex`.
  - Correctness sensitive to ID handling and digest alignment between signer/verifier.
  - Internal verify enforces strict DER canonical encoding (good for malleability/rejection) and rejects trailing garbage.
  - Uses low-level EC/ECDSA internals marked deprecated for public use, implying maintenance burden if internals evolve.
- **Study notes**:
  - Verification flow follows SM2 spec steps closely (`t = (r+s) mod n`, point recomputation, compare `r` with `(e+x1) mod n`).
  - Good companion read with `sm2_crypt.c` to contrast SM2 signing `Z`-binding vs encryption KDF/C3 construction.

