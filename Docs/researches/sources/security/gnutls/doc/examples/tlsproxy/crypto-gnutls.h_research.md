# Research: sources/security/gnutls/doc/examples/tlsproxy/crypto-gnutls.h

Source group: `group-026534-4bb4292f0b95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.gitignore`
- **Purpose:** Keeps local build/editor artifacts out of version control for the `tlsproxy` example.
- **Important entries:** `*~` (editor backups), `*.o` (object files), `tlsproxy` (built binary).
- **Dependencies/Integration:** Works with local build workflow; no runtime impact.
- **Risks:** Minimal. If build output name changes, stale artifacts may be committed unless ignore rules are updated.
- **Study notes:** Indicates a simple C build flow producing a single executable.

### `LICENSE`
- **Purpose:** Declares MIT license terms for the example code.
- **Important terms:** Broad reuse rights; requires copyright + permission notice retention; no warranty/liability.
- **Dependencies/Integration:** Governs redistribution/modification across all listed source files.
- **Risks:** Compliance risk if notice is omitted in derived distributions.
- **Study notes:** Standard permissive license; suitable for educational/sample reuse.

### `README.md`
- **Purpose:** Explains architecture and usage of `tlsproxy` as a non-blocking GnuTLS example.
- **Important symbols/configuration:** Modes (`client` default, `-s` server mode), TLS files (`-K/-C/-A`), hostname validation (`-H`), insecure toggle (`-i`), process behavior (`-n`), debug (`-d`).
- **Dependencies:** GnuTLS plus socket networking.
- **Integration role:** High-level map to module boundaries: `crypto.c` (TLS I/O loop), `buffer.c` (ring buffer), `tlsproxy.c` (CLI/socket plumbing).
- **Risks:** Option text says hostname extracted from `-C` in one line; implementation actually derives from connect address if unset (in client mode).
- **Study notes:** Best entry point for understanding runtime mode selection before reading code.

### `buffer.c`
- **Purpose:** Implements a circular/ring buffer used to decouple read/write pacing across plaintext and TLS sockets.
- **Important symbols/configuration:**
  - `struct buffer { buf,size,hwm,ridx,widx,empty }`
  - Span APIs: `bufGetReadSpan`, `bufGetWriteSpan`
  - State transitions: `bufDoneRead`, `bufDoneWrite`
  - Flow control helpers: `bufIsOverHWM`, `bufGetCount`, `bufGetFree`
- **Dependencies:** `buffer.h`, libc allocation, `ssize_t`.
- **Integration role:** Core transport backpressure mechanism in `tlssession_mainloop` (`plainToCrypt`, `cryptToPlain`).
- **Risks:**
  - No parameter validation (e.g., negative `size/hwm`, null buffer pointer).
  - Non-thread-safe by design.
  - Correctness depends on caller respecting span/done contract.
- **Study notes:** `empty` flag disambiguates `ridx == widx` (empty vs full), which is central to logic correctness.

### `buffer.h`
- **Purpose:** Public interface for ring buffer implementation.
- **Important symbols:** Opaque `buffer_t`; lifecycle (`bufNew`/`bufFree`); span-based I/O and state/query functions.
- **Dependencies:** `<stdlib.h>`, `<sys/types.h>` for `ssize_t`.
- **Integration role:** Allows transport loop to stay zero-copy-ish within contiguous spans.
- **Risks:** API does not encode ownership/nullability contracts; misuse can cause undefined behavior.
- **Study notes:** Opaque type keeps internal invariants encapsulated in `buffer.c`.

### `crypto-gnutls.c`
- **Purpose:** TLS session setup/verification and the non-blocking proxy data pump between encrypted and plaintext FDs.
- **Important symbols/configuration:**
  - `struct tlssession` holds GnuTLS creds/session, hostname, callbacks, debug flag.
  - `tlssession_new(...)`: credentials loading, trust store config, optional verification callback, SNI setup, default priority, server cert-request mode.
  - `verify_certificate_callback(...)`: peer cert + hostname/chain checks (unless insecure path disables callback registration).
  - `tlssession_mainloop(...)`: `select`-based loop with two ring buffers and `gnutls_record_recv/send`.
  - Constants: `BUF_SIZE=65536`, `BUF_HWM=3/4`.
- **Dependencies:** GnuTLS (`gnutls`, `x509`, `abstract`), POSIX sockets/select/fcntl, `buffer.*`.
- **Integration role:** Runtime core called by `tlsproxy.c`; bridges accepted socket and outbound socket with TLS on one side.
- **Risks:**
  - `tlssession_new` error path does not free allocated creds (`gnutls_certificate_free_credentials` missing), possible leak on setup failure.
  - In `GNUTLS_E_AGAIN` send path, `tls_wr_interrupted` is set but never reset on success; may cause repeated zero-length retry behavior.
  - Uses `select`, limiting FD scalability.
  - Server mode requests but does not validate client certs (`GNUTLS_CERT_REQUEST` only).
- **Study notes:** Good reference for handling `GNUTLS_E_INTERRUPTED` vs `GNUTLS_E_AGAIN` and combining TLS pending data with socket readiness.

### `crypto-gnutls.h`
- **Purpose:** Exposes TLS session abstraction and mainloop entry points.
- **Important symbols:** `tlssession_t` opaque handle; `tlssession_init`, `tlssession_new`, `tlssession_close`, `tlssession_mainloop`.
- **Dependencies:** Implied `va_list` usage in callback signature (header assumes caller context includes needed stdarg types).
- **Integration role:** Boundary between CLI/network orchestrator (`tlsproxy.c`) and TLS engine (`crypto-gnutls.c`).
- **Risks:** Callback signature relies on correct function prototype matching; no explicit include for `<stdarg.h>` here.
- **Study notes:** API is small and focused, making this a useful seam for replacing GnuTLS backend in experiments.

### `tlsproxy.c`
- **Purpose:** CLI parsing, address bind/connect setup, signal handling, accept loop, and per-connection handoff to TLS engine.
- **Important symbols/configuration:**
  - Globals for CLI state: `connectaddr`, `listenaddr`, `keyfile`, `certfile`, `cacertfile`, `hostname`, `insecure`, `nofork`, `server`.
  - Networking helpers: `bindtoaddress`, `connecttoaddress`.
  - Control flow: `runlistener` -> `runproxy` -> `tlssession_mainloop`.
  - Signals: `SIGINT`/`SIGTERM` set quit flag, `SIGPIPE` ignored.
- **Dependencies:** POSIX sockets/getaddrinfo/fork/signals, getopt, `crypto-gnutls.h`.
- **Integration role:** Top-level executable wiring plaintext/TLS direction based on `-s` mode.
- **Risks:**
  - `nofork` behavior appears inverted vs help text: code forks only when `nofork >= 2`; default path is single-process per accept.
  - Fixed `addr[128]` with `snprintf` truncation risk for long address strings.
  - `AI_PASSIVE` used in connect helper (unusual for active connect; mostly harmless if hostname provided).
  - Error handling sometimes prints generic messages (reduced diagnosability).
- **Study notes:** Main place to verify mode semantics: server mode TLS wraps accepted/listen side; client mode TLS wraps outbound/connect side.

