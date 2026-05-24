# Research: sources/security/openssl/demos/guide/quic-server-non-block.c

Source group: `group-026953-ce8907088bf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/demos/guide/Makefile`
- **Purpose:** Local UNIX-style build/run helper for TLS/QUIC guide demos plus self-signed cert generation (`chain.pem`, `pkey.pem`).
- **Important symbols/config:** `TESTS` target list; `CFLAGS=-I../../include -g -Wall`; `LDFLAGS=-L../..`; `LDLIBS=-lcrypto -lssl`; `chain` target uses `openssl genpkey` + `openssl req`.
- **Dependencies:** Requires built OpenSSL tree (`../../libcrypto`, `../../libssl`) and `openssl` CLI in `PATH`.
- **Integration role:** Developer-facing build path outside OpenSSL’s `build.info` system; used for quick demo compilation and local cert bootstrap.
- **Risks/study notes:** `clean` does not remove generated `chain.pem`/`pkey.pem`; `test` is a placeholder (“skipped”); runtime needs `LD_LIBRARY_PATH=../..` when using shared libs.

## FILE: `sources/security/openssl/demos/guide/README.md`
- **Purpose:** Operational guide for running TLS and QUIC demo binaries and local test server setup.
- **Important symbols/config:** Uses `LD_LIBRARY_PATH`; trust override via `SSL_CERT_FILE`; sample `openssl s_server` invocation; references guide docs (`ossl-guide-*`).
- **Dependencies:** Assumes OpenSSL source tree built in default layout; relies on test cert/key files in this directory.
- **Integration role:** Bridges tutorial docs and runnable demo binaries.
- **Risks/study notes:** Mentions `quic-hq-interop` behavior; if source/binary not present locally, doc/code drift should be expected and checked before reuse.

## FILE: `sources/security/openssl/demos/guide/build.info`
- **Purpose:** OpenSSL internal build metadata for demo programs (`PROGRAMS{noinst}`).
- **Important symbols/config:** Per-program `INCLUDE[...]`, `SOURCE[...]`, `DEPEND[...]` entries pointing to `../../include`, `../../libcrypto`, `../../libssl`.
- **Dependencies:** OpenSSL build system parser + libraries.
- **Integration role:** Integrates demos into OpenSSL’s native build graph (non-installed helper binaries).
- **Risks/study notes:** `quic-client-non-block` appears twice in `PROGRAMS`; `tls-server-block` is absent here though present in `Makefile` (possible intentional split or stale metadata).

## FILE: `sources/security/openssl/demos/guide/quic-client-block.c`
- **Purpose:** Blocking QUIC client demo: connect, ALPN `http/1.1`, send simple HTTP request, print response.
- **Important symbols/config:** `create_socket_bio()` builds UDP datagram BIO + nonblocking socket; `OSSL_QUIC_client_method`; `SSL_set1_initial_peer_addr`; `SSL_set_alpn_protos`; `SSL_write_ex2(...SSL_WRITE_FLAG_CONCLUDE...)`.
- **Dependencies:** OpenSSL QUIC APIs (`ssl.h`, `quic runtime` via libssl/libcrypto), platform sockets.
- **Integration role:** Canonical “single stream, blocking API surface” sample aligned with `ossl-guide-quic-client-block`.
- **Risks/study notes:** Demonstrates HTTP/1.1-over-QUIC (non-standard); requires trust store or custom `SSL_CERT_FILE`; handles stream reset/conn-closed states but is intentionally minimal.

## FILE: `sources/security/openssl/demos/guide/quic-client-non-block.c`
- **Purpose:** Non-blocking QUIC client variant with explicit retry loop and socket/event waiting.
- **Important symbols/config:** `SSL_set_blocking_mode(ssl, 0)`; `wait_for_activity()` using `SSL_net_{read,write}_desired` + `SSL_get_event_timeout` + `select`; `handle_io_failure()` centralizes `WANT_READ/WANT_WRITE`.
- **Dependencies:** Same as blocking client plus `select()` facilities.
- **Integration role:** Demonstrates correct event-loop style integration with OpenSSL QUIC.
- **Risks/study notes:** `select()`-based loop is instructional, not scalable for high-connection workloads; still uses demo protocol semantics (HTTP/1.1 over QUIC).

## FILE: `sources/security/openssl/demos/guide/quic-multi-stream.c`
- **Purpose:** Demonstrates QUIC multi-stream usage (bidirectional + unidirectional + server-initiated stream).
- **Important symbols/config:** `SSL_set_default_stream_mode(...SSL_DEFAULT_STREAM_MODE_NONE)`; `SSL_new_stream`; `SSL_accept_stream`; stream-specific `SSL_get_stream_read_state`.
- **Dependencies:** OpenSSL QUIC stream APIs.
- **Integration role:** Shows how one QUIC connection multiplexes independent streams and per-stream I/O/error handling.
- **Risks/study notes:** “Protocol” is intentionally artificial (HTTP/1.1 framing across multiple QUIC streams); good for API learning, not production design guidance.

## FILE: `sources/security/openssl/demos/guide/quic-server-block.c`
- **Purpose:** Blocking QUIC echo server with ALPN negotiation and certificate/key loading.
- **Important symbols/config:** `OSSL_QUIC_server_method`; `SSL_new_listener` + `SSL_accept_connection`; ALPN callback `select_alpn` only accepts `http/1.0` or `hq-interop`; `SSL_stream_conclude` + repeated `SSL_shutdown`.
- **Dependencies:** OpenSSL QUIC server APIs, UDP socket/bind.
- **Integration role:** Companion server for QUIC client demos and tutorial documentation.
- **Risks/study notes:** Binds IPv4 UDP socket with zeroed address (effectively all interfaces, despite “localhost” comments); infinite loop by design; return-value flow (`ok=0`) is error-oriented and non-reusable as a library routine.

