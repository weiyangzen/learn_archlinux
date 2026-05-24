# Research: sources/security/openssl/demos/encrypt/rsa_encrypt.c

Source group: `group-026952-552bcc9febb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/demos/encrypt/Makefile`

- **Purpose**: Standalone demo build/test driver for `rsa_encrypt` using direct `cc` invocation.
- **Important symbols/configuration**:
  - `TESTS = rsa_encrypt`
  - `CFLAGS = -I../../include -g -Wall`
  - `LDFLAGS = -L../..`
  - `LDLIBS = -lcrypto`
  - `test` target runs binaries with `LD_LIBRARY_PATH=../..`.
- **Dependencies**: Requires OpenSSL headers under `../../include` and `libcrypto` in `../..` at link/runtime.
- **Integration role**: Non-install demo harness; parallels OpenSSL’s in-tree demo workflow and validates encrypt/decrypt behavior via executable run.
- **Risks / caveats**:
  - Runtime depends on `LD_LIBRARY_PATH`; easy to fail in misconfigured envs.
  - No hardened flags or reproducible build settings; this is explicitly demo-oriented.
- **Study notes**: Useful to compare with `build.info` for how OpenSSL supports both traditional Makefile demo builds and unified project build metadata.

---

### FILE: `sources/security/openssl/demos/encrypt/build.info`

- **Purpose**: OpenSSL unified build-system metadata for the same demo program.
- **Important symbols/configuration**:
  - `PROGRAMS{noinst} = rsa_encrypt` (build but do not install)
  - `INCLUDE[rsa_encrypt]=../../include`
  - `SOURCE[rsa_encrypt]=rsa_encrypt.c`
  - `DEPEND[rsa_encrypt]=../../libcrypto`
- **Dependencies**: Declares compile-time include path and explicit dependency on `libcrypto`.
- **Integration role**: Bridges this demo into OpenSSL’s internal build orchestration (instead of manual Makefile-only flow).
- **Risks / caveats**:
  - Same runtime shared-library path caveat noted in comments.
  - If build graph paths move, these relative references are fragile.
- **Study notes**: Good minimal example of `build.info` syntax for a no-install demo target.

---

### FILE: `sources/security/openssl/demos/encrypt/rsa_encrypt.c`

- **Purpose**: Demonstrates RSA public-key encryption and private-key decryption through provider-friendly EVP APIs (`EVP_PKEY_encrypt/decrypt`), including OAEP parameterization.
- **Important symbols/configuration**:
  - `msg[]`: plaintext input.
  - `get_key(...)`: decodes embedded DER key bytes via `OSSL_DECODER_CTX_new_for_pkey`.
  - `set_optional_params(...)`: sets OAEP mode, label, digest (`SHA256`), optional digest properties.
  - `do_encrypt(...)` / `do_decrypt(...)`: two-pass buffer sizing + operation pattern (`*_encrypt/decrypt(..., NULL, &len, ...)` then real call).
  - `main()`: encrypt → decrypt → `CRYPTO_memcmp` verify; prints OpenSSL error stack on failure.
- **Dependencies**:
  - OpenSSL APIs: `EVP`, `OSSL_DECODER`, `OSSL_PARAM`, `BIO_dump_indent_fp`, `CRYPTO_memcmp`, `ERR_print_errors_fp`.
  - Local key blob header: `rsa_encrypt.h`.
- **Integration role**: Serves as runnable cryptographic API example for correct context setup, parameter passing, memory ownership, and result verification.
- **Risks / caveats**:
  - Embedded private key is hardcoded in source (acceptable for demo, unsafe pattern for real systems).
  - `OSSL_DECODER_from_data` return value is ignored; decode failure is only inferred later from null `pkey`.
  - `libctx`/`propq` remain default (`NULL`), so provider/property selection behavior is implicit.
  - Message-size limits for RSA are only noted in comments; caller-side bound checks are not explicit in code.
- **Study notes**:
  - Clear reference for modern OpenSSL 3.x asymmetric cipher parameter flow.
  - Highlights requirement that decrypt-side params match encrypt-side params (OAEP settings symmetry).

---

### FILE: `sources/security/openssl/demos/encrypt/rsa_encrypt.h`

- **Purpose**: Stores demo RSA key material as static DER byte arrays.
- **Important symbols/configuration**:
  - `priv_key_der[]`: embedded PKCS#1 private key DER.
  - `pub_key_der[]`: matching public key DER.
  - Both declared `static const unsigned char`.
- **Dependencies**: Consumed directly by `rsa_encrypt.c:get_key(...)`.
- **Integration role**: Makes demo self-contained (no external key files needed) so encryption/decryption path can run deterministically except for RSA randomness.
- **Risks / caveats**:
  - Contains full private key in plaintext source; must never be reused outside demo/testing.
  - Header-level `static` data duplicates per translation unit if included elsewhere.
- **Study notes**:
  - Useful fixture format for decoder-based examples.
  - If adapting for production-like patterns, replace with external key loading and secure key management.

