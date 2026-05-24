# Research: sources/security/openssl/apps/s512-req.pem

Source group: `group-026795-586a00310922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/apps/req.c`
- **Purpose:** Implements `openssl req` command logic for CSR creation, CSR inspection/modification, and optional self/CA-signed X.509 cert output (`-x509` path).
- **Important symbols/config:** `req_main()`, `make_REQ()`, `prompt_info()`, `auto_info()`, `set_keygen_ctx()`, `duplicated()`; config keys like `default_bits`, `distinguished_name`, `req_extensions`, `x509_extensions`, `string_mask`, `utf8`.
- **Dependencies:** OpenSSL app framework (`apps.h`, `progs.h`), EVP/PKEY keygen+signing, X509/X509_REQ APIs, X509V3 extension config machinery, CONF/NCONF parsing, provider/options plumbing.
- **Integration role:** Central CLI frontend for request workflows; bridges config file + CLI options + keygen + extension handling + output formatting.
- **Risks/edge cases:** Many conflicting-option cases are warnings (not hard failures), so behavior can be surprising; extension handling is complex (`-extensions`, `-addext`, `-copy_extensions`) and easy to misconfigure; input length checks are byte-based; legacy/insecure choices are still possible (small keys near minimum, deprecated `-nodes` alias).
- **Study notes:** Follow control split in `req_main`: parse options → load config/addext conf → load/gen key → load/build CSR → optional cert issuance (`gen_x509`) → verify/print/write. `set_keygen_ctx()` is key for understanding `-newkey` grammar (`alg:bits`, `alg:paramfile`, `param:file`).

### `sources/security/openssl/apps/req.pem`
- **Purpose:** Sample PEM-encoded certificate signing request.
- **Important symbols/config:** Static CSR blob only; no code.
- **Dependencies:** Parsed by `load_csr_autofmt()` / PEM readers when used by app/tests.
- **Integration role:** Fixture/input artifact for request parsing/signature verification paths.
- **Risks/edge cases:** Embedded key/signature algorithms are historical and may be weak by modern policy; unsuitable as production material.
- **Study notes:** Useful for deterministic CLI/manual tests of `openssl req -in ... -text/-verify`.

### `sources/security/openssl/apps/rsa.c`
- **Purpose:** Implements `openssl rsa` command for reading, validating, transforming, and writing RSA/RSA-PSS keys/public keys.
- **Important symbols/config:** `rsa_main()`, `try_legacy_encoding()`, `rsa_options`; output controls (`-pubout`, `-RSAPublicKey_out`, `-traditional`, `-outform`), validation (`-check`), display (`-text`, `-modulus`).
- **Dependencies:** EVP key loading/checking, OSSL encoder framework (`OSSL_ENCODER_CTX_new_for_pkey`), optional legacy RSA serializers, PVK/MSBLOB support.
- **Integration role:** Key conversion/inspection utility, now primarily encoder-driven with fallback for legacy public-key encodings.
- **Risks/edge cases:** Legacy formats (`pkcs1`, PVK/MSBLOB) and traditional private key output may reduce interoperability/security posture; public/private mode combinations are subtle; unsupported encoder paths rely on legacy fallback behavior.
- **Study notes:** Read the output-selection block carefully: `selection`, `output_type`, and `output_structure` determine final wire/container format.

### `sources/security/openssl/apps/rsa8192.pem`
- **Purpose:** PEM-encoded 8192-bit RSA private key sample.
- **Important symbols/config:** Data fixture only.
- **Dependencies:** Consumed by key loaders in RSA/REQ/other app commands.
- **Integration role:** Stress/compatibility fixture for large-key handling and serialization.
- **Risks/edge cases:** Very large RSA keys are computationally expensive and can trigger operational limits.
- **Study notes:** Good for testing performance/error paths around large modulus handling.

