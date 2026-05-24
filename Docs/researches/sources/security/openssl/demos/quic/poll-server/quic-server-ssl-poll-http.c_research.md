# Research: sources/security/openssl/demos/quic/poll-server/quic-server-ssl-poll-http.c

Source group: `group-026961-0ccf8e421f8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/demos/quic/poll-server/Makefile`

- **Purpose:** Standalone build/run helper for the QUIC poll-server demo binary `quic-server-ssl-poll-http`.
- **Important symbols/configuration:**  
  `CFLAGS += -I../../../include -g -Wall -Wsign-compare`, `LDFLAGS += -L../../..`, `LDLIBS = -lcrypto -lssl`, target `all: quic-server-ssl-poll-http`, and `run` target with `LD_LIBRARY_PATH=../../..`.
- **Dependencies:** Local OpenSSL tree headers/libs under `../../../`; runtime expects shared `libcrypto`/`libssl` discoverable via `LD_LIBRARY_PATH`.
- **Integration role:** Developer-facing build path outside the main OpenSSL build system; mirrors the same demo executable defined in `build.info`.
- **Risks:** `clean` removes `server *.o` (stale name mismatch; binary is `quic-server-ssl-poll-http`), so cleanup is incomplete. Hard-coded relative paths make invocation directory-sensitive.
- **Study notes:** Good reference for minimal manual compile/link flags when testing QUIC demos against an in-tree OpenSSL build.

## FILE: `sources/security/openssl/demos/quic/poll-server/build.info`

- **Purpose:** Registers this demo program with OpenSSL’s internal build metadata system.
- **Important symbols/configuration:**  
  `PROGRAMS{noinst} = quic-server-ssl-poll-http`; include path via `INCLUDE[...] = ../../../include`; source file binding; explicit dependency on `../../../libcrypto ../../../libssl`.
- **Dependencies:** OpenSSL core libraries and include tree from the same source checkout.
- **Integration role:** Canonical build-system definition (non-installed demo artifact), parallel to the ad-hoc `Makefile`.
- **Risks:** None major in file itself; correctness depends on path stability in OpenSSL tree layout.
- **Study notes:** Useful to compare OpenSSL’s `build.info` conventions vs direct Makefile workflows for demos.

## FILE: `sources/security/openssl/demos/quic/poll-server/quic-server-ssl-poll-http.c`

- **Purpose:** Non-blocking QUIC demo server using `SSL_poll()`; accepts QUIC connections/streams, parses simple `GET` requests, returns synthetic `HTTP/1.0 200 OK` text payloads.
- **Important symbols/configuration:**  
  `poll_manager`/`poll_event` abstraction around `SSL_POLL_ITEM`; event masks `SSL_POLL_IN`, `SSL_POLL_OUT`, `SSL_POLL_ERROR`; stream types (`PE_STREAM`, `PE_STREAM_UNI_IN`, `PE_STREAM_UNI_OUT`); response buffer polymorphism (`response_buffer`, `response_txt_full`); ALPN list (`http/1.0`, `hq-interop`); context/socket setup in `create_ctx`, `create_socket`, `run_quic_server`.
- **Dependencies:** OpenSSL QUIC APIs (`SSL_new_listener`, `SSL_accept_connection`, `SSL_accept_stream`, `SSL_new_stream`, `SSL_poll`, stream state helpers), OpenSSL allocators, internal OpenSSL list macros (`internal/list.h`), platform socket APIs.
- **Integration role:** Demo/reference implementation showing how to drive QUIC with non-blocking polling and callback-style event dispatch inside OpenSSL’s demos tree.
- **Risks:**  
  `app_destroy_qconn` calls `peccx->peccx_cb_ondestroy` but `request_new_stream` never initializes that callback (possible invalid call on teardown).  
  `app_accept_stream_cb` calls `SSL_accept_stream(..., SSL_STREAM_FLAG_UNI)` in both branches, so bidirectional branch appears wrong/unimplemented.  
  `create_socket` comment says localhost, but bind uses zeroed `sin_addr` (`INADDR_ANY`).  
  `run_quic_server` destroys `pm`; `main` also calls `destroy_poll_manager(pm)` after return (double-free risk).  
  `rb_txt_simple_eof_cb` checks `rb_to_txt_full(rb)` instead of `rb_to_txt_simple(rb)` (likely copy/paste bug; currently low impact due to unused simple-response path).
- **Study notes:**  
  The key pattern is list-backed event ownership plus a rebuilt contiguous poll array, with `pe_self` linking array copies back to owned objects.  
  Read/write lifecycle is intentionally aggressive: stream errors or completion often return `-1` to force event destruction, simplifying demo control flow at cost of protocol nuance.

