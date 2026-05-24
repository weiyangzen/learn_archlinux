# Research: sources/security/openssl/demos/cipher/aeskeywrap.c

Source group: `group-026948-000287bc18ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/cipher/Makefile`
- **Purpose**: Builds and runs four demo binaries (`aesccm`, `aesgcm`, `aeskeywrap`, `ariacbc`) against local OpenSSL build artifacts.
- **Important symbols/config**:
  - `TESTS` drives build and test loop membership.
  - `CFLAGS=-I../../include -g -Wall`, `LDFLAGS=-L../..`, `LDLIBS=-lcrypto`.
  - `test` target sets `LD_LIBRARY_PATH=../..` before executing each demo.
- **Dependencies**: Requires C compiler, local `libcrypto` shared library in `../..`, and object files from each demo source.
- **Integration role**: Lightweight demo harness outside main OpenSSL build flow; complements `build.info`-driven build by enabling direct manual compile/run.
- **Risks**:
  - Runtime depends on `LD_LIBRARY_PATH`; missing/incorrect path causes loader failures.
  - Links only `-lcrypto` here, while `build.info` also declares `libssl` dependency.
- **Study notes**: Good reference for EVP demo execution order and expected standalone invocation pattern.

---

### `sources/security/openssl/demos/cipher/aesccm.c`
- **Purpose**: Demonstrates AES-192-CCM AEAD encrypt/decrypt using EVP fetch APIs and NIST-style fixed vectors.
- **Important symbols/config**:
  - Test vectors: `ccm_key`, `ccm_nonce` (7-byte nonce), `ccm_adata`, `ccm_pt`, `ccm_ct`, `ccm_tag`.
  - Config hooks: `static OSSL_LIB_CTX *libctx = NULL;`, `static const char *propq = NULL;`.
  - Core flow: `EVP_CIPHER_fetch("AES-192-CCM")`, `EVP_EncryptInit_ex2`/`EVP_DecryptInit_ex2` with `OSSL_PARAM` (`AEAD_IVLEN`, `AEAD_TAG`).
- **Dependencies**: OpenSSL EVP/BIO/ERR/core-names APIs; cipher provider must expose `AES-192-CCM`.
- **Integration role**: Canonical CCM sequencing example (set lengths/AAD before payload, single payload update in CCM).
- **Risks**:
  - Hardcoded key/nonce/test vectors are demo-only, not production-safe.
  - Comment inconsistency (“default 96 bits”) in decrypt path is misleading for CCM context.
  - Fixed `outbuf[1024]` with no dynamic bounds strategy.
- **Study notes**: Useful for correct CCM ordering constraints and tag get/set via `EVP_CIPHER_CTX_{get,set}_params`.

---

### `sources/security/openssl/demos/cipher/aesgcm.c`
- **Purpose**: Demonstrates AES-256-GCM AEAD encrypt/decrypt with AAD and tag verification.
- **Important symbols/config**:
  - Test vectors: `gcm_key`, `gcm_iv` (12-byte), `gcm_pt`, `gcm_aad`, `gcm_ct`, `gcm_tag`.
  - Fetch + init: `EVP_CIPHER_fetch("AES-256-GCM")`, `EVP_EncryptInit_ex2` / `EVP_DecryptInit_ex2`.
  - Param use: `OSSL_CIPHER_PARAM_AEAD_IVLEN` and `OSSL_CIPHER_PARAM_AEAD_TAG`.
- **Dependencies**: Same EVP/BIO/ERR/core-names stack; requires GCM implementation from loaded provider.
- **Integration role**: Reference for modern provider-based GCM usage and explicit authentication check (`EVP_DecryptFinal_ex` result).
- **Risks**:
  - Decrypted bytes are printed before final tag verification; code warns later, but this pattern is risky if copied blindly.
  - Demo IV is fixed; real systems must avoid nonce reuse.
- **Study notes**: Good contrast with CCM: GCM supports streaming update patterns and final auth decision at decrypt finalization.

---

### `sources/security/openssl/demos/cipher/aeskeywrap.c`
- **Purpose**: Demonstrates AES key wrap (`AES-256-WRAP`) encrypt/decrypt and expected-vector comparison.
- **Important symbols/config**:
  - Vectors: `wrap_key`, `wrap_iv` (16-byte), `wrap_pt`, `wrap_ct`.
  - Required flag: `EVP_CIPHER_CTX_set_flags(ctx, EVP_CIPHER_CTX_FLAG_WRAP_ALLOW)`.
  - Fetch names differ in case (`"AES-256-WRAP"` encrypt, `"aes-256-wrap"` decrypt), showing name matching behavior.
- **Dependencies**: EVP + BIO + ERR + `CRYPTO_memcmp`; wrap-capable cipher implementation.
- **Integration role**: Focused example of non-default wrap-mode enablement and ciphertext/plaintext validation.
- **Risks**:
  - Wrap parameters and IV handling are fixed for demo; interoperability/security depends on correct standard profile in real use.
  - Assumes one-shot buffer fits `outbuf[1024]`.
- **Study notes**: Key point is the wrap-allow context flag; without it, wrap ciphers may fail.

---

### `sources/security/openssl/demos/cipher/ariacbc.c`
- **Purpose**: Demonstrates ARIA-256-CBC encryption/decryption with expected vector checks.
- **Important symbols/config**:
  - Vectors: `cbc_key`, `cbc_iv`, `cbc_pt`, `cbc_ct`.
  - Fetch/init: `EVP_CIPHER_fetch("ARIA-256-CBC")`, `EVP_EncryptInit_ex2` / `EVP_DecryptInit_ex2`.
  - Verification via `CRYPTO_memcmp`.
- **Dependencies**: EVP/BIO/ERR/core-names/crypto; provider must include ARIA cipher.
- **Integration role**: Basic block-cipher (non-AEAD) EVP pattern including padding-finalization behavior.
- **Risks**:
  - CBC provides confidentiality only; no integrity/authentication.
  - Fixed IV/key and demo vectors unsuitable for production.
- **Study notes**: Useful baseline to compare classic block mode vs AEAD demos in same folder.

---

### `sources/security/openssl/demos/cipher/build.info`
- **Purpose**: Declares demo programs for OpenSSL’s unified build system (non-installed binaries).
- **Important symbols/config**:
  - `PROGRAMS{noinst}=aesccm aesgcm aeskeywrap ariacbc`.
  - Per-target `INCLUDE`, `SOURCE`, and `DEPEND`.
  - All targets depend on `../../libcrypto ../../libssl`.
- **Dependencies**: OpenSSL build metadata interpreter; corresponding source files and local libraries.
- **Integration role**: Authoritative build-graph entry for these demos inside OpenSSL’s build framework.
- **Risks**:
  - Potential dependency mismatch with local `Makefile` (which links only `libcrypto`).
  - If provider/cipher availability changes, demos may build but fail at runtime fetch.
- **Study notes**: Use this file as source of truth for official build integration; treat `Makefile` as convenience path.

