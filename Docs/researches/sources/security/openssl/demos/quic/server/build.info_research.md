# Research: sources/security/openssl/demos/quic/server/build.info

Source group: `group-026962-4d139063aaa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/quic/server/Makefile`

- **Purpose:** Standalone demo build/run script for a QUIC server example (`server.c`) outside full OpenSSL build orchestration.
- **Important symbols/configuration:**  
  - `CFLAGS += -I../../../include -g -Wall -Wsign-compare` (uses in-tree headers, debug info, warning flags).  
  - `LDFLAGS += -L../../..` and `LDLIBS = -lcrypto -lssl` (links against in-tree OpenSSL libs).  
  - Targets: `all`, `server`, `clean`, `run`, `s_client`.
- **Dependencies:** Requires C compiler (`$(CC)`), OpenSSL source tree layout, shared libs discoverable via `LD_LIBRARY_PATH=../../..`, demo cert/key under `../../../test/certs/`.
- **Integration role:** Developer convenience entrypoint for local compile/test loop; `run` starts server and `s_client` invokes OpenSSL CLI QUIC client with `-alpn ossltest`.
- **Risks/limitations:**  
  - Hardcoded relative paths and Linux-style `LD_LIBRARY_PATH`; portability limits (Windows not handled here).  
  - `s_client` target swallows failures with `|| true`, which can hide test regressions.
- **Study notes:** Useful to understand expected runtime environment and handshake ALPN (`ossltest`) before reading server logic.

### `sources/security/openssl/demos/quic/server/README.md`

- **Purpose:** Minimal usage guide for the single-connection QUIC server demo.
- **Important symbols/configuration:**  
  - Run form: `./server <port-number> <certificate-file> <key-file>`.  
  - Client example: `openssl s_client -quic -alpn ossltest -connect 127.0.0.1:<port-number>`.
- **Dependencies:** Assumes OpenSSL CLI with QUIC support and valid server cert/key files.
- **Integration role:** Human-facing quickstart matching the Makefile run/test targets and ALPN contract used in code.
- **Risks/limitations:**  
  - “Simple single-connection” may be misread: implementation loops forever but handles one accepted connection at a time (serial, not concurrent).  
  - No troubleshooting notes for cert/ALPN/library-path failures.
- **Study notes:** Confirms demo intent: blocking API usage, not production architecture.

### `sources/security/openssl/demos/quic/server/build.info`

- **Purpose:** OpenSSL-internal build metadata to include this demo program in OpenSSL’s build system (`PROGRAMS{noinst}`).
- **Important symbols/configuration:**  
  - `PROGRAMS{noinst} = server` (build but do not install).  
  - `INCLUDE[server]=../../../include`, `SOURCE[server]=server.c`.  
  - `DEPEND[server]=../../../libcrypto ../../../libssl`.
- **Dependencies:** Coupled to OpenSSL’s `Configure`/`build.info` machinery and repository-relative paths.
- **Integration role:** Canonical build definition when building demos through OpenSSL’s native build flow, parallel to ad-hoc Makefile.
- **Risks/limitations:** Same runtime shared-library path caveat as Makefile comments; relative path fragility if tree layout changes.
- **Study notes:** Confirms this demo is intentionally non-installed and tightly tied to in-tree OpenSSL artifacts.

### `sources/security/openssl/demos/quic/server/server.c`

- **Purpose:** Demonstrates a blocking QUIC server using OpenSSL APIs: accept one QUIC connection, write `hello\n`, gracefully close, repeat.
- **Important symbols/configuration:**  
  - `alpn_ossltest`: wire-format ALPN (`\x08ossltest`) used for negotiation.  
  - `select_alpn(...)`: server ALPN callback via `SSL_CTX_set_alpn_select_cb`.  
  - `create_ctx(...)`: `OSSL_QUIC_server_method()`, loads cert chain/private key, validates key match.  
  - `create_socket(...)`: UDP socket + `bind` on requested port.  
  - `run_quic_server(...)`: `SSL_new_listener`, `SSL_set_fd`, `SSL_listen`, `SSL_accept_connection` loop in blocking mode.  
  - `run_quic_conn(...)`: `SSL_write_ex2(..., SSL_WRITE_FLAG_CONCLUDE, ...)` then `SSL_shutdown`.
- **Dependencies:** OpenSSL QUIC/TLS headers and libs (`libssl`, `libcrypto`), platform sockets (`winsock2.h` on Windows, `netinet/in.h` + `unistd.h` on Unix), valid PEM cert/key.
- **Integration role:** Example-level reference for OpenSSL QUIC server API usage patterns (listener lifecycle, accepted connection handling, ALPN setup, graceful stream conclusion).
- **Risks/limitations:**  
  - Serial processing only; no concurrency, no multiplexed app protocol behavior.  
  - Minimal socket setup (no explicit address binding beyond family/port, no reuse/tuning options).  
  - Sparse input validation (`strtoul` without endptr checks for malformed strings).  
  - Error handling is demo-grade (stderr prints, broad `ERR_print_errors_fp`), not structured recovery.  
  - Hardcoded application behavior (`hello\n`, fixed ALPN) makes interoperability narrow.
- **Study notes:**  
  - Good starting point for understanding blocking QUIC object model in OpenSSL.  
  - Key extension points for real systems: ALPN policy, nonblocking mode/event loop, per-connection worker model, richer stream I/O and shutdown/error paths.

