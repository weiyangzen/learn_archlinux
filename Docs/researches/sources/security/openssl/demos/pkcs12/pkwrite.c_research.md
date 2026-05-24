# Research: sources/security/openssl/demos/pkcs12/pkwrite.c

Source group: `group-026958-f4c150bc088c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/demos/pkcs12/pkread.c`

**Purpose**
- Demo utility to read a PKCS#12 (`.p12/.pfx`) file, parse contents with a password, and export human-readable output: friendly name, private key, end-entity cert, and extra certs in PEM.

**Important symbols / flow**
- `find_friendly_name(PKCS12 *p12)`: walks authsafes/bags to locate first bag-friendly name via `PKCS12_get_friendlyname`.
- `d2i_PKCS12_fp`: decodes DER PKCS#12 from input file.
- `PKCS12_parse`: decrypts and extracts `EVP_PKEY *`, `X509 *`, and CA chain stack from the container.
- `PEM_write_PrivateKey`, `PEM_write_X509_AUX`: serializes extracted objects.
- Cleanup: `OPENSSL_free(name)`, `X509_free`, `EVP_PKEY_free`, `OSSL_STACK_OF_X509_free`.

**Dependencies**
- OpenSSL PKCS#12/PEM/X509/EVP/ERR APIs (`<openssl/pkcs12.h>`, `<openssl/pem.h>`, `<openssl/err.h>`).
- C stdio/stdlib for file IO and exit handling.

**Integration role**
- Acts as a minimal reference for consuming PKCS#12 in C.
- Useful in test/demo pipelines where extraction and inspection of bundle contents is needed.

**Risks / caveats**
- Writes private key unencrypted to output PEM (`PEM_write_PrivateKey` with NULL cipher).
- `find_friendly_name` only handles `NID_pkcs7_data` safes; may miss names in other safe types (e.g., encrypted data).
- No strong validation of output write success (return values of PEM write calls ignored).
- Assumes trusted local usage; not hardened CLI tooling.

**Study notes**
- Good example of `PKCS12_parse` ownership/lifetime patterns.
- Shows manual low-level bag traversal when metadata (friendly name) is needed beyond parse outputs.
- Demonstrates modern stack free helper `OSSL_STACK_OF_X509_free`.

---

### FILE: `sources/security/openssl/demos/pkcs12/pkwrite.c`

**Purpose**
- Demo utility to create a PKCS#12 bundle from a PEM cert + private key file, with password and friendly name.

**Important symbols / flow**
- Reads cert and key from same input file: `PEM_read_X509`, then `rewind`, then `PEM_read_PrivateKey`.
- `PKCS12_create(password, name, pkey, cert, NULL, ...)`: builds PKCS#12 object.
- `i2d_PKCS12_fp`: serializes container to DER output file.

**Dependencies**
- OpenSSL PKCS#12/PEM/ERR APIs.
- Legacy OpenSSL init calls: `OpenSSL_add_all_algorithms()`, `ERR_load_crypto_strings()`.

**Integration role**
- Minimal producer counterpart to `pkread.c`; useful for creating demo/test PKCS#12 fixtures from PEM assets.

**Risks / caveats**
- No explicit checks that `PEM_read_X509` / `PEM_read_PrivateKey` succeeded before `PKCS12_create`.
- Uses default `PKCS12_create` algorithm/iteration parameters (all zeros), which delegates policy to library defaults; security properties depend on OpenSSL version/config.
- Legacy init calls are unnecessary/deprecated in newer OpenSSL and can be misleading in modern codebases.
- Key/cert matching is not explicitly validated in-code.

**Study notes**
- Compact example of PKCS#12 generation API shape and argument ordering.
- Highlights difference between demo simplicity and production requirements (input validation, algorithm policy, error-path cleanup).

