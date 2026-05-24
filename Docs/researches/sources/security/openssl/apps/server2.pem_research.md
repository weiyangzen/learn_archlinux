# Research: sources/security/openssl/apps/server2.pem

Source group: `group-026796-b919d6782c95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/security/openssl/apps/s_server.c
- **Purpose**: Main implementation of the `openssl s_server` CLI test server. It accepts TLS/DTLS connections and supports interactive, HTTP-like (`-www/-WWW/-HTTP`), and reverse-echo (`-rev`) modes.
- **Important symbols/config**:
  - `s_server_main()` is the orchestration entrypoint: parses options, builds `SSL_CTX`/optional `ctx2`, loads cert/key material, configures callbacks, then calls `do_server(...)`.
  - Major callbacks: `psk_server_cb`, `psk_find_session_cb`, `cert_status_cb` (OCSP stapling), `alpn_cb`, `ssl_servername_cb` / `ssl_ech_servername_cb`, session cache callbacks (`add_session/get_session/del_session`), and `generate_session_id`.
  - Large option surface via `OPTION_CHOICE` + `s_server_options[]`: protocol/version, cert/chain/verify, SNI/ECH, OCSP, PSK/SRP, DTLS, ALPN/NPN, early data, KTLS/sendfile, RPK.
- **Dependencies**: Heavy use of OpenSSL SSL/X509/OCSP/BIO APIs plus app-layer helpers from `apps.h`, `s_apps.h`, `timeouts.h`, provider/config loaders, and socket abstractions in `internal/sockets.h`.
- **Integration role**: Central server-side exerciser for OpenSSL features; used in local testing, interop checks, and recipes (including ECH-related test flows).
- **Risks/edge cases**:
  - Extremely branchy CLI path and many feature gates (`OPENSSL_NO_*`) increase maintenance/regression risk.
  - Interactive loop handles many nonblocking/async/error states; subtle retry/EOF paths can be fragile.
  - Includes external cache demo and file-serving logic; path sanitization exists but deserves careful review in HTTP modes.
  - ECH/SNI context-switch behavior depends on cert-name matching logic and callback state (`ctx` vs `ctx2`).
- **Study notes**: Best read in layers: (1) option parsing in `s_server_main`, (2) context construction, (3) per-connection bodies `sv_body/www_body/rev_body`, (4) extension callbacks (SNI/ECH/ALPN/OCSP), (5) cleanup and session-cache utilities.

## sources/security/openssl/apps/s_time.c
- **Purpose**: `openssl s_time` benchmarking client for TLS connection throughput and optional page fetch throughput over a fixed duration.
- **Important symbols/config**:
  - `s_time_main()` parses options (`-new`, `-reuse`, `-time`, `-www`, version/cipher flags), configures `SSL_CTX`, then runs timed loops.
  - `doConnection()` creates/reuses an `SSL` object, connects via `BIO_s_connect`, performs `SSL_connect`, and applies socket linger settings.
  - Defaults: host `localhost:4433`, duration `30` seconds.
- **Dependencies**: OpenSSL SSL/BIO/X509 plus app helpers (`opt_*`, verify config, cert loading, `app_tminterval`).
- **Integration role**: Lightweight performance/regression utility for handshake and session-resumption behavior.
- **Risks/edge cases**:
  - Throughput numbers are simplistic; not a full benchmark harness.
  - `-www` request path length is bounded, but behavior depends on remote endpoint correctness and network variability.
  - Reuse path depends on correct `SSL_clear()` semantics and session state reuse.
- **Study notes**: Compare “new connections” vs “session reuse” loops to understand what is actually measured and where bytes-read counters are incremented.

## sources/security/openssl/apps/server.pem
- **Purpose**: Bundled test server certificate plus private key in PEM.
- **Important symbols/config**: Contains a full cert block followed by `BEGIN PRIVATE KEY`; CN includes `server.example`.
- **Dependencies**: Consumed by `s_server` defaults (`TEST_CERT "server.pem"`).
- **Integration role**: Default identity material for quick local server startup and tests.
- **Risks/edge cases**:
  - Private key is present in-repo; safe only as test fixture, never for production.
  - Long validity/test issuance values can confuse real-world validation expectations.
- **Study notes**: Treat as fixture data; trace use through `load_cert_pass`/`load_key` paths in `s_server_main`.

## sources/security/openssl/apps/server.srl
- **Purpose**: Serial-number file (`01`) typically used by OpenSSL CA/test signing workflows.
- **Important symbols/config**: Single serial value text.
- **Dependencies**: Used indirectly by cert-generation tooling/scripts, not by handshake code directly.
- **Integration role**: Test PKI artifact supporting deterministic local cert issuance flows.
- **Risks/edge cases**: Easy to desync/overwrite in parallel test runs if reused carelessly.
- **Study notes**: Track alongside CA/test cert generation commands, not runtime server logic.

## sources/security/openssl/apps/server2.pem
- **Purpose**: Secondary test server cert+key fixture, used for alternate SNI/ECH context testing.
- **Important symbols/config**: Human-readable subject/issuer lines plus PEM certificate and RSA private key.
- **Dependencies**: Referenced by `s_server` default `TEST_CERT2 "server2.pem"` and `-cert2/-key2` handling (`ctx2` path).
- **Integration role**: Enables multi-certificate server scenarios (servername switching and ECH-related context selection).
- **Risks/edge cases**:
  - Contains private key in repo; test-only.
  - Certificate dates/issuer chain are test-oriented and may fail strict modern validation outside test trust anchors.
- **Study notes**: Useful when tracing `tlsextctx`, `SSL_set_SSL_CTX`, and dual-context setup.

## sources/security/openssl/apps/sess_id.c
- **Purpose**: `openssl sess_id` utility for reading, inspecting, modifying context, and re-encoding `SSL_SESSION` objects.
- **Important symbols/config**:
  - `sess_id_main()` handles `-inform/-outform`, `-text`, `-cert`, `-context`, and file I/O.
  - `load_sess_id()` reads session from PEM/DER.
  - Supports output as PEM/DER/NSS keylog-style (`FORMAT_NSS` via `SSL_SESSION_print_keylog`).
- **Dependencies**: OpenSSL SSL_SESSION, X509, PEM/BIO APIs and app option/file helpers.
- **Integration role**: Diagnostic/conversion tool for session artifacts, complements server/client session debugging.
- **Risks/edge cases**:
  - Context length must not exceed `SSL_MAX_SID_CTX_LENGTH`.
  - Output mode interactions (`-noout`, `-cert`, `-text`) can be easy to misuse.
- **Study notes**: Focus on the output decision tree and how peer cert extraction (`SSL_SESSION_get0_peer`) is handled.

## sources/security/openssl/apps/skeyutl.c
- **Purpose**: Newer `openssl skeyutl` utility focused on symmetric opaque key management; currently supports key generation.
- **Important symbols/config**:
  - `skeyutl_main()` parses `-skeymgmt`, `-skeyopt opt:value`, `-cipher`, `-genkey`.
  - Fetches `EVP_SKEYMGMT`, builds `OSSL_PARAM` from options, calls `EVP_SKEY_generate`.
  - Reports key id/provider/skeymgmt name on success.
- **Dependencies**: EVP provider framework (`EVP_SKEY`, `EVP_SKEYMGMT`, `EVP_CIPHER`), app provider/parameter helpers.
- **Integration role**: CLI surface for provider-backed symmetric key objects (opaque key workflows).
- **Risks/edge cases**:
  - Functionality is intentionally narrow (“generation only supported as of now”).
  - Provider availability and parameter compatibility drive success/failure.
- **Study notes**: Good entrypoint for understanding OpenSSL’s emerging opaque symmetric key APIs in apps layer.

## sources/security/openssl/apps/smime.c
- **Purpose**: `openssl smime` command implementing S/MIME/PKCS#7 encrypt, decrypt, sign, resign, verify, and structure export.
- **Important symbols/config**:
  - `smime_main()` is the main state machine for operation selection, flags, cert/key loading, and I/O format handling.
  - Operation constants (`SMIME_ENCRYPT`, `SMIME_SIGN`, etc.) and `SET_OPERATION` macro enforce mutually exclusive actions.
  - Uses `PKCS7_*` APIs (`PKCS7_encrypt_ex`, `PKCS7_sign_ex`, `PKCS7_verify`, `PKCS7_decrypt`) and supports streaming (`PKCS7_STREAM`).
- **Dependencies**: PKCS7/CMS-adjacent OpenSSL APIs, X509 store verification setup, app config/random/provider/verify helpers.
- **Integration role**: Full-featured mail-security CLI for PKCS#7 S/MIME workflows, verification, and message transformation.
- **Risks/edge cases**:
  - Complex option interactions (detached vs opaque signing, binary/text, stream/indef, signer/key list pairing).
  - Verification behavior is sensitive to `-noverify/-nochain/-nointern` and trust-store configuration.
  - Multiple input/output encodings (SMIME/PEM/DER) can trigger subtle compatibility issues.
- **Study notes**: Read by operation path: parse/validate options, build inputs (certs/keys/store), execute PKCS7 op, then output formatting and signer export (`save_certs`).