### `sources/security/openssl/apps/rsautl.c`
- **Purpose:** Implements `openssl rsautl` style raw RSA operations: sign/verify-recover/encrypt/decrypt on a single input block.
- **Important symbols/config:** `rsautl_main()`, mode constants (`RSA_SIGN`, `RSA_VERIFY`, etc.), padding switches (`-raw`, `-pkcs`, `-oaep`, `-x931`), key-source modes (`-pubin`, `-certin`).
- **Dependencies:** EVP_PKEY context ops (`EVP_PKEY_sign/encrypt/decrypt/verify_recover`), app key/cert loaders, BIO I/O.
- **Integration role:** Low-level RSA block utility for compatibility/testing flows.
- **Risks/edge cases:** Exposes dangerous primitives (notably `-raw` and legacy paddings); reads a bounded single chunk (`<= 2*keysize`) rather than streaming; misuse can cause security failures.
- **Study notes:** This is a thin wrapper around EVP_PKEY_CTX with manual padding selection; useful for understanding one-shot RSA primitives rather than modern envelope/signature workflows.

### `sources/security/openssl/apps/s1024key.pem`
- **Purpose:** Sample 1024-bit RSA private key.
- **Important symbols/config:** Data fixture only.
- **Dependencies:** PEM key parser/key-loading utilities.
- **Integration role:** Test input for RSA/REQ app commands and regression fixtures.
- **Risks/edge cases:** 1024-bit RSA is below modern security recommendations.
- **Study notes:** Pairs with `s1024req.pem` for key/CSR consistency checks.

### `sources/security/openssl/apps/s1024req.pem`
- **Purpose:** Sample CSR corresponding to 1024-bit RSA material.
- **Important symbols/config:** Data fixture only.
- **Dependencies:** CSR PEM decoding and request-print/verify code.
- **Integration role:** Fixture for CSR parsing, text output, and self-signature verification.
- **Risks/edge cases:** Cryptographic strength is legacy-level.
- **Study notes:** Useful paired input when testing `req -verify` and subject/extension print paths.

### `sources/security/openssl/apps/s512-key.pem`
- **Purpose:** Sample 512-bit RSA private key.
- **Important symbols/config:** Data fixture only.
- **Dependencies:** PEM key loading.
- **Integration role:** Legacy/negative-test fixture (very small key).
- **Risks/edge cases:** 512-bit RSA is insecure; should only be used in controlled test contexts.
- **Study notes:** Helpful for validating minimum-key checks and legacy compatibility behavior.

### `sources/security/openssl/apps/s512-req.pem`
- **Purpose:** Sample CSR using a 512-bit RSA key.
- **Important symbols/config:** Data fixture only.
- **Dependencies:** CSR parser/print/verify paths.
- **Integration role:** Regression fixture for handling weak/legacy requests.
- **Risks/edge cases:** Insecure key strength; can be rejected by stricter policy checks.
- **Study notes:** Useful to test behavior when loading legacy CSRs in modern builds.

### `sources/security/openssl/apps/s_client.c`
- **Purpose:** Implements `openssl s_client`, a comprehensive TLS/DTLS/QUIC client diagnostic and interoperability tool.
- **Important symbols/config:** `s_client_main()`, giant `s_client_options[]`, `print_stuff()`, `new_session_cb()`, `user_data_*` command processor, STARTTLS protocol switch handling, DANE TLSA parsing/import (`tlsa_import_rr*`), PSK/ECH/OCSP callbacks.
- **Dependencies:** SSL/TLS core (`SSL_CTX`, `SSL`, session APIs), X509 verify/store APIs, BIO/socket/event loop (`select`), protocol helpers (`s_apps.h`, `timeouts.h`), many optional compile-time features (OCSP, CT, SRP, ECH, QUIC, SCTP, KTLS).
- **Integration role:** Primary troubleshooting client in OpenSSL apps; exercises broad library surface (handshake, authn, extensions, session resumption, key logging, STARTTLS adaptations).
- **Risks/edge cases:** High cyclomatic complexity and many compile-time feature branches increase maintenance risk; mixed blocking/non-blocking/event-timeout paths are subtle; STARTTLS preambles are protocol-specific and brittle to server quirks; interactive command parsing adds statefulness.
- **Study notes:** Best read by phases: option parsing/validation → credential/store loading → `SSL_CTX` feature setup → connection/bootstrap/STARTTLS pre-handshake → central I/O loop (`select` + `SSL_read/write`) → shutdown/reporting. `print_stuff()` is the main post-handshake observability hub.

