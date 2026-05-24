# Research: sources/security/openssl/demos/sslecho/A-SSL-Docs.txt

Source group: `group-026965-e59f88b58679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/sslecho/A-SSL-Docs.txt`
- **Purpose:** Quick operator notes for running the demo and generating local TLS materials.
- **Important symbols/config:** `openssl req -newkey rsa:4096 -x509 -sha256 -days 3650 -nodes -out cert.pem -keyout key.pem`; guidance to set Common Name to `localhost` or real hostname.
- **Dependencies:** OpenSSL CLI installed; generated `cert.pem`/`key.pem` expected by demo binaries.
- **Integration role:** Bridges docs and runtime by defining how certificate/key artifacts used by `main.c`/`echecho.c` are created.
- **Risks:** `-nodes` creates unencrypted private key on disk; CN mismatch can cause client hostname verification failure.
- **Study notes:** Links point to API docs/wiki/simple server origin, useful for mapping demo code back to canonical examples.

## `sources/security/openssl/demos/sslecho/Makefile`
- **Purpose:** Standalone build for demo binaries `sslecho` and `echecho`.
- **Important symbols/config:** `TESTS = sslecho echecho`; `CFLAGS=-I../../include -g -Wall`; `LDFLAGS=-L../..`; `LDLIBS=-lssl -lcrypto`; runtime note about `LD_LIBRARY_PATH=../..`.
- **Dependencies:** Local OpenSSL source tree layout (`../../include`, `../..` libs), C compiler.
- **Integration role:** Developer-facing build path outside OpenSSL’s `build.info` flow; explicitly includes ECH demo build.
- **Risks:** Hardcoded relative paths are fragile if run from different directory context; `test` target is placeholder (`skipped`).
- **Study notes:** Contrast with `build.info` (which only registers `sslecho`) to understand which demos are officially wired into main build.

## `sources/security/openssl/demos/sslecho/README.md`
- **Purpose:** Functional overview and run instructions for classic TLS echo and ECH-enabled variant.
- **Important symbols/config:** `sslecho` interface (`s`/`c host`), `echecho` ECH behavior, APIs called out: `SSL_connect`, `SSL_read`, `SSL_write`, `OSSL_ECHSTORE_read_*`, `SSL_CTX_set1_echstore`, `SSL_ech_get1_status`.
- **Dependencies:** Built binaries, cert/key files, shared libs visible via `LD_LIBRARY_PATH`.
- **Integration role:** Explains expected handshake outcomes across mixed ECH/non-ECH client/server combinations and error signatures.
- **Risks:** Demo uses hard-coded ECH config and self-signed cert flow; real DNS/ECHConfig discovery and fallback logic intentionally omitted.
- **Study notes:** Good source for expected runtime logs when validating behavior or debugging handshake failures.

## `sources/security/openssl/demos/sslecho/build.info`
- **Purpose:** OpenSSL build-system metadata for this demo directory.
- **Important symbols/config:** `PROGRAMS{noinst} = sslecho`; source `main.c`; include/depend links to `../../libcrypto` and `../../libssl`.
- **Dependencies:** OpenSSL unified build infrastructure consuming `build.info`.
- **Integration role:** Registers only `sslecho` for no-install build artifacts in-tree.
- **Risks:** `echecho.c` is not listed here, so ECH demo may be unavailable unless built via the standalone `Makefile`.
- **Study notes:** Confirms ECH sample is likely optional/experimental relative to baseline demo integration.

## `sources/security/openssl/demos/sslecho/cert.pem`
- **Purpose:** Committed self-signed X.509 cert used by demo server and trusted directly by demo client.
- **Important symbols/config:** Subject/CN appears set to `localhost`; long validity window; paired with `key.pem`.
- **Dependencies:** Loaded by `SSL_CTX_use_certificate_chain_file` (server) and `SSL_CTX_load_verify_locations` (client).
- **Integration role:** Enables demo TLS handshake without external CA trust store.
- **Risks:** Static bundled cert encourages non-production trust model; hostname mismatch if client target is not matching certificate identity.
- **Study notes:** Useful for deterministic local testing; regenerate for realistic hostname scenarios.

## `sources/security/openssl/demos/sslecho/echecho.c`
- **Purpose:** TLS echo client/server demo extended to show minimal Encrypted ClientHello (ECH) enablement.
- **Important symbols/config:** `server_port=4433`; hard-coded `echconfig` and `echprivbuf`; `configure_ech()` uses `OSSL_ECHSTORE_*` and `SSL_CTX_set1_echstore`; ECH status via `SSL_ech_get1_status`.
- **Dependencies:** POSIX sockets (`socket/bind/listen/accept/connect`), OpenSSL SSL+ERR APIs, local `cert.pem`/`key.pem`.
- **Integration role:** Demonstrates both sides of ECH setup in one file and preserves baseline echo logic for comparison with `main.c`.
- **Risks:** Hard-coded ECH and key material are demo-only; no timeout/nonblocking design (`server_running` comment notes this); potential buffer bug (`rxbuf[128]` then `SSL_read(..., rxcap)` allows `rxlen==128`, making `rxbuf[rxlen]=0` out-of-bounds).
- **Study notes:** Best place to trace ECH API sequence end-to-end; compare with README’s expected success/failure matrices.

## `sources/security/openssl/demos/sslecho/key.pem`
- **Purpose:** Private key paired with `cert.pem` for server authentication in demo.
- **Important symbols/config:** PEM PKCS#8 private key; loaded as `SSL_FILETYPE_PEM`.
- **Dependencies:** Required by `SSL_CTX_use_PrivateKey_file`.
- **Integration role:** Completes server credential setup for TLS handshakes.
- **Risks:** High-severity secret exposure pattern if reused outside demo; unencrypted key at rest.
- **Study notes:** Keep strictly demo-scoped; rotate/regenerate for any non-sample environment.

## `sources/security/openssl/demos/sslecho/main.c`
- **Purpose:** Cross-platform simple TLS echo client/server baseline (non-ECH).
- **Important symbols/config:** `create_socket`, `create_context`, `configure_server_context`, `configure_client_context`, `usage`; `server_port=4433`; client sets SNI via `SSL_set_tlsext_host_name` and hostname verification via `SSL_set1_dnsname`.
- **Dependencies:** OpenSSL SSL/ERR, POSIX sockets or Winsock (`#if OPENSSL_SYS_WINDOWS`), local cert/key files.
- **Integration role:** Core teaching sample adapted from OpenSSL wiki; also the program registered in `build.info`.
- **Risks:** Same null-termination edge risk as `echecho` (`rxbuf[128]` + `SSL_read(..., 128)` then `rxbuf[rxlen]=0`); server shutdown control via plaintext `"kill\n"` command; blocking I/O limits graceful interrupt behavior.
- **Study notes:** Good reference for basic TLS lifecycle (TCP connect -> `SSL_connect`/`SSL_accept` -> `SSL_read`/`SSL_write` -> shutdown) with explicit peer verification for self-signed cert workflow.

