# Research: sources/security/openssl/test/quic-openssl-docker/hq-interop/quic-hq-interop-server.c

Source group: `group-027119-97f0dead5dbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/quic-openssl-docker/hq-interop/build.info`

- **Purpose**: OpenSSL build metadata for two non-installed QUIC interop test binaries: `quic-hq-interop` (client) and `quic-hq-interop-server` (server).
- **Important symbols/configuration**:
  - `PROGRAMS{noinst}`: marks both binaries as test/helper programs, not install targets.
  - `INCLUDE[...] = ../../../include`: both compile against OpenSSL tree headers.
  - `SOURCE[...]`: maps each target to its C source.
  - `DEPEND[...] = ../../../libcrypto ../../../libssl`: explicit linkage dependency on OpenSSL core libs.
- **Dependencies**: OpenSSL build system (`build.info` semantics), `libcrypto`, `libssl`.
- **Integration role**: Wires this interop pair into OpenSSL’s test build graph so QUIC hq-interop tooling is built alongside test artifacts.
- **Risks**: Relative paths are tightly coupled to tree layout; moving this directory without updating paths will break build resolution.
- **Study notes**: This file is the authoritative place to confirm target names and linkage when tracing where these binaries come from in OpenSSL test builds.

---

## FILE: `sources/security/openssl/test/quic-openssl-docker/hq-interop/quic-hq-interop-server.c`

- **Purpose**: Minimal QUIC HTTP/0.9 file server for interoperability runs (not general production server).
- **Important symbols/configuration**:
  - `alpn_ossltest`: ALPN wire value for `hq-interop`.
  - `fileprefix`: serving root from `FILEPREFIX` env, default `./downloads`.
  - `create_ctx()`: QUIC server `SSL_CTX` setup via `OSSL_QUIC_server_method()`, cert/key load, ALPN callback.
  - `create_socket()`: IPv6 UDP bind with optional dual-stack behavior (`IPV6_V6ONLY` off).
  - `run_quic_server()`: listener lifecycle (`SSL_new_listener`, `SSL_accept_connection`, `SSL_accept_stream`), incoming stream policy accept-all.
  - `process_new_stream()`: reads request to FIN, derives filename from last `/`, serves file bytes, concludes stream.
  - Env flags: `NO_ADDR_VALIDATE` toggles `SSL_LISTENER_FLAG_NO_VALIDATE`; `SSLKEYLOGFILE` documented for key logging behavior.
- **Dependencies**:
  - OpenSSL QUIC/TLS APIs: listener, connection, stream APIs; BIO datagram/file I/O; error stack utilities.
  - OS sockets (UDP/IPv6; Windows and POSIX branches).
- **Integration role**: Acts as the server endpoint for QUIC interop harnesses (e.g., dockerized test scenarios), validating OpenSSL QUIC server behavior with simple application protocol handling.
- **Risks**:
  - Request parsing is intentionally minimal: no strict HTTP method/version validation.
  - Fixed request buffer accumulation can hit edge-case handling issues for oversized requests.
  - `run_quic_server()` initializes `ok = 0` and never sets success, so function only exits as failure path.
  - Blocking loops and retry loops can stall or spin under adverse network/error conditions.
  - File selection is basename-oriented from last `/`; safer than raw path join, but still not a full request sanitizer/normalizer.
- **Study notes**:
  - Good reference for OpenSSL QUIC server object model (listener -> connection -> stream).
  - Useful for learning QUIC stream lifecycle and conclude/shutdown sequencing with OpenSSL APIs.

---

## FILE: `sources/security/openssl/test/quic-openssl-docker/hq-interop/quic-hq-interop.c`

- **Purpose**: QUIC interop client that opens a QUIC connection, issues many HTTP/0.9-style `GET /...` stream requests, and writes each response to local files.
- **Important symbols/configuration**:
  - `create_socket_bio()`: UDP socket lookup/connect, nonblocking mode, peer address capture.
  - `setup_connection()`: `OSSL_QUIC_client_method()`, peer verification, default trust store, SNI/DNS verification, ALPN `hq-interop`, initial peer address, nonblocking handshake.
  - Session cache path via `SSL_SESSION_FILE`; callback `cache_new_session()` persists one session PEM through `session_bio`.
  - Parallel request machinery:
    - `req_array`, `total_requests`, `req_idx`.
    - `poll_list` (`SSL_POLL_ITEM`), `outbiolist`, `outnames`, `poll_count`.
    - `build_request_set()` creates up to batch-size streams (practical cap around 25), sends request with `SSL_write_ex2(..., SSL_WRITE_FLAG_CONCLUDE, ...)`.
  - Runtime env knobs: `SSLKEYLOGFILE`, `SSL_CERT_FILE`, `SSL_SESSION_FILE`, `SSL_CIPHER_SUITES`.
- **Dependencies**:
  - OpenSSL QUIC client + polling/event APIs (`SSL_poll`, `SSL_handle_events`, stream APIs).
  - OpenSSL BIO for socket and file operations.
  - POSIX/Windows socket headers (`select` used for activity waiting).
- **Integration role**: Companion to the server binary for QUIC interop suites; exercises stream concurrency, session reuse, and certificate validation paths in client mode.
- **Risks**:
  - Parsing request-file tokens with `strtok(..., " ")` ignores newline delimiters unless spaces are used exactly as documented.
  - Null-termination logic after request-file reads uses `read_offset + 1`, which is fragile and can leave parsing edge cases.
  - Hardcoded output path prefix `"/downloads/%s"` reduces portability/flexibility.
  - Poll loop uses zero timeout, which can cause busy-spin CPU behavior.
  - Some allocated structures (`outnames`, `req_array`) are not clearly freed on normal exit.
- **Study notes**:
  - Strong example of OpenSSL QUIC nonblocking flow mixing `SSL_poll`, manual retry/error classification, and multi-stream request fan-out.
  - Demonstrates practical handling of server stream limits (`SSL_R_STREAM_COUNT_LIMITED`) by driving events and retrying stream creation.

