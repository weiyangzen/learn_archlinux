# Research: sources/security/openssl/doc/designs/ddd/ddd-02-conn-nonblocking-threads.c

Source group: `group-026971-814e0aa46d05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/designs/ddd/Makefile`
- **Purpose:** Builds the DDD demo binaries for both TLS and QUIC variants from shared source files.
- **Important symbols/config:**
  - `TESTS_BASE` defines six core demo families.
  - `TESTS` expands each base to `-tls` and `-quic`.
  - Pattern rules compile `ddd-%.c` to `ddd-%-tls` / `ddd-%-quic` and `ddd-%-uv.c` to `ddd-%-uv-*`.
  - QUIC builds use `-DUSE_QUIC`; libuv demos add `-luv`.
- **Dependencies:** OpenSSL headers/libs via relative paths (`../../../include`, `-lcrypto -lssl`), plus `libuv` for `ddd-06`.
- **Integration role:** Encodes the comparison matrix (same codebase, compile-time QUIC switch), central to DDD’s “minimal diff” evaluation method.
- **Risks:** Relative include/lib paths assume in-tree build context; runtime requires correct shared library path (`LD_LIBRARY_PATH`), easy to misconfigure.
- **Study notes:** This file is the fastest map of demo coverage and QUIC toggling strategy.

## `sources/security/openssl/doc/designs/ddd/README.md`
- **Purpose:** Defines Demo-Driven Design (DDD) as a method to evaluate OpenSSL API evolution impact on real-world usage patterns.
- **Important symbols/config:** Usage taxonomy:
  - Blocking mode: `S` vs `A`.
  - FD ownership/mode classes: `AOSF`, `AOSFx`, `BIOc`, `BIOx`, `BIOm`.
  - Demo table maps each `ddd-0x` file to a representative class.
- **Dependencies:** Conceptually depends on OpenSSL client APIs and, for demo 6, `libuv`.
- **Integration role:** Serves as the design contract explaining why these demos live in-tree and how they inform QUIC API decisions.
- **Risks:** Scope is intentionally narrow (client-focused, QUIC-relevant surfaces only), so it is not a full OpenSSL API guide.
- **Study notes:** Read this before code; it explains why each demo exists and what behavior differences matter.

## `sources/security/openssl/doc/designs/ddd/REPORT.md`
- **Purpose:** Post-MVP retrospective comparing originally planned QUIC migration diffs against actual required changes.
- **Important symbols/config:** Highlights final API names and pivots:
  - `OSSL_QUIC_client_method` / `OSSL_QUIC_client_thread_method`
  - `SSL_set_alpn_protos`
  - `BIO_get_rpoll_descriptor`/`BIO_get_wpoll_descriptor`
  - `SSL_net_read_desired` / `SSL_net_write_desired`
  - `SSL_get_event_timeout`
  - `SSL_handle_events`
- **Dependencies:** Depends on all demo files and their `#ifdef USE_QUIC` blocks as “ground truth”.
- **Integration role:** Documents API evolution decisions and validates DDD objective (“minimal and limited” app changes).
- **Risks:** Historical narrative can age if APIs evolve again; conclusions are specific to single-stream QUIC client MVP period.
- **Study notes:** Best reference for “what changed vs what was expected” when auditing migration burden.

## `sources/security/openssl/doc/designs/ddd/WINDOWS.md`
- **Purpose:** Analyzes how Windows I/O models affect demo applicability, especially poll/select vs IOCP.
- **Important symbols/config:** Key distinction is readiness-based polling vs completion-based IOCP; maps demos by portability to IOCP.
- **Dependencies:** Windows socket behavior, WSAPoll history, and async frameworks like libuv.
- **Integration role:** Explains why memory-BIO demos (`ddd-05`, `ddd-06`) are critical for IOCP-compatible architectures.
- **Risks:** Platform-specific guidance is architectural, not executable code; implementers still need concrete Windows integration work.
- **Study notes:** Treat this as migration strategy guidance, not API reference.

## `sources/security/openssl/doc/designs/ddd/ddd-01-conn-blocking.c`
- **Purpose:** Minimal blocking client using `BIO_new_ssl_connect`; baseline “simplest usage” demo.
- **Important symbols/config:**
  - `create_ssl_ctx`, `new_conn`, `tx`, `rx`, `teardown`.
  - QUIC switch: `TLS_client_method()` vs `OSSL_QUIC_client_method()`.
  - Hostname verification via `SSL_set1_host`; QUIC requires ALPN setup.
- **Dependencies:** libssl/libcrypto; default trust store.
- **Integration role:** Reference baseline for smallest TLS→QUIC delta.
- **Risks:** Demo omits richer error handling and protocol negotiation realism (ALPN hardcoded `"dummy"`).
- **Study notes:** Good starting point for understanding context setup and cert validation flow.

## `sources/security/openssl/doc/designs/ddd/ddd-02-conn-nonblocking-threads.c`
- **Purpose:** Nonblocking managed-connection demo using BIO-level I/O and poll loop, with QUIC thread-assisted method.
- **Important symbols/config:**
  - `APP_CONN` tracks BIO + retry state.
  - `get_conn_fd`, `get_conn_pending_tx/rx` expose poll integration points.
  - QUIC path uses `BIO_get_rpoll_descriptor` and `SSL_net_*_desired`.