## FILE: `sources/security/openssl/demos/guide/quic-server-non-block.c`
- **Purpose:** Non-blocking QUIC echo server demonstrating listener/connection I/O retries and activity waits.
- **Important symbols/config:** `BIO_socket_nbio` on UDP fd; `SSL_set_blocking_mode(listener, 0)`; `wait_for_activity()` + `handle_io_failure()`; `SSL_write_ex2(...SSL_WRITE_FLAG_CONCLUDE...)`.
- **Dependencies:** OpenSSL QUIC + `select()` event waiting.
- **Integration role:** Server-side non-blocking counterpart to non-blocking client demo.
- **Risks/study notes:** Fixed 8KB accumulation buffer can fail large requests; `select()` model is simple but not scalable; same demo-only ALPN/protocol constraints as blocking server.

## FILE: `sources/security/openssl/demos/guide/rootcert.pem`
- **Purpose:** Test root CA certificate used to validate demo server certificate chains.
- **Important symbols/config:** PEM-encoded X.509 with subject `CN=Root CA`.
- **Dependencies:** Consumed by clients via `SSL_CERT_FILE=rootcert.pem`.
- **Integration role:** Provides isolated trust anchor for local demo testing without system CA store.
- **Risks/study notes:** Demo trust anchor must not be mixed into production trust stores.

## FILE: `sources/security/openssl/demos/guide/rootkey.pem`
- **Purpose:** Private key corresponding to `rootcert.pem` (demo CA signing key).
- **Important symbols/config:** PEM private key material in repository.
- **Dependencies:** Used to issue demo certificates (directly or historically).
- **Integration role:** Enables reproducible local CA-driven demo cert chain workflows.
- **Risks/study notes:** High sensitivity material checked into source; acceptable only for demos/tests. Never reuse in real environments.

## FILE: `sources/security/openssl/demos/guide/servercert.pem`
- **Purpose:** Demo server certificate (for `localhost`) signed by demo root CA.
- **Important symbols/config:** Subject `CN=localhost`; PEM X.509.
- **Dependencies:** Used by test servers (`s_server`, demo servers) and trusted by clients via `rootcert.pem`/`SSL_CERT_FILE`.
- **Integration role:** Out-of-box cert for running sample TLS/QUIC server locally.
- **Risks/study notes:** Hostname-limited and non-production CA chain; intended only for local/testing scenarios.

## FILE: `sources/security/openssl/demos/guide/serverkey.pem`
- **Purpose:** Private key matching `servercert.pem`.
- **Important symbols/config:** PEM private key material in repository.
- **Dependencies:** Loaded by test/demo servers.
- **Integration role:** Completes immediate runnable local server setup.
- **Risks/study notes:** Embedded private key is insecure outside demo context.

## FILE: `sources/security/openssl/demos/guide/tls-client-block.c`
- **Purpose:** Blocking TLS client demo: TCP connect, TLS handshake, send HTTP GET, print response.
- **Important symbols/config:** `TLS_client_method`; min protocol `TLS1_2_VERSION`; peer verification (`SSL_VERIFY_PEER`), SNI (`SSL_set_tlsext_host_name`), hostname verification (`SSL_set1_dnsname`).
- **Dependencies:** OpenSSL TLS APIs, socket BIO.
- **Integration role:** Baseline “good client defaults” example for guide tutorials.
- **Risks/study notes:** Single-request linear flow; no timeout/event-loop handling; depends on valid trust chain in system store or overridden cert file.

## FILE: `sources/security/openssl/demos/guide/tls-client-non-block.c`
- **Purpose:** Non-blocking TLS client demo with retry-on-`WANT_READ/WRITE`.
- **Important symbols/config:** Socket nonblocking via `BIO_socket_nbio`; `wait_for_activity()` using `select`; `handle_io_failure()` abstraction; looped `SSL_connect`/`SSL_write_ex`/`SSL_read_ex`/`SSL_shutdown`.
- **Dependencies:** OpenSSL TLS APIs + OS `select()`.
- **Integration role:** Event-driven counterpart to blocking TLS client, showing integration pattern for GUI/reactor apps.
- **Risks/study notes:** Demo loops can block inside `select()`; not a full reactor framework; still single-connection/single-request oriented.

## FILE: `sources/security/openssl/demos/guide/tls-server-block.c`
- **Purpose:** Blocking TLS echo server demo with session cache configuration.
- **Important symbols/config:** `TLS_server_method`; min TLS 1.2; options include `SSL_OP_IGNORE_UNEXPECTED_EOF`, `SSL_OP_NO_RENEGOTIATION`, `SSL_OP_SERVER_PREFERENCE`; loads `chain.pem` + `pkey.pem`; enables session cache and timeout tuning.
- **Dependencies:** OpenSSL TLS APIs, BIO acceptor (`BIO_new_accept`).
- **Integration role:** Companion server for TLS client demos; illustrates sane server-side context hardening knobs.
- **Risks/study notes:** Infinite accept loop with no shutdown path; no client auth; assumes local cert files in working directory; echo behavior is intentionally minimal.