- **Dependencies:** `poll(2)`, OpenSSL nonblocking BIO behavior.
- **Integration role:** Demonstrates reduced app-side changes with thread-assisted QUIC API.
- **Risks:**
  - `conn->ssl` is never assigned but is read in QUIC polling helpers; this can break QUIC path.
  - Buffer BIO push may be irrelevant for QUIC and is mostly pedagogical.
- **Study notes:** Compare directly against `ddd-02-conn-nonblocking.c` to see thread-assisted simplification.

## `sources/security/openssl/doc/designs/ddd/ddd-02-conn-nonblocking.c`
- **Purpose:** Nonblocking managed-connection demo without thread-assisted QUIC; includes explicit event pumping support.
- **Important symbols/config:**
  - Same core API as threads variant plus QUIC-only `get_conn_pump_timeout` and `pump` (`SSL_handle_events`).
  - Timeout merging logic combines app timeout and QUIC event deadline.
  - Commentary documents QUIC incompatibility with network-side `BIO_f_buffer` semantics.
- **Dependencies:** `poll(2)`, `gettimeofday`/`timeval` helpers, OpenSSL QUIC event APIs.
- **Integration role:** Canonical example of explicit QUIC event-loop integration in poll-based apps.
- **Risks:**
  - `conn->ssl` is never assigned, yet QUIC helpers use it.
  - In QUIC ALPN failure branch, `conn` is leaked (`BIO_free_all(out)` then `return NULL`).
- **Study notes:** This file captures most nuanced migration mechanics (desired readiness + event timeout + pump).

## `sources/security/openssl/doc/designs/ddd/ddd-03-fd-blocking.c`
- **Purpose:** Blocking client where application owns socket creation and passes fd via `SSL_set_fd`.
- **Important symbols/config:**
  - `new_conn` sets connect state, hostname verification (`SSL_set1_host` + SNI).
  - QUIC changes transport socket to UDP (`SOCK_DGRAM/IPPROTO_UDP`) and requires ALPN.
- **Dependencies:** POSIX sockets, DNS (`getaddrinfo`), signals (`SIGPIPE`).
- **Integration role:** Represents common AOSF pattern with explicit socket lifecycle.
- **Risks:** Simplified resolver/socket setup (`AF_INET` only, single address path, blocking connect).
- **Study notes:** Useful for apps that cannot use `BIO_new_ssl_connect` and already own networking stack.

## `sources/security/openssl/doc/designs/ddd/ddd-04-fd-nonblocking.c`
- **Purpose:** Nonblocking fd-owned client using `SSL_read/SSL_write` + poll.
- **Important symbols/config:**
  - `APP_CONN` stores `SSL*`, fd, and WANT_* dependency flags.
  - `tx`/`rx` map `SSL_get_error` to `-2` (would block) and signal required poll direction.
  - QUIC path adds readiness via `SSL_net_*_desired`, deadlines via `SSL_get_event_timeout`, and `SSL_handle_events`.
- **Dependencies:** POSIX nonblocking socket (`fcntl(O_NONBLOCK)`), poll/time APIs.
- **Integration role:** Bridges common nonblocking socket code to QUIC with explicit state-machine pumping.
- **Risks:** No fd close in `teardown` (main owns cleanup discipline); demo error paths are intentionally coarse.
- **Study notes:** Strong template for existing poll-driven TLS clients migrating incrementally.

## `sources/security/openssl/doc/designs/ddd/ddd-05-mem-nonblocking.c`
- **Purpose:** Nonblocking memory-BIO architecture where app fully controls encrypted network I/O.
- **Important symbols/config:**
  - `BIO_new_bio_pair` (TLS) vs `BIO_new_bio_dgram_pair` (QUIC).
  - Split-plane API: `tx`/`rx` for plaintext, `read_net_tx`/`write_net_rx` for ciphertext/datagrams.
  - Capacity helpers: `net_rx_space`, `net_tx_avail`.
  - `pump` helper in driver shuttles between socket and BIO queues.
- **Dependencies:** OpenSSL BIO pair semantics, nonblocking socket I/O, poll loop.
- **Integration role:** Core pattern for frameworks needing transport abstraction or IOCP-style integration.
- **Risks:** QUIC datagram truncation risk if buffers too small; driver comment flags 1472-byte minimum concern.
- **Study notes:** Key file for understanding “OpenSSL as pure state machine” integration model.

## `sources/security/openssl/doc/designs/ddd/ddd-06-mem-uv.c`
- **Purpose:** Full async reactor integration using libuv + memory BIOs, with TLS/QUIC compile-time switch.
- **Important symbols/config:**
  - `APP_CONN` embeds SSL state + libuv handles (`uv_tcp_t` or `uv_udp_t` + QUIC timer).
  - Two-queue architecture:
    - Upper writes (`UPPER_WRITE_OP`) for app payload retries.
    - Lower writes (`LOWER_WRITE_OP`) for network flush from BIO.
  - Handshake/event flow via `handshake_ssl`, `flush_write_buf`, `set_rx`, callbacks.
  - QUIC timer loop uses `SSL_get_event_timeout` + `SSL_handle_events`.
- **Dependencies:** libuv event loop and socket primitives; OpenSSL QUIC/TLS APIs; memory BIO pairs.
- **Integration role:** Most production-like demo proving DDD API viability with a real async runtime and QUIC event scheduling.
- **Risks:** Complex callback/state interactions can hide lifecycle bugs; teardown blocks synchronously on async closes.
- **Study notes:** Best deep-dive file for real-world integration patterns (queueing, retries, callbacks, timer-driven QUIC maintenance).

